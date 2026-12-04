IMAGE=ienv-docker-np.oneartifactoryci.verizon.com/jarvis/nvidia/tritonserver:rt-abandoned-cart-leads-v1-triton

podman tag \
localhost/rt-abandoned-cart-leads-v1-triton:v1.25 \
"$IMAGE" && podman push "$IMAGE"
