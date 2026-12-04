DST=/application1/sajjna8/tfy_triton_work/rt-abandoned-cart-leads-v1/artifacts/v1.25-triton/rt-abandoned-cart-leads-v1

test "$(whoami)" = sajjna8 && \
test -f "$DST/1/model.py" && \
find "$DST" -type d -exec chmod 755 {} + && \
find "$DST/1" -type f -exec chmod 644 {} + && \
chmod 644 "$DST/config.pbtxt" && \
echo "Permissions PASS"
