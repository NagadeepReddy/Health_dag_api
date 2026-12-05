cd /application/sajjna8/tfy_triton_work && \
git clone --depth 1 --single-branch -b development \
https://gitlab.verizon.com/jarvis/jarvis_models/vcg-realtime-ssd/rt-pzai-bplan-v1.git && \
cd rt-pzai-bplan-v1 && \
git switch -c triton && \
ls -lh artifacts && \
df -h /application
