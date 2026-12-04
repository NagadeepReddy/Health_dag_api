for f in artifacts/v1.25/core-artifact/*.pt; do
    cmp -s "$f" "$DST/1/core-artifact/$(basename "$f")" \
    && echo "PASS: $(basename "$f")" \
    || echo "FAIL: $(basename "$f")"
done
