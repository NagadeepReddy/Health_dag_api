SRC=artifacts/v2.5

cat "$SRC/Model.py"

ls -lh "$SRC/core-artifact/"
ls -lh "$SRC/config/"
ls -lh "$SRC/samples/"
ls -lh artifacts/sanityCheck/

grep -RnE --include='*.py' \
'def test_|assert |def load\(|def predict_raw\(|torch.load|joblib.load|from_pretrained' \
"$SRC/core-artifact" artifacts/sanityCheck
