DST=artifacts/v1.116-triton/rt-pzai-bplan-v1

cat > "$DST/1/model.py" <<'PY'
import os
import sys
import json
import time
import traceback
from pathlib import Path

import numpy as np
import triton_python_backend_utils as pb_utils


class TritonPythonModel:

    def initialize(self, args):
        root = Path(__file__).resolve().parent

        settings = json.loads(
            (root / "model-settings.json").read_text()
        )

        for k, v in settings["parameters"]["extra"].items():
            os.environ[k] = str(v)

        self.model_name = os.environ["modelName"]
        self.model_version = os.environ["modelVersion"]

        sys.path.insert(0, str(root / "core-artifact"))
        sys.path.insert(0, str(root / "utils/dependency-utils"))

        for path, dirs, files in os.walk(root):
            for name in dirs:
                if not name.startswith((".", "_")):
                    sys.path.append(os.path.join(path, name))

        from pipeline import pipeline
        self.pipeline = pipeline()
        self.pipeline.load()

    def execute(self, requests):
        responses = []

        for request in requests:
            try:
                start = time.time()

                tensor = pb_utils.get_input_tensor_by_name(
                    request, "input_request"
                )
                raw = tensor.as_numpy().reshape(-1)[0]
                payload = json.loads(raw)

                output = {"jsonData": {"prediction": {}}}

                try:
                    output = self.pipeline.predict_raw(payload)
                except Exception as exc:
                    if isinstance(exc, ValueError):
                        output["error_code"] = 4100
                    output["error_msg"] = str(exc)
                    output["stack_trace"] = traceback.format_exc()
                    output["transactionMetadata"] = {}

                output["modelDetails"] = {
                    "modelName": self.model_name,
                    "modelVersion": self.model_version
                }

                output["transactionMetadata"]["infraMetadata"] = {
                    "pod_name": os.getenv("POD_NAME", "null"),
                    "pod_namespace": os.getenv("POD_NAMESPACE", "null"),
                    "container_name": os.getenv("CONTAINER_NAME", "null"),
                    "node_name": os.getenv("NODE_NAME", "null"),
                    "time_taken": str(round((time.time()-start)*1000, 4))
                }

                encoded = json.dumps(output).encode("utf-8")
                responses.append(pb_utils.InferenceResponse(
                    output_tensors=[pb_utils.Tensor(
                        "output_response",
                        np.array([encoded], dtype=object)
                    )]
                ))

            except Exception as exc:
                responses.append(pb_utils.InferenceResponse(
                    error=pb_utils.TritonError(str(exc))
                ))

        return responses
PY

cat > "$DST/config.pbtxt" <<'EOF'
name: "rt-pzai-bplan-v1"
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

chmod 755 "$DST" "$DST/1"
chmod 644 "$DST/1/model.py" "$DST/config.pbtxt"

python3 -c 'import ast,sys; ast.parse(open(sys.argv[1]).read()); print("Adapter syntax PASS")' "$DST/1/model.py"
