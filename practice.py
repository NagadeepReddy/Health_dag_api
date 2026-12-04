rsync -avn \
--exclude='__pycache__' \
--exclude='.ipynb_checkpoints' \
--exclude='pipeline_test.py' \
artifacts/v1.25/{config,core-artifact,lookup,utils} \
"$DST/1/"

df -h /application1
