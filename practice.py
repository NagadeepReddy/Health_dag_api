BUILD_TMP=$(mktemp -d /application/sajjna8/tfy_triton_work/.podman-tmp.XXXXXX)

TMPDIR="$BUILD_TMP" podman pull nvcr.io/nvidia/tritonserver:24.09-py3

df -h /application
