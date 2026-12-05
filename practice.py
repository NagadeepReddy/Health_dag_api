GCS=gs://jarvis_optio/jarvis-np/triton/rt-pzai-bplan-v1

for f in config.pbtxt 1/model.py \
1/core-artifact/base_model.pt \
1/core-artifact/bplan_model.pt; do
    (
        set -o pipefail
        "$GC" storage cat "$GCS/$f" | cmp -s "$SRC/$f" -
    ) && echo "PASS: $f" || echo "FAIL: $f"
done
