DST=/application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1/artifacts/v1.116-triton/rt-pzai-bplan-v1

podman run --rm --pull=never \
--network none --cpus=2 --memory=6g \
--shm-size=256m --user 65532 \
-e HF_HOME=/tmp/hf-cache \
-e HF_HUB_OFFLINE=1 \
-e TRANSFORMERS_OFFLINE=1 \
-e PYTHONDONTWRITEBYTECODE=1 \
-v "$DST/1:/model:ro" \
-w /model/core-artifact \
--entrypoint python3 \
localhost/rt-pzai-bplan-v1-triton:v1.116 \
-c '
import os, sys, json, runpy

with open("/model/model-settings.json") as f:
    settings = json.load(f)

for k,v in settings["parameters"]["extra"].items():
    os.environ[k] = str(v)

sys.path.insert(0, "/model/utils/dependency-utils")
sys.path.insert(0, "/model/core-artifact")

runpy.run_path(
    "test_samples/test_apple_tv_music_perks.py",
    run_name="__main__"
)
'
