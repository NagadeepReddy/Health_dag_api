rsync -acni \
--exclude='__pycache__' \
--exclude='.ipynb_checkpoints' \
--exclude='pipeline_test.py' \
--exclude='*.pt' \
artifacts/v1.25/{config,core-artifact,utils} \
"$DST/1/"
