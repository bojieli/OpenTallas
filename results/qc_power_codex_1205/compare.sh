#!/usr/bin/env bash
# Usage: compare.sh REPAIRED.def UNPOWERED.def CHILD.def.zst NEW_OUTPUT_DIR
set -eu
script_dir=$(cd "$(dirname "$0")" && pwd)
mkdir "$4"
python3 "$script_dir/trace_contacts.py" "$1" "$3" > "$4/repaired.json"
rc=0
python3 "$script_dir/trace_contacts.py" "$2" "$3" > "$4/control.json" || rc=$?
test "$rc" -eq 1
jq -e 'length == 8 and (map(.contacts)|add) == 76842 and (map(.uncovered)|add) == 0' "$4/repaired.json"
jq -e 'length == 8 and (map(.contacts)|add) == 0 and (map(.uncovered)|add) == 2128' "$4/control.json"
