DST=/application/sajjna8/tfy_triton_work/rt-pzai-channel-recommendation-v1/artifacts/v1.13-triton/rt-pzai-channel-recommendation-v1

chmod 755 "$DST" "$DST/1" &&
chmod 644 "$DST/config.pbtxt" "$DST/1/model.py" &&
ls -ld "$DST" "$DST/1" &&
ls -l "$DST/config.pbtxt" "$DST/1/model.py"



podman start channel-triton-test
podman logs --tail 40 channel-triton-test
