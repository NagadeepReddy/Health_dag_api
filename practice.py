watch -n 2 df -h /application1 /tmp




podman --root /application1/podman/storage --runroot /run/containers/storage build --pull=never --layers=true -t localhost/rt-aal-upg-leads-v1-triton:dev /application1/sajjna8/tfy_triton_work/aal_image_build
