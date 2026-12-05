for v in v1.{105..116}; do
    echo "=== $v ==="
    git ls-tree HEAD "artifacts/$v/samples/sanity_input.json"
    git ls-tree HEAD "artifacts/$v/samples/sanity_output.json"
done

git diff --stat \
HEAD:artifacts/v1.115/core-artifact/pipeline.py \
HEAD:artifacts/v1.116/core-artifact/pipeline.py
