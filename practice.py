git clone --depth 1 --single-branch \
--no-checkout -b development \
https://gitlab.verizon.com/jarvis/jarvis_models/vcg-realtime-ssd/rt-pzai-channel-recommendation-v1.git && \
cd rt-pzai-channel-recommendation-v1 && \
git rev-parse HEAD && \
git ls-tree --name-only HEAD:artifacts && \
df -h /application
