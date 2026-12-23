#!/bin/bash
# drc_passes_seeded.sh ODB OUTDIR THREADS MEM_GB: like drc_passes.sh, but a finished pass of an earlier run in OUTDIR is kept (QC-DRC-CLASS rerun),
# only when it is PROVEN to belong to this database and shift: p1 needs done.txt rc=0 with this database's sha, thread count and image; p2/p3 need the stamp file
# (src=<sha256> shift step threads mem image) that this script writes after the pass finished. Anything else is run again. Verdict files as in drc_passes.sh.
set -u; P=$1; D=$2; T=$3; M=$4; S=$(cd "$(dirname "$0")/.." && pwd)
[ -n "$D" ] || { echo "drc_passes: empty OUTDIR" >&2; exit 64; }; mkdir -p $D
rm -f $D/verdict.json $D/verdict.tsv $D/verdict.partial.json $D/verdict.partial.tsv
[ -n "$P" ] && [ -f "$P" ] && [ -s "$P" ] || { echo "drc_passes: database missing or empty: '$P'" >&2; exit 66; }
[ -z "${EXPECT_SHA:-}" ] || [ ${#EXPECT_SHA} -ge 12 ] || { echo "drc_passes: EXPECT_SHA needs at least 12 characters: $EXPECT_SHA" >&2; exit 67; }
[ -z "${EXPECT_SHA:-}" ] || [ "$(sha256sum "$P" | cut -c1-${#EXPECT_SHA})" = "$EXPECT_SHA" ] || { echo "drc_passes: database sha differs from EXPECT_SHA=$EXPECT_SHA: $P" >&2; exit 67; }
IMG=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock-ot6 2>/dev/null | cut -c8-19)
sha=$(sha256sum "$P" | cut -c1-64); echo "$sha  $P" > $D/source.sha
if [ -n "${EXPECT_SHA:-}" ]; then echo "EXPECT_SHA given: $EXPECT_SHA" > $D/expect_sha.txt; else echo "EXPECT_SHA not given" > $D/expect_sha.txt; fi
grep -q "^rc=0 .* sha=${sha:0:12} threads=$T .* image=$IMG own=" $D/p1/done.txt 2>/dev/null && [ -s $D/p1/check.log ] && [ -e $D/p1/c.rpt ] || $S/bin/chk.sh $P $D/p1 $T $M || exit 3
grep -q "^rc=0 " $D/p1/done.txt || exit 3
step=$(sed -n 's/.*GCELLGRID X -\?[0-9]* DO [0-9]* STEP \([0-9]*\).*/\1/p' $D/p1/check.log | head -1); x0=$(sed -n 's/.*GCELLGRID X \(-\?[0-9]*\) DO.*/\1/p' $D/p1/check.log | head -1)
[ -n "$step" ] || exit 3
pass() { # name origin-shift
  want="src=$sha shift=$2 step=$step threads=$T mem=$M image=$IMG"
  [ "$(cat $D/$1/stamp 2>/dev/null)" = "$want" ] && grep -q "^rc=0 " $D/$1/chk/done.txt 2>/dev/null && [ -s $D/$1/chk/check.log ] && [ -e $D/$1/chk/c.rpt ] && return 0
  rm -f $D/$1/stamp
  $S/bin/orpy.sh regrid2.py $(dirname $P) $D/$1 $M "ODB=/d/$(basename $P) OUT=/w/g.odb STEP=$step START=$((x0 + $2)) CLEAR=1" || return 3
  $S/bin/chk.sh $D/$1/g.odb $D/$1/chk $T $M; crc=$?; rm -f $D/$1/g.odb; [ $crc = 0 ] || return 3; grep -q "^rc=0 " $D/$1/chk/done.txt || return 3
  echo "$want" > $D/$1/stamp; }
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
