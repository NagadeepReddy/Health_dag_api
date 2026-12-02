podman --root /application1/podman/storage --runroot /run/containers/storage history --no-trunc 8a501d7e7a40 | grep -Ei 'FROM|24.09|requirements.txt|pip install' | cut -c1-250
