podman --root /application1/podman/storage \
--runroot /run/containers/storage \
exec -i aal-triton-nomount-check python3 -c '
import json, sys, urllib.request
payload = json.load(sys.stdin)
body = {"inputs":[{"name":"input_request","shape":[1],"datatype":"BYTES","data":[json.dumps(payload)]}]}
req = urllib.request.Request("http://127.0.0.1:8000/v2/models/rt-aal-upg-leads-v1/infer", data=json.dumps(body).encode(), headers={"Content-Type":"application/json"})
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
with opener.open(req, timeout=60) as r:
    print("HTTP:", r.status)
    result = json.loads(r.read())
    print(json.loads(result["outputs"][0]["data"][0])["jsonData"]["prediction"])
' < /application1/sajjna8/tfy_triton_work/rt-aal-upg-lead-v1/artifacts/v1.4/samples/load_input_3.json
