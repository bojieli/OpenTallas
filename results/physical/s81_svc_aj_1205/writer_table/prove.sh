#!/usr/bin/env bash
set -euo pipefail
out=$(realpath "${1:?directory populated by verify.sh}")
here=$(cd "$(dirname "$0")" && pwd)
for form in candidate mutant; do
    rc=0
    docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -e FORM="$form" -v "$out:/work:ro" -v "$here:/src:ro" openroad/orfs:asap7lock bash -lc '
        source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
        cd /work
        flag=""; [[ "$FORM" != mutant ]] || flag=-DWRONG
        yosys -p "read_verilog -sv $flag reference.sv /src/writer_table.sv mutant.sv /src/miter.sv; synth -top compare -flatten -noabc; sat -seq 2 -set in_range 1 -set-at 1 equal 1 -set-at 2 same_address 1 -prove-skip 1 -prove equal 1 -verify"' >"$out/$form.proof.log" 2>&1 || rc=$?
    if [[ $form == candidate ]]; then
        test "$rc" = 0
        grep -F 'SAT proof finished - no model found: SUCCESS!' "$out/$form.proof.log"
    else
        test "$rc" != 0
        grep -F 'proof did fail' "$out/$form.proof.log"
    fi
done
