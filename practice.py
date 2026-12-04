podman run --rm --pull=never --network none \
--entrypoint python3 \
localhost/rt-abandoned-cart-leads-v1-triton:v1.25 \
-c 'import torch, transformers, numpy, pandas, faiss, einops, sentencepiece; print("Dependencies PASS"); print("Torch:", torch.__version__); print("Transformers:", transformers.__version__)'
