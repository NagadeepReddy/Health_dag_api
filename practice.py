podman exec -i channel-triton-test python3 - <<'PY'
import ast, os, sys, json, copy
import urllib.request
from pathlib import Path

name = "rt-pzai-channel-recommendation-v1"
root = Path("/models") / name / "1"
base = "http://127.0.0.1:8000"

opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)

for path in [
    "/v2/health/live",
    "/v2/health/ready",
    f"/v2/models/{name}/ready"
]:
    with opener.open(base + path, timeout=30) as r:
        assert r.status == 200
        print(path, "HTTP", r.status)

settings = json.loads(
    (root / "model-settings.json").read_text()
)

for k, v in settings["parameters"]["extra"].items():
    os.environ[k] = str(v)

sys.path.insert(0, str(root / "core-artifact"))
sys.path.insert(0, str(root / "utils/dependency-utils"))

from pipeline import pipeline

p = pipeline()
p.load()

tree = ast.parse(
    (root / "core-artifact/pipeline_test.py").read_text()
)

payloads = {}

for node in tree.body:
    if isinstance(node, ast.Assign):
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id in (
                "DEV_REC_PAYLOAD", "ACC_REC_PAYLOAD"
            ):
                payloads[target.id] = ast.literal_eval(node.value)

assert len(payloads) == 2
real_inference = 0

for label, body in payloads.items():
    expected = p.predict_raw(copy.deepcopy(body))
    expected = json.loads(json.dumps(expected))
    assert "error_msg" not in expected

    request = {
        "inputs": [{
            "name": "input_request",
            "shape": [1],
            "datatype": "BYTES",
            "data": [json.dumps(body)]
        }]
    }

    req = urllib.request.Request(
        base + f"/v2/models/{name}/infer",
        data=json.dumps(request).encode(),
        headers={"Content-Type": "application/json"}
    )

    with opener.open(req, timeout=120) as r:
        assert r.status == 200
        print(label, "INFERENCE HTTP", r.status)
        actual = json.loads(json.load(r)["outputs"][0]["data"][0])

    assert "error_msg" not in actual

    a = actual["jsonData"]["prediction"]
    b = expected["jsonData"]["prediction"]

    assert a == b, label + " PARITY FAIL"
    assert actual["modelDetails"]["modelVersion"] == "v1.13"

    print(label, "FRESH DS PARITY PASS")
    print("isNewRcmd:", a.get("isNewRcmd"))

    if a.get("isNewRcmd") is True and a.get("channels"):
        real_inference += 1

print("Channel recommendation cases:", real_inference)
assert real_inference > 0, "Only fallback paths tested"
print("CHANNEL SANITY PASS")
PY
