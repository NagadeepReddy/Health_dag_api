podman run --rm --pull=never --network none \
--cpus=2 --memory=6g \
-e HF_HOME=/tmp/hf-cache \
-e HF_HUB_OFFLINE=1 \
-e TRANSFORMERS_OFFLINE=1 \
-e torchThread=2 \
-v "$PWD/artifacts/v1.25-triton/rt-abandoned-cart-leads-v1/1:/model:ro" \
--entrypoint python3 \
localhost/rt-abandoned-cart-leads-v1-triton:v1.25 \
-c 'import sys; sys.path.insert(0,"/model/core-artifact"); from pipeline import pipeline; p=pipeline(); p.load(); assert p.loaded; print("MODEL LOAD PASS")'
