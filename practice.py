cd /application/sajjna8/tfy_triton_work/rt-abandoned-cart-leads-v1

DST=artifacts/v1.25-triton/rt-abandoned-cart-leads-v1

git log -1 --oneline

if [ "$(df -Pk /application | awk 'NR==2 {print $4}')" -ge 10485760 ]; then
    rsync -av --chmod=F644 \
    artifacts/v1.25/core-artifact/*.pt \
    "$DST/1/core-artifact/"
fi

ls -lh "$DST/1/core-artifact/"*.pt
df -h /application
