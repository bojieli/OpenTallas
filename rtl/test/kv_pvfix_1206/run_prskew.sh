#!/bin/bash
# KV-PVFIX: usage run_prskew.sh RTL_ROOT OUT   (SKEW 0 must PASS; +1 and -1, the bound binds' four ports, must FAIL)
set -u
rtl=$1; out=$2; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$out"; fail=0
for sk in 0 1 -1; do
  iverilog -g2012 -s tb_kvpf_prskew -Ptb_kvpf_prskew.SKEW=$sk -o "$out/prskew.vvp" "$here/tb_kvpf_prskew.sv" "$rtl/qwen_sys/kv_bootage_20261019/qkd_pv16_vport_b.sv" || { fail=1; continue; }
  r=$(vvp "$out/prskew.vvp" | grep KVPF_PRSKEW); echo "$r"
  if [ $sk = 0 ]; then case "$r" in *" PASS "*) ;; *) fail=1;; esac; else case "$r" in *" FAIL "*) ;; *) fail=1;; esac; fi
done
echo "RESULT fail=$fail"; exit $fail
