#!/bin/bash
# drc_passes.sh ODB OUTDIR THREADS MEM_GB   (run it through ot-run with an honest --mem; analysis only, changes no count)
# Standalone drt::check_drc judged without a person: pass 1 on the database as built, pass 2 on a private copy with the gcell origin moved
# by half a window, pass 3 (origin moved by a quarter window) only if a marker is still undecided. The database itself is never written.
# Exit: 66 = database missing or empty (nothing run), 67 = EXPECT_SHA (optional env, sha256 prefix) differs; 0 = no real marker; 1 = real or undecided markers remain (list in OUTDIR/verdict.tsv); 2 = a marker with full context is missing
# in another pass (hidden or non-deterministic violation: stop, do not count); 3 = a pass failed, was not complete, or input unusable.
# verdict.json / verdict.tsv exist ONLY as the final verdict of this run: an earlier one is deleted at the start, the verdict after pass 2 is
# written as verdict.partial.* (read only once the line "drc_passes rc=" is in the run log) and renamed when the last pass is in.
set -u; P=$1; D=$2; T=$3; M=$4; S=$(cd "$(dirname "$0")/.." && pwd)
[ -n "$D" ] || { echo "drc_passes: empty OUTDIR" >&2; exit 64; }; mkdir -p $D
rm -f $D/verdict.json $D/verdict.tsv $D/verdict.partial.json $D/verdict.partial.tsv
[ -n "$P" ] && [ -f "$P" ] && [ -s "$P" ] || { echo "drc_passes: database missing or empty: '$P'" >&2; exit 66; }
[ -z "${EXPECT_SHA:-}" ] || [ ${#EXPECT_SHA} -ge 12 ] || { echo "drc_passes: EXPECT_SHA needs at least 12 characters: $EXPECT_SHA" >&2; exit 67; }
[ -z "${EXPECT_SHA:-}" ] || [ "$(sha256sum "$P" | cut -c1-${#EXPECT_SHA})" = "$EXPECT_SHA" ] || { echo "drc_passes: database sha differs from EXPECT_SHA=$EXPECT_SHA: $P" >&2; exit 67; }
sha=$(sha256sum "$P" | cut -c1-64); echo "$sha  $P" > $D/source.sha
if [ -n "${EXPECT_SHA:-}" ]; then echo "EXPECT_SHA given: $EXPECT_SHA" > $D/expect_sha.txt; else echo "EXPECT_SHA not given" > $D/expect_sha.txt; fi
$S/bin/chk.sh $P $D/p1 $T $M || exit 3; grep -q "^rc=0 " $D/p1/done.txt || exit 3
step=$(sed -n 's/.*GCELLGRID X -\?[0-9]* DO [0-9]* STEP \([0-9]*\).*/\1/p' $D/p1/check.log | head -1); x0=$(sed -n 's/.*GCELLGRID X \(-\?[0-9]*\) DO.*/\1/p' $D/p1/check.log | head -1)
[ -n "$step" ] || exit 3
pass() { # name origin-shift
  $S/bin/orpy.sh regrid2.py $(dirname $P) $D/$1 $M "ODB=/d/$(basename $P) OUT=/w/g.odb STEP=$step START=$((x0 + $2)) CLEAR=1" || return 3
  $S/bin/chk.sh $D/$1/g.odb $D/$1/chk $T $M; crc=$?; rm -f $D/$1/g.odb; [ $crc = 0 ] || return 3; grep -q "^rc=0 " $D/$1/chk/done.txt || return 3; }
pass p2 $((7 * step / 2)) || exit 3
python3 $S/bin/passes_verdict.py --require-own $D/verdict.partial.tsv $D/p1 $D/p2/chk > $D/verdict.partial.json; rc=$?
[ $rc = 3 ] && exit 3
if [ $rc = 1 ] && grep -q '"pass1_undecided": [1-9]' $D/verdict.partial.json; then
  pass p3 $((7 * step / 4)) || exit 3
  python3 $S/bin/passes_verdict.py --require-own $D/verdict.partial.tsv $D/p1 $D/p2/chk $D/p3/chk > $D/verdict.partial.json; rc=$?
  [ $rc = 3 ] && exit 3
fi
[ "$(sha256sum "$P" | cut -c1-64)" = "$sha" ] || exit 3
mv $D/verdict.partial.tsv $D/verdict.tsv; mv $D/verdict.partial.json $D/verdict.json
echo "drc_passes rc=$rc sha=${sha:0:12} $(cut -c1-400 $D/verdict.json)"; exit $rc
