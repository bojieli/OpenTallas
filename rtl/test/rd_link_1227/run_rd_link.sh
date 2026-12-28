#!/bin/sh
# Bench matrix for ot_rd_link (iverilog). usage: run_rd_link.sh OUTDIR
set -u
here=$(cd "$(dirname "$0")" && pwd)
rtl=${RTL:-$here/../../common/ot_rd_link.sv}
tb=${TB:-$here/tb_ot_rd_link.sv}
out=$1; mkdir -p "$out"; nfail=0; nrun=0
run() { # name defines params...
    name=$1; def=$2; shift 2; p=""
    for a in "$@"; do p="$p -Ptb_ot_rd_link.$a"; done
    iverilog -g2012 $def $p -s tb_ot_rd_link -o "$out/$name.vvp" "$rtl" "$tb" > "$out/$name.log" 2>&1 \
        && vvp "$out/$name.vvp" >> "$out/$name.log" 2>&1
    nrun=$((nrun+1))
    if grep -q '^PASS' "$out/$name.log" && ! grep -q '^FAIL' "$out/$name.log"; then r=PASS; else r=FAIL; nfail=$((nfail+1)); fi
    echo "$r $name $(grep '^TB' "$out/$name.log")"
}
S=-DOT_RD_SLICE
for n in 2 4 8; do
  for w in 1104 1882 277; do
    run s_w${w}_n${n}   $S W=$w N=$n CRD=0 R=2
    run c_w${w}_n${n}   $S W=$w N=$n CRD=12 R=2
  done
done
run c_tight   $S W=553 N=4 CRD=1 R=6
run c_norelay $S W=553 N=2 CRD=6 R=0
run nosof     $S W=1882 N=4 CRD=0 SOF=0
run nosof_crd $S W=682 N=2 CRD=12 SOF=0
for i in 1 2; do run fn$i $S W=1104 N=4 CRD=0 SOF=0 INJ=$i; done
run n1        $S W=1104 N=1 CRD=0 R=0
run n1_relay  $S W=1104 N=1 CRD=0 R=2
run off       ""  W=1104 N=4 CRD=0 R=2
run off_crd   ""  W=1104 N=4 CRD=4 R=2
for i in 1 2 3 4 7; do run f$i $S W=1104 N=4 CRD=0 INJ=$i; done
for i in 1 2 3 4 5 6; do run fc$i $S W=1104 N=4 CRD=4 INJ=$i; done
echo "runs=$nrun fail=$nfail"
[ $nfail -eq 0 ]
