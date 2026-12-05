(
set -e
cd "$CHANNEL_TMP/repo"
test "$(git rev-parse --short HEAD)" = "57a5b75"
STATUS=$(git status --porcelain --untracked-files=all --ignored)
test -z "$STATUS"

case "$CHANNEL_TMP" in
    /tmp/channel-triton.??????)
        cd /tmp
        rm -rf --one-file-system -- "$CHANNEL_TMP"
        ;;
    *) exit 1 ;;
esac

echo "TEMP CLEANUP PASS"
df -h /tmp
)
