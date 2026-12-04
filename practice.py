cd /application/sajjna8/tfy_triton_work/rt-abandoned-cart-leads-v1

DST=artifacts/v1.25-triton/rt-abandoned-cart-leads-v1

git add -- "$DST/1/core-artifact/"*.pt

git diff --cached --stat
git status --short --branch
