SRC=artifacts/v2.5

cat artifacts/baseImage/Dockerfile

grep -nE '^(import |from )' \
"$SRC"/utils/dependency-utils/*.py

grep -nE 'def inference|\.eval\(|no_grad|manual_seed' \
"$SRC/core-artifact/pipeline.py"

python3 - <<'PY'
import json
from pathlib import Path

for p in sorted(Path("artifacts/v2.5/samples").glob("*.json")):
    d = json.loads(p.read_text())
    print(p.name, list(d) if isinstance(d, dict) else type(d).__name__)

d = json.loads(Path("artifacts/sanityCheck/config.json").read_text())
print("Sanity cases:", len(d))
for k, v in d.items():
    print(k, "Payload keys:", list(v.get("payload", {})))
PY
