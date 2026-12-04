rsync -a \
--exclude='.ipynb_checkpoints' \
--exclude='__pycache__' \
artifacts/v1.25/lookup "$DST/1/"

du -sh "$DST/1/lookup"
