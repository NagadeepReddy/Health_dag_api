mkdir -m 700 /application/sajjna8
mkdir -p /application/sajjna8/tfy_triton_work

podman info --format '{{.Store.GraphRoot}}'
