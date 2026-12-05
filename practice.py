git add -- artifacts/baseImage-triton/ artifacts/v2.5-triton/

git diff --cached --stat | tail -8

git diff --cached --name-only | grep -E '\.(ckpt|bin|safetensors|pkl|joblib)$'

git diff --cached --name-only | grep -vE '^artifacts/(baseImage-triton|v2\.5-triton)/'
