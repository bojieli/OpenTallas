#!/bin/bash
# merged DRC of 818f38c5869d with nk caae5fdb6e10 (rerun of 25 Dec run mdrc_cl622_r7, which used nk f13163598a4b)
B=/srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622/md2; R=/srv/opentallas-scratch2/claude/rt/0b7f4d9db946; cd $B; [ -e out ] && exit 7; exec > run.log 2>&1
echo "start=$(date -u +%FT%TZ) rt=$R"; sha256sum parent/6_final.def cores/*.odb nk/* lef/*
echo "56dfee633e60a67d20b2bceccd44f9e0e5903e7d7a84cc4ea50b20faf88923bb  parent/6_final.def" | sha256sum -c || exit 4
echo "caae5fdb6e10414c086b6f5992ac0531b3530e38f7ab64b15a87e4016ece2c05  nk/qfd_tile_nk_a0c.odb" | sha256sum -c || exit 5
A="--core qfd_tile_nk_a0c=$B/nk/core_qfd_tile_nk_a0c.gds"; LF="--lef $B/nk/qfd_tile_nk_a0c.lef"; J="{\"qfd_tile_nk_a0c\":\"$B/nk/qfd_tile_nk_a0c.odb\""
for f in cores/sle_*.odb; do n=$(basename $f .odb); A="$A --core $n=$B/$f"; J="$J,\"$n\":\"$B/$f\""; done; echo "$J}" > map.json
for l in $B/lef/sle_*.lef; do LF="$LF --lef $l"; done
OT_MDRC_CORE_ODB_MAP=$B/map.json OT_CORE_GDS_PACK=$B/nk python3 -I $R/tools/die_plan/merged_gds_drc.py run --parent-def $B/parent/6_final.def --design cbn_q00__cl622f65d2 $A $LF --allow-empty '(^|>)ot_(sram|rom)_.*$' --halo-um 1.0 --deck beol --out $B/out --image openroad/orfs:asap7lock-ot6 --mem-gb 48
rc=$?; echo "EXIT $rc $(date -u +%FT%TZ)"; exit $rc
