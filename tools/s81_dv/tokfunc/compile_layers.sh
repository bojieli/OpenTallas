#!/bin/bash
# TOK-FUNC-S81 step 3 (fleet): compile the layer programmes on the 72-frame RTL assembly die tree, in parallel.
#   compile_layers.sh <root> <tree> <fixtures dir> <out dir> [LAYER ...]
# <root> = git archive of claude/tokfunc-s81-1021 (tools rtl compiler/models/deepseek-v4.1-flash results/arch/token_path_20261009
# results/arch/s81_dv_1016 results/arch/s81_map72_1021 results/token_pass); <tree> = mk_tree.py output; fixtures
# <fix>/<L0|L2|L14|L20|HEAD|MTP> (dv_layer_fixtures.py, manifests results/rtl/s81_layer_tput_1018/fixtures).
# LAYER: L0 L2 L14 L20 (single user, --fixtures) and L0:mu etc. (multi-user: --mu-cal <out>/mu_cal.json --mu-ctx).
set -u
H=$(cd "$(dirname "$0")" && pwd); ROOT=$(realpath $1); T=$(realpath $2); F=$(realpath $3); O=$(realpath -m $4); shift 4
LAYERS=${*:-L0 L2 L14 L20}
mkdir -p $O
cd "$ROOT"
# The define list of the build: OT_S81_SELECTED_DEFINES, or the manifest of the bound die; without either nothing is compiled.
. "$H/../selected_defines.sh"; if [ -n "${OT_BOUND_DATA_MANIFEST:-}" ]; then ot_s81_manifest_defines "$OT_BOUND_DATA_MANIFEST" || exit 2
elif [ -z "${OT_S81_SELECTED_DEFINES:-}" ]; then echo "compile_layers.sh: set OT_S81_SELECTED_DEFINES (the defines of the die in <tree>, or none)" >&2; exit 2; fi
# Service slices of a bound die: OT_SVC_CYCLES = lane cycles table of its plan (layer_prog/svc_cycles.py), OT_SVC_ARRIVAL = res.json of
# tools/die_plan/svc_arrival_check.py --go-offset 0 on the bind (only for a die with OT_SVC_GDX).  Handed to the layers with fixtures.
if [ -z "${OT_BOUND_DATA:-}" ] && [ -n "${OT_SVC_CYCLES:-}${OT_SVC_ARRIVAL:-}" ]; then
  echo "compile_layers.sh: OT_SVC_CYCLES / OT_SVC_ARRIVAL belong to a bind, set OT_BOUND_DATA too" >&2; exit 2; fi
# LP parents add per-path ages: never compile against stale flat/archive timing.
# Explicit caller models remain subject to lower_xs source-hash validation.
if [ -z "${OT_XS_FRAME_SCHEDULE_DIR:-}" ]; then
  prep_bd=()
  # TOK-VERIFY-1 11-10: under OT_BOUND_DATA the LP model prep reads the same bound die top as the compile
  if [ -n "${OT_BOUND_DATA:-}" ]; then
    prep_bd=(--bound-data "$OT_BOUND_DATA" --bound-data-manifest "${OT_BOUND_DATA_MANIFEST:?OT_BOUND_DATA needs OT_BOUND_DATA_MANIFEST}")
  fi
  python3 tools/s81_dv/tokfunc/prepare_frame_schedules.py --tree "$T" --out "$O/frame_schedules" "${prep_bd[@]}" \
    > "$O/frame_schedules.log" 2>&1 || exit $?
  export OT_XS_FRAME_SCHEDULE_DIR="$O/frame_schedules"
fi
# Every invocation names the engine calendar. An explicit override still passes
# the compiler's selected-source check; absent override derive it from the
# caller's actual bind define set.
PROFILE=${OT_SVC_TIMING_PROFILE:-}
if [ -z "$PROFILE" ]; then
  case ",${OT_S81_SELECTED_DEFINES:-}," in
    *,SVCQ_ENG_FG3,*) PROFILE=legacy_fg3 ;;
    *) PROFILE=closing_allq ;;
  esac
fi
if [ "$PROFILE" = closing_allq ]; then
  : "${OT_SVC_ALLQ:=1}" "${OT_SVC_SMT:=1}"
  export OT_SVC_ALLQ OT_SVC_SMT
fi
pids=(); progs=()
set_aside() { [ ! -e "$1" ] || mv "$1" "$1.old.$(date +%s).$$"; }
set_aside "$O/engram_token_check.json"      # a record of an earlier run clears nothing
for L in $LAYERS; do
  base=${L%%:*}; mode=${L#*:}; [ "$mode" = "$L" ] && mode=su
  layer_arg=$base; fixture_name=$base
  case "$base" in
    HEAD|head) layer_arg=head; fixture_name=HEAD ;;
    MTP|mtp_draft) layer_arg=mtp_draft; fixture_name=MTP ;;
  esac
  args=(--layer "$layer_arg" --out $O/prog_${base}_$mode --die-src $T --svc-timing-profile "$PROFILE")
  case "$base" in L[0-9]*) progs+=("$O/prog_${base}_$mode") ;; esac
  [ -d "$F/$fixture_name" ] && args+=(--fixtures "$F/$fixture_name")
  if [ "$mode" = mu ]; then args+=(--mu-cal $O/mu_cal.json --mu-ctx); fi
  # multi-user HEAD / MTP: only the slot table is written, nothing else is used there
  if [ "$mode" = mu ]; then case "$layer_arg" in head|mtp_draft)
    ( python3 tools/s81_dv/dv_layer_compile.py --layer "$layer_arg" --out $O/prog_${base}_mu --mu-cal $O/mu_cal.json > $O/cc_${base}_mu.log 2> $O/cc_${base}_mu.err
      status=$?; echo "CC $L rc $status $(tail -n 1 $O/cc_${base}_mu.log | cut -c1-200)"; exit "$status" ) &
    pids+=("$!"); continue ;; esac; fi
  # TOK-S81-2 (opt-in): re-age every die link from one strict bind (dv_layer_compile --bound-data); default unchanged
  if [ -n "${OT_BOUND_DATA:-}" ]; then
    args+=(--bound-data "$OT_BOUND_DATA" --bound-data-manifest "${OT_BOUND_DATA_MANIFEST:?OT_BOUND_DATA needs OT_BOUND_DATA_MANIFEST}")
    if [ "${OT_BOUND_DATA_DIAGNOSTIC:-0}" != 1 ]; then : "${OT_LEAF_ROUTES:?a bound plan needs OT_LEAF_ROUTES, the emitted_leaf_routes report of its bind}"; fi
    [ -n "${OT_LEAF_ROUTES:-}" ] && args+=(--leaf-routes "$OT_LEAF_ROUTES")
    if [ -d "$F/$fixture_name" ]; then
      [ -n "${OT_SVC_CYCLES:-}" ] && args+=(--svc-cycles "$OT_SVC_CYCLES")
      [ -n "${OT_SVC_ARRIVAL:-}" ] && args+=(--svc-arrival "$OT_SVC_ARRIVAL")
    fi
    [ "${OT_BOUND_DATA_DIAGNOSTIC:-0}" = 1 ] && args+=(--bound-data-diagnostic)
  fi
  ( /usr/bin/time -v -o $O/cc_${base}_$mode.time python3 tools/s81_dv/dv_layer_compile.py "${args[@]}" > $O/cc_${base}_$mode.log 2> $O/cc_${base}_$mode.err
    status=$?
    echo "CC $L rc $status $(tail -n 2 $O/cc_${base}_$mode.log | head -1 | cut -c1-200)"
    exit "$status" ) &
  pids+=("$!")
done
status=0
for pid in "${pids[@]}"; do wait "$pid" || status=1; done
# Engram windows against the reads of all layers and users of the same die (layer_prog/eng_window.py); run_layers.py needs the record
if [ "$status" = 0 ] && [ "${#progs[@]}" -gt 0 ]; then
  python3 tools/s81_dv/layer_prog/eng_window.py --out "$O/engram_token_check.json" \
    --stage-map "${OT_S81_STAGE_MAP:-results/arch/s81_map72_1021/r2_241/stage_map_f72r224gpq_241.json}" "${progs[@]}" || status=1
fi
exit "$status"
