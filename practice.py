(
set -o pipefail

python3 - <<'PY' | podman exec -i bplan-triton-test python3 -c '
import json, sys, urllib.request

data = json.load(sys.stdin)

request = {
    "inputs": [{
        "name": "input_request",
        "shape": [1],
        "datatype": "BYTES",
        "data": [json.dumps(data["input"])]
    }],
    "outputs": [{"name": "output_response"}]
}

url = "http://127.0.0.1:8000/v2/models/rt-pzai-bplan-v1/infer"

opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)

req = urllib.request.Request(
    url,
    data=json.dumps(request).encode(),
    headers={"Content-Type": "application/json"}
)

with opener.open(req, timeout=120) as r:
    response = json.load(r)

actual = json.loads(response["outputs"][0]["data"][0])

assert "error_msg" not in actual, "Model returned an error"

pred = actual["jsonData"]["prediction"]
expected = data["expected"]["jsonData"]["prediction"]

assert pred, "Empty prediction"
print("TRITON INFERENCE PASS")

assert pred == expected, "Prediction differs from DS sample"
print("SAMPLE DS PARITY PASS")
'
import json
from pathlib import Path

p = Path("artifacts/v1.116/samples")

print(json.dumps({
    "input": json.loads((p / "sanity_input.json").read_text()),
    "expected": json.loads((p / "sanity_output.json").read_text())
}))
PY
)
