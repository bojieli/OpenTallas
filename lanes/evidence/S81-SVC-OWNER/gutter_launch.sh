#!/bin/bash
# usage: gutter_launch.sh UNIT TAG HOST   (private gutter plan d952c824 + plain GPL + M9 three flags + strict views)
export OT_LANE=S81-SVC-OWNER
RT=352efc32d7ba
RTP=/srv/opentallas-scratch2/claude/rt/$RT/tools/autopilot/kit_wave.py
[ -f $RTP ] || RTP=$(ls /srv/opentallas-scratch3/claude/rt-data/352efc32d7ba/tools/autopilot/kit_wave.py)
u=$1; tag=$2; h=$3
G=/srv/opentallas-scratch2/claude/S81-SVC-OWNER/gutter
out=$(python3 -I $RTP private-spec s81 $u --lane S81-SVC-OWNER --goal route --host $h --priority die --rt $RT \
  --plan $G/plan_gutter_svc.json --no-plan-bundle --bind-out $G/bind_$tag/bound \
  --ab OT_GEN_STACK13=1 --ab OT_GEN_STACK13_MAX=M9 --ab OT_GEN_DIE_BAYS=1 --ab OT_GPL_PLAIN_OPTIN=1 --ab OT_LEF_STRICT=1 \
  --why "COORD 12-18: private gutter plan d952c824 (budgets.gutter_block_types 12->36), plain GPL (#303), M9 three flags, strict views; NO export before the plan PR merges" 2>&1 | grep -E "^private-spec s81|REFUS|rror|private-spec")
echo "$out" | cut -c1-400
spec=$(echo "$out" | sed -n 's#.*: \(/home/[^ ]*spec.json\).*#\1#p' | head -1)
[ -z "$spec" ] && { echo "TABLE $u $h NOSPEC"; exit 1; }
(setsid nohup python3 -I $RTP run-item $spec > /tmp/svcowner_gutter_$tag.out 2>&1 < /dev/null &)
echo "TABLE $u $h spec=$(basename $(dirname $spec)) plan=d952c824 rt=$RT"
