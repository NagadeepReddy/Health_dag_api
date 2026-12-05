python3 - <<'PY'
from pathlib import Path
import re

src = Path("artifacts/baseImage/requirements.txt")
dst = Path("artifacts/baseImage-triton/requirements.txt")

text, count = re.subn(
    r"^(torch|torchvision|torchaudio)==([\d.]+)$",
    r"\1==\2+cpu",
    src.read_text(),
    flags=re.M
)

assert count == 3, "CPU dependency conversion failed"
dst.write_text(text.rstrip() + "\n")
print(dst.read_text())
print("CPU REQUIREMENTS PASS")
PY
