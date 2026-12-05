set -eu
type=slw_su_c__cl92142dac
k=$PWD/$type
src=/srv/opentallas-scratch2/claude/FLEET-OPS-R5/qcprobe/$type/kit
b=run/results/asap7/dp_${type}/base
df -h .
rsync -aH --ignore-existing "$src/$b/" "$k/$b/"
if test -f "$k/FAIL_PREFLOOR"; then mv "$k/FAIL_PREFLOOR" "$PWD/first_preflight_failure"; fi
OT_KEEP_STAGE_ODBS=1 bash run_kit.sh "$k" route 96 16 > padded_retry.log 2>&1
