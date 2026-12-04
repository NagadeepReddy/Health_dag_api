git add -- "$DST/config.pbtxt" "$DST/1/model.py" "$DST/test_triton_client.py"

git diff --cached --check
git diff --cached --stat
