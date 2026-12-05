IMAGE=ienv-docker-np.oneartifactoryci.verizon.com/jarvis/nvidia/tritonserver:rt-pzai-bplan-v1-triton

(
set -o pipefail

LOCAL_ID=$(podman image inspect \
--format '{{.Id}}' \
localhost/rt-pzai-bplan-v1-triton:v1.116) || exit 1

if command -v skopeo >/dev/null; then
    skopeo inspect --raw "docker://$IMAGE"
else
    podman manifest inspect "docker://$IMAGE"
fi | python3 -c '
import json, sys
remote = json.load(sys.stdin)["config"]["digest"]
assert remote.split(":")[-1] == sys.argv[1].split(":")[-1]
print("REMOTE IMAGE VERIFICATION PASS")
' "$LOCAL_ID"
)
