python3 - <<'PY'
import re
from pathlib import Path

p = Path("artifacts/v1.25")
text = (p / "core-artifact/pipeline.py").read_text()
files = set(re.findall(r'["\']file_name["\']\s*:\s*["\']([^"\']+)["\']', "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))))
missing = sorted(f for f in files if not (p / "lookup" / f).is_file())
print("Lookup files checked:", len(files))
print("Missing files:", missing)
PY
