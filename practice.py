curl --proxy http://proxy.ebiz.verizon.com:80 \
--noproxy "" --connect-timeout 10 --max-time 20 \
-sS -o /dev/null -w 'HTTP: %{http_code}\n' \
https://nvcr.io/v2/
