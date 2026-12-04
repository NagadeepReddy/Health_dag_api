python3 - <<'PY'
import ast
import json
from pathlib import Path

tree = ast.parse(Path(
    "artifacts/v1.25/core-artifact/pipeline_test.py"
).read_text())

for node in tree.body:
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
        call = node.value
        if getattr(call.func, "attr", "") == "predict_raw":
            payload = json.loads(ast.literal_eval(call.args[0]))
            print("JSON validation PASS")
            print("Top-level keys:", list(payload))
PY
