cd /application/sajjna8/tfy_triton_work/rt-abandoned-cart-leads-v1 && \
test -d "${BUILD_TMP:-}" && \
TMPDIR="$BUILD_TMP" podman build --pull=never \
-t localhost/rt-abandoned-cart-leads-v1-triton:v1.25 \
-f artifacts/baseImage-triton/Dockerfile \
artifacts/baseImage-triton

df -h /application
