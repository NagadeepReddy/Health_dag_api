mkdir -p artifacts/baseImage-triton

cp -n ../abandoned_cart_image_build/{Dockerfile,requirements.txt} \
artifacts/baseImage-triton/

ls -lh artifacts/baseImage-triton/
git status --short --branch
