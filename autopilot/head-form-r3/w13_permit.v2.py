"""HEAD-FORM-R3 W13 permit v2 (w12_permit.py pattern; live event from env W13_LIVE_EVENT, default W12f). argv: CANDIDATE_JSON OUTDIR [HOLDS_JSON]. Read-only projection; writes candidate copy, forms, plan-visual requests."""
from pathlib import Path
import json,os,sys
d=Path("/srv/opentallas-scratch2/claude"); root=d/"hub-coord"
r=(d/"rt/current/tools/autopilot").resolve(); sys.path.insert(0,str(r))
import kit_wave as kw, plan_visual_review as pvr, publish_gate as pg
cand_f,out=Path(sys.argv[1]),Path(sys.argv[2]); out.mkdir(exist_ok=True)
candidate=json.loads(cand_f.read_bytes()); mark=candidate["marker"]; config=mark["config"]
if len(sys.argv)>3: candidate["hold_records_add"]=json.loads(Path(sys.argv[3]).read_bytes())
live=json.loads((root/"autopilot/kit_wave.json").read_bytes())["dies"]["s81_head"]
assert live["event"]==os.environ.get("W13_LIVE_EVENT","head_rp21z20NF15f_r18w12_1126"),live["event"]
candidate["keep_gen_hosts"]=True
text,die,_=pg.project_cfg(root,candidate,live["src"],live["event"],item=config["only_items"][0])
cfg=kw.load_config(text); cfg["_hub"]="intel2"; cfg["_otrun_status"]={}
p=cfg["dies"][die]
assert p["src_manifest_hash"]==mark["manifest_hash"] and p["plan_sha256"]==mark["plan_sha256"]
assert p.get("review_before_route")==config.get("review_before_route")
if "review_before_route" in config: assert p["launch_plan_review_required"]
ledger=pvr.read_ledger("localhost"); forms={}
for item in sorted(set(p["only_items"])|set(sys.argv[4].split(",") if len(sys.argv)>4 else [])):
    spec=kw.spec_for(cfg,die,item,"intel2")
    assert spec["plan"]==mark["plan"] and spec["src_manifest_hash"]==mark["manifest_hash"],(item,spec["plan"])
    assert pvr.applies(spec)
    req=pvr.request(spec,plan_sha=mark["plan_sha256"]); pvr.write_request(out/(item+".json"),req)
    forms[item]={"form":req["form_sha256"],"current_review":pvr.verdict(ledger,req),"only_items":item in p["only_items"]}
candidate.pop("keep_gen_hosts")
(out/"candidate.json").write_text(json.dumps(candidate,indent=1)+"\n")
(out/"forms.json").write_text(json.dumps(forms,indent=1)+"\n")
(out/"projected_kit_wave.json").write_text(text)
print(json.dumps(forms,indent=1))
