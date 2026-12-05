podman stop churn-triton-test && \
podman rm churn-triton-test && \
echo "CHURN TEST CLEANUP PASS" && \
df -h /application /tmp
