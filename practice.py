podman stop channel-seeded-test &&
podman rm channel-seeded-test channel-triton-test &&
rm -- /tmp/channel-seed.Ev1vZ2/model.py &&
rmdir /tmp/channel-seed.Ev1vZ2 &&
echo "CHANNEL TEST CLEANUP PASS"

df -h /application /tmp
