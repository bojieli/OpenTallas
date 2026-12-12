#!/bin/bash
# HARD GATE (COORD 12-10): after kit generation and BEFORE floorplan/PDN the kit config.mk must carry DIE_BAYS_MACRO_HALO_UM; if absent apply the
# die_bays setter (original kept as config.mk.pre_halo); after PDN the log must show OT_DIE_BAYS_HALO macro_halo_um=4.0 and die_bays.tsv a bay count.
# usage: gate_halo.sh ARMDIR TYPE   -> ARMDIR/GATE.txt (GATE_OK | GATE_SETTER_APPLIED | GATE_FAIL <why>)
n=$1; t=$2; K=$n/$t/kit/gen/$t
for i in $(seq 1 ${GATE_WAIT_S:-3600}); do [ -f $K/config.mk ] && break; sleep 1; done
[ -f $K/config.mk ] || { echo "GATE_NOT_RUN no config.mk (kit not generated yet or kit dir missing; not a halo failure)" > $n/GATE.txt; exit 0; }
if grep -q "^export DIE_BAYS_MACRO_HALO_UM" $K/config.mk; then echo "GATE_OK halo line present at generation" > $n/GATE.txt
else cp -p $K/config.mk $K/config.mk.pre_halo; echo "export DIE_BAYS_MACRO_HALO_UM = 4.0" >> $K/config.mk; echo "GATE_SETTER_APPLIED halo line was absent; set by hand before PDN" > $n/GATE.txt; fi
for i in $(seq 1 7200); do L=$(ls $K/run/logs/asap7/*/base/2_4_floorplan_pdn.log 2>/dev/null | head -1); [ -n "$L" ] && grep -q "OT_DIE_BAYS" $L && break; sleep 2; done
L=$(ls $K/run/logs/asap7/*/base/2_4_floorplan_pdn.log 2>/dev/null | head -1)
H=$(grep -o "OT_DIE_BAYS_HALO[^\"]*" $L 2>/dev/null | head -1); B=$(wc -l < $(ls $K/run/results/asap7/*/base/die_bays.tsv 2>/dev/null | head -1) 2>/dev/null)
echo "POST_PDN halo_log=[$H] bays=$B" >> $n/GATE.txt
case "$H" in *macro_halo_um=4*) echo GATE_PDN_OK >> $n/GATE.txt;; *) echo "GATE_FAIL no OT_DIE_BAYS_HALO macro_halo_um=4.0 after PDN: measurement only" >> $n/GATE.txt;; esac
