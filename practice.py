sed -i '102s/[[:blank:]]*$//;133s/[[:blank:]]*$//' "$DST/1/core-artifact/pipeline.py"

git add -- "$DST/1/core-artifact/pipeline.py"
git diff --cached --check
