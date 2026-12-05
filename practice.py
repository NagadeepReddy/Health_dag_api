(
set -e
SRC=artifacts/v1.13
DST=artifacts/v1.13-triton/rt-pzai-channel-recommendation-v1

git sparse-checkout add \
artifacts/v1.13-triton artifacts/baseImage-triton

test ! -e "$DST"

mkdir -p "$DST/1" artifacts/baseImage-triton

rsync -a --chmod=D755,F644 \
--exclude='__pycache__' \
--exclude='.ipynb_checkpoints' \
"$SRC/config" \
"$SRC/core-artifact" \
"$SRC/lookup" \
"$SRC/utils" \
"$SRC/model-settings.json" \
"$DST/1/"

cat > "$DST/config.pbtxt" <<'EOF'
name: "rt-pzai-channel-recommendation-v1"
backend: "python"
max_batch_size: 0

input [
  {
    name: "input_request"
    data_type: TYPE_STRING
    dims: [1]
  }
]

output [
  {
    name: "output_response"
    data_type: TYPE_STRING
    dims: [1]
  }
]

instance_group [
  {
    count: 1
    kind: KIND_CPU
  }
]
EOF

cat > "$DST/1/model.py" <<'PY'
import os
import sys
import json
import traceback
import numpy as np
from pathlib import Path
import triton_python_backend_utils as pb_utils


class TritonPythonModel:

    def initialize(self, args):
        root = Path(__file__).resolve().parent

        settings = json.loads(
            (root / "model-settings.json").read_text()
        )

        extra = settings["parameters"]["extra"]

        for k, v in extra.items():
            os.environ[k] = str(v)

        self.model_name = extra["modelName"]
        self.model_version = extra["modelVersion"]

        sys.path.insert(0, str(root / "core-artifact"))
        sys.path.insert(0, str(root / "utils/dependency-utils"))

        from pipeline import pipeline

        self.pipeline = pipeline()
        self.pipeline.load()

    def execute(self, requests):
        responses = []

        for request in requests:
            try:
                raw = pb_utils.get_input_tensor_by_name(
                    request, "input_request"
                ).as_numpy().reshape(-1)[0]

                body = json.loads(raw)

                result = {"jsonData": {"prediction": {}}}
                details = {
                    "modelName": self.model_name,
                    "modelVersion": self.model_version
                }

                try:
                    output = self.pipeline.predict_raw(body)
                    result["jsonData"]["prediction"] = \
                        output["jsonData"]["prediction"]
                    result["modelDetails"] = details
                    result["transactionMetadata"] = \
                        output["transactionMetadata"]

                except Exception as e:
                    if isinstance(e, ValueError):
                        result["error_code"] = 4100
                    result["error_msg"] = str(e)
                    result["stack_trace"] = traceback.format_exc()
                    result["modelDetails"] = details

                tensor = pb_utils.Tensor(
                    "output_response",
                    np.array(
                        [json.dumps(result).encode("utf-8")],
                        dtype=object
                    )
                )

                responses.append(
                    pb_utils.InferenceResponse(
                        output_tensors=[tensor]
                    )
                )

            except Exception as e:
                responses.append(
                    pb_utils.InferenceResponse(
                        error=pb_utils.TritonError(str(e))
                    )
                )

        return responses
PY

python3 - "$DST/1/model.py" <<'PY'
import sys
from pathlib import Path
compile(Path(sys.argv[1]).read_text(), sys.argv[1], "exec")
print("Adapter syntax PASS")
PY

du -sh "$DST"
df -h /application
)
