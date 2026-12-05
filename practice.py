SRC=artifacts/v1.116
DST=artifacts/v1.116-triton/rt-pzai-bplan-v1

git sparse-checkout add artifacts/v1.116-triton artifacts/baseImage-triton && \
mkdir -p "$DST/1" artifacts/baseImage-triton && \
rsync -a --chmod=D755,F644 \
--exclude='__pycache__' \
--exclude='.ipynb_checkpoints' \
"$SRC/config" \
"$SRC/core-artifact" \
"$SRC/lookup" \
"$SRC/utils" \
"$SRC/model-settings.json" \
"$DST/1/" && \
du -sh "$DST" && \
df -h /application
