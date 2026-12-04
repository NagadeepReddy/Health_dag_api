rsync -acni \
--exclude='.ipynb_checkpoints' \
--exclude='__pycache__' \
artifacts/v1.25/lookup "$DST/1/"

git add -- "$DST/1/lookup/"
git diff --cached --stat | tail -5
