SRC=artifacts/v1.13/core-artifact

cat "$SRC/config.py"

grep -nE '^(class |def |    def (load|predict_raw|loadModel|loadLookup))' \
"$SRC/pipeline.py"

grep -nE '^(class |def |[A-Z_]+_PAYLOAD|if __name__)|assert |\.predict_raw\(' \
"$SRC/pipeline_test.py"

ls -lh artifacts/v1.13/config/
