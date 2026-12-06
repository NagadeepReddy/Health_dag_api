(
set -e
set -o pipefail

GC=/application1/google-cloud-sdk/bin/gcloud
SRC=/tmp/churn-triton.ayEnzX/repo/artifacts/v2.5-triton/rt-pzai-churn-v2
GCS=gs://jarvis_optio/jarvis-np/triton/rt-pzai-churn-v2

LOCAL=$(find "$SRC" -type f | wc -l)
REMOTE=$("$GC" storage ls "$GCS/**" | wc -l)

echo "Local files: $LOCAL"
echo "GCS files:   $REMOTE"

test "$LOCAL" -eq 30
test "$LOCAL" -eq "$REMOTE"

find "$SRC" -type f -printf '%P\n' | while IFS= read -r f; do
    "$GC" storage cat "$GCS/$f" | cmp -s "$SRC/$f" -
    echo "PASS: $f"
done

echo "CHURN GCS VERIFICATION PASS"
)
