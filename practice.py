git status --short --branch

cat artifacts/baseImage/requirements.txt

cat artifacts/v1.116/model-settings.json

grep -nE '^(class |[[:space:]]+def |from |import )' \
artifacts/v1.116/Model.py

ls -lh artifacts/v1.116/samples/
