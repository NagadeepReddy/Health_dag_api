git add -- artifacts/baseImage-triton/ \
"$DST/1/config/" \
"$DST/1/core-artifact/" \
"$DST/1/utils/"

git diff --cached --check
git diff --cached --stat
