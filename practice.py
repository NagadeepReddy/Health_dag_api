cd /application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1

echo "Our source commit:"
git rev-parse HEAD^

echo "Current development commit:"
git ls-remote origin refs/heads/development

python3 - <<'PY'
import json
from pathlib import Path

p = Path("artifacts/v1.116")

settings = json.loads((p/"model-settings.json").read_text())
sample = json.loads((p/"samples/sanity_output.json").read_text())

print("Current model version:",
      settings["parameters"]["extra"].get("modelVersion"))

print("Saved sanity model version:",
      sample.get("modelDetails", {}).get("modelVersion"))
PY
