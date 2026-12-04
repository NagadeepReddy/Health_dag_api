git switch -c triton &&
mkdir -p artifacts/v1.25-triton/rt-abandoned-cart-leads-v1/1 &&
sed 's/rt-aal-upg-leads/rt-abandoned-cart-leads/g; s/v1\.4/v1.25/g' \
../aal_triton_stage/triton_repo/rt-aal-upg-leads-v1/config.pbtxt \
> artifacts/v1.25-triton/rt-abandoned-cart-leads-v1/config.pbtxt

git status --short --branch
