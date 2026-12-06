(
set -e

GC=/application1/google-cloud-sdk/bin/gcloud

SRC=/tmp/churn-triton.ayEnzX/repo/artifacts/v2.5-triton/rt-pzai-churn-v2

GCS=gs://jarvis_optio/jarvis-np/triton

test -f "$SRC/config.pbtxt"
test -f "$SRC/1/model.py"

"$GC" storage cp --recursive --no-clobber "$SRC" "$GCS/"

echo "CHURN GCS UPLOAD PASS"
)
