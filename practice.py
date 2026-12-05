sed 's/^torch==2\.9\.1$/torch==2.9.1+cpu/' \
artifacts/baseImage/requirements.txt \
> artifacts/baseImage-triton/requirements.txt

cat > artifacts/baseImage-triton/Dockerfile <<'EOF'
FROM nvcr.io/nvidia/tritonserver:24.09-py3

USER root

COPY requirements.txt /tmp/requirements.txt

RUN python3 -m pip install --no-cache-dir -r /tmp/requirements.txt

USER 65532
EOF




podman build --pull=never --layers=true \
-t localhost/rt-pzai-channel-recommendation-v1-triton:v1.13 \
/application/sajjna8/tfy_triton_work/rt-pzai-channel-recommendation-v1/artifacts/baseImage-triton \
&& df -h /application
