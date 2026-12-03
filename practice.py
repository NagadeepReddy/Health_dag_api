nano /application1/sajjna8/tfy_triton_work/aal_image_build/Dockerfile

FROM nvcr.io/nvidia/tritonserver:24.09-py3

ENV http_proxy=http://proxy.ebiz.verizon.com:80
ENV https_proxy=http://proxy.ebiz.verizon.com:80
ENV HTTP_PROXY=http://proxy.ebiz.verizon.com:80
ENV HTTPS_PROXY=http://proxy.ebiz.verizon.com:80

USER root

COPY requirements.txt /tmp/aal-requirements.txt

RUN python3 -m pip install --no-cache-dir -r /tmp/aal-requirements.txt \
    && rm /tmp/aal-requirements.txt

USER 65532
