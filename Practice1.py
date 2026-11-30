podman --root /application1/podman/storage \
--runroot /run/containers/storage \
exec aal-triton-nomount-check \
curl --noproxy '*' -s -o /dev/null \
-w '%{http_code}\n' \
http://127.0.0.1:8000/v2/models/rt-aal-upg-leads-v1/ready
