cd /application/sajjna8/tfy_triton_work/rt-pzai-churn-v2

(
set -e
set -o pipefail

SRC=artifacts/v2.5
NAME=rt-pzai-churn-v2
DST=artifacts/v2.5-triton/$NAME

test ! -e "$DST"
mkdir -p "$DST/1"

tar --exclude='__pycache__' \
--exclude='.ipynb_checkpoints' \
-C "$SRC" -cf - \
config core-artifact lookup utils model-settings.json \
| tar -C "$DST/1" -xf -

cat > "$DST/config.pbtxt" <<'EOF'
name: "rt-pzai-churn-v2"
backend: "python"
max_batch_size: 0

input [
  {
    name: "input_request"
    data_type: TYPE_STRING
    dims: [1]
  }
]

output [
  {
    name: "output_response"
    data_type: TYPE_STRING
    dims: [1]
  }
]

instance_group [
  {
    count: 1
    kind: KIND_CPU
  }
]
EOF

chmod -R a+rX "$DST"
du -sh "$DST"
df -h /application

echo "CHURN ARTIFACT STAGING PASS"
)
