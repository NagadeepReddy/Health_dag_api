(
set -e

cd /application/sajjna8/tfy_triton_work/rt-pzai-channel-recommendation-v1

SRC=artifacts/v1.13
DST=artifacts/v1.13-triton/rt-pzai-channel-recommendation-v1

for d in config core-artifact lookup utils; do
    diff -qr -x '__pycache__' -x '.ipynb_checkpoints' \
    "$SRC/$d" "$DST/1/$d"
    echo "PASS: $d"
done

cmp "$SRC/model-settings.json" "$DST/1/model-settings.json"
echo "MODEL SETTINGS PASS"

git diff --exit-code HEAD -- artifacts/v1.13 artifacts/baseImage

if grep -nE 'manual_seed|random.seed' "$DST/1/model.py"; then
    echo "FAIL: Test seed found in final adapter"
    exit 1
fi

echo "ARTIFACT INTEGRITY PASS"

git status --short --branch
)
