DST=/application/sajjna8/tfy_triton_work/rt-pzai-churn-v2/artifacts/v2.5-triton/rt-pzai-churn-v2

podman run -d --pull=never \
--name churn-triton-test \
--network none --cpus=2 --memory=6g \
--shm-size=256m --user 65532 \
-e HF_HOME=/tmp/hf-cache \
-e HF_HUB_OFFLINE=1 \
-e TRANSFORMERS_OFFLINE=1 \
-e PYTHONDONTWRITEBYTECODE=1 \
-v "$DST:/models/rt-pzai-churn-v2:ro" \
--entrypoint tritonserver \
localhost/rt-pzai-churn-v2-triton:v2.5 \
--model-repository=/models \
--allow-grpc=false \
--allow-metrics=false \
--http-address=127.0.0.1



podman logs --tail 50 churn-triton-test
