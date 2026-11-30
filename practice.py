podman --root /application1/podman/storage --runroot /run/containers/storage ps --format "{{.Names}} {{.Mounts}}"
