set -eu
k=$PWD/slw_su_c__cl92142dac
src=/srv/opentallas-scratch2/claude/FLEET-OPS-R5/qcprobe/slw_su_c__cl92142dac/kit
b=run/results/asap7/dp_slw_su_c__cl92142dac/base
test -s "$k/$b/5_1_grt.sdc"
test -s ../grt_hold/hold_grt.odb
python3 -I guides.py "$src/$b/route.guide" ../grt_hold/route.guide "$k/$b/route.guide" > guide_check.txt
ln ../grt_hold/hold_grt.odb "$k/$b/5_1_grt.odb"
python3 - "$k" <<'PY'
from pathlib import Path
import json,sys
(Path(sys.argv[1])/"resume.json").write_text(json.dumps(dict(start="route",reused_steps=["synth","floorplan","place","cts","grt"],source=dict(host="epyc8",kit="/dev/shm/CODEX-L/grt_hold"))))
PY
OT_KEEP_STAGE_ODBS=1 bash run_kit.sh "$k" route 96 16 > padded_route.log 2>&1
