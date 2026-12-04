DST=/application1/sajjna8/tfy_triton_work/rt-abandoned-cart-leads-v1/artifacts/v1.25-triton/rt-abandoned-cart-leads-v1

test ! -e "$DST/test_triton_client.py" &&
install -o sajjna8 -g vzusers -m 600 \
/test_triton_client.py "$DST/test_triton_client.py"

ls -lh "$DST/test_triton_client.py"
