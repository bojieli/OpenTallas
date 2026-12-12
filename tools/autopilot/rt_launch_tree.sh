#!/bin/bash
# rt_launch_tree.sh SRC RT L -- TOOLS-DECOUPLE-1118 (OWNER via COORD, FABLE-WORKFLOW-0400 do-now 1).
# Compose the launch tree L of a kit: the tools of the rt snapshot RT (rt/<sha12>, immutable, on every host) with the design data of
# the die tree SRC.  L/tools and L/physical/common_flow are hardlinks of RT's (rt files always win; tool files only the die tree has
# are COPIED in after them and listed in L/.rt_launch_filled; never linked: a link into a
# sealed die tree is a write partner and fails its seal check, C-RTLAUNCH-HARDLINK-PARTNER 11-29); every other entry of SRC and of SRC/physical is a symlink into SRC.
# A tool run from L finds its repo root at L (parents of its own file), so its tools are RT's and its design inputs are SRC's.
# Idempotent and cheap once made (L/.rt_launch_ok); made under a flock in L.tmp.<pid> and renamed, so a reader never sees half a tree.
# L is never changed after the rename: a new rt sha is a new L.  Exit 97 = cannot compose (missing tree / rt snapshot).
set -u
S=${1%/}; RT=${2%/}; L=${3%/}
PR=""; PIN_ARGS=""
if [ $# -ge 5 ] && [ -n "$5" ]; then
  PR=${4%/}; PIN_ARGS=$5
fi
stamp_matches() {
  local marker="$1/.rt_launch_ok"
  [ -f "$marker" ] && [ ! -L "$marker" ] || return 1
  python3 -I - "$marker" "$S" "$RT" "$PR" "$PIN_ARGS" <<'PY'
import json
import os
from pathlib import Path
import sys

# STAMPSHA_1201 (COORD 12-01, lane FLEET-R2): an rt snapshot is immutable and named by its sha (rt/<sha12>), so the same runtime is the same
# runtime under scratch2/claude/rt/<sha> and scratch3/claude/rt-data/<sha>.  Compare the runtime (and pin runtime) by that name and the die tree by
# its resolved path, not by the path string a lane happened to spell; the old path-string compare made every shared launch tree stamped by another
# lane "incompatible" (K2, kv_c3_pub_current_1201@0770aba07e65, 12-01).
def rtid(p):
    return os.path.basename(p.rstrip("/")) if p else ""


def real(p):
    return os.path.realpath(p) if p else ""


marker, src, rt, pin_rt, pin_args = sys.argv[1:]
try:
    stamp = json.loads(Path(marker).read_text())
    pins = dict(pair.split("=", 1) for pair in pin_args.replace(",", " ").split())
    actual = (real(stamp.get("src")), rtid(stamp.get("rt")), rtid(stamp.get("pin_rt", "")), stamp.get("pins", {}))
except (OSError, ValueError, AttributeError, TypeError):
    sys.exit(1)
sys.exit(actual != (real(src), rtid(rt), rtid(pin_rt), pins))
PY
}
# FLEET-OPS-R5 12-12 (COORD, KV-AREA varG4P launch tree): the first launch of a fresh overlay saw an EMPTY \"$S/physical\" (glob matched nothing), stamped a launch tree with only
# common_flow as complete, and every later launch reused it (the stamp compares src/rt/pins, never the content).  Fail closed on a thin view, and never reuse a tree that has fewer
# physical entries than the source shows now.  The fail-closed check is OPT-IN (a source tree with a small physical dir is legitimate, 12-12 the first version broke test_publish_gate_launch_key and the rt replay gate): set RT_LAUNCH_MIN_PHYSICAL=N (KV-AREA chains: 100) to refuse a view that lists fewer than N entries.
physical_count() { ls -A "$1/physical" 2>/dev/null | wc -l; }
view_thin() { [ -d "$S/physical" ] && [ "${RT_LAUNCH_MIN_PHYSICAL:-0}" -gt 0 ] && [ "$(physical_count "$S")" -lt "$RT_LAUNCH_MIN_PHYSICAL" ]; }
reusable() {
  stamp_matches "$L" || return 1
  [ -d "$S/physical" ] || return 0
  [ "$(physical_count "$L")" -ge "$(physical_count "$S")" ]
}
H=$(hostname -s)
[ -d "$S" ] || { echo "KW_RT_TOOLS FAIL: die tree $S missing on $H" >&2; exit 97; }
[ -d "$RT/tools" ] || { echo "KW_RT_TOOLS FAIL: rt snapshot $RT/tools missing on $H" >&2; exit 97; }
if view_thin; then echo "KW_RT_TOOLS FAIL: $S/physical lists $(physical_count "$S") entries on $H, fewer than RT_LAUNCH_MIN_PHYSICAL=$RT_LAUNCH_MIN_PHYSICAL (unreadable or partial view): no launch tree composed, no stamp written" >&2; exit 97; fi
reusable && exit 0
mkdir -p "${L%/*}" || exit 97
exec 8>"$L.lock"
flock 8
reusable && exit 0
if [ -e "$L/.rt_launch_ok" ] || [ -L "$L/.rt_launch_ok" ]; then
  if stamp_matches "$L"; then
    echo "KW_RT_TOOLS: stale launch tree $L on $H (physical $(physical_count "$L") entries, source shows $(physical_count "$S")): rebuilding" >&2
  else
    echo "KW_RT_TOOLS FAIL: incompatible launch stamp in $L on $H" >&2
    exit 97
  fi
fi
T="$L.tmp.$$"
# SEALED-INODE-SHARED (COORD 11-26): files of an incomplete L may be HARD LINKS of rt files; chmod on a link changes the rt inode, so only DIRECTORIES are made writable (removing
# a name needs write on its dir, never on the file).  find does not follow symlinks.
find "$T" "$L" -type d ! -perm -u+w -exec chmod u+w {} + 2>/dev/null; rm -rf "$T" "$L"   # an L without .rt_launch_ok was never complete, so nothing runs from it
mkdir -p "$T/physical" || exit 97
for e in "$S"/* "$S"/.[!.]*; do
  [ -e "$e" ] || [ -L "$e" ] || continue
  b=${e##*/}
  case $b in tools|physical|.rt_launch_ok|.rt_launch_filled) continue;; esac
  ln -s "$e" "$T/$b" || exit 97
done
if [ -d "$S/physical" ]; then
  for e in "$S"/physical/* "$S"/physical/.[!.]*; do
    [ -e "$e" ] || [ -L "$e" ] || continue
    b=${e##*/}
    [ "$b" = common_flow ] && continue
    ln -s "$e" "$T/physical/$b" || exit 97
  done
fi
link_tree() { cp -al "$1" "$2" 2>/dev/null || { find "$2" -type d ! -perm -u+w -exec chmod u+w {} + 2>/dev/null; rm -rf "$2"; cp -a "$1" "$2"; }; }   # dirs only: a chmod -R u+w here changed the rt inodes (SEALED-INODE-SHARED)   # cp -a keeps rt's a-w dir modes
link_tree "$RT/tools" "$T/tools" || exit 97
if [ -d "$RT/physical/common_flow" ]; then
  link_tree "$RT/physical/common_flow" "$T/physical/common_flow" || exit 97
elif [ -d "$S/physical/common_flow" ]; then
  ln -s "$S/physical/common_flow" "$T/physical/common_flow" || exit 97
fi
# rt dirs are read-only: the copies' dirs get u+w (python __pycache__, the fill below); the hardlinked files keep their mode
find "$T/tools" "$T/physical/common_flow" -type d ! -perm -u+w -exec chmod u+w {} + 2>/dev/null
fill() {
  [ -d "$S/$1" ] && [ -d "$T/$1" ] && [ ! -L "$T/$1" ] || return 0
  (cd "$S/$1" && find . -name __pycache__ -prune -o \( -type f -o -type l \) -print) | while IFS= read -r f; do
    { [ -e "$T/$1/$f" ] || [ -L "$T/$1/$f" ]; } && continue
    mkdir -p "$T/$1/$(dirname "$f")" && cp -a --reflink=auto "$S/$1/$f" "$T/$1/$f" && echo "$1/${f#./}"
  done
}
{ fill tools; fill physical/common_flow; } > "$T/.rt_launch_filled" || exit 97
n=$(wc -l < "$T/.rt_launch_filled")
# BIND-PIN-1124: rt_launch_tree.sh SRC RT L [PINRT NAME=SHA256,...] -- the named tools/die_plan generators come from PINRT (the bind's rt), each
# checked against the sha256 the bind stamped; any mismatch or missing file = exit 97 (never a launch tree with other generators than the bind's)
PINS=""
if [ -n "$PIN_ARGS" ]; then
  for kv in ${PIN_ARGS//,/ }; do
    f=${kv%%=*}; want=${kv#*=}
    case $f in */*|..*|"") echo "KW_RT_TOOLS FAIL: bad pin $kv" >&2; exit 97;; esac
    got=$(sha256sum "$PR/tools/die_plan/$f" 2>/dev/null | cut -d' ' -f1)
    [ "$got" = "$want" ] || { echo "KW_RT_TOOLS FAIL: pin $f of $PR is ${got:-missing}, the bind stamped $want" >&2; exit 97; }
    rm -f "$T/tools/die_plan/$f" && cp -p "$PR/tools/die_plan/$f" "$T/tools/die_plan/$f" || exit 97
    PINS="$PINS${PINS:+, }\"$f\": \"$want\""
  done
fi
printf '{"rt": "%s", "src": "%s", "tree_only_tool_files": %d, "made": "%s", "host": "%s", "pin_rt": "%s", "pins": {%s}}\n' "$RT" "$S" "$n" "$(date -Is)" "$H" "$PR" "$PINS" > "$T/.rt_launch_ok" || exit 97
stamp_matches "$T" || { echo "KW_RT_TOOLS FAIL: could not verify launch stamp for $L on $H" >&2; exit 97; }
mv -T "$T" "$L" || exit 97
echo "KW_RT_TOOLS composed $L (rt $RT; $n tool files only the die tree has kept${PINS:+; pinned from $PR: $PINS})"
