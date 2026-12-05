git sparse-checkout set --cone \
artifacts/baseImage artifacts/v2.5 artifacts/sanityCheck && \
git checkout development && \
git switch -c triton && \
git status --short --branch && \
ls -lh artifacts/v2.5/ && \
cat artifacts/baseImage/requirements.txt && \
cat artifacts/v2.5/model-settings.json && \
find artifacts/v2.5 artifacts/sanityCheck -type f \
\( -iname '*test*' -o -iname '*sanity*' \) && \
du -sh artifacts/v2.5
