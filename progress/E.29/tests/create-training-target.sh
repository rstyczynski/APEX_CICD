# Source this file in the E.29 Bash session to keep the saved connection available.
source "$E29_PROGRESS/sprint-work/E.29/checks.sh" &&
E29_SQL_HOME="$E29_WORK/private/sqlcl" &&
python3 "$E29_PROGRESS/sprint-work/E.29/training_target.py" start "$E29_WORK" &&
if [[ -n ${E29_LOCAL_PREVIEW_ROOT:-} ]]; then
  python3 - "$E29_WORK/private/e29-app-url" "$E29_LOCAL_PREVIEW_ROOT/.local-apex/e29-preview-app.js" <<'PYTHON'
import json
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile

url = Path(sys.argv[1]).read_text().strip()
destination = Path(sys.argv[2])
destination.parent.mkdir(parents=True, exist_ok=True)
with NamedTemporaryFile("w", dir=destination.parent, delete=False) as script:
    script.write("window.e29PreviewAppUrl = " + json.dumps(url) + ";\n")
Path(script.name).replace(destination)
PYTHON
fi
