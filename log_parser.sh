#!/bin/bash
# Usage: ./log_parser.sh <logfile>
if [ -z "$1" ]; then
  echo "Usage: $0 <logfile>"
  exit 1
fi

LOG_FILE="$1"

echo "=== Log Report: $LOG_FILE ==="
echo "Total requests: $(wc -l < "$LOG_FILE")"
echo ""
echo "Status code counts:"
awk '{print $9}' "$LOG_FILE" | sort | uniq -c | sort -nr
echo ""
echo "Top 3 IPs:"
awk '{print $1}' "$LOG_FILE" | sort | uniq -c | sort -nr | head -3
echo ""
echo "Server errors (500): $(grep -c ' 500 ' "$LOG_FILE")"
