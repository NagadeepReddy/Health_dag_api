podman build --pull=never --layers=true \
--build-arg HTTP_PROXY=http://proxy.ebiz.verizon.com:80 \
--build-arg HTTPS_PROXY=http://proxy.ebiz.verizon.com:80 \
--build-arg http_proxy=http://proxy.ebiz.verizon.com:80 \
--build-arg https_proxy=http://proxy.ebiz.verizon.com:80 \
-t localhost/rt-pzai-churn-v2-triton:v2.5 \
/application/sajjna8/tfy_triton_work/rt-pzai-churn-v2/artifacts/baseImage-triton \
&& df -h /application /tmp
