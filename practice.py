T=artifacts/v1.116/core-artifact/test_samples

grep -nE -i '4359|4361|2622|B811|B812|expected|scenario' \
"$T/test_travelpass_flat_tiers.py" \
"$T/test_travelers_plus_bundle.py"
