/application1/google-cloud-sdk/bin/gcloud storage rsync --recursive --no-clobber \
--exclude='.*__pycache__/.*' \
/application1/sajjna8/tfy_triton_work/aal_triton_stage/triton_repo/rt-aal-upg-leads-v1/ \
gs://jarvis_optio/jarvis-np/triton/rt-aal-upg-leads-v1/
