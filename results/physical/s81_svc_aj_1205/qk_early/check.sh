#!/usr/bin/env bash
set -eu
bound=$(realpath "${1:?original high t1 bound SV}")
out=$(realpath -m "${2:?scratch output directory}")
here=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
mkdir -p "$out"
python3 -I "$here/extract.py" "$bound" "$out/baseline.sv"
sed -n '/^module dsdv_svc_qk_tail(/,/^endmodule/p' "$repo/rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv" > "$out/tail.sv"
cp "$here/compare.sv" "$out/compare.sv"
sed 's/s5\[24+tile\]/s5[24+(tile+1)%4]/' "$out/compare.sv" > "$out/mutant.sv"
for form in compare mutant; do
    rc=0
    docker run --rm -e HOME=/tmp -e FORM="$form" -v "$out:/aj:ro" openroad/orfs:asap7lock bash -lc '
      source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
      cd /aj
      yosys -p "read_verilog -sv baseline.sv tail.sv $FORM.sv; prep -top compare -flatten; sat -verify -seq 3 -prove mismatch 0 -prove-skip 2 -show mismatch"' > "$out/$form.log" 2>&1 || rc=$?
    if [[ $form == compare ]]; then
        test "$rc" = 0
        grep -F 'SAT proof finished - no model found: SUCCESS!' "$out/$form.log"
    else
        test "$rc" != 0
        grep -F 'proof did fail' "$out/$form.log"
    fi
done
