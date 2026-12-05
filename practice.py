python3 - <<'PY'
import json, re
from pathlib import Path

p = Path("artifacts/v1.116/samples")

for name, section in [
    ("sanity_input.json", "serviceHeader"),
    ("sanity_output.json", "transactionMetadata")
]:
    d = json.loads((p/name).read_text())
    dates = re.findall(
        r"\b\d{4}-\d{2}-\d{2}\b",
        json.dumps(d.get(section, {}))
    )
    print(name, "Dates:", sorted(set(dates)))
PY

git log -1 --format='%h %ai %s' -- artifacts/v1.116/samples/
