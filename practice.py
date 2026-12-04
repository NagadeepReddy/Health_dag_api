podman run -d --pull=never \
--name abandoned-cart-triton-test \
--network none --cpus=2 --memory=6g \
--shm-size=256m \
-e HF_HOME=/tmp/hf-cache \
-e HF_HUB_OFFLINE=1 \
-e TRANSFORMERS_OFFLINE=1 \
-e torchThread=2 \
-v "${DST:?}:/models/rt-abandoned-cart-leads-v1:ro" \
--entrypoint tritonserver \
localhost/rt-abandoned-cart-leads-v1-triton:v1.25 \
--model-repository=/models \
--allow-grpc=false \
--allow-metrics=false \
--http-address=127.0.0.1
