chmod 755 "$DST"

find "$DST/1" -type d -exec chmod 755 {} +
find "$DST/1" -type f -exec chmod 644 {} +

chmod 644 "$DST/config.pbtxt"

df -h /application1
