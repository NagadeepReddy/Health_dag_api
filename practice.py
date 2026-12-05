cd /application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1

if podman image exists nvcr.io/nvidia/tritonserver:24.09-py3 &&
[ "$(df -Pk /application | awk 'NR==2 {print $4}')" -ge 12582912 ]; then

    BUILD_TMP=$(mktemp -d /application/sajjna8/tfy_triton_work/.bplan-tmp.XXXXXX) && \
    HTTP_PROXY=http://proxy.ebiz.verizon.com:80 \
    HTTPS_PROXY=http://proxy.ebiz.verizon.com:80 \
    http_proxy=http://proxy.ebiz.verizon.com:80 \
    https_proxy=http://proxy.ebiz.verizon.com:80 \
    TMPDIR="$BUILD_TMP" \
    podman build --pull=never --layers=true \
    -t localhost/rt-pzai-bplan-v1-triton:v1.116 \
    artifacts/baseImage-triton

else
    echo "STOP: Insufficient disk or missing base image"
fi

df -h /application
