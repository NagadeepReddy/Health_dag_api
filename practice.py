(
set -e

GC=/application1/google-cloud-sdk/bin/gcloud
NAME=rt-pzai-channel-recommendation-v1
SRC=/tmp/channel-triton.HeLQtJ/repo/artifacts/v1.13-triton/$NAME
GCS=gs://jarvis_optio/jarvis-np/triton

test -f "$SRC/config.pbtxt"
test -f "$SRC/1/model.py"

"$GC" storage cp --recursive --no-clobber \
"$SRC" "$GCS/"

echo "CHANNEL GCS UPLOAD PASS"
)
