find /application1 -maxdepth 1 -type d \
\( -name 'CTA_MAX_*' -o -name 'cta_max_*' \
-o -name 'BPLAN_MAX_*' \) \
-exec mv -vn -t /application1/sajjna8/max_archive/ -- {} +
