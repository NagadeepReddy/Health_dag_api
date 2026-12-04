DST=artifacts/v1.25-triton/rt-abandoned-cart-leads-v1

rsync -av \
--exclude='__pycache__' \
--exclude='.ipynb_checkpoints' \
--exclude='pipeline_test.py' \
--exclude='*.pt' \
artifacts/v1.25/{config,core-artifact,utils} \
"$DST/1/"

du -sh "$DST"
