IMAGE=ienv-docker-np.oneartifactoryci.verizon.com/jarvis/nvidia/tritonserver:rt-pzai-bplan-v1-triton

podman tag \
localhost/rt-pzai-bplan-v1-triton:v1.116 \
"$IMAGE" && podman push "$IMAGE"
