(
set -e

REPO=/tmp/bplan-triton.kpsjhU/repo

cd "$REPO"

test "$(git rev-parse HEAD)" = "07690d0d0a3e4a81ab80dea4fb02037ccb210639"

STATUS=$(git status --porcelain --untracked-files=all --ignored)
test -z "$STATUS"

cd /tmp
rm -rf --one-file-system -- "$REPO"
rmdir /tmp/bplan-triton.kpsjhU

echo "BPLAN TEMP CLEANUP PASS"
df -h /tmp
)
