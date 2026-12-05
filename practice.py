sed -n '20,180p' artifacts/v1.116/Model.py

ls -lh artifacts/v1.116/core-artifact/

grep -nE 'def (load|predict_raw|__init__)' \
artifacts/v1.116/core-artifact/pipeline.py
