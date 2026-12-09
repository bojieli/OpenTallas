# ro_tile.sh TILE : before / patch / after on one QC tile (no sudo; run under ot-run)
T=/srv/opentallas-scratch2/claude/DIE-QC/qc8r/tiles/$1
W=/srv/opentallas-scratch2/claude/LAYERS2/ropatch
IMG=openroad/orfs:asap7lock
OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
mkdir -p $W/$1
D="docker run --rm -e EUCLID -e SPACE_NM --network none --memory 28g -u $(id -u):$(id -g) -v $T:/d:ro -v $W/$1:/w -v $W:/tool:ro"
printf 'read_db /d/routed.odb\ndrt::check_drc -output_file /w/before.rpt\nputs BEFORE_DONE\n' > $W/$1/before.tcl
$D $IMG $OR -no_init -threads 4 -exit /w/before.tcl 2>&1 | grep -a "BEFORE_DONE\|rror" | head -2
$D -e ODB=/d/routed.odb -e RPT=/w/before.rpt -e OUT=/w/result.json -e PATCHED=/w/patched.odb $IMG $OR -python -no_init -exit /tool/rect_only_patch.py 2>&1 | grep -a "ROPATCH\|rror\|Trace" | head -3
printf 'read_db /w/patched.odb\ndrt::check_drc -output_file /w/after.rpt\nputs AFTER_DONE\n' > $W/$1/after.tcl
$D $IMG $OR -no_init -threads 4 -exit /w/after.tcl 2>&1 | grep -a "AFTER_DONE\|rror" | head -2
for f in before after; do echo "$1 $f: $(grep -a 'violation type' $W/$1/$f.rpt | sort | uniq -c | tr '\n' ';')"; done
printf 'read_db /w/patched.odb\n' > /dev/null
$D -e OT_SHORT_SCAN_ARGS="/w/patched.odb --out /w/short.json --min-wired-frac 0.5" $IMG $OR -no_init -python -exit /tool/odb_short_scan.py 2>&1 | grep -a "ODB_SHORT_SCAN [a-z_]" | head -2 | cut -c1-200
$D -e OT_SHORT_SCAN_ARGS="/d/routed.odb --out /w/short_before.json --min-wired-frac 0.5" $IMG $OR -no_init -python -exit /tool/odb_short_scan.py 2>&1 | grep -a "ODB_SHORT_SCAN [a-z_]" | head -2 | cut -c1-200
rm -f $W/$1/patched.odb
