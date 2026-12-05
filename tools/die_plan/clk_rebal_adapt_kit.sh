#!/bin/bash
# clk_rebal_adapt_kit.sh TYPE GEN_DIR KITNAME GROUPS_JSON [CELL] [MEM] [CPUS]  (run on the host that holds GEN_DIR)
# Private copy of a wave kit (W/gen with run_kit.sh) + TOOL-SINKLAT installed, cts_post.tcl chained, balancer patch applied, resumed at CTS through the kit's own run_kit.sh route.
set -euo pipefail
TYPE=$1; SRC=$2; KN=$3; GJ=$4; CELL=${5:-HB4xp67_ASAP7_75t_R}; MEM=${6:-64}; CPUS=${7:-16}
T=/srv/opentallas-scratch2/claude/CLK-REBAL; REF=$T/tool/ref; H=$(hostname -s)
D=$T/ad_$TYPE
mkdir -p $D; [ -d $D/gen ] || cp -al "$SRC" $D/gen 2>/dev/null || true; cp -an "$SRC/." $D/gen/   # hardlink what the OS allows, real copy of the rest; hardlink copy (no disk): every file edited below is replaced by a new inode, never written in place
K=$D/gen/$KN
cp --remove-destination $REF/sink_latency.tcl $K/sink_latency.tcl
python3 -I $T/tool/clk_rebal_adapt.py $K "$GJ" $REF "$CELL"
R=$(ls -d $K/run/results/asap7/*/base)
rm -f $R/4_* $R/5_* $R/6_* $K/resume.json $K/FAIL_* $K/signoff/signoff.json 2>/dev/null || true
# logs/reports are written in place by the flow: unlink the hardlinked copies so the source kit's logs are never truncated
find $K/run/logs $K/run/reports -type f -exec rm -f {} + 2>/dev/null || true
OLD=$(( $(stat -c %Y $(ls $R/1_* | head -1)) - 3600 ))   # older than every stage result (RESYNTH-GUARD)
# root kit files: new inode (the hardlinked source kit keeps its own mtimes), then older than the stage results (RESYNTH-GUARD)
for f in $(find $K -maxdepth 1 -type f); do cp -p "$f" "$f.clkr" && mv "$f.clkr" "$f" && touch -d "@$OLD" "$f"; done
cd $D && nohup ot-run --mem $MEM --threads $CPUS --hosts $H --dir $K -- bash $D/gen/run_kit.sh $K route $MEM $CPUS > $D/otrun.log 2>&1 < /dev/null &
echo launched $D
