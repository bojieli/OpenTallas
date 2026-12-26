#!/bin/bash
# read time of the ASTK E-read chain, 8 real owners with the given link lengths: read_time.sh OUT [IVERILOG]
# Expected numbers are written here by hand from the first run (12-25); tools/qwen_kv_die/test_kv_astk_links.py uses the same four.
set -u; r=$(cd "$(dirname "$0")/../../.." && pwd); o=$(realpath -m "$1"); iv=${2:-iverilog}; mkdir -p "$o"; bad=0
run() { n=$1; want=$2; shift 2; i=0; p=; for x in "$@"; do p="$p -Ptb_kv_astk_read_time.L$i=$x"; i=$((i + 1)); done
 "$iv" -g2012 -DKVD_ERMUT=0 -o "$o/$n.vvp" -s tb_kv_astk_read_time $p "$r/rtl/test/kv_astk_read_time/tb_kv_astk_read_time.sv" "$r/rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv" || { echo "$n COMPILE FAIL"; exit 1; }
 vvp "$o/$n.vvp" > "$o/$n.txt"; g=$(grep -c "read time $want data_ok 1 fault 0" "$o/$n.txt"); echo "$n links $* : $g of 8 owners answer after $want"; [ "$g" = 8 ] || { cat "$o/$n.txt"; bad=1; }; }
run reference 42 3 3 3 3 3 3 3
run WS 73 11 5 10 11 5 5 5
run WN 68 17 5 5 5 5 5 5
run ES 69 11 5 12 5 5 5 5
run EN 68 17 5 5 5 5 5 5
[ $bad = 0 ] && echo KV_ASTK_READ_TIME PASS || { echo KV_ASTK_READ_TIME FAIL; exit 1; }
