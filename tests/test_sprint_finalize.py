"""Exercise the sprint launcher without starting Codex or changing sprint state."""
import json
import os
import shutil
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "bin/sprint-finalize.sh"
MOCK = r'''#!/usr/bin/env python3
import json
import os
from pathlib import Path
import sys

args = sys.argv[1:]
if args == ["--broker", "stop"]:
    sys.exit(0)
capture = Path(os.environ["CAPTURE"])
previous = capture.read_text().splitlines() if capture.exists() else []
with capture.open("a") as output:
    output.write(json.dumps({"args": args, "cwd": os.getcwd()}) + "\n")
mode = os.environ["MOCK_MODE"]
missing = "codex-cli: thread not found in this broker instance: saved-thread; use --new"
active = "codex-cli: thread has active turn saved-turn; use --interrupt-pending"
if mode == "active" or (mode == "active_after_retry" and previous):
    print(active, file=sys.stderr)
    sys.exit(2)
if mode in ("recover_active", "recover_then_transient", "recover_after_retry"):
    active_call = 1 if mode == "recover_after_retry" else 0
    if len(previous) == active_call:
        print(active, file=sys.stderr)
        sys.exit(2)
    if mode == "recover_then_transient" and len(previous) == 1:
        print("codex-cli: connection reset by peer", file=sys.stderr)
        sys.exit(2)
if mode == "missing" or (mode == "missing_after_retry" and previous):
    print(missing, file=sys.stderr)
    sys.exit(2)
if mode in ("transient", "missing_stdout", "active_stdout") and not previous:
    print(active if mode == "active_stdout" else missing if mode == "missing_stdout" else "codex-cli: connection reset by peer",
          file=sys.stdout if mode in ("missing_stdout", "active_stdout") else sys.stderr)
    sys.exit(2)
state = Path(args[args.index("--state") + 1])
if not state.exists():
    state.write_text("saved state")
if mode == "signal":
    import signal
    os.kill(os.getppid(), signal.SIGINT)
complete = mode in ("retry", "transient", "missing_stdout", "active_stdout", "recover_active", "recover_then_transient", "recover_after_retry") and bool(previous)
print("Sprint status: COMPLETE")  # An interim status must never suffice.
if mode != "unmarked":
    print("Sprint result:")
    print("Sprint status: COMPLETE" if complete or mode == "error" else "Sprint status: INCOMPLETE")
sys.exit(130 if mode in ("interrupt", "signal") else 7 if mode == "error" else 0)
'''


class SprintFinalizeTest(unittest.TestCase):
    def setUp(self):
        checkout = tempfile.TemporaryDirectory(prefix="test-sprint-checkout-")
        self.addCleanup(checkout.cleanup)
        self.project_root = Path(checkout.name).resolve()
        (self.project_root / "bin").mkdir()
        shutil.copy2(SCRIPT, self.project_root / "bin/sprint-finalize.sh")
        shutil.copytree(ROOT / "etc", self.project_root / "etc")
        self.script = self.project_root / "bin/sprint-finalize.sh"

    def run_launcher(self, mode, *args):
        with tempfile.TemporaryDirectory(prefix="test-sprint-finalize-") as directory:
            root = Path(directory)
            cli = root / "codex-cli"
            cli.write_text(MOCK)
            cli.chmod(0o755)
            capture = root / "calls.jsonl"
            env = dict(os.environ, PATH=directory + os.pathsep + os.environ["PATH"],
                       CAPTURE=str(capture), MOCK_MODE=mode, TMPDIR=directory)
            result = subprocess.run(["bash", str(self.script), *args], cwd=directory,
                                    env=env, capture_output=True, text=True, timeout=30)
            calls = [json.loads(line) for line in capture.read_text().splitlines()] if capture.exists() else []
            pointer = self.project_root / ".codex-cli/sprint-finalize/E.18.last-run"
            self.saved_pointer = pointer.read_text() if pointer.exists() else None
            run = Path(self.saved_pointer.strip()) if self.saved_pointer else None
            self.saved_files = {str(p.relative_to(run)): p.read_bytes()
                                for p in run.rglob("*") if p.is_file()} if run and run.exists() else {}
            return result, calls

    def test_unavailable_saved_chat_stops_and_preserves_recovery_state(self):
        run = self.project_root / "previous-run"
        run.mkdir()
        original = {"thread.json": b'{"threadId":"saved-thread"}\n',
                    "sprint.txt": b"E.18\n", "prompt.txt": b"Original instructions.\n",
                    "attempt-1.txt": b"Earlier assistant output.\n"}
        for name, data in original.items():
            (run / name).write_bytes(data)
        result, calls = self.run_launcher("missing", "--sprint", "E.18", "--continue", str(run))
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(len(calls), 1)
        self.assertNotIn("--new", calls[0]["args"])
        self.assertNotIn("Retrying in the same chat", result.stderr)
        self.assertIn("Saved chat is unavailable", result.stderr)
        self.assertIn("without --continue", result.stderr)
        self.assertIn(str(run / "prompt.txt"), result.stderr)
        self.assertEqual(self.saved_pointer.strip(), str(run))
        for name, data in original.items():
            self.assertEqual(self.saved_files[name], data)
        diagnostics = [data for name, data in self.saved_files.items()
                       if name.endswith("attempt-1-stderr.txt")]
        self.assertEqual(len(diagnostics), 1)
        self.assertIn(b"thread not found in this broker instance", diagnostics[0])
        self.assertIn("thread not found in this broker instance", result.stderr)

    def test_unavailable_chat_during_automatic_retry_stops(self):
        result, calls = self.run_launcher("missing_after_retry", "--sprint", "E.18")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(len(calls), 2)
        self.assertIn("--new", calls[0]["args"])
        self.assertNotIn("--new", calls[1]["args"])
        self.assertIn("Saved chat is unavailable", result.stderr)

    def test_active_turn_recovers_automatically_in_same_chat(self):
        run = self.project_root / "previous run"
        run.mkdir()
        original = {"thread.json": b'{"threadId":"saved-thread"}\n',
                    "sprint.txt": b"E.18\n", "prompt.txt": b"Original instructions.\n",
                    "attempt-1.txt": b"Earlier assistant output.\n"}
        for name, data in original.items():
            (run / name).write_bytes(data)
        for mode, count in (("recover_active", 2), ("recover_then_transient", 3)):
            with self.subTest(mode=mode):
                result, calls = self.run_launcher(mode, "--sprint", "E.18",
                                                  "--continue", str(run))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(len(calls), count)
                self.assertIn("Recovering the active turn", result.stderr)
                self.assertEqual(self.saved_pointer.strip(), str(run))
                for index, call in enumerate(calls):
                    args = call["args"]
                    self.assertNotIn("--new", args)
                    self.assertEqual("--interrupt-pending" in args, index == 1)
                    self.assertEqual(args[args.index("--state") + 1], str(run / "thread.json"))
                    self.assertIn("Original instructions.", args[args.index("--prompt") + 1])
                self.assertEqual(calls[0]["args"][calls[0]["args"].index("--prompt") + 1],
                                 calls[1]["args"][calls[1]["args"].index("--prompt") + 1])
                for name, data in original.items():
                    self.assertEqual(self.saved_files[name], data)
                self.assertTrue(any(b"thread has active turn saved-turn" in data
                                    for name, data in self.saved_files.items()
                                    if name.endswith("attempt-1-stderr.txt")))

    def test_active_turn_during_automatic_retry_recovers(self):
        result, calls = self.run_launcher("recover_after_retry", "--sprint", "E.18")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(calls), 3)
        self.assertIn("--new", calls[0]["args"])
        self.assertTrue(all("--new" not in call["args"] for call in calls[1:]))
        self.assertEqual(["--interrupt-pending" in call["args"] for call in calls],
                         [False, False, True])
        self.assertEqual(len({call["args"][call["args"].index("--state") + 1]
                              for call in calls}), 1)

    def test_persistent_active_turn_stops_after_one_recovery(self):
        result, calls = self.run_launcher("active_after_retry", "--sprint", "E.18")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(len(calls), 3)
        self.assertIn("--new", calls[0]["args"])
        self.assertNotIn("--new", calls[1]["args"])
        self.assertNotIn("--new", calls[2]["args"])
        self.assertIn("--interrupt-pending", calls[2]["args"])
        self.assertIn("Cannot automatically recover", result.stderr)

    def test_active_turn_without_saved_state_never_creates_replacement(self):
        result, calls = self.run_launcher("active", "--sprint", "E.18")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(len(calls), 1)
        self.assertIn("Cannot automatically recover", result.stderr)

    def test_explicit_interruption_is_once_only_and_not_repeated_automatically(self):
        run = self.project_root / "previous-run"
        run.mkdir()
        for name, value in {"thread.json": '{"threadId":"saved-thread"}\n',
                            "sprint.txt": "E.18\n", "prompt.txt": "Original instructions.\n"}.items():
            (run / name).write_text(value)
        for mode, count, status in (("transient", 2, 0), ("active", 1, 2)):
            with self.subTest(mode=mode):
                result, calls = self.run_launcher(mode, "--sprint", "E.18", "--continue",
                                                  str(run), "--interrupt-pending")
                self.assertEqual(result.returncode, status, result.stderr)
                self.assertEqual(len(calls), count)
                self.assertIn("--interrupt-pending", calls[0]["args"])
                self.assertTrue(all("--interrupt-pending" not in call["args"] for call in calls[1:]))
                self.assertTrue(all("--new" not in call["args"] for call in calls))

    def test_transient_failure_and_assistant_diagnostic_text_still_retry(self):
        run = self.project_root / "previous-run"
        run.mkdir()
        for name, value in {"thread.json": "saved state", "sprint.txt": "E.18\n",
                            "prompt.txt": "Original instructions.\n"}.items():
            (run / name).write_text(value)
        for mode in ("transient", "missing_stdout", "active_stdout"):
            with self.subTest(mode=mode):
                result, calls = self.run_launcher(mode, "--sprint", "E.18", "--continue", str(run))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(len(calls), 2)
                self.assertTrue(all("--new" not in call["args"] for call in calls))
                self.assertTrue(all("--interrupt-pending" not in call["args"] for call in calls))

    def test_retry_resumes_checkout_and_preserves_literal_instructions(self):
        literal = 'Keep $(do-not-execute) and `literal text`.'
        result, calls = self.run_launcher("retry", "--sprint", "E.18",
                                          "--extra-prompt", literal,
                                          "--extra-prompt", "Check compatibility.")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(calls), 2)
        self.assertIn("--new", calls[0]["args"])
        self.assertNotIn("--new", calls[1]["args"])
        states = []
        for call in calls:
            self.assertEqual(call["cwd"], str(self.project_root))
            args = call["args"]
            states.append(args[args.index("--state") + 1])
            prompt = args[args.index("--prompt") + 1]
            self.assertIn("Additional instructions for Sprint E.18:", prompt)
            self.assertIn(literal + "\n\nCheck compatibility.", prompt)
            self.assertNotIn("Sprint E.17", prompt)
        self.assertEqual(states[0], states[1])
        master = (ROOT / "etc/sprint-finalize-master.prompt").read_text().rstrip("\n")
        expected = master.replace("${sprint}", "E.18")
        expected += "\n\nAdditional instructions for Sprint E.18:\n" + literal + "\n\nCheck compatibility."
        first_args, retry_args = (call["args"] for call in calls)
        self.assertEqual(first_args[first_args.index("--prompt") + 1], expected)
        retry = (ROOT / "etc/sprint-finalize-retry.prompt").read_text().rstrip("\n")
        retry = retry.replace("${sprint}", "E.18").replace("${rc}", "0").replace("${prompt}", expected)
        self.assertEqual(retry_args[retry_args.index("--prompt") + 1], retry)

    def test_incomplete_unmarked_and_failed_process_exhaust_retries(self):
        for mode in ("incomplete", "unmarked", "error"):
            with self.subTest(mode=mode):
                result, calls = self.run_launcher(mode, "--sprint", "E.18")
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(len(calls), 10)

    def test_interruption_is_not_retried(self):
        for mode in ("interrupt", "signal"):
            with self.subTest(mode=mode):
                result, calls = self.run_launcher(mode, "--sprint", "E.18")
                self.assertEqual(result.returncode, 130)
                self.assertEqual(len(calls), 1)
                self.assertIn("Resume with:", result.stderr)

    def test_continue_after_interruption_preserves_thread_prompt_and_logs(self):
        with tempfile.TemporaryDirectory(prefix="test-sprint-resume-") as directory:
            root = Path(directory)
            cli = root / "codex-cli"
            cli.write_text(MOCK)
            cli.chmod(0o755)
            capture = root / "calls.jsonl"
            env = dict(os.environ, PATH=directory + os.pathsep + os.environ["PATH"],
                       CAPTURE=str(capture), MOCK_MODE="signal", TMPDIR=directory)

            def invoke(*args):
                return subprocess.run(["bash", str(self.script), "--sprint", "E.18", *args],
                                      cwd=directory, env=env, capture_output=True,
                                      text=True, timeout=30)

            result = invoke("--extra-prompt", "Preserve original instructions.")
            self.assertEqual(result.returncode, 130, result.stderr)
            first = json.loads(capture.read_text().splitlines()[0])["args"]
            state = first[first.index("--state") + 1]
            run_dir = Path(state).parent
            log = (run_dir / "attempt-1.txt").read_bytes()
            env["MOCK_MODE"] = "retry"
            result = invoke("--continue", "--extra-prompt", "Error fixed.")
            self.assertEqual(result.returncode, 0, result.stderr)
            calls = [json.loads(line)["args"] for line in capture.read_text().splitlines()]
            self.assertEqual(len(calls), 2)
            resumed = calls[1]
            self.assertNotIn("--new", resumed)
            self.assertEqual(resumed[resumed.index("--state") + 1], state)
            prompt = resumed[resumed.index("--prompt") + 1]
            self.assertIn("Continue and finalize Sprint E.18", prompt)
            self.assertIn("Preserve original instructions.", prompt)
            self.assertIn("Error fixed.", prompt)
            self.assertEqual((run_dir / "attempt-1.txt").read_bytes(), log)
            self.assertEqual(len(list(run_dir.glob("continue.*/attempt-1.txt"))), 1)

            # Another sprint must never silently attach to this sprint's thread.
            result = invoke("--continue", "--sprint", "E.19")
            self.assertEqual(result.returncode, 2)
            self.assertIn("No saved run for Sprint E.19", result.stderr)
            result = invoke("--continue", str(run_dir), "--sprint", "E.19")
            self.assertEqual(result.returncode, 2)
            self.assertIn("Cannot continue Sprint E.19", result.stderr)
            (run_dir / "thread.json").unlink()
            result = invoke("--continue", str(run_dir))
            self.assertEqual(result.returncode, 2)
            self.assertIn("thread.json", result.stderr)
            self.assertEqual(len(capture.read_text().splitlines()), 2)

            # A new run supersedes the previous one for the same sprint.
            result = invoke()
            self.assertEqual(result.returncode, 0, result.stderr)
            latest = json.loads(capture.read_text().splitlines()[-1])["args"]
            latest_state = latest[latest.index("--state") + 1]
            self.assertNotEqual(latest_state, state)
            result = invoke("--continue")
            self.assertEqual(result.returncode, 0, result.stderr)
            resumed = json.loads(capture.read_text().splitlines()[-1])["args"]
            self.assertEqual(resumed[resumed.index("--state") + 1], latest_state)
            self.assertNotIn("--new", resumed)

    def test_help_and_invalid_arguments_never_launch(self):
        for args, expected in (([], 2), (["--help"], 0), (["--sprint"], 2),
                               (["--extra-prompt", "Check compatibility."], 2),
                               (["--extra-prompt"], 2), (["--unknown"], 2),
                               (["--continue"], 2),
                               (["--sprint", "E.18", "--interrupt-pending"], 2),
                               (["--sprint", "E.18", "--continue"], 2),
                               (["--sprint", "../E.18"], 2),
                               (["--sprint", ""], 2)):
            with self.subTest(args=args):
                result, calls = self.run_launcher("retry", *args)
                self.assertEqual(result.returncode, expected)
                self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
