ienv-docker-np.oneartifactoryci.verizon.com/jarvis/nvidia/tritonserver:rt-abandoned-cart-leads-v1-triton


sh -c 'set -eu; test -f "$MODEL_PATH/config.pbtxt"; test -d "$MODEL_PATH/1"; repo=$(mktemp -d /tmp/acl-repo.XXXXXX); ln -s "$MODEL_PATH" "$repo/rt-abandoned-cart-leads-v1"; exec tritonserver --model-repository="$repo" --log-verbose=0'
