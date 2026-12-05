ls -lhR artifacts/sanityCheck/

grep -RnE \
'sanity_input|sanity_output|predict|assert|compare' \
artifacts/sanityCheck/
