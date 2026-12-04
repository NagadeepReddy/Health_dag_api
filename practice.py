test ! -e "$DST/test_triton_client.py" &&
install -m 600 \
-o "$(stat -c %u "$DST/1/model.py")" \
-g "$(stat -c %g "$DST/1/model.py")" \
/test_triton_client.py "$DST/test_triton_client.py"

ls -ln "$DST/test_triton_client.py"
