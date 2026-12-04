git --no-pager diff --cached --check -- \
artifacts/baseImage-triton/ \
"$DST/1/model.py" \
"$DST/config.pbtxt" \
"$DST/test_triton_client.py"

df -h /application1
