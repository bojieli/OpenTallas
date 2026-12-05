#!/usr/bin/env bash
set -eu
out=$(realpath -m "${1:?scratch output directory}")
here=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
mkdir -p "$out"
sed -n '/^module dsdv_svc_ik_addrs (/,/^endmodule/p' "$repo/rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv" > "$out/helper.sv"
cp "$here/miter.sv" "$out/miter.sv"
sed "s/5'b10000, column\[3\]/5'b00000, column[3]/" "$out/helper.sv" > "$out/wrong.sv"
for form in helper wrong; do
  rc=0
  docker run --rm -v "$out:/aj:ro" -e HOME=/tmp -e FORM="$form" openroad/orfs:asap7lock bash -lc '
    source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
    cd /aj
    yosys -p "read_verilog -sv $FORM.sv miter.sv; prep -top compare -flatten; sat -seq 3 -set-at 1 hdr 1 -prove-skip 1 -prove mismatch 0 -verify"' > "$out/$form.log" 2>&1 || rc=$?
  if [[ $form == helper ]]; then
    test "$rc" = 0
    grep -F 'SAT proof finished - no model found: SUCCESS!' "$out/$form.log"
  else
    test "$rc" != 0
    grep -F 'proof did fail' "$out/$form.log"
  fi
done
