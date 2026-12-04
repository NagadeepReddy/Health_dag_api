grep -nE '^[A-Z_]+PAYLOAD|^if __name__' artifacts/v1.25/core-artifact/pipeline.py

grep -nE 'predict_raw\(|^if __name__' artifacts/v1.25/core-artifact/pipeline_test.py | tail -20
