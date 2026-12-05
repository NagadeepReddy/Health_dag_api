podman ps -a --filter name=churn-triton-test

podman logs --tail 60 churn-triton-test
