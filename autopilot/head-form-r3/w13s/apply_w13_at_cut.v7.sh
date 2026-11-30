#!/bin/bash
# HEAD-FORM-R3: stock atomic apply of W13s (W13q v4 rebuilt: deferral v3 a981ccc4bcc0 + wave_prepare lineage moved, ruling a) at the 09:00 PST 11-29 cut (COORD 6472be99f2c3 roll; v6 adds the publish_gate record check, COORD 2100). v7 (HEAD-INT-R4 11-29): base-10 HHMM test (v6 line 9 octal bug, exit 64 at 09:00:20).
set -euo pipefail
D=/srv/opentallas-scratch2/claude
C=$HOME/coord
P=$C/autopilot/head-form-r3/w13s
R=$D/rt/b71c5218e0b5
export TZ=America/Los_Angeles
[[ $(date +%F) == 2026-11-29 && $((10#$(date +%H%M))) -ge 900 ]] || { echo "The scheduled W13 cut time has not been reached on the cut date." >&2; exit 64; }
for v in "$P/VERDICT_w13_noeast_4fca0de51ee0.txt" "$P/VERDICT_pinreg_41e860a82c5f.txt"; do
  head -1 "$v" | grep -qxE "VERDICT: (GOOD|GOOD-WITH-WATCH)" || { echo "review verdict not GOOD/GOOD-WITH-WATCH: $v" >&2; exit 65; }
  ! grep -q "BLOCKING" "$v" || grep -qi "none BLOCKING\|0 BLOCKING\|no blocking\|nothing.*block" "$v" || { echo "blocking finding in $v" >&2; exit 65; }
done
python3 -I -B - "$P/permit/candidate.json" "$C/autopilot/kit_wave.json" <<PY
import json,sys
from pathlib import Path
candidate,live=map(Path,sys.argv[1:])
obj=json.loads(candidate.read_bytes()); m=obj["marker"]; cfg=m["config"]
assert m["plan_sha256"]=="148712eff5f7c79cd1d6eb162597fda6279f3edc857b6a8841bb9f81ef382fa7"
assert m["src_manifest_sha"]=="4f0adfcde697fd82ef9a064aed0f69463291b95dcdf79e7460eea7e8f2b8641f"
assert m["tools_sha"]=="b71c5218e0b5f4acad7d41c239464bb36c1eaf0d"
assert m["tree"]=="/srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w13s_1129"
assert "CREDITED-UNVERSIONED" in cfg["take_states"]
assert len(cfg["only_items"])==15 and not {"hd_mesh","hd_ctl_e","hd_st_m"} & set(cfg["only_items"])
assert cfg["review_before_route"]=={"event":"head_rp21z20NF15f_r18w13s_1129","all_items":True,"required":True}
assert {h["id"] for h in obj["hold_records_add"]}=={"HEAD-W13-ROUTE-HD-HOST-E-PINREG","HEAD-W13-ROUTE-HD-CTL-PINREG"}
old=json.loads(live.read_bytes())["dies"]["s81_head"]
assert old["event"]=="head_rp21z20NF15f_r18w12_1126",old["event"]
assert old["src"]=="/srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w12_1126",old["src"]
assert len(old.get("hold_records") or [])>=16
PY
python3 -I -B "$R/tools/autopilot/publish_gate.py" check --coord "$C" --die s81_head \
   --tree "$D/kw45/snap_s81_head/s81_head_r18w13s_1129" \
   --manifest 4f0adfcde697fd82ef9a064aed0f69463291b95dcdf79e7460eea7e8f2b8641f \
   --plan-sha256 148712eff5f7c79cd1d6eb162597fda6279f3edc857b6a8841bb9f81ef382fa7 || { echo "publish_gate record not PASS" >&2; exit 67; }
python3 -I -B "$C/autopilot/head-form-r3/w13_launch_guard.py" "$P/permit/candidate.json" "$P/holds_w13q.json" hd_ctl_n,hd_host_n,hd_spn_wshim_tx,hd_st_k5,hd_st_n3_transit,hd_st_n3_turn,hd_st_str,hd_st_turn,hd_turn_a || { echo "launch guard refused" >&2; exit 66; }
exec python3 -I -B "$R/tools/autopilot/publish_apply.py" apply \
   --candidate "$P/permit/candidate.json" \
   --expect-source "$D/kw45/snap_s81_head/s81_head_r18w12_1126" \
   --expect-event head_rp21z20NF15f_r18w12_1126 --lane head-form-r3 --coord "$C" \
   --no-post-bind \
   --allow-no-post-bind "Exact sealed W13s source 4f0adfcde697: strict bind 48 jobs (8338 inst, 0 unbound), cohort 27/27, LAT334, native release, PRE 0 and G0 0 errors all passed on the same source plan 148712eff5f7 and rt b71c5218e0b5 at intel1:$D/HEAD-INT-R3/form_i1/gate_w13s_b71c/summary.json (form_gate.v8 c649eae6eb1e); script export uses this exact source and no bind-out posthook."
