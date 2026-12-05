podman rm bplan-triton-test
exit


cd /application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1

SRC=artifacts/v1.116
DST=artifacts/v1.116-triton/rt-pzai-bplan-v1

for f in "$SRC/core-artifact/"*.pt; do
    cmp -s "$f" "$DST/1/core-artifact/$(basename "$f")" \
    && echo "PASS: $(basename "$f")" \
    || echo "FAIL: $(basename "$f")"
done

git status --short --branch
df -h /application
