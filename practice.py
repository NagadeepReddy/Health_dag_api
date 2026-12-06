cd /tmp

(
set -e

REPO=/tmp/churn-triton.ayEnzX/repo

cd "$REPO"

test "$(git rev-parse --short HEAD)" = "1e09c0a"

STATUS=$(git status --porcelain --untracked-files=all --ignored)
test -z "$STATUS"

cd /tmp

rm -rf --one-file-system -- "$REPO"
rmdir /tmp/churn-triton.ayEnzX

echo "CHURN TEMP CLEANUP PASS"
df -h /tmp
)
