#!/bin/bash
set -euo pipefail
D=$PWD
C=$PWD/../clock
K=$D/kit
R=$K/run/results/asap7/dp_hd_lep0N/base
B=$D/bind
test -s "$D/reset_rebound.odb"
test -s "$C/out/extracted.sha256"
mkdir -p "$B" "$D/original"
cp "$C/dump_clock_pins.py" "$B/"
docker run --rm --network none --user "$(id -u):$(id -g)"   -v "$D/reset_rebound.odb:/input.odb:ro" -v "$B:/out" openroad/orfs:asap7lock bash -c   'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /out/dump_clock_pins.py'   > "$B/pins.log" 2>&1
python3 -I -B "$C/bind_extracted.py" lep0N "$C/out" "$B/physical_pins.json"   "$D/reset_rebound.odb" "$K" "$B"
for name in constraint.sdc core_taps_ff.sdc; do
  mv "$K/$name" "$D/original/"
  ln "$B/$name" "$K/$name"
done
mv "$K/rtl/ot_s81hd_lep0N.sv" "$D/original/"
ln "$D/candidate_r.sv" "$K/rtl/ot_s81hd_lep0N.sv"
ln "$D/reset_rebound.odb" "$R/4_cts.odb"
ln "$K/constraint.sdc" "$R/4_cts.sdc"
bash route.sh
exec bash audit.sh kit routed_audit
