mkdir -p ../abandoned_cart_image_build

sed 's/aal-requirements/abandoned-cart-requirements/g' \
../aal_image_build/Dockerfile \
> ../abandoned_cart_image_build/Dockerfile

sed 's/^torch==2\.2\.0$/torch==2.2.0+cpu/' \
artifacts/baseImage/requirements.txt \
> ../abandoned_cart_image_build/requirements.txt

ls -lh ../abandoned_cart_image_build/
cat ../abandoned_cart_image_build/requirements.txt
