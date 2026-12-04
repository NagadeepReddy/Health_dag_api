podman info --format '{{.Store.GraphRoot}}'

podman images | grep -Ei 'triton|aal|cta'

df -h /application /var/tmp /tmp
