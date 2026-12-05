cd /application/sajjna8/tfy_triton_work/rt-pzai-bplan-v1

git --no-pager diff \
HEAD:artifacts/v1.114/core-artifact/pipeline.py \
HEAD:artifacts/v1.116/core-artifact/pipeline.py |
grep -iE -C 5 'travelpass|B811|B812|4359|4361|2622'
