"""Summarize four finished R5f static-programme builds and their deployed-image checks."""
import hashlib
import json
from pathlib import Path

def load(p):
    return json.loads(p.read_text())
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def hs(d):
    return {f.name:digest(f) for f in sorted(d.glob("target*.hex"))}
source=Path("/srv/opentallas-scratch2/claude/KV-PUB-R5/combF/gateF/bind")
ref=Path("reference/results/rtl/kv_boot_r5f_1203/targets.sha256")
official={n:h for h,n in (l.split() for l in ref.read_text().splitlines()) if n.startswith("target")}
out={"R5f_lane_receipt":load(source/"bind_lane_asbuilt.json")["summary"],"R5f_lane_receipt_sha":digest(source/"bind_lane_asbuilt.json"),"cases":{}}
base=Path("B0F0/image")
for name in ("B0F0","B4F0","B0F3","B4F3"):
    d=Path(name)
    assert (d/"rc").read_text().strip()=="0"
    im=d/"image"
    report=load(im/"cmp_mu833/report.json")
    prog=im/"cmp_mu833"
    frames=report["mu_frame"]
    stage=load(im/"prep/depth_map.json")
    pairs=load(d/"pair_check.json")
    pads=load(im/"prep/vport_dq_pads.json")["pad_stages"]
    prior=load(base/"prep/vport_dq_pads.json")["pad_stages"]
    t=hs(prog); baseline=hs(base/"cmp_mu833")
    ages=load(im/"prep/die_ages_bound_padded.json")
    out["cases"][name]=dict(status=report["status"],T=frames["T"],F=frames["F"],H=frames["H"],
        compile_status=(d/"rc").read_text().strip(),image_sha=digest(im/"img_bnd/d2d_cal_image.svh"),
        image_changed_targets=[n for n in t if t[n]!=baseline[n]],target_hashes=t,
        archived_targets_identical=sum(t[n]==official[n] for n in t),changed_sink_members=load(d/"overlay.json")["changed"],
        affected_schedule_paths={r["key"]:r["bound"] for r in stage["schedule_paths"] if r["key"] in ("pvrs_ES_2_0","pvrs_WS_2_0")},
        schedule_parameters={k:ages["schedule"]["vport"][k] for k in ("vport_ES_2","vport_WS_2")},
        compiler_bus_count=len(stage["relay_buses"]),mapped_broadcast_relay_buses=[r["key"] for r in stage["relay_buses"] if set(r["lanes"]) & {"L408","L472","L411","L475"}],
        request_pad_deltas={k:pads[k]-prior[k] for k in prior if prior[k]!=pads[k]},
        service_pad={k:v for k,v in load(im/"service_pad.json").items() if k not in ("ages","rule","schema")},
        deployed_pair_check=pairs["verdict"],deployed_pair_failures=pairs["failures"])
print(json.dumps(out,indent=2))
