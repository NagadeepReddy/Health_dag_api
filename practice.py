podman exec -i channel-triton-test python3 - <<'PY'
import os, sys, json, ast, copy, gc, random
import torch
import numpy as np
from pathlib import Path

root = Path("/models/rt-pzai-channel-recommendation-v1/1")

settings = json.loads(
    (root / "model-settings.json").read_text()
)
for k,v in settings["parameters"]["extra"].items():
    os.environ[k] = str(v)

sys.path.insert(0, str(root / "core-artifact"))
sys.path.insert(0, str(root / "utils/dependency-utils"))

from pipeline import pipeline

tree = ast.parse(
    (root / "core-artifact/pipeline_test.py").read_text()
)

payloads = {}
for node in tree.body:
    if isinstance(node, ast.Assign):
        for t in node.targets:
            if isinstance(t, ast.Name) and t.id in (
                "DEV_REC_PAYLOAD", "ACC_REC_PAYLOAD"
            ):
                payloads[t.id] = ast.literal_eval(node.value)

assert len(payloads) == 2
results = []

for seed in [11, 22, 11]:
    torch.manual_seed(seed)
    np.random.seed(seed)
    random.seed(seed)

    p = pipeline()
    p.load()

    result = {}
    for label, body in payloads.items():
        out = p.predict_raw(copy.deepcopy(body))
        pred = out["jsonData"]["prediction"]
        assert pred["isNewRcmd"] is True
        result[label] = pred["channels"]
        print("Seed:", seed, label, pred["channels"])

    results.append(result)
    del p
    gc.collect()

print("Different seed match:", results[0] == results[1])
print("Same seed match:", results[0] == results[2])
PY
