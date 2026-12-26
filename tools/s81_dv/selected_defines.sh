# Source this file.  The S81 calendar compiler (dv_layer_compile.py and all that imports it) takes the define list of the build from
# OT_S81_SELECTED_DEFINES and stops without one.  These helpers take the list from the file that belongs to the plan or programme in use;
# a list the caller has set must be the same set, a missing one stops.  "none" = really no defines.
ot_s81_defines_of() {   # FILE KEY : the comma list under KEY; "none" for an empty list
  python3 -I - "$1" "$2" <<'PY'
import json, sys
f, key = sys.argv[1:]
try:
    v = json.load(open(f)).get(key)
except (OSError, ValueError) as e:
    sys.exit(f'define list: cannot read {f}: {e}')
if not isinstance(v, list) or not all(isinstance(d, str) and d for d in v):
    sys.exit(f'define list: {f} has no list "{key}"')
print(','.join(v) or 'none')
PY
}
ot_s81_use_defines() {  # LIST FROM : export LIST; stop if the caller set another one
  [ -n "${1:-}" ] || { echo "define list: none found (${2:-})" >&2; return 2; }
  if [ -n "${OT_S81_SELECTED_DEFINES:-}" ] && [ "$(tr ',' '\n' <<< "$OT_S81_SELECTED_DEFINES" | sort -u)" != "$(tr ',' '\n' <<< "$1" | sort -u)" ]; then
    echo "define list: OT_S81_SELECTED_DEFINES differs from ${2:-}: set $OT_S81_SELECTED_DEFINES, needed $1" >&2; return 2
  fi
  export OT_S81_SELECTED_DEFINES=$1
  echo "define list from ${2:-}: $1" >&2
}
ot_s81_manifest_defines() {  # MANIFEST : an as-built manifest
  local l; l=$(ot_s81_defines_of "$1" defines) || return 2; ot_s81_use_defines "$l" "$1"
}
