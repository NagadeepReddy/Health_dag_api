python3 - <<'PY'
import json
import subprocess
from pathlib import Path

repo = Path("/application/sajjna8/tfy_triton_work/rt-pzai-churn-v2")
src = repo / "artifacts/v2.5"

cases = {}
for p in sorted((src / "samples").glob("*.json")):
    body = json.loads(p.read_text())
    if isinstance(body, dict) and "Events" in body and "profile" in body:
        cases[p.name] = body

assert cases, "No DS sample inputs found"

code = r'''
import os, sys, json, copy, logging, contextlib
import urllib.request
from pathlib import Path

cases = json.load(sys.stdin)
name = "rt-pzai-churn-v2"
root = Path("/models") / name / "1"

settings = json.loads((root / "model-settings.json").read_text())
for k, v in settings["parameters"]["extra"].items():
    os.environ[k] = str(v)

sys.path.insert(0, str(root / "core-artifact"))
sys.path.insert(0, str(root / "utils/dependency-utils"))

opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)
base = "http://127.0.0.1:8000"

for path in [
    "/v2/health/live",
    "/v2/health/ready",
    f"/v2/models/{name}/ready"
]:
    with opener.open(base + path, timeout=30) as r:
        assert r.status == 200
        print(path, "HTTP 200", flush=True)

logging.disable(logging.CRITICAL)

with open(os.devnull, "w") as quiet:
    with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
        from pipeline import pipeline
        p = pipeline()
        p.load()

    for label, body in cases.items():
        with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
            expected = p.predict_raw(copy.deepcopy(body))

        req = urllib.request.Request(
            base + f"/v2/models/{name}/infer",
            data=json.dumps({"inputs":[{
                "name":"input_request",
                "shape":[1],
                "datatype":"BYTES",
                "data":[json.dumps(body)]
            }]}).encode(),
            headers={"Content-Type":"application/json"}
        )

        with opener.open(req, timeout=120) as r:
            assert r.status == 200
            actual = json.loads(
                json.load(r)["outputs"][0]["data"][0]
            )

        assert "error_msg" not in actual, label
        a = actual["jsonData"]["prediction"]
        b = expected["jsonData"]["prediction"]

        assert a == b, label + " DS PARITY FAIL"

        for category in ["churn", "port_out", "gamers"]:
            s = a["predict_score"][category]
            assert 0 <= s["orig_score_value"] <= 1
            assert 0 <= s["adj_score_churn"] <= 1
            assert 1 <= s["score_decile"] <= 10
            assert 1 <= s["score_centile"] <= 100

        assert actual["modelDetails"]["modelVersion"] == "v2.5"
        assert "infraMetadata" in actual["transactionMetadata"]

        print(label, "HTTP 200 / DS PARITY / SANITY PASS", flush=True)

print("ALL DS SAMPLE CHECKS PASSED", flush=True)
'''

subprocess.run(
    ["podman", "exec", "-i", "churn-triton-test",
     "python3", "-c", code],
    input=json.dumps(cases),
    text=True,
    check=True
)
PY
