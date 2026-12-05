cd /application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1

git ls-tree -r --name-only HEAD | grep -iE 'goal-response|travelpass.*json'

grep -nE 'GOAL|load_goal|open\(' \
artifacts/v1.116/core-artifact/test_samples/test_travelpass_business_rules.py
