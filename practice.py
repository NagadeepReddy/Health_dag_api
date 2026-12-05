git sparse-checkout set --cone \
artifacts/baseImage artifacts/v1.13 && \
git checkout development && \
git switch -c triton && \
git status --short --branch && \
ls -lh artifacts/v1.13/ && \
cat artifacts/baseImage/requirements.txt && \
cat artifacts/v1.13/model-settings.json && \
find artifacts/v1.13 -type f \
\( -iname '*test*' -o -iname '*sanity*' \) && \
df -h /application
