git rev-parse HEAD

git ls-remote --exit-code origin refs/heads/triton

git status --porcelain --untracked-files=all --ignored
