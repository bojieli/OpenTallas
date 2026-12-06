#!/bin/bash
set -euo pipefail
source "$(dirname "$0")/common.sh"
case $1 in
  finish)
    test -s "$r/5_2_route.odb"
    test -s "$logs/5_2_route.json"
    "${run[@]}" "$image" bash -c 'mkdir /out/scripts && cp /OpenROAD-flow-scripts/flow/scripts/{final_report,final_outputs}.tcl /out/scripts && python3 /work/partition_ir.py patch /out/scripts'
    for name in final_report final_outputs partition_ir_runtime partition_ir_analysis; do
      run+=(-v "$out/scripts/$name.tcl:/OpenROAD-flow-scripts/flow/scripts/$name.tcl:ro")
    done
    "${run[@]}" -v "$kit/run:/work/run" -e OT_DEFER_PARTITION_IR=1 "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /out && exec make -f /OpenROAD-flow-scripts/flow/Makefile DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES="$THREADS" do-5_3_fillcell do-5_route do-5_route.sdc do-6_1_fill do-6_1_fill.sdc do-6_report' > "$out/finish.log" 2>&1
    for ext in odb def sdc spef v; do test -s "$r/6_final.$ext"; done
    ;;
  abstract)
    "${run[@]}" -v "$kit/run:/work/run" "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /out && exec make -f /OpenROAD-flow-scripts/flow/Makefile DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES="$THREADS" "CORNERS=tc bc" do-generate_abstract' > "$out/abstract.log" 2>&1
    "${run[@]}" "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -exit /audit/detail.tcl' >> "$out/abstract.log" 2>&1
    shopt -s nullglob
    candidates=("$r"/*.lef)
    [[ ${#candidates[@]} == 1 ]]
    cp --reflink=auto "${candidates[0]}" "$out/blanket.lef"
    if [[ -s "$kit/m8_grant.json" ]]; then
      python3 -I "$kit/m8_grant.py" fixlef --grant "$kit/m8_grant.json" "$out/blanket.lef" >> "$out/abstract.log" 2>&1
    fi
    python3 -I "$kit/abstract_exact.py" form --base "$out/blanket.lef" --detail "$out/detail.lef" --out "$out/abstract.lef" --receipt "$out/abstract_exact_receipt.json" >> "$out/abstract.log" 2>&1 || {
      rc=$?
      case "$rc" in
        1|2) cp --reflink=auto "$out/blanket.lef" "$out/abstract.lef" ;;
        *) exit "$rc";;
      esac
    }
    sha256sum "$r/6_final.odb" > "$out/odb.sha256"
    ;;
  timing)
    test -s "$r/6_final.spef"
    export THREADS="$threads"
    OT_AUTO_EXPORT=0 OT_SIGNOFF_PROFILE=minimal python3 -I "$kit/signoff.py" run --run-dir "$kit/run" --kit "$kit" --out "$out" --corners tt,ff --image "$image" --flow-tag "$(head -1 "$kit/flow_tag")" --docker "$audit/docker-nonroot" > "$out/signoff.log" 2>&1
    ;;
  fresh)
    "${run[@]}" "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads "$THREADS" -no_init -exit /audit/fresh.tcl' > "$out/fresh.log" 2>&1
    python3 "$audit/count_drc.py" "$r/6_final.odb" "$logs/5_2_route.json" "$out"
    ;;
  short)
    "${run[@]}" -e SS_DB="/work/run/results/$base/6_final.odb" -e SS_OUT=/out/short_scan.json "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads "$THREADS" -python -exit /audit/short_scan.py' > "$out/short.log" 2>&1
    test -s "$out/short_scan.json"
    sha256sum "$r/6_final.odb" "$audit/short_scan.py" "$out/short_scan.json" > "$out/sha256"
    ;;
  export)
    python3 "$audit/export.py" "$kit" "${TIMING_DIR:?}" "${ABSTRACT_DIR:?}" "${FRESH_DIR:?}" "${SHORT_DIR:?}" "$out"
    ;;
  merged)
    pack="$lane/core-pack"
    test -s "$pack/core_map.json"
    "${run[@]}" -v "$pack:/pack:ro" "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /out && exec python3 /audit/merge.py /work /pack /out' > "$out/merged.log" 2>&1
    ;;
  *)
    echo "Usage: job.sh {finish|abstract|timing|fresh|short|export|merged}" >&2; exit 2;;
esac
