git -c gc.auto=0 commit \
-m "Prepare BPLAN v1.116 Triton migration" \
-m "Fresh DS parity passed; saved sanity output mismatch pending investigation." && \
git -c gc.auto=0 push -u origin triton
