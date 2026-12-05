DST=/application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1/artifacts/v1.116-triton/rt-pzai-bplan-v1

podman run --rm --pull=never \
--network none --cpus=2 --memory=6g \
--shm-size=256m --user 65532 \
-e HF_HOME=/tmp/hf-cache \
-e HF_HUB_OFFLINE=1 \
-e TRANSFORMERS_OFFLINE=1 \
-e PYTHONDONTWRITEBYTECODE=1 \
-v "$DST/1:/model:ro" \
-v "$DST/1/core-artifact/test_samples:/test-source:ro" \
--tmpfs /model/core-artifact/test_samples:rw,size=64m,mode=1777 \
-w /model/core-artifact \
--entrypoint python3 \
localhost/rt-pzai-bplan-v1-triton:v1.116 \
-c '
import os, sys, json, shutil, subprocess

shutil.copytree(
    "/test-source", "test_samples",
    dirs_exist_ok=True
)

with open("/model/model-settings.json") as f:
    settings = json.load(f)

for k,v in settings["parameters"]["extra"].items():
    os.environ[k] = str(v)

os.environ["PYTHONPATH"] = "/model/core-artifact:/model/utils/dependency-utils"

failed = []
for name in [
    "test_myplan_bundle_scenarios.py",
    "test_vhi_fwa_movie_bundle_scenarios.py"
]:
    r = subprocess.run(
        [sys.executable, "test_samples/" + name],
        capture_output=True, text=True
    )
    print(name, "EXIT CODE:", r.returncode)
    print("\n".join((r.stdout + r.stderr).splitlines()[-8:]))
    if r.returncode:
        failed.append(name)

print("FAILED SCRIPTS:", failed)
sys.exit(bool(failed))
'
