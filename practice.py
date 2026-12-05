python3 - <<'PY'
import json, subprocess
from pathlib import Path

src = Path("artifacts/v1.116").resolve()
payload = (src / "samples/sanity_input.json").read_text()
expected = json.loads(
    (src / "samples/sanity_output.json").read_text()
)["jsonData"]["prediction"]

def run(cmd, label):
    r = subprocess.run(
        cmd, input=payload, text=True,
        capture_output=True
    )
    if r.returncode:
        raise SystemExit(label + " FAILED; exit code "
                         + str(r.returncode))
    return json.loads(r.stdout)

triton = run([
    "podman", "exec", "-i", "bplan-triton-test",
    "python3", "-c", '''
import json, sys, urllib.request
body = {"inputs": [{
    "name": "input_request",
    "shape": [1],
    "datatype": "BYTES",
    "data": [sys.stdin.read()]
}]}
url = "http://127.0.0.1:8000/v2/models/rt-pzai-bplan-v1/infer"
opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({})
)
req = urllib.request.Request(
    url, json.dumps(body).encode(),
    {"Content-Type": "application/json"}
)
with opener.open(req, timeout=120) as r:
    out = json.loads(json.load(r)["outputs"][0]["data"][0])
assert "error_msg" not in out
print(json.dumps(out["jsonData"]["prediction"]))
'''
], "Triton inference")

subprocess.run(
    ["podman", "stop", "bplan-triton-test"],
    check=True, stdout=subprocess.DEVNULL
)

owner = src.stat()

ds = run([
    "podman", "run", "--rm", "-i", "--pull=never",
    "--network", "none", "--cpus=2", "--memory=6g",
    "--user", f"{owner.st_uid}:{owner.st_gid}",
    "-e", "HF_HOME=/tmp/hf-cache",
    "-e", "HF_HUB_OFFLINE=1",
    "-e", "TRANSFORMERS_OFFLINE=1",
    "-e", "PYTHONDONTWRITEBYTECODE=1",
    "-v", f"{src}:/model:ro",
    "--entrypoint", "python3",
    "localhost/rt-pzai-bplan-v1-triton:v1.116",
    "-c", '''
import os, sys, json, contextlib
payload = json.load(sys.stdin)
with contextlib.redirect_stdout(sys.stderr):
    with open("/model/model-settings.json") as f:
        settings = json.load(f)
    for k,v in settings["parameters"]["extra"].items():
        os.environ[k] = str(v)
    sys.path.insert(0, "/model/core-artifact")
    sys.path.insert(0, "/model/utils/dependency-utils")
    from pipeline import pipeline
    p = pipeline()
    p.load()
    result = p.predict_raw(payload)
print(json.dumps(result["jsonData"]["prediction"]))
'''
], "Original DS inference")

print("FRESH DS INFERENCE PASS")
print("Triton vs Fresh DS:",
      "PASS" if triton == ds else "FAIL")
print("Fresh DS vs Saved Sample:",
      "PASS" if ds == expected else "FAIL")
PY
