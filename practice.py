GC=/application1/google-cloud-sdk/bin/gcloud

GCS=gs://jarvis_optio/jarvis-np/triton/rt-abandoned-cart-leads-v1

"$GC" storage cp --no-clobber \
"$DST/config.pbtxt" "$GCS/config.pbtxt" && \

"$GC" storage cp --recursive --no-clobber \
"$DST/1/config" \
"$DST/1/core-artifact" \
"$DST/1/lookup" \
"$DST/1/utils" \
"$GCS/1/" && \

"$GC" storage cp --no-clobber \
"$DST/1/model.py" "$GCS/1/model.py" && \

"$GC" storage cp --no-clobber \
"$SRC/core-artifact/"*.pt \
"$GCS/1/core-artifact/"
