p() { podman --root /application1/podman/storage --runroot /run/containers/storage "$@"; }
p inspect $(p ps -q) --format '{{.Name}} {{range .Mounts}}{{.Source}} {{end}}'
