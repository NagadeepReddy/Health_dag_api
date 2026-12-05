(
set -e

NAME=rt-pzai-channel-recommendation-v1
DST=/application/sajjna8/tfy_triton_work/$NAME/artifacts/v1.13-triton/$NAME

TESTDIR=$(mktemp -d /tmp/channel-seed.XXXXXX)

python3 - "$DST/1/model.py" "$TESTDIR/model.py" <<'PY'
import sys
from pathlib import Path

code = Path(sys.argv[1]).read_text()
target = "        self.pipeline = pipeline()"

assert code.count(target) == 1

code = code.replace(target, """        import torch
        import random
        torch.manual_seed(11)
        np.random.seed(11)
        random.seed(11)
        self.pipeline = pipeline()""")

compile(code, "model.py", "exec")
Path(sys.argv[2]).write_text(code)
print("TEST-ONLY SEEDED ADAPTER PASS")
PY

chmod 644 "$TESTDIR/model.py"

podman stop channel-triton-test

podman run -d --pull=never \
--name channel-seeded-test \
--network none --cpus=2 --memory=6g \
--shm-size=256m --user 65532 \
-e HF_HOME=/tmp/hf-cache \
-e HF_HUB_OFFLINE=1 \
-e TRANSFORMERS_OFFLINE=1 \
-e PYTHONDONTWRITEBYTECODE=1 \
-v "$DST:/models/$NAME:ro" \
-v "$TESTDIR/model.py:/models/$NAME/1/model.py:ro" \
--entrypoint tritonserver \
localhost/rt-pzai-channel-recommendation-v1-triton:v1.13 \
--model-repository=/models \
--allow-grpc=false \
--allow-metrics=false \
--http-address=127.0.0.1

echo "Temporary test directory: $TESTDIR"
)
