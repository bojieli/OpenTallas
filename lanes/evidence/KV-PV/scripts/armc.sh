#!/bin/bash
# on epyc9: arm B -> arm B+SELPIPE (new vport RTL + define, fresh synthesis); same dir / unit names
set -e
W=/srv/opentallas-scratch2/claude/KV-PV; D=$W/ex13b; K=$D/kv3_pv_v12e
systemd-run --user --unit=kvpv-hold-ex13c --collect /usr/bin/bash -c "sleep 7200; :" $D
bash $W/S13/stopmine.sh $K kvpv-ex13b kvpv-ex13b-bf || true
cp $K/rtl/qkd_pv16_vport_b.sv $D/qkd_pv16_vport_b.pre_selpipe.sv
python3 -I $W/S13/selpipe.py $K/rtl/qkd_pv16_vport_b.sv; grep -c OT_PV_VPORT_SELPIPE $K/rtl/qkd_pv16_vport_b.sv
sed -i 's/^export VERILOG_DEFINES = .*-DOT_PV_VPORT_SELREP32$/& -DOT_PV_VPORT_SELPIPE/' $K/config.mk
grep "^export VERILOG_DEFINES" $K/config.mk
mkdir -p $D/old_run; mv $K/run $D/old_run/run.$(date +%H%M); mkdir -p $K/run
rm -f $K/resume.json $K/.kwrs_done.* $D/STATE; [ -e $K/FAIL_route ] && mv $K/FAIL_route $D/
python3 -I $K/kit_preflight.py $K --out $D/preflight.json 2>&1 | grep -E "PREFLIGHT (PASS|FAIL)"
systemd-run --user --unit=kvpv-ex13b --collect /usr/bin/bash -c "bash $W/ex13b_run.sh ex13b > $D/go.log 2>&1" $D
systemd-run --user --unit=kvpv-ex13b-bf --collect /usr/bin/bash $W/ex13b_bf.sh
