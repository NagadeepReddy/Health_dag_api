hostname
df -h /tmp

CHURN_TMP=$(mktemp -d /tmp/churn-triton.XXXXXX)

git clone --depth 1 --single-branch \
--no-checkout -b triton \
https://gitlab.verizon.com/jarvis/jarvis_models/vcg-realtime-ssd/rt-pzai-churn-v2.git \
"$CHURN_TMP/repo" && \
cd "$CHURN_TMP/repo" && \
git sparse-checkout set --cone artifacts/v2.5-triton && \
git checkout triton && \
git rev-parse --short HEAD && \
du -sh artifacts/v2.5-triton && \
df -h /tmp
