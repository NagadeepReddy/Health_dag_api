(
set -e

REPO=/application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1

cd "$REPO"

test "$(git rev-parse HEAD)" = "07690d0d0a3e4a81ab80dea4fb02037ccb210639"
test -z "$(git status --porcelain --untracked-files=all --ignored)"

cd ..
rm -rf --one-file-system -- "$REPO"
test ! -e "$REPO"

echo "BPLAN LOCAL CLEANUP PASS"
df -h /application
)
