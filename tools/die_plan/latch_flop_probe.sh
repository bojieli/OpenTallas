#!/bin/bash
# latch_flop_probe.sh KIT ARMDIR MATCH_REGEX   (heavy: run it through ot-run --mem 40)
# LATCH-FLOP in-DB probe on the kit's placed DB: every falling-edge flop (DFFLQN*) whose instance name matches MATCH_REGEX is
# swapped for the same-size rising-edge flop (DFFHQN*), then the DB is re-timed in the repository TT frame (placement RC).
# LF_MODE=swap (default: falling flop -> rising flop) | relay (rising relay flop before the falling capture flop).  KIT is read only; results in ARMDIR/probe.log (LF_NUM base|after lines, LF_SWAP counts) and ARMDIR/lf.odb.
set -e
KIT=$(readlink -f "$1"); OUT=$2; MATCH=$3
R=$(cd "$(dirname "$0")/.." && pwd)
BASE=$(ls -d "$KIT"/run/results/asap7/*/base)
mkdir -p "$OUT/tool"; OUT=$(readlink -f "$OUT")
cp --reflink=auto "$BASE/3_place.odb" "$OUT/orig.odb"; cp "$BASE/3_place.sdc" "$OUT/orig.sdc"
cp "$R/die_plan/autoclose.py" "$OUT/tool/"
python3 - "$R" "$OUT" <<PY
import sys
R, OUT = sys.argv[1:3]
fr = open(R + "/die_plan/tt_setup_repair.tcl").read().split("\n")
cut = next(i for i, l in enumerate(fr) if "return [list \$max_hop \$length \$span \$stages]" in l)
open(OUT + "/tool/run.tcl", "w").write("\n".join(fr[:cut + 2]) + "\n" + open(R + "/die_plan/autoclose_dump.tcl").read() + "\n"
                                       + open(R + "/die_plan/latch_flop_probe.tcl").read())
PY
docker run --rm --name lfp-$$ --cpus=8 --memory=40g --memory-swap=40g --user $(id -u):$(id -g) -e HOME=/tmp -v "$KIT":/work:ro -v "$OUT":/out \
  -e ODB=/out/orig.odb -e OT_POSTPLACE_WORST=1 -e OT_TT_SETUP_RC=placement -e ACL_TARGET=58 -e ACL_NPATH=${LF_NPATH:-20000} -e LF_MATCH="$MATCH" -e LF_MODE="${LF_MODE:-swap}" \
  openroad/orfs:asap7lock bash -c "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /out; openroad -threads 8 -exit /out/tool/run.tcl > /out/probe.log 2>&1"
echo rc=$? >> "$OUT/probe.log"
