CHANNEL_TMP=$(mktemp -d /tmp/channel-triton.XXXXXX)

git clone --depth 1 --single-branch \
--no-checkout -b triton \
https://gitlab.verizon.com/jarvis/jarvis_models/vcg-realtime-ssd/rt-pzai-channel-recommendation-v1.git \
"$CHANNEL_TMP/repo" && \
cd "$CHANNEL_TMP/repo" && \
git sparse-checkout set --cone artifacts/v1.13-triton && \
git checkout triton && \
git rev-parse --short HEAD && \
du -sh artifacts/v1.13-triton && \
df -h /tmp
