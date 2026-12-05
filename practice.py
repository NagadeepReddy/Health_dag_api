PROXY=http://proxy.ebiz.verizon.com:80

HTTP_PROXY="$PROXY" HTTPS_PROXY="$PROXY" \
http_proxy="$PROXY" https_proxy="$PROXY" \
podman build --pull=never --layers=true \
--http-proxy=true \
-t localhost/rt-pzai-channel-recommendation-v1-triton:v1.13 \
/application/sajjna8/tfy_triton_work/rt-pzai-channel-recommendation-v1/artifacts/baseImage-triton \
&& df -h /application
