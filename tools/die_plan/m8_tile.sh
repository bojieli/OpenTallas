# m8_tile.sh TILE [TYPES] (env LAYER=M8|M7|M5: real_<LAYER>_<type>.json from real_m8.sh; MERGE=1: exact track-wise merge of the added obstructions): real-metal cover opening on tile routed.odb and region.odb, with check_drc + short scan before/after (ot-run, host holding the tile)
T=/srv/opentallas-scratch2/claude/DIE-QC/qc8r/tiles/$1
Q=/srv/opentallas-scratch2/claude/DIE-QC/qc8r
W=/srv/opentallas-scratch2/claude/LAYERS2/m8open
IMG=openroad/orfs:asap7lock
OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
O=$W/$1; mkdir -p $O
D="docker run --rm --network none --memory 30g -u $(id -u):$(id -g) -v $T:/d:ro -v $Q:/q:ro -v $O:/w -v $W:/tool:ro"
chk(){ printf 'read_db %s\ndrt::check_drc -output_file %s\nputs CHK_DONE\n' $1 $2 > $O/chk.tcl; $D $IMG $OR -no_init -threads 4 -exit /w/chk.tcl 2>&1 | grep -a "CHK_DONE\|rror" | head -2; }
cp $T/drt_drc.rpt $O/router_drc.rpt 2>/dev/null
chk /d/routed.odb /w/before.rpt
$D -e IN=/d/routed.odb -e OUT=/w/routed_open.odb -e PLAN=/q/m8fix/source_plan.json -e REAL=/tool/real -e LAYER=${LAYER:-M8} -e MERGE=${MERGE:-0} -e BLOAT_NM=${BLOAT_NM:-40} ${2:+-e TYPES=$2} $IMG $OR -python -no_init -exit /tool/m8_open.py 2>&1 | grep -a "OPEN\|rror\|Trace\|File" | head -6
chk /w/routed_open.odb /w/after.rpt
for f in before after; do echo "$1 $f: $(grep -a 'violation type' $O/$f.rpt | sort | uniq -c | tr '\n' ';')"; for L in M8; do echo "$1 $f Short on $L: $(grep -a -A3 'violation type: Short' $O/$f.rpt | grep -a -c "on Layer $L")"; done; done
$D -e OT_SHORT_SCAN_ARGS="/w/routed_open.odb --out /w/short_after.json --min-wired-frac 0.5" $IMG $OR -no_init -python -exit /tool/odb_short_scan.py 2>&1 | grep -a "ODB_SHORT_SCAN [a-z_]" | head -2 | cut -c1-200
$D -e OT_SHORT_SCAN_ARGS="/d/routed.odb --out /w/short_before.json --min-wired-frac 0.5" $IMG $OR -no_init -python -exit /tool/odb_short_scan.py 2>&1 | grep -a "ODB_SHORT_SCAN [a-z_]" | head -2 | cut -c1-200
$D -e IN=/d/region.odb -e OUT=/w/region_open.odb -e PLAN=/q/m8fix/source_plan.json -e REAL=/tool/real -e LAYER=${LAYER:-M8} -e MERGE=${MERGE:-0} -e BLOAT_NM=${BLOAT_NM:-40} ${2:+-e TYPES=$2} $IMG $OR -python -no_init -exit /tool/m8_open.py 2>&1 | grep -a "OPEN" | head -3
