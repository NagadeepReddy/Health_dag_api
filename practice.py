HTTP_PROXY=http://proxy.ebiz.verizon.com:80 \
HTTPS_PROXY=http://proxy.ebiz.verizon.com:80 \
http_proxy=http://proxy.ebiz.verizon.com:80 \
https_proxy=http://proxy.ebiz.verizon.com:80 \
TMPDIR="$BUILD_TMP" \
podman pull nvcr.io/nvidia/tritonserver:24.09-py3

df -h /application
