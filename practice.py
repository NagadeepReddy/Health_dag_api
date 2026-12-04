DST=artifacts/v1.25-triton/rt-abandoned-cart-leads-v1

python3 -c "from pathlib import Path; p=Path('$DST/test_triton_client.py'); compile(p.read_text(), str(p), 'exec'); print('Test client syntax PASS')"
