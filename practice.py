SRC=artifacts/v1.13/core-artifact

sed -n '603,680p' "$SRC/pipeline.py"

sed -n '2218,2320p' "$SRC/pipeline.py"

python3 - <<'PY'
import ast
from pathlib import Path

p = Path("artifacts/v1.13/core-artifact/pipeline_test.py")
tree = ast.parse(p.read_text())

for node in tree.body:
    if isinstance(node, ast.Assign):
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id.endswith("_PAYLOAD"):
                print(target.id)
                if isinstance(node.value, ast.Dict):
                    print("Keys:", [
                        k.value for k in node.value.keys
                        if isinstance(k, ast.Constant)
                    ])
PY
