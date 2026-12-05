git add -- artifacts/baseImage-triton/ artifacts/v1.116-triton/

git diff --cached --stat | tail -8

git diff --cached --name-only | grep -E '\.pt$'

git diff --cached --name-only | grep -vE '^artifacts/(baseImage-triton|v1\.116-triton)/'

df -h /application
