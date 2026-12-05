podman exec channel-triton-test sh -c '
cd /models/rt-pzai-channel-recommendation-v1/1

grep -nE -C 4 "out_norm|remove_tasks|tasks_dense|tasks_act|def forward" \
utils/dependency-utils/models.py

grep -nE -C 4 "self.model\(|def inference|def postprocess|manual_seed|random.seed|strict=False" \
core-artifact/pipeline.py
'
