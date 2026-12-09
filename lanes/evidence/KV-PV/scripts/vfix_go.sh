#!/bin/bash
S=/srv/opentallas-scratch2/claude/KV-DISPATCH/S14/stack14_go.sh; [ -f $S ] || S=$HOME/tmp/kv-dispatch/S14c/stack14_go.sh
D=/srv/opentallas-scratch2/claude/KV-PV/vfix; K=$D/kv3_pv_v12e
export OT_LANE=KV-PV
bash $S $K $D/run_kit.sh intel2 KV-PV
mkdir -p $K/stage1; cp $K/STACK14_PG_PROVISIONAL.txt $K/stage1/
