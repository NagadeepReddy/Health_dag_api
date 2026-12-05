git clone --depth 1 --single-branch \
--no-checkout -b development \
https://gitlab.verizon.com/jarvis/jarvis_models/vcg-realtime-ssd/rt-pzai-churn-v2.git && \
cd rt-pzai-churn-v2 && \
git rev-parse HEAD && \
git ls-tree --name-only HEAD:artifacts && \
df -h /application
