set -eu
df -h .
src=/srv/opentallas-scratch2/claude/FLEET-OPS-R5/qcprobe/slw_su_c__cl92142dac/kit
type=slw_su_c__cl92142dac
mkdir -p "$type"
cp "$src/../run_kit.sh" .
rsync -aH --exclude='/run/' --exclude='*.odb' --exclude='*.log' --exclude='lec_async.*' --exclude='stage_resume*' "$src/" "$type/"
cp -p "$src/lec_async.sh" "$type/"
b=run/results/asap7/dp_${type}/base
mkdir -p "$type/$b"
cp -p "$src/$b"/{4_cts.sdc,5_1_grt.sdc,clock_period.txt,1_2_yosys.v} "$type/$b/"
