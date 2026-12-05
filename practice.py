sed 's/^torch==2\.9\.1$/torch==2.9.1+cpu/' \
artifacts/baseImage/requirements.txt \
> artifacts/baseImage-triton/requirements.txt

cat > artifacts/baseImage-triton/Dockerfile <<'EOF'
FROM nvcr.io/nvidia/tritonserver:24.09-py3

USER root

COPY requirements.txt /tmp/bplan-requirements.txt

RUN python3 -m pip install --no-cache-dir -r /tmp/bplan-requirements.txt

USER 65532
EOF

cat artifacts/baseImage-triton/requirements.txt
cat artifacts/baseImage-triton/Dockerfile

df -h /application
