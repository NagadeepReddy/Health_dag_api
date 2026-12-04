podman info --format '{{.Store.GraphDriverName}}'

podman run --rm --pull=never --network none \
--entrypoint python3 \
nvcr.io/nvidia/tritonserver:24.09-py3 --version
