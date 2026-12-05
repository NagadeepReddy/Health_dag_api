IMAGE=ienv-docker-np.oneartifactoryci.verizon.com/jarvis/nvidia/tritonserver:rt-pzai-churn-v2-triton

podman tag \
localhost/rt-pzai-churn-v2-triton:v2.5 \
"$IMAGE" && podman push "$IMAGE"
