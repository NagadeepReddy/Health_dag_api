GC=/application1/google-cloud-sdk/bin/gcloud

SRC=/tmp/bplan-triton.kpsjhU/repo/artifacts/v1.116-triton/rt-pzai-bplan-v1

test -f "$SRC/config.pbtxt" && \
test -f "$SRC/1/model.py" && \
"$GC" storage cp --recursive --no-clobber \
"$SRC" gs://jarvis_optio/jarvis-np/triton/
