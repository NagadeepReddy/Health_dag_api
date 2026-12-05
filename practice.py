SRC=artifacts/v2.5

sed -n '1,90p' "$SRC/core-artifact/pipeline.py"

sed -n '308,450p' "$SRC/core-artifact/pipeline.py"

sed -n '1103,1250p' "$SRC/core-artifact/pipeline.py"

cat artifacts/sanityCheck/job.py

ls -lh "$SRC/utils/dependency-utils/"
