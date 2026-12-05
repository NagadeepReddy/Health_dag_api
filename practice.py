IMAGE=ienv-docker-np.oneartifactoryci.verizon.com/jarvis/nvidia/tritonserver:rt-pzai-channel-recommendation-v1-triton

podman tag \
localhost/rt-pzai-channel-recommendation-v1-triton:v1.13 \
"$IMAGE" && podman push "$IMAGE"
