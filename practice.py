FROM nvcr.io/nvidia/tritonserver:24.09-py3

USER root

COPY requirements.txt /tmp/aal-requirements.txt

RUN python3 -m pip install --no-cache-dir -r /tmp/aal-requirements.txt \
    && rm /tmp/aal-requirements.txt

USER 65532
