"""Remove an explicitly allowlisted disposable tutorial application and schema."""
import argparse
from pathlib import Path
import subprocess

TARGETS = {
    'e29-legacy-page': ('E29_TARGET2', 829002),
    'e29-migration': ('E29_QUALIFIED', 829003),
    'e29-browser': ('E29_VISUAL', 829004),
    'e30-author': ('E30_AUTHOR_REPLAY', 830003),
    'e30-patch': ('E30_PATCH', 830001),
    'e30-migration': ('E30_MIGRATION', 830002),
}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('profile', choices=TARGETS)
    a = p.parse_args()
    schema, app = TARGETS[a.profile]
    sql = Path(__file__).with_suffix('.sql').read_text()
    sql = sql.replace("'&1'", "'" + schema + "'").replace('&2', str(app))
    result = subprocess.run([
        'podman', '--connection', 'apex-cicd', 'exec', '-i', '--user', 'oracle',
        'apex-db', 'sqlplus', '-s', '/', 'as', 'sysdba',
    ], input=sql, text=True, capture_output=True, timeout=90)
    print(result.stdout + result.stderr)
    if result.returncode or 'TUTORIAL_TARGET_REMOVED' not in result.stdout:
        raise SystemExit('Cleanup incomplete; inspect the reported Oracle error before retrying')

if __name__ == '__main__':
    main()
