python3 - <<'PY' | podman exec -i abandoned-cart-triton-test python3 -c '
import json, sys, urllib.request

payload = json.load(sys.stdin)

body = {
    "inputs": [{
        "name": "input_request",
        "shape": [1],
        "datatype": "BYTES",
        "data": [json.dumps(payload)]
    }]
}

req = urllib.request.Request(
    "http://127.0.0.1:8000/v2/models/rt-abandoned-cart-leads-v1/infer",
    data=json.dumps(body).encode(),
    headers={"Content-Type": "application/json"}
)

opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)
result = json.loads(opener.open(req, timeout=60).read())
output = json.loads(result["outputs"][0]["data"][0])
assert "error_msg" not in output
pred = output["jsonData"]["prediction"]

print("Propensity:", pred["propensityScore"])
print("Decile:", pred["decile"])

assert float(pred["propensityScore"]) == 0.0
assert str(pred["decile"]) == "1"
print("TRITON INFERENCE PASS")
print("SAMPLE DS PARITY PASS")
'
import ast, json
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
