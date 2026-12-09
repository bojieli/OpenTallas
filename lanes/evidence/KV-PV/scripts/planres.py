import json,re,sys
P=json.load(open("/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_REFLOOR-KV.json"))
T=P["partition_types"]["kv3_pv_v12e"]
def walk(o,path):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,path+[str(k)])
    elif isinstance(o,list):
        nums=[a for a in o if isinstance(a,(int,float))]
        if len(nums)==len(o) and len(o) in (2,4):
            x,y=o[0],o[1]
            for tx,ty in ((159.2,1045.2),(159.2,1002.0),(159.2,1330.3),(799.5,570.0),(800,1424.5)):
                if abs(x-tx)<3 and abs(y-ty)<3: print("/".join(path),o)
        else:
            for i,v in enumerate(o): walk(v,path+[str(i)])
walk(T,[])
for k,v in T["clock"].items():
    if re.search("island|reserv|bay|stack",k): print(k,type(v).__name__,len(v),json.dumps(v)[:300])
