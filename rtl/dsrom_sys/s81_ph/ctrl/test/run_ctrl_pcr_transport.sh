#!/bin/bash
# S81-TRANSPORT-FIX gate of ot_s81ph_ctrl_pcr at bound transport. Run from the repo root: run_ctrl_pcr_transport.sh <out dir>
# Good build: every depth PASS and no PHY refusal.  Controls that must fail: S81CTRL_MUT_CREDIT (limit PQD + 1), +FK=1.
set -u
O=${1:?out dir}; mkdir -p "$O"; C=rtl/dsrom_sys/s81_ph/ctrl; L=rtl/dsrom_sys/s81_link
b(){ verilator --binary --timing -j 4 --top-module tb_krdy -Wno-fatal -Wno-WIDTH -Wno-UNOPTFLAT -Wno-LATCH -Wno-CASEINCOMPLETE -Wno-BLKSEQ $2 -Mdir "$O/$1" \
  -y $C -y $L -y rtl/dsrom_sys/s81_ph -y rtl/dsrom_sys/s81_dv/common $L/ot_s81_hbm_pcc.sv $C/ot_s81ph_afifo_g.sv rtl/dsrom_sys/s81_ph/ot_s81ph_afifo.sv \
  $C/ot_s81ph_ctrl_pcr.sv $C/test/tb_ctrl_pcr_transport.sv >"$O/build_$1.log" 2>&1 || { echo BUILD FAIL $1; exit 2; }; }
b good ""; b mut "+define+S81CTRL_MUT_CREDIT"
b krl "+define+OT_S81_CTRL_KRLOST"; b krm "+define+OT_S81_CTRL_KRLOST+S81CTRL_MUT_KRLOST"
rc=0
# PHY-BRIDGE 12-22: the S81 growth puts register bridges between the rigid PHY and svc_lo (tools/die_plan/phy_bridge.py).
# A bridge adds ceil(path / hop) stations each way: 5/5, 7/7, 10/10 are the bridged lanes of svc_2 / svc_4,6 / svc_8,10,12
# (PHY fixed, 432-um strip), 11/14 svc_0 through svc_2, 21/22 svc_14 through eng + its bridge.
# OT_TRANSPORT_DEPTHS="dn up;dn up" replaces the list.
DEPTHS=${OT_TRANSPORT_DEPTHS:-"0 0;1 0;2 2;5 4;5 5;7 7;10 9;10 10;11 14;15 12;20 21;21 22;31 31"}
IFS=';' read -ra DL <<< "$DEPTHS"
for d in "${DL[@]}"; do set -- $d
  for t in "+MAXL=1" "+MAXL=4" "+MAXL=4 +WP=50"; do
    "$O/good/Vtb_krdy" +DN=$1 +UP=$2 +MODE=0 +N=3000 +SEED=1 $t | grep RESULT | tee -a "$O/good.out" | grep -q ' PASS$' || { echo "FAIL good DN $1 UP $2 $t"; rc=1; }
    "$O/mut/Vtb_krdy" +DN=$1 +UP=$2 +MODE=0 +N=3000 +SEED=1 $t | grep RESULT | tee -a "$O/mut.out" | grep -q ' FAIL$' || { echo "MUTANT NOT CAUGHT DN $1 UP $2 $t"; rc=1; }
  done
done
"$O/good/Vtb_krdy" +DN=2 +UP=2 +MODE=0 +MAXL=4 +N=300 +SEED=1 +FK=1 | grep RESULT | grep -q 'fault 1 ' || { echo "k_bad CONTROL NOT CAUGHT"; rc=1; }
# OT_S81_CTRL_KRLOST: normal rate -> PASS (no fault) at every depth; one response beat every clock at equal clocks -> beats are
# refused and the fault rises; option off or fault term cut (S81CTRL_MUT_KRLOST) -> the same loss without a fault.
for d in "${DL[@]}"; do set -- $d
  for t in "+MAXL=1" "+MAXL=4" "+MAXL=4 +WP=50"; do
    "$O/krl/Vtb_krdy" +DN=$1 +UP=$2 +MODE=0 +N=3000 +SEED=1 $t | grep RESULT | tee -a "$O/krl.out" | grep -q ' krlost 0 .* PASS$' || { echo "FAIL krl DN $1 UP $2 $t"; rc=1; }
  done
done
for v in "krl 1" "krm 0" "good 0"; do set -- $v
  "$O/$1/Vtb_krdy" +DN=2 +UP=2 +MODE=0 +MAXL=4 +N=300 +SEED=1 +CKS=900 +KRB=64 | grep RESULT | tee -a "$O/krb.out" | grep -q "fault $2 .* krlost [1-9]" || { echo "KRLOST $1: fault $2 with refused beats expected"; rc=1; }
done
[ $rc = 0 ] && echo CTRL_PCR_TRANSPORT PASS || echo CTRL_PCR_TRANSPORT FAIL
exit $rc
