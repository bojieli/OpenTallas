"""usage: fixsolve_mkcounted.py PLAN.json PARAM-MATCH.tsv OUT.json  (counted values per slice from PARAM-MATCH counted_value)"""
import json,csv,sys
p=json.load(open(sys.argv[1]))
typ={x["name"]:x["type"] for x in p["partitions"]}
pm={}
for r in csv.DictReader(open(sys.argv[2]),delimiter="\t"):
    v=r["counted_value"]
    pm.setdefault(r["unit"],{})[r["parameter"]]=int(v) if v.lstrip("-").isdigit() else None
out={}
for s in [f"E{i}" for i in range(6)]+[f"W{i}" for i in range(6)]:
    h={};g={}
    for c in range(4):
        t=typ.get(f"sl_{s}_hc{c}")
        d=pm.get(t,{}) if t else {}
        h[c]={k:d[k] for k in ("S_PAD","N_PAD") if d.get(k) is not None}
    ta=pm.get(typ.get(f"sl_{s}_st_a"),{}); tb=pm.get(typ.get(f"sl_{s}_st_b"),{})
    reg={}
    for r in range(4): reg[r]={k:ta[k] for k in ("HI_PAD","BT_LAT") if ta.get(k) is not None}
    for r in range(4,8): reg[r]={k:tb[k] for k in ("HI_PAD","RD_PAD","NB_PAD","NB_IN_PAD","BT_LAT") if tb.get(k) is not None}
    out[s]={"heads":h,"regions":reg,"units":{f"hc{c}":typ.get(f"sl_{s}_hc{c}") for c in range(4)}|{"st_a":typ.get(f"sl_{s}_st_a"),"st_b":typ.get(f"sl_{s}_st_b")}}
json.dump(out,open(sys.argv[3],"w"),indent=1)
print(json.dumps(out["E1"]))
print(json.dumps(out["W3"]))
