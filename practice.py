python3 - <<'PY' | podman run --rm -i --pull=never \
--network none --cpus=2 --memory=6g \
-e HF_HOME=/tmp/hf-cache \
-e HF_HUB_OFFLINE=1 \
-e TRANSFORMERS_OFFLINE=1 \
-e torchThread=2 \
-v "${DST:?}/1:/model:ro" \
--entrypoint python3 \
localhost/rt-abandoned-cart-leads-v1-triton:v1.25 \
-c '
import sys, json
payload = json.load(sys.stdin)
sys.path.insert(0, "/model/core-artifact")
from pipeline import pipeline
p = pipeline()
p.load()
result = p.predict_raw(payload)
pred = result["jsonData"]["prediction"]
assert "propensityScore" in pred
assert "decile" in pred
print("Propensity:", pred["propensityScore"])
print("Decile:", pred["decile"])
print("DS INFERENCE PASS")
'
import ast
import json
from pathlib import Path

tree = ast.parse(Path(
    "artifacts/v1.25/core-artifact/pipeline_test.py"
).read_text())

for node in tree.body:
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
        call = node.value
        if getattr(call.func, "attr", "") == "predict_raw":
            print(json.dumps(json.loads(ast.literal_eval(call.args[0]))))
            break
PY
