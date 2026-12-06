import json,pathlib
p=json.load(open("/srv/opentallas-scratch2/claude/PARENT-HOLD/qc/plan_roll_qwen_compute_r002p.json"))
print(sorted(p))
q=p["clock"]["landing_network"]
for k,v in q.items(): print(k, type(v),len(v) if hasattr(v,"__len__") else 0,str(v)[:1200])
print("rh",p["clock"]["ring_hold"])
print("sample ports", [x for x in p["ports"] if x["dst"]["part"].endswith("E2_stm")][:1])
