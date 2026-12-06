#!/usr/bin/env bash
set -euo pipefail

mode=$1
kit=$(realpath "$2")
scripts=$(realpath "$(dirname "$0")")
top=kv3_pc_v1__cl23f6a148
b=asap7/dp_${top}/base
base=$kit/run/results/$b
metrics=$kit/run/logs/$b/5_2_route.json
out=$PWD
image_tag=${3:-openroad/orfs:asap7lock}
image=$(docker image inspect --format '{{.Id}}' "$image_tag")
openroad=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
export PYTHONDONTWRITEBYTECODE=1
test -s "$base/5_2_route.odb"
python3 - "$metrics" <<'PY'
import json
import sys
from pathlib import Path

key = "detailedroute__route__drc_errors"
count = json.loads(Path(sys.argv[1]).read_text())[key]
if type(count) is not int or count < 0:
    raise ValueError(f"{key} is not a valid final count: {count!r}")
print(f"Router DRC {count} from {sys.argv[1]}")
PY

case "$mode" in
    sta)
        test -s "$base/6_final.odb"
        test -s "$base/6_final.spef"
        test -s "$base/6_final.v"
        sha256sum "$base"/6_final.{odb,spef,v,sdc} "$kit/constraint.sdc" "$metrics" > sta.inputs
        set +e
        python3 "$scripts/signoff_taps.py" "$kit" run --base "$base" --kit "$kit" \
            --sdc "$kit/constraint.sdc" --corners tt,ff --name "$top" \
            --image "$image" --docker "$scripts/nonroot-docker" --retain-child-clock-witness \
            --out "$out/signoff"
        status=$?
        set -e
        sha256sum -c sta.inputs
        exit "$status"
        ;;
    route)
        test -s "$base/6_final.odb"
        sha256sum "$base"/{5_2_route,6_final}.odb "$metrics" > route.inputs
        cat > fresh.tcl <<'TCL'
read_db /in/6_final.odb
drt::check_drc -output_file /out/fresh.rpt
TCL
        "$scripts/nonroot-docker" run --rm -v "$out:/out" -v "$base:/in:ro" "$image" \
            "$openroad" -no_init -threads 8 -exit /out/fresh.tcl > fresh.log 2>&1
        test -f fresh.rpt
        awk '/^violation type:/{n++} END {print "Fresh DRT markers", n+0}' fresh.rpt
        "$scripts/nonroot-docker" run --rm -e SS_DB=/in/6_final.odb -e SS_OUT=/out/shorts.json \
            -v "$out:/out" -v "$base:/in:ro" -v "$scripts:/checks:ro" "$image" \
            "$openroad" -python -exit /checks/short_scan.py > shorts.log 2>&1
        python3 -m json.tool shorts.json
        sha256sum -c route.inputs
        ;;
    export)
        staged=$out/flow_run/results/$b
        bundle=$out/exported
        mkdir -p "$staged" "$bundle"
        for ext in odb def v sdc spef; do
            file=6_final.$ext
            test -s "$base/$file"
            ln "$base/$file" "$staged/$file"
        done
        "$scripts/nonroot-docker" run --rm -v "$kit:/work:ro" -v "$out/flow_run:/work/run" \
            "$image" bash -c '
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -eu
cd /OpenROAD-flow-scripts/flow
exec make --no-print-directory DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 do-generate_abstract'
        test -s "$staged/$top.lef"
        ln "$staged"/6_final.{odb,def,v,sdc,spef} "$staged/$top.lef" "$metrics" "$bundle/"
        (cd "$bundle"; sha256sum 6_final.{odb,def,v,sdc,spef} "$top.lef" 5_2_route.json > SHA256SUMS)
        ;;
    merged)
        test -s "$base/6_final.def"
        args=()
        for lef in "$kit"/macros/*.lef; do
            args+=(--lef "$lef")
        done
        for master in qkd_kvs_pcc qkd_kvs_pcf; do
            test -s "$kit/macros/$master.gds"
            args+=(--core "$master=$kit/macros/$master.gds")
        done
        sha256sum "$base/6_final.def" "$kit"/macros/*.gds "$kit"/macros/*.lef > merged.inputs
        python3 -IB "$kit/merged_gds_drc.py" run --design "$top" --parent-def "$base/6_final.def" \
            "${args[@]}" --allow-empty '^(ot_rom_.*|ot_sram_1r1w_128x256_m1_r2c2)$' \
            --image "$image" --out "$out/merged"
        sha256sum -c merged.inputs
        ;;
    *)
        printf 'usage: %s {sta|route|export|merged} KIT\n' "$0" >&2
        exit 2
        ;;
esac
