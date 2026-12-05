python3 - <<'PY'
import ast
from pathlib import Path

src = Path("artifacts/v2.5/Model.py")
dst = Path("artifacts/v2.5-triton/rt-pzai-churn-v2/1/model.py")

assert not dst.exists(), "Adapter already exists"

source = src.read_text()
lines = source.splitlines()
tree = ast.parse(source)

cls = next(n for n in tree.body
           if isinstance(n, ast.ClassDef)
           and n.name == "Model_Class")

methods = {}

for n in cls.body:
    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
        if n.name in ("predict_raw", "load"):
            text = "\n".join(lines[n.lineno-1:n.end_lineno])
            methods[n.name] = text.replace(
                "async def load(", "def load(", 1
            )

assert len(methods) == 2

header = '''import os
import sys
import json
import time
import logging
import traceback
import numpy as np
from pathlib import Path
import triton_python_backend_utils as pb_utils

here = Path(__file__).resolve().parent

settings = json.loads(
    (here / "model-settings.json").read_text()
)

for k, v in settings["parameters"]["extra"].items():
    os.environ[k] = str(v)

sys.path.insert(0, str(here / "core-artifact"))
sys.path.insert(0, str(here / "utils/dependency-utils"))

from pipeline import pipeline

class TritonPythonModel:
    def initialize(self, args):
        self.load()
        if not self.ready:
            raise RuntimeError("Model loading failed")

'''

execute = '''
    def execute(self, requests):
        responses = []

        for request in requests:
            try:
                st = time.time()

                tensor = pb_utils.get_input_tensor_by_name(
                    request, "input_request"
                )

                values = tensor.as_numpy().reshape(-1)
                if values.size != 1:
                    raise ValueError("Expected one JSON input")

                raw = values[0]
                if isinstance(raw, bytes):
                    raw = raw.decode("utf-8")

                body = json.loads(raw)
                outputs = self.predict_raw(body)

                tt = round((time.time() - st) * 1000, 4)
                self.infra_metadata["time_taken"] = str(tt)

                outputs["transactionMetadata"]["infraMetadata"] = dict(
                    self.infra_metadata
                )

                result = pb_utils.Tensor(
                    "output_response",
                    np.array(
                        [json.dumps(outputs).encode("utf-8")],
                        dtype=object
                    )
                )

                responses.append(
                    pb_utils.InferenceResponse(
                        output_tensors=[result]
                    )
                )

            except Exception as e:
                responses.append(
                    pb_utils.InferenceResponse(
                        error=pb_utils.TritonError(str(e))
                    )
                )

        return responses
'''

code = header + methods["load"] + "\n\n" + methods["predict_raw"] + "\n" + execute

compile(code, str(dst), "exec")
dst.write_text(code)
dst.chmod(0o644)

print("ORIGINAL DS METHODS PRESERVED")
print("CHURN ADAPTER SYNTAX PASS")
PY
