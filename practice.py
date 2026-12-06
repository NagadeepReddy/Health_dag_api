cd /application/sajjna8/tfy_triton_work

(
set -e
set -o pipefail

REPO=/application/sajjna8/tfy_triton_work/rt-pzai-churn-v2

cd "$REPO"

test "$(git rev-parse --show-toplevel)" = "$REPO"
test "$(git branch --show-current)" = triton
test "$(git rev-parse --short HEAD)" = "1e09c0a"

LOCAL=$(git rev-parse HEAD)
REMOTE=$(git ls-remote --exit-code origin refs/heads/triton | awk '{print $1}')

test "$LOCAL" = "$REMOTE"

STATUS=$(git status --porcelain --untracked-files=all --ignored)
test -z "$STATUS"

cd ..

rm -rf --one-file-system -- "$REPO"
test ! -e "$REPO"

echo "CHURN LOCAL CLEANUP PASS"
df -h /application
)
