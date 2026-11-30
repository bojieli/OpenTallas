#!/bin/bash
# HEAD-FORM-R3: stock atomic apply of W13u (W13s + W13t b53c0f83a758 + RSTFAN 723165b219fd, plan d800d60e1df0) at the 21:00 PST 11-29 cut,
# on top of the live W13s event (applied 18:09 by HEAD-INT-R4, receipt s81_head_atomic_apply_1796004550301064082.json).
# Pattern = apply_w13_at_cut.v7.sh (base-10 HHMM). Run by HEAD-INT-R4 (owner of the apply), not by HEAD-FORM-R3.
# Differences vs v7: no review_before_route and no new hold_records (OWNER 11-29 07:20 iterate busy; HEAD-INT-R4 release d522940645ab),
# config tools_sha "current" (OWNER 11-28 no pinned rt; SHARED-CODE 48e09132c45), guard v3 (projection on the live W13s event).
# No review-verdict precondition: OWNER 11-28/11-29 reviews gate sign-off, not launch/route.
set -euo pipefail
D=/srv/opentallas-scratch2/claude
C=$HOME/coord
P=$C/autopilot/head-form-r3/w13u
R=$D/rt/59deba30ed38
export TZ=America/Los_Angeles W13_LIVE_EVENT=head_rp21z20NF15f_r18w13s_1129
[[ $(date +%F) == 2026-11-29 && $((10#$(date +%H%M))) -ge 2100 ]] || { echo "The scheduled W13u cut time (2026-11-29 21:00 PST) has not been reached." >&2; exit 64; }
python3 -I -B - "$P/permit/candidate.json" "$C/autopilot/kit_wave.json" <<PY
import json,sys
from pathlib import Path
candidate,live=map(Path,sys.argv[1:])
obj=json.loads(candidate.read_bytes()); m=obj["marker"]; cfg=m["config"]
assert m["plan_sha256"]=="d800d60e1df05191a254cd4a583197a226e5abca28ded519bcb482db827ee98b"
assert m["src_manifest_sha"]=="79e3d302cebcbbe5787b5555d0f46c3e53237ac8efcfbd0fb90ef71a385e56c3"
assert m["tools_sha"]=="59deba30ed38e98944297658853a3feb054f293e" and cfg["tools_sha"]=="current"
assert m["tree"]=="/srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w13u_1129"
assert cfg["event"]=="head_rp21z20NF15f_r18w13u_1129"
assert len(cfg["only_items"])==17 and not {"hd_ctl_e","hd_st_m","hd_lep0N"} & set(cfg["only_items"])
assert "review_before_route" not in cfg and obj.get("hold_records_add")==[]
old=json.loads(live.read_bytes())["dies"]["s81_head"]
assert old["event"]=="head_rp21z20NF15f_r18w13s_1129",old["event"]
assert old["src"]=="/srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w13s_1129",old["src"]
PY
python3 -I -B "$R/tools/autopilot/publish_gate.py" check --coord "$C" --die s81_head \
   --tree "$D/kw45/snap_s81_head/s81_head_r18w13u_1129" \
   --manifest 79e3d302cebcbbe5787b5555d0f46c3e53237ac8efcfbd0fb90ef71a385e56c3 \
   --plan-sha256 d800d60e1df05191a254cd4a583197a226e5abca28ded519bcb482db827ee98b || { echo "publish_gate record not PASS" >&2; exit 67; }
python3 -I -B "$C/autopilot/head-form-r3/w13_launch_guard.v3.py" "$P/permit/candidate.json" "$P/holds_w13u.json" hd_host_n,hd_spn_wshim_tx,hd_st_k5,hd_st_n3_transit,hd_st_n3_turn,hd_st_str,hd_st_turn,hd_turn_a || { echo "launch guard refused" >&2; exit 66; }
exec python3 -I -B "$R/tools/autopilot/publish_apply.py" apply \
   --candidate "$P/permit/candidate.json" \
   --expect-source "$D/kw45/snap_s81_head/s81_head_r18w13s_1129" \
   --expect-event head_rp21z20NF15f_r18w13s_1129 --lane head-form-r3 --coord "$C" \
   --no-post-bind \
   --allow-no-post-bind "Exact sealed W13u source 79e3d302cebc: strict bind 48 jobs PASS (0 unbound), cohort 27/27, LATCHECK failed 0, native release QUALIFIED, PRE PASS and G0 0 errors all passed on the same source plan d800d60e1df0 and rt 59deba30ed38 at intel1:$D/HEAD-INT-R3/form_i1/w13u/gate_w13u_d800d60e1df0_59de/summary.json (w13u_form_gate.sh 6fe8b0a8afa5); script export uses this exact source and no bind-out posthook."
