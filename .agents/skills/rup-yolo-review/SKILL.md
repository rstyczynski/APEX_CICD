---
name: rup-yolo-review
description: Run independent Codex review rounds at the end of executed RUP Strikes Back phases when an active YOLO sprint defines a Review profile. Use the existing round-record convention for the prompt, findings, response, and decisions.
---

# Review a YOLO sprint phase

Use this skill only during an authorized sprint cycle when the active sprint has `Mode: YOLO` and a configured `Review` profile. The manager owns scope, corrections, evidence, and phase transitions. The reviewer assesses the phase as a separate read-only agent.

1. At the end of each executed phase, identify the phase exit criteria and record the full baseline commit plus any working-tree diff or untracked phase artifacts in scope. Use the phase's artifact stem for the review. Read the [existing round contract](../rup-external-review/references/round-contract.md) for round numbering, filenames, headers, stable finding IDs, responses, and closure. Apply those record conventions to this internal exchange.
2. Save the round prompt with the sprint and phase, `Review` profile, exact revision and working changes in scope, evidence paths, relevant acceptance criteria, and prior findings to recheck. Create an independent subagent with `fork_turns: none` and the configured model and reasoning effort. Give it the prompt and the minimum relevant inputs. Ask for findings with severity, code or document location, failure impact, and evidence, or an explicit statement that no findings were found. Ask it to distinguish observations from risks and report verification limits. Its task is read-only and has no authority for external actions.
3. Wait for the reviewer and preserve its response as the review file. The manager answers findings against the evidence and records corrections, reasons for deferrals or rejections, and closure criteria. Fix any finding that would invalidate the phase exit criteria and have the reviewer recheck the changed revision in the next numbered round. Carry forward stable finding IDs. If a necessary finding cannot be resolved within the authorized sprint scope, leave the phase pending and report the decision needed.
4. Advance only after the configured review has returned and all findings that affect the phase exit criteria have been resolved with evidence. Link the review from the phase record. If the selected model or reasoning effort cannot be used, report that the review is pending. Apply the sprint's existing test, handover, and external-action rules throughout.
