SRC=artifacts/v1.13

cat "$SRC/Model.py"

ls -lh "$SRC/core-artifact/"

sed -n '1,100p' "$SRC/core-artifact/pipeline_test.py"

tail -n 60 "$SRC/core-artifact/pipeline_test.py"

du -sh "$SRC"
