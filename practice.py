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
import os, sys, json, subprocess
from pathlib import Path

with open("/model/model-settings.json") as f:
    settings = json.load(f)

for k,v in settings["parameters"]["extra"].items():
    os.environ[k] = str(v)

os.environ["PYTHONPATH"] = "/model/core-artifact:/model/utils/dependency-utils"

failed = []
for p in sorted(Path("test_samples").glob("test_*.py")):
    if p.name == "test_apple_tv_music_perks.py":
        continue
    r = subprocess.run(
        [sys.executable, str(p)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )
    print(p.name, "EXIT CODE:", r.returncode, flush=True)
    print("\n".join(r.stdout.splitlines()[-5:]), flush=True)
    if r.returncode != 0:
        failed.append(p.name)

print("FAILED SCRIPTS:", failed)
sys.exit(bool(failed))
'
