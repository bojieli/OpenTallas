#!/bin/bash
set -eu
cd "${1:-/dev/shm/CODEX-C/west_broadcast}"
a=gen/kv3_hgcol_ea; c=gen/kv3_hgcol_ec; o=gen/hgcol_o
for mut in "0 0 0" "1 0 0" "0 1 0" "0 0 1"; do
    read -r dw sw restart <<< "$mut"
    echo "DROP_WEST=$dw SWAP_FIELDS=$sw RESTART=$restart"
    iverilog -g2012 -s tb_array -Ptb_array.RESTART="$restart" -Ptb_array.DROP_WEST="$dw" -Ptb_array.SWAP_FIELDS="$sw" -o array.vvp kv3_hgi_west_columns.sv tb_array.sv "$a"/rtl/*.sv "$c"/rtl/kv3_hgcol_ec.sv "$o"/rtl/kv3_hgcol_o.sv "$a"/tb/{gold,stubs}.sv "$c"/tb/gold.sv "$o"/tb/{gold,stubs}.sv
    vvp -n array.vvp
done
