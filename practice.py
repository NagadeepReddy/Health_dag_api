BPLAN_TMP=$(mktemp -d /tmp/bplan-triton.XXXXXX)

git clone --depth 1 --single-branch \
--no-checkout -b triton \
https://gitlab.verizon.com/jarvis/jarvis_models/vcg-realtime-ssd/rt-pzai-bplan-v1.git \
"$BPLAN_TMP/repo" && \
cd "$BPLAN_TMP/repo" && \
git sparse-checkout set --cone artifacts/v1.116-triton && \
git checkout triton && \
du -sh artifacts/v1.116-triton && \
df -h /tmp
