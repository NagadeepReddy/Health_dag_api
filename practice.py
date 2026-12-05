(
set -e

REPO=/tmp/channel-triton.HeLQtJ/repo

cd "$REPO"

test "$(git rev-parse --short HEAD)" = "57a5b75"

STATUS=$(git status --porcelain --untracked-files=all --ignored)
test -z "$STATUS"

cd /tmp

rm -rf --one-file-system -- "$REPO"
rmdir /tmp/channel-triton.HeLQtJ

echo "CHANNEL TEMP CLEANUP PASS"
df -h /tmp
)
