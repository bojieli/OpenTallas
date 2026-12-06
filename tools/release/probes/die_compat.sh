#!/bin/bash
# die_compat.sh MODE RT SRC PLAN SIDECAR ASBUILT BASE EXTRA WORK [TYPES]   (TOOL-RELEASE per-die compatibility run, read-only on the die tree)
#   MODE    pre | g0 | lat
#   RT      the rt snapshot under test (resolved once with readlink -f)
#   SRC     the die tree; PLAN SIDECAR ASBUILT BASE are paths relative to SRC (or absolute), "-" = none
#   EXTRA   g0: native reset receipt (relative to SRC); lat: the bind out dir of record (read only); pre: "-"
#   WORK    the existing work dir of this run (outputs in WORK/run); the launch tree is WORK/launch-<rt12> (rt_launch_tree.sh: hardlinks of RT's tools + symlinks
#           into SRC, idempotent per (SRC, RT), never written after it is made)
#   TYPES   pre only: fnmatch globs (comma list) to scope the per-type classes (plan_gate_pre --types), for a die whose full PRE
#           does not fit the release budget
# Prints every FAIL/WARN class line of the tool, then DIE_RC <tool exit code>.  INFRA-INPUT-MISSING / KW_RT_TOOLS FAIL = could not run.
set -u
MODE=$1; RT=$(readlink -f "$2"); SRC=${3%/}; PLAN=$4; SC=$5; AB=$6; BASE=$7; EXTRA=$8; W=$9/run; TYPES=${10:--}   # WORK exists (ot-run refuses a missing path under --dir)
[ -d "$SRC" ] || { echo "INFRA-INPUT-MISSING die tree $SRC"; echo "DIE_RC 97"; exit 0; }
[ -d "$RT/tools/die_plan" ] || { echo "KW_RT_TOOLS FAIL rt $RT missing"; echo "DIE_RC 97"; exit 0; }
mkdir -p "$W" || exit 97
L=$(dirname "$W")/launch-$(basename "$RT")
bash "$RT/tools/autopilot/rt_launch_tree.sh" "$SRC" "$RT" "$L" > "$W/launch.log" 2>&1 || { echo "KW_RT_TOOLS FAIL launch tree: $(tail -1 "$W/launch.log")"; echo "DIE_RC 97"; exit 0; }
cd "$L" || { echo "KW_RT_TOOLS FAIL no launch tree"; echo "DIE_RC 97"; exit 0; }
P() { case "$1" in /*) echo "$1";; *) echo "$L/$1";; esac; }
[ -e "$(P "$PLAN")" ] || { echo "INFRA-INPUT-MISSING plan $PLAN"; echo "DIE_RC 97"; exit 0; }
case "$MODE" in
  pre)
    A=(--tree "$L" --plan "$(P "$PLAN")")
    [ "$SC" != "-" ] && A+=(--sidecar "$(P "$SC")")
    [ "$AB" != "-" ] && A+=(--asbuilt "$(P "$AB")")
    [ "$BASE" != "-" ] && A+=(--baseline-plan "$(P "$BASE")" --remap-base "$(P "$BASE")")
    [ "$TYPES" != "-" ] && A+=(--types "$TYPES")
    OT_PRE_GENDRY=${OT_PRE_GENDRY:-0} python3 -I -B tools/die_plan/plan_gate_pre.py check "${A[@]}" --json "$W/pre.json" > "$W/tool.log" 2>&1; rc=$? ;;
  g0)
    G=("$(P "$PLAN")" --repo-root "$L" --out "$W/g0" --quiet)
    [ "$BASE" != "-" ] && G+=(--band-base "$(P "$BASE")")
    [ "$EXTRA" != "-" ] && G+=(--native-reset-receipt "$SRC/$EXTRA")
    python3 -I -B tools/die_plan/check.py "${G[@]}" > "$W/tool.log" 2>&1; rc=$? ;;
  lat)
    [ -d "$EXTRA" ] || { echo "INFRA-INPUT-MISSING bind dir $EXTRA"; echo "DIE_RC 97"; exit 0; }
    python3 -I -B tools/die_plan/lane_asbuilt_latency.py "$EXTRA" "$(P "$PLAN")" --asbuilt "$(P "$AB")" --tsv "$W/latcheck.tsv" --json "$W/latcheck.json" > "$W/tool.log" 2>&1; rc=$?
    [ "${OT_LATENCY_STRICT:-0}" = 1 ] && grep -q '"verdict": *"FAIL"' "$W/tool.log" && echo "FAIL LATCHECK lane_asbuilt verdict FAIL" ;;
  *) echo "usage: die_compat.sh pre|g0|lat ..."; echo "DIE_RC 2"; exit 0 ;;
esac
if [ "$MODE" = g0 ] && [ -s "$W/g0/g0_report.json" ]; then        # one FAIL line per G0 error, classed by its check name
  python3 -I -c '
import json, sys
r = json.load(open(sys.argv[1]))
errs = r.get("errors") if isinstance(r, dict) else None
for e in errs if isinstance(errs, list) else []:
    k = (e.get("check") or e.get("code") or e.get("kind") or "ERR") if isinstance(e, dict) else str(e).split(":")[0].split()[0]
    print("FAIL G0-" + "".join(ch if ch.isalnum() or ch in "-_" else "-" for ch in str(k).upper())[:40], str(e)[:200])
' "$W/g0/g0_report.json" 2>/dev/null
fi
grep -E "^\s*FAIL [A-Z]|^PLAN-GATE-PRE|^G0 (PASS|FAIL)|^LANE_ASBUILT|Traceback|^[A-Za-z]*Error:" "$W/tool.log" | cut -c1-400
grep -oE "^\s*WARN [A-Z][A-Z0-9_-]+" "$W/tool.log" | sort | uniq -c | awk '{print "WARN " $3 " x" $1}'
echo "DIE_RC $rc"
exit 0
