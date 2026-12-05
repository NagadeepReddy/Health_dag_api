podman exec -i channel-triton-test python3 - <<'PY'
import ast, os, sys, json, copy
import urllib.request
from pathlib import Path

name = "rt-pzai-channel-recommendation-v1"
root = Path("/models") / name / "1"

settings = json.loads(
    (root / "model-settings.json").read_text()
)
for k,v in settings["parameters"]["extra"].items():
    os.environ[k] = str(v)

sys.path.insert(0, str(root / "core-artifact"))
sys.path.insert(0, str(root / "utils/dependency-utils"))

from pipeline import pipeline
p = pipeline()
p.load()

tree = ast.parse(
    (root / "core-artifact/pipeline_test.py").read_text()
)

opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)

def ds(body):
    out = p.predict_raw(copy.deepcopy(body))
    assert "error_msg" not in out
    return json.loads(json.dumps(out["jsonData"]["prediction"]))

def triton(body):
    req = urllib.request.Request(
        f"http://127.0.0.1:8000/v2/models/{name}/infer",
        data=json.dumps({"inputs":[{
            "name":"input_request",
            "shape":[1],
            "datatype":"BYTES",
            "data":[json.dumps(body)]
        }]}).encode(),
        headers={"Content-Type":"application/json"}
    )
    with opener.open(req, timeout=120) as r:
        print("INFERENCE HTTP:", r.status)
        out = json.loads(json.load(r)["outputs"][0]["data"][0])
    assert "error_msg" not in out
    return out["jsonData"]["prediction"]

for node in tree.body:
    if not isinstance(node, ast.Assign):
        continue
    for t in node.targets:
        if not isinstance(t, ast.Name) or t.id not in (
            "DEV_REC_PAYLOAD", "ACC_REC_PAYLOAD"
        ):
            continue

        body = ast.literal_eval(node.value)
        a, b = ds(body), ds(body)
        c, d = triton(body), triton(body)

        print("\nCASE:", t.id)
        print("DS repeat match:", a == b)
        print("Triton repeat match:", c == d)
        print("DS vs Triton:", a == c)
        print("Differing fields:", [
            k for k in sorted(set(a) | set(c))
            if k not in a or k not in c or a[k] != c[k]
        ])
        print("DS isNewRcmd:", a.get("isNewRcmd"))
        print("Triton isNewRcmd:", c.get("isNewRcmd"))
PY
