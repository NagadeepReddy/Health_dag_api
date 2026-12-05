(
set -e
set -o pipefail

GC=/application1/google-cloud-sdk/bin/gcloud
NAME=rt-pzai-channel-recommendation-v1
SRC=/tmp/channel-triton.HeLQtJ/repo/artifacts/v1.13-triton/$NAME
GCS=gs://jarvis_optio/jarvis-np/triton/$NAME

LOCAL=$(find "$SRC" -type f | wc -l)
REMOTE=$("$GC" storage ls "$GCS/**" | wc -l)

echo "Local files: $LOCAL"
echo "GCS files:   $REMOTE"

test "$LOCAL" -eq "$REMOTE"

for f in config.pbtxt 1/model.py \
1/model-settings.json 1/core-artifact/model_0.pt; do
    "$GC" storage cat "$GCS/$f" | cmp -s "$SRC/$f" -
    echo "PASS: $f"
done

echo "CHANNEL GCS VERIFICATION PASS"
)
