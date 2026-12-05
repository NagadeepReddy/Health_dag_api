for p in /application /opt /usr/local /usr/lib /root /application/sajjna8; do
    if [ -x "$p/google-cloud-sdk/bin/gcloud" ]; then
        echo "FOUND: $p/google-cloud-sdk/bin/gcloud"
    fi
done
