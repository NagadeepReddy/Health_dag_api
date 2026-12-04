ls -lh artifacts/v1.25/config/

grep -nE 'from_pretrained|from_config|AutoConfig|torch.load' artifacts/v1.25/utils/dependency-utils/models.py

grep -nE 'from_pretrained|torch.load' artifacts/v1.25/core-artifact/pipeline.py
