#!/usr/bin/env bash
# Simulation of the host receiver with the identity from the host's record (ID_RECORD=1).  run.sh <empty output folder>, from the repo root.
#  pass   no host words: every ring word passes in the same clock as with the receiver off (control: one host word)
#  chain  three dies in a row, 81 host scripts with lost, damaged and repeated records and late resets; six forms must fail
#  hop    the same 81 and 23 more with ID_RECORD=2 (distance, copy bit and word number in every frame): wrong stage, rank, copy, distance and
#         number, repeated words, frames nobody takes; seven forms must fail
set -euo pipefail
O=$(mkdir -p "$1" && cd "$1" && pwd); D=$(cd "$(dirname "$0")" && pwd); V=${VERILATOR:-verilator}; J=${JOBS:-8}
H=rtl/dsrom_sys/s81_dv/hostb; S=physical/die_plan/s81/bind/source_modules/portfix178/dsdv_hostb_stage_hbc.sv; L=$H/dsdv_hbc1_loader_id.sv
C="rtl/lib/ot_reset_sync.sv"; for f in hold crc512 rx tx stage return; do C="$C $H/dsdv_hostb_$f.sv"; done; C="$C $H/dsdv_hbc1_loader.sv $H/dsdv_hbc1_affine_book.sv"
W="-Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-TIMESCALEMOD --x-initial unique --x-assign unique"; bad=0
$V --binary --timing $W --build-jobs "$J" --top-module tb_hbc_pass -Mdir "$O/pass" $C $L $S "$D/tb_hbc_pass.sv" > "$O/pass.log" 2>&1
for s in 1 2 3 4 5 6; do "$O/pass/Vtb_hbc_pass" +verilator+rand+reset+2 +verilator+seed+$s | grep HBC_PASS | tee "$O/pass.$s"; grep -q "HBC_PASS PASS" "$O/pass.$s" || bad=1; done
"$O/pass/Vtb_hbc_pass" +verilator+rand+reset+2 +ctl=1 | grep HBC_PASS > "$O/pass.ctl"; grep -q "HBC_PASS FAIL" "$O/pass.ctl" && echo "control: red" || { echo "control NOT red"; bad=1; }
python3 "$D/gen_chain.py" "$O/vec" tools/s81_dv/hostctx_1021/gen_vectors.py
python3 "$D/gen_chain.py" "$O/vec3" tools/s81_dv/hostctx_1021/gen_vectors.py hop
mut(){ sed "$2" $L > "$O/$1.sv"; if cmp -s "$O/$1.sv" $L; then echo "mutant $1 not applied"; bad=1; fi; }
cp $L "$O/new.sv"; cp $L "$O/asbuilt.sv"
mut nofwd 's/wire fwd=hv&&(fpend||(hdr&&other));/wire fwd=0;/'
mut nohop '/wire load_shape\|c_ok<=!/s/&&hop==1//'
mut nodup 's/(!valid||retire||same)/(!valid||retire)/'
mut nocrc 's/crc_ok<=crc_q==expected\[31:0\]/crc_ok<=1/'
mut notmo 's/&&(hv||pend_late)/\&\&hv/; s/pend_late=(fpend/pend_late=0\&\&(fpend/'
cp $L "$O/hop.sv"
mut hop_nocopy 's/&&cpy==copyq;/;/'
mut hop_nodist 's/wire refuse=own_hbe&&(hop!=1||/wire refuse=own_hbe\&\&(/'
mut hop_notwice "s/&&numv&&p\[417:414\]==num-4'd1/\&\&0/"
mut hop_nonum 's/&&!again&&p\[417:414\]!=num/\&\&0/'
mut hop_noend 's/other&&(hop<=1||mine)/other\&\&(hbc\&\&hop<=1||mine)/'
mut hop_noown 's/(hop<=1||mine)/(hop<=1)/'
mut hop_nobody 's/(other||again||refuse)/other/'
for n in new asbuilt nofwd nohop nodup nocrc notmo hop hop_nocopy hop_nodist hop_notwice hop_nonum hop_noend hop_noown hop_nobody; do
 f=2; v=vec; [ $n = asbuilt ] && f=1; case $n in hop*) f=3; v=vec3;; esac
 $V --binary --timing -O1 $W --build-jobs "$J" --top-module tb_hbc_chain -GFORM=$f -Mdir "$O/o_$n" $C "$O/$n.sv" $S "$D/tb_hbc_chain.sv" > "$O/$n.log" 2>&1
 ls "$O"/$v/*.memh | xargs -P "$J" -I{} bash -c 'v={}; "$0" +verilator+rand+reset+2 +F=$v $(cat ${v%.memh}.arg) > '"$O/$n"'.$(basename $v .memh).out 2>&1 || true' "$O/o_$n/Vtb_hbc_chain"
 p=$(cat "$O/$n".*.out | grep -c ^PASS || true); a=$(ls "$O"/$v/*.memh | wc -l); echo "chain $n: $p of $a"
 if [ $n = new ] || [ $n = hop ]; then [ "$p" = "$a" ] || bad=1; else [ "$p" -lt "$a" ] || { echo "$n NOT red"; bad=1; }; fi
done
[ $bad = 0 ] && echo "HOST_RECEIVER PASS" || { echo "HOST_RECEIVER FAIL"; exit 1; }
