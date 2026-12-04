for f in "$SRC/core-artifact/"*.pt; do
    (
        set -o pipefail
        "$GC" storage cat "$GCS/1/core-artifact/$(basename "$f")" |
        cmp -s "$f" -
    ) && echo "PASS: $(basename "$f")" \
      || echo "FAIL: $(basename "$f")"
done
