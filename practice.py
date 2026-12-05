cd /application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1

DST="$PWD/artifacts/v1.116-triton/rt-pzai-bplan-v1"

podman run -d --pull=never \
--name bplan-triton-test \
--network none --cpus=2 --memory=6g \
--shm-size=256m --user 65532 \
-e HF_HOME=/tmp/hf-cache \
-e HF_HUB_OFFLINE=1 \
-e TRANSFORMERS_OFFLINE=1 \
-e PYTHONDONTWRITEBYTECODE=1 \
-v "${DST:?}:/models/rt-pzai-bplan-v1:ro" \
--entrypoint tritonserver \
localhost/rt-pzai-bplan-v1-triton:v1.116 \
--model-repository=/models \
--allow-grpc=false \
--allow-metrics=false \
--http-address=127.0.0.1
