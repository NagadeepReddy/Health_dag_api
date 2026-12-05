podman exec -i channel-triton-test python3 - <<'PY'
import os, sys, json, ast, copy, torch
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

original = torch.nn.Module.load_state_dict

def checked_load(self, *args, **kwargs):
    result = original(self, *args, **kwargs)
    print("Missing weights:", result.missing_keys)
    print("Unexpected weights:", result.unexpected_keys)
    return result

torch.nn.Module.load_state_dict = checked_load

from pipeline import pipeline
p = pipeline()
p.load()

tree = ast.parse(
    (root / "core-artifact/pipeline_test.py").read_text()
)

opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)

for node in tree.body:
    if not isinstance(node, ast.Assign):
        continue
    for t in node.targets:
        if not isinstance(t, ast.Name) or t.id not in (
            "DEV_REC_PAYLOAD", "ACC_REC_PAYLOAD"
        ):
            continue

        body = ast.literal_eval(node.value)
        expected = p.predict_raw(copy.deepcopy(body))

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
            actual = json.loads(
                json.load(r)["outputs"][0]["data"][0]
            )

        print("\nCASE:", t.id)
        print("DS channels:",
              expected["jsonData"]["prediction"]["channels"])
        print("Triton channels:",
              actual["jsonData"]["prediction"]["channels"])
PY
