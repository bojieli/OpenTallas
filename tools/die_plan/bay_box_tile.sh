# bt.sh TILE [REAL_BOX json under ckfix] : bay-box opening of the cover on a staged tile (x/<tile>/d/routed.odb): check_drc + short scan before/after (ot-run)
TILE=$1
W=/srv/opentallas-scratch2/claude/LAYERS2/ckfix; T=$W/x/$TILE/d; O=$W/x/$TILE/bo; mkdir -p $O
IMG=openroad/orfs:asap7lock; OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
D="docker run --rm --network none --memory 30g -u $(id -u):$(id -g) -v $T:/d:ro -v $O:/w -v $W:/tool:ro"
chk(){ printf 'read_db %s\ndrt::check_drc -output_file %s\nputs CHK_DONE\n' $1 $2 > $O/chk.tcl; $D $IMG $OR -no_init -threads 4 -exit /w/chk.tcl 2>&1 | grep -a "CHK_DONE\|rror" | head -1; }
chk /d/routed.odb /w/before.rpt
$D -e IN=/d/routed.odb -e OUT=/w/open.odb -e CK=1 ${2:+-e REAL_BOX=/tool/$2} $IMG $OR -python -no_init -exit /tool/m_box_open.py 2>&1 | grep -a "BOXOPEN\|rror\|Trace\|File" | head -4
chk /w/open.odb /w/after.rpt
for f in before after; do echo "$TILE $f: $(grep -a 'violation type' $O/$f.rpt | sort | uniq -c | tr '\n' ';') | Short: $(grep -a -c 'violation type: Short' $O/$f.rpt)"; done
$D -e OT_SHORT_SCAN_ARGS="/w/open.odb --out /w/short_after.json --min-wired-frac 0.5" $IMG $OR -no_init -python -exit /tool/odb_short_scan.py 2>&1 | grep -a "ODB_SHORT_SCAN [a-z_]" | head -1 | cut -c1-160
$D -e OT_SHORT_SCAN_ARGS="/d/routed.odb --out /w/short_before.json --min-wired-frac 0.5" $IMG $OR -no_init -python -exit /tool/odb_short_scan.py 2>&1 | grep -a "ODB_SHORT_SCAN [a-z_]" | head -1 | cut -c1-160
