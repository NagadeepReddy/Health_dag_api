podman --root /application1/podman/storage \
--runroot /run/containers/storage \
run --rm --pull=never --network=none \
--name aal-tfy-startup-check \
--user 65532 --memory=2g --cpus=1 \
--shm-size=256m \
-e HF_HUB_OFFLINE=1 \
-e PYTHONDONTWRITEBYTECODE=1 \
-e MODEL_PATH=/aal-artifact \
-v /application1/sajjna8/tfy_triton_work/aal_triton_stage/triton_repo/rt-aal-upg-leads-v1:/aal-artifact:ro \
--entrypoint /bin/sh \
ienv-docker-np.oneartifactoryci.verizon.com/jarvis/nvidia/tritonserver:rt-cta-offers \
-c 'set -eu; test -f "$MODEL_PATH/config.pbtxt"; test -d "$MODEL_PATH/1"; repo=$(mktemp -d /tmp/aal-repo.XXXXXX); ln -s "$MODEL_PATH" "$repo/rt-aal-upg-leads-v1"; exec tritonserver --model-repository="$repo" --log-verbose=0'
