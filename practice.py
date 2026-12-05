GCS_TOOLS=/application/sajjna8/tfy_triton_work/gcs_tools

export CLOUDSDK_CONFIG="$GCS_TOOLS/gcloud-config"

GC="$GCS_TOOLS/google-cloud-sdk/bin/gcloud"

"$GC" auth list --filter=status:ACTIVE --format='value(status)'
