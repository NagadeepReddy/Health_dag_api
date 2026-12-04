cat > "$DST/test_triton_client.py" <<'PY'
import ast
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

source = Path(__file__).resolve().parents[2] / "v1.25/core-artifact/pipeline_test.py"
tree = ast.parse(source.read_text())

for node in tree.body:
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
        if getattr(node.value.func, "attr", "") == "predict_raw":
            payload = json.loads(ast.literal_eval(node.value.args[0]))
            break
else:
    raise RuntimeError("Test payload not found")

body = {
    "inputs": [{
        "name": "input_request",
        "shape": [1],
        "datatype": "BYTES",
        "data": [json.dumps(payload)]
    }],
    "outputs": [{"name": "output_response"}]
}

port = int(sys.argv[1])
url = f"http://127.0.0.1:{port}/v2/models/rt-abandoned-cart-leads-v1/infer"

req = Request(url, json.dumps(body).encode(),
              {"Content-Type": "application/json"})

with urlopen(req, timeout=60) as res:
    result = json.loads(res.read())

output = json.loads(result["outputs"][0]["data"][0])
assert "error_msg" not in output, "Model returned an error"
assert output["jsonData"]["prediction"], "Empty prediction"
print("Inference smoke test PASS")
PY

ls -lh "$DST/test_triton_client.py"
