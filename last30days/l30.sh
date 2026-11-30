#!/bin/bash
# last30days 简化入口: ./l30.sh "话题"  (不用记任何参数)
# 默认 compact + quick + auto-resolve, 不存档. 加话题之外的参数会原样透传.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
export LAST30DAYS_NATIVE_SEARCH=1
exec python3.12 "$DIR/scripts/last30days.py" --emit compact --quick --auto-resolve --save-dir "" "$@"
