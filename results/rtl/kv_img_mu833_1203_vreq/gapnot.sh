#!/bin/bash
set -eu
w=/srv/opentallas-scratch2/claude/KV-BOOT; R=$w/root; d=$(readlink -f $R/rtl/test/mu_qwen_1018)
rm -rf $w/benchscr; mkdir -p $w/benchscr/lists; cp $d/lists/tb_mu_kv_boot.f $w/benchscr/lists/
sed 's#^cd "$W"$#chmod -R u+w "$W"; cd "$W"#; s#^if \[ -n "$MF" \]; then#chmod -R u+w "$W"\nif [ -n "$MF" ]; then#' $d/run_mu_kv_boot.sh > $w/benchscr/run.sh
chmod -R u+w $w/bench/src_kb_gapnot; export VERILATOR=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator
if bash $w/benchscr/run.sh $w/benchroot $w/bench kb_gapnot; then echo NOT-CAUGHT; exit 1; fi
grep -E "^FAIL.*lprg fault 01" $w/bench/kb_gapnot.log | head -1 && echo KB-GAPNOT-CAUGHT
(cd $w; sha256sum bench/tb_mu_kv_boot.log bench/kb_*.log gate/static.json gate/abi.txt img/targets.sha256 img/RECIPE root/tools/qwen_static_schedule/mu_opcal.py root/tools/qwen_static_schedule/mu_calendar.py > $w/EVIDENCE.sha256); cat $w/EVIDENCE.sha256
