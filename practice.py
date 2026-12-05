SRC=artifacts/v1.116

grep -nE '^(from |import |(ARTIFACT_PATH|CONFIG_DIRS|LOOKUP_DIRS|DEVICE)[[:space:]]*=)' \
"$SRC/core-artifact/pipeline.py"

find "$SRC" -name config.py

python3 - <<'PY'
import json
from pathlib import Path

for f in Path("artifacts/v1.116/samples").glob("*.json"):
    d = json.loads(f.read_text())
    print(f.name, type(d).__name__)
    if isinstance(d, dict):
        print("Keys:", list(d))
PY
