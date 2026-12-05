DST="$PWD/artifacts/v1.116-triton/rt-pzai-bplan-v1"

podman run --rm --pull=never --network none \
--cpus=2 --memory=6g --user 65532 \
-e HF_HOME=/tmp/hf-cache \
-e HF_HUB_OFFLINE=1 \
-e TRANSFORMERS_OFFLINE=1 \
-e PYTHONDONTWRITEBYTECODE=1 \
-v "${DST:?}/1:/model:ro" \
--entrypoint python3 \
localhost/rt-pzai-bplan-v1-triton:v1.116 \
-c '
import os, sys, json
import torch, transformers, numpy, pandas
import faiss, sklearn, sentencepiece, einops
print("DEPENDENCIES PASS")

with open("/model/model-settings.json") as f:
    settings = json.load(f)

for k, v in settings["parameters"]["extra"].items():
    os.environ[k] = str(v)

sys.path.insert(0, "/model/core-artifact")
sys.path.insert(0, "/model/utils/dependency-utils")

from pipeline import pipeline
p = pipeline()
p.load()
assert p.loaded
print("MODEL LOAD PASS")
'
