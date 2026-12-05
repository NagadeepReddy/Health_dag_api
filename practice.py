cd /application/sajjna8/tfy_triton_work/rt-pzai-churn-v2

(
set -e

SRC=artifacts/v2.5
DST=artifacts/v2.5-triton/rt-pzai-churn-v2

for d in config core-artifact lookup utils; do
    diff -qr --exclude='__pycache__' \
    --exclude='.ipynb_checkpoints' \
    "$SRC/$d" "$DST/1/$d"
    echo "PASS: $d"
done

cmp "$SRC/model-settings.json" \
"$DST/1/model-settings.json"

echo "MODEL SETTINGS PASS"

echo "CHURN ARTIFACT INTEGRITY PASS"

git status --short --branch
)
