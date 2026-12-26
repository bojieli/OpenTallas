#!/bin/bash
# ot_pair_rom_out: the cell must pass, the cell with its clear cut must fail
set -eu
cd "$(dirname "$0")/../../.."; D=$(mktemp -d); trap 'rm -r "$D"' EXIT
for m in 0 1 2; do iverilog -g2012 -P tb_pair_rom_out.MUT=$m -s tb_pair_rom_out -o "$D/v$m" rtl/test/qwen_split/tb_pair_rom_out.sv rtl/qwen_split/ot_pair_rom_out.sv; vvp "$D/v$m" > "$D/l$m"; done
tail -n 2 "$D/l0"; grep -qx PASS "$D/l0" && grep -qx FAIL "$D/l1" && grep -qx FAIL "$D/l2" && echo "RESULT PASS (cut clear path fails: $(grep -c BAD "$D/l1") checks; no flush fails: $(grep -c BAD "$D/l2") checks)"
