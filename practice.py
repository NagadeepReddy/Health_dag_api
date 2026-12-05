SRC=artifacts/v1.116

grep -RnE --include='*.py' \
'\.now\(|\.today\(|\.utcnow\(|date\.today|time\.time\(|random\.|manual_seed|current_date|currentDate' \
"$SRC/core-artifact/pipeline.py" \
"$SRC/core-artifact/helper" \
"$SRC/utils"
