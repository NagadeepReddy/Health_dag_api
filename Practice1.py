podman --root /application1/podman/storage \
--runroot /run/containers/storage \
container inspect aal-triton-check \
--format '{{range .Mounts}}{{println .Source "->" .Destination}}{{end}}'
