#!/bin/bash
set -euo pipefail
cd /srv/opentallas-scratch2/claude/CODEX2-KVPV/clock-access
test "$(id -u)" != 0
docker run --rm --user 1000:1000 --cpus=4 --memory=40g --memory-swap=40g -v "$PWD:/w" -v "$PWD/../v2/kit:/kit:ro" -v "$PWD/../merge-inputs:/merge:ro" -e HOME=/tmp -w /w openroad/orfs:asap7lock-ot6 bash -c '
set -e
sed "s#/lefs/ot_sram_1r1w_32x128_m1.lef#/kit/macros/kv3_pv_pair.lef#" /merge/pack/kv3_pv_pair__6216df818b34.gds.work/k.lyt > /w/k.lyt
python3 -c "import sys;sys.path.insert(0,\"/merge/tools\");import merged_gds_drc as m;open(\"beol.awk\",\"w\").write(m.BEOL_AWK)"
klayout -b -r /w/clock_windows.py
cd /w/local-deck
awk -f /w/beol.awk /OpenROAD-flow-scripts/flow/platforms/asap7/drc/asap7.lydrc > beol.lydrc
echo "d8b963c69872510159604162dd0c0585d97ea58e51940b2cabffed20fdd50ea9  beol.lydrc" | sha256sum -c -
for role in parent_only macros_only merged; do
    klayout -b -r beol.lydrc -rd in_gds="$role.gds" -rd report_file="$role.lyrdb" > "$role.log" 2>&1
done
klayout -b -r /merge/tools/merged_gds_drc_pya.py -rd mode=compare -rd merged=merged.lyrdb -rd parent_only=parent_only.lyrdb -rd macros_only=macros_only.lyrdb -rd cells_json=/w/parent_cells.json -rd out_file=/w/window_compare.json
'
