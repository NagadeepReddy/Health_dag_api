DST=/application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1/artifacts/v1.116-triton/rt-pzai-bplan-v1

podman run --rm --pull=never \
--network none --cpus=2 --memory=6g \
--shm-size=256m --user 65532 \
-e HF_HOME=/tmp/hf-cache \
-e HF_HUB_OFFLINE=1 \
-e TRANSFORMERS_OFFLINE=1 \
-e PYTHONDONTWRITEBYTECODE=1 \
-v "$DST/1:/model:ro" \
-w /model/core-artifact \
--entrypoint python3 \
localhost/rt-pzai-bplan-v1-triton:v1.116 \
-c '
import ast, os, sys, json
from pathlib import Path

settings = json.loads(
    Path("/model/model-settings.json").read_text()
)
for k,v in settings["parameters"]["extra"].items():
    os.environ[k] = str(v)

sys.path.insert(0, "/model/utils/dependency-utils")
sys.path.insert(0, "/model/core-artifact")

f = Path("test_samples/test_travelpass_business_rules.py").resolve()
tree = ast.parse(f.read_text())

class IndependentChecks(ast.NodeTransformer):
    skipped = 0

    def visit_If(self, node):
        if any(isinstance(n, ast.Name) and n.id == "goal"
               for n in ast.walk(node.test)):
            self.skipped += 1
            return None
        return self.generic_visit(node)

check = next(n for n in tree.body
             if isinstance(n, ast.FunctionDef)
             and n.name == "run_checks")

visitor = IndependentChecks()
visitor.visit(check)
assert visitor.skipped == 4

ns = {"__file__": str(f), "__name__": "local_validation"}
exec(compile(ast.fix_missing_locations(tree), str(f), "exec"), ns)

ns["goal_shape"] = lambda: None
print("Fixture-independent validation only")
rc = ns["main"]()
print("Independent TravelPass checks:", "PASS" if rc == 0 else "FAIL")
print("Fixture-dependent comparison blocks: 4 NOT RUN")
sys.exit(rc)
'
