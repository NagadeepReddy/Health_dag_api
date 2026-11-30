podman --root /application1/podman/storage \
--runroot /run/containers/storage \
run --rm --pull=never --network=none \
--name aal-triton-nomount-check \
--user 65532 --memory=2g --cpus=1 \
--shm-size=256m \
-e HF_HUB_OFFLINE=1 \
-e PYTHONDONTWRITEBYTECODE=1 \
-v /application1/sajjna8/tfy_triton_work/aal_triton_stage/triton_repo:/models:ro \
ienv-docker-np.oneartifactoryci.verizon.com/jarvis/nvidia/tritonserver:rt-cta-offers \
tritonserver --model-repository=/models --log-verbose=0
