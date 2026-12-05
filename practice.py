(
set -o pipefail

python3 - <<'PY' | podman exec -i bplan-triton-test python3 -c '
import json, sys, urllib.request
from collections import Counter

data = json.load(sys.stdin)
base = "http://127.0.0.1:8000"
opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)

for path in ["/v2/health/live",
             "/v2/health/ready",
             "/v2/models/rt-pzai-bplan-v1/ready"]:
    with opener.open(base + path, timeout=30) as r:
        print(path, "HTTP", r.status)
        assert r.status == 200

body = {"inputs": [{
    "name": "input_request",
    "shape": [1],
    "datatype": "BYTES",
    "data": [json.dumps(data["input"])]
}]}

req = urllib.request.Request(
    base + "/v2/models/rt-pzai-bplan-v1/infer",
    json.dumps(body).encode(),
    {"Content-Type": "application/json"}
)

with opener.open(req, timeout=120) as r:
    print("INFERENCE HTTP", r.status)
    assert r.status == 200
    actual = json.loads(json.load(r)["outputs"][0]["data"][0])

assert "error_msg" not in actual

a = actual["jsonData"]["prediction"]
b = data["expected"]["jsonData"]["prediction"]

diff = Counter()

def compare(a, b, path="prediction"):
    if isinstance(a, dict) and isinstance(b, dict):
        if a.keys() != b.keys():
            diff[(path, "Different keys")] += 1
        for k in a.keys() & b.keys():
            compare(a[k], b[k], path + "." + k)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            diff[(path, "Different length")] += 1
        for x, y in zip(a, b):
            compare(x, y, path + "[]")
    elif a != b:
        diff[(path, "Different value")] += 1

compare(a, b)

print("Mismatch summary:")
for (path, reason), count in diff.most_common(30):
    print(path, reason, count)

print("SAVED DS PARITY:", "FAIL" if diff else "PASS")
'
import json
from pathlib import Path
p = Path("artifacts/v1.116/samples")
print(json.dumps({
    "input": json.loads((p/"sanity_input.json").read_text()),
    "expected": json.loads((p/"sanity_output.json").read_text())
}))
PY
)
