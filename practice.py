python3 - <<'PY'
import json
import subprocess
from pathlib import Path

repo = Path("/application/sajjna8/tfy_triton_work/rt-pzai-churn-v2")
config = json.loads(
    (repo / "artifacts/sanityCheck/config.json").read_text()
)

def extract(obj):
    found = []
    if isinstance(obj, dict):
        if "Events" in obj and "profile" in obj:
            return [obj]
        for v in obj.values():
            found.extend(extract(v))
    elif isinstance(obj, list):
        for v in obj:
            found.extend(extract(v))
    return found

cases = {}
assert len(config) == 4

for name, case in config.items():
    matches = extract(case["payload"]["serviceRequest"])
    assert len(matches) == 1, f"{name}: Payload mapping needs inspection"
    cases[name] = matches[0]

code = r'''
import json, sys, urllib.request

opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)

url = "http://127.0.0.1:8000/v2/models/rt-pzai-churn-v2/infer"

for name, body in json.load(sys.stdin).items():
    req = urllib.request.Request(
        url,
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
        out = json.loads(json.load(r)["outputs"][0]["data"][0])

    assert "error_msg" not in out, name
    scores = out["jsonData"]["prediction"]["predict_score"]

    for category in ["churn", "port_out", "gamers"]:
        s = scores[category]
        assert 0 <= s["orig_score_value"] <= 1
        assert 0 <= s["adj_score_churn"] <= 1
        assert 1 <= s["score_decile"] <= 10
        assert 1 <= s["score_centile"] <= 100

    print(name, "HTTP 200 / 12 SANITY ASSERTIONS PASS")

print("ALL FOUR DS SANITY CASES PASSED")
'''

subprocess.run(
    ["podman", "exec", "-i", "churn-triton-test",
     "python3", "-c", code],
    input=json.dumps(cases),
    text=True,
    check=True
)
PY
