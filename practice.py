SRC=../aal_triton_stage/triton_repo/rt-aal-upg-leads-v1
du -ah "$SRC" | sort -h | tail -15
find "$SRC" -type l -ls
