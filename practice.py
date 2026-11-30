mkdir -p /application1/sajjna8/max_archive

find /application1 -maxdepth 1 -type f \
\( -name 'CTA_MAX_*' -o -name 'cta_*' \
-o -name 'BPLAN_MAX_*' -o -name 'bplan_fresh_handoff_response.json' \) \
-exec mv -vn -t /application1/sajjna8/max_archive/ -- {} +
