if STATUS=$(git status --porcelain) && [ -z "$STATUS" ]; then
    git sparse-checkout set --cone \
    artifacts/baseImage \
    artifacts/sanityCheck \
    artifacts/v1.116 &&
    df -h /application
else
    echo "STOP: Check Git status"
fi
