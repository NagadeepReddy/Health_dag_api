DST=artifacts/v1.25-triton/rt-abandoned-cart-leads-v1

git add -u -- "$DST"
git diff --cached --stat | tail -5
df -h /application1
