cd /application1/sajjna8/tfy_triton_work/rt-abandoned-cart-leads-v1

test "$(git branch --show-current)" = triton && \
git -c gc.auto=0 commit -m "WIP: Prepare Abandoned Cart v1.25 Triton migration"
