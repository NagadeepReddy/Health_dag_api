(
set -e
set -o pipefail

LOCAL=$(podman image inspect \
localhost/rt-pzai-channel-recommendation-v1-triton:v1.13 \
--format '{{.Id}}')

REMOTE=$(skopeo inspect --raw "docker://$IMAGE" | \
python3 -c 'import json,sys; print(json.load(sys.stdin)["config"]["digest"])')

echo "Local:  $LOCAL"
echo "Remote: $REMOTE"

test "${LOCAL#sha256:}" = "${REMOTE#sha256:}"

echo "REMOTE IMAGE VERIFICATION PASS"
)
