if [ "$(df -Pk /application1 | awk 'NR==2 {print $4}')" -ge 10485760 ]; then
    rsync -av --chmod=F644 \
    artifacts/v1.25/core-artifact/*.pt \
    "${DST:?DST not set}/1/core-artifact/"
else
    echo "Disk cleanup pending"
fi

df -h /application1
