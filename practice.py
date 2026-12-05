(
set -e
cd /application/sajjna8/tfy_triton_work
mkdir -p gcs_tools
cd gcs_tools

test ! -e google-cloud-sdk

curl -fL --retry 2 \
--proxy http://proxy.ebiz.verizon.com:80 \
-o gcloud.tar.gz \
https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/google-cloud-cli-linux-x86_64.tar.gz

echo "c6fdba4cb1551b0da7c1d744eb0dfaf68b59861238d6a6b5ef6bad1ba596b567  gcloud.tar.gz" | sha256sum -c -

tar -xzf gcloud.tar.gz

CLOUDSDK_CONFIG="$PWD/gcloud-config" \
./google-cloud-sdk/bin/gcloud --version
)
