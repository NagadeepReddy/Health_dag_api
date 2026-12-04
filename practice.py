DST=artifacts/v1.25-triton/rt-abandoned-cart-leads-v1

cat > "$DST/1/model.py" <<'PY'
import json
import os
import sys
import time
import traceback
from pathlib import Path

import numpy as np
import triton_python_backend_utils as pb_utils


class TritonPythonModel:

    def initialize(self, args):
        config = json.loads(args["model_config"])
        params = config["parameters"]

        self.model_name = params["modelName"]["string_value"]
        self.model_version = params["modelVersion"]["string_value"]

        os.environ["modelName"] = self.model_name
        os.environ["modelVersion"] = self.model_version
        os.environ["modelId"] = config["name"]

        root = Path(__file__).resolve().parent
        sys.path.insert(0, str(root / "core-artifact"))
        sys.path.insert(0, str(root / "utils/dependency-utils"))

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
                if isinstance(raw, bytes):
                    raw = raw.decode("utf-8")

                payload = json.loads(raw)

                response = {
                    "jsonData": {"prediction": {}},
                    "modelDetails": {
                        "modelName": self.model_name,
                        "modelVersion": self.model_version
                    },
                    "transactionMetadata": {}
                }

                try:
                    result = self.pipeline.predict_raw(payload)
                    response["jsonData"]["prediction"] = result["jsonData"]["prediction"]
                    response["transactionMetadata"] = result["transactionMetadata"]
                except Exception as exc:
                    if isinstance(exc, ValueError):
                        response["error_code"] = 4100
                    response["error_msg"] = str(exc)
                    response["stack_trace"] = traceback.format_exc()

                response["transactionMetadata"]["infraMetadata"] = {
                    "pod_name": os.getenv("POD_NAME", "null"),
                    "pod_namespace": os.getenv("POD_NAMESPACE", "null"),
                    "container_name": os.getenv("CONTAINER_NAME", "null"),
                    "node_name": os.getenv("NODE_NAME", "null"),
                    "time_taken": str(round((time.time() - start) * 1000, 4))
                }

                encoded = json.dumps(response).encode("utf-8")
                output = pb_utils.Tensor(
                    "output_response",
                    np.array([encoded], dtype=object)
                )
                responses.append(
                    pb_utils.InferenceResponse(output_tensors=[output])
                )

            except Exception as exc:
                responses.append(
                    pb_utils.InferenceResponse(
                        error=pb_utils.TritonError(str(exc))
                    )
                )

        return responses
PY

ls -lh "$DST/1/model.py"
