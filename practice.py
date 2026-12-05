grep -nE 'ctaList|propositionList' \
artifacts/v1.116/core-artifact/pipeline.py

ls -lh artifacts/v1.116/core-artifact/test_samples/

grep -nE '^def test_|^class Test' \
artifacts/v1.116/core-artifact/test_samples/*.py
