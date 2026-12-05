(
set -e

REPO=/application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1

cd "$REPO"

test "$(git rev-parse --show-toplevel)" = "$REPO"
test "$(git branch --show-current)" = triton
test "$(git rev-parse HEAD)" = "$(git rev-parse origin/triton)"

STATUS=$(git status --porcelain --untracked-files=all --ignored)

if [ -n "$STATUS" ]; then
    echo "STOP: Local files need review"
    echo "$STATUS"
    exit 1
fi

cd ..
rm -rf -- "$REPO"

echo "BPLAN LOCAL REPO CLEANUP PASS"
df -h /application
)
