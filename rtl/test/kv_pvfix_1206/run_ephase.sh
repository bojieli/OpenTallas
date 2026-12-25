#!/bin/bash
# KV-PVFIX: usage run_ephase.sh OUT BIND HALVES BOOT_AGES RTL   -> 16 ports x 8 owners x modes 0..3
set -u
out=$1; bind=$2; halves=$3; ages=$4; rtl=$5; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$out"
fix=${KVPF_RTL:-$rtl/qwen_sys/kv_pvfix_20261206}
python3 -I "$here/extract_ephase.py" "$bind" "$halves" "$ages" > "$out/flags.txt" || exit 2
fail=0; n=0
while read -r vp flags; do
  for own in 0 3 7; do
    # shellcheck disable=SC2086
    iverilog -g2012 -s tb -o "$out/$vp.$own.vvp" $flags -DOWN=$own "$here/tb_kvpf_ephase.sv" "$fix/qkd_pv16_erlead.sv" \
      "$rtl/lib/ot_rst_relay_bounded32.sv" "$rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv" "$rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv" \
      "$rtl/qwen_sys/kv_bootage_20261019/qkd_pv16_vport_b.sv" || { echo "$vp COMPILE-FAIL"; fail=1; continue; }
    for mode in 0 1 2 3; do
      r=$(vvp "$out/$vp.$own.vvp" +mode=$mode | grep KVPF_EPHASE)
      echo "$vp $r"; n=$((n+1))
      if [ $mode = 0 ]; then case "$r" in *" ALIGNED") ;; *) fail=1; echo "  UNEXPECTED";; esac
      else case "$r" in *" MISALIGNED") ;; *) fail=1; echo "  UNEXPECTED (negative control passed)";; esac; fi
    done
  done
done < "$out/flags.txt"
echo "RESULT runs=$n fail=$fail"; exit $fail
