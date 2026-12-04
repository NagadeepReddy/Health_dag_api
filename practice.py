sed -i '/^assert output\["jsonData"\]\["prediction"\]/a assert "propensityScore" in output["jsonData"]["prediction"]\nassert "decile" in output["jsonData"]["prediction"]' "$DST/test_triton_client.py"

git add -- "$DST/test_triton_client.py"
tail -8 "$DST/test_triton_client.py"
