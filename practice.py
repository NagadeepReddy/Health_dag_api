SRC=../aal_triton_stage/triton_repo/rt-aal-upg-leads-v1
DST=artifacts/v1.4-triton/rt-aal-upg-leads-v1

if [ "$(git branch --show-current)" = triton ] && [ ! -e "$DST" ]; then
    mkdir -p "$DST" &&
    rsync -a --exclude='__pycache__' --exclude='*.pyc' "$SRC/" "$DST/"
fi

git status --short --branch
