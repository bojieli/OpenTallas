import json,copy
a=json.load(open("/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_k3hgr_pub_1203/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-PUB-K3HGR.json"))
b=json.load(open("/srv/opentallas-scratch2/claude/KV-HGV3/gate/plan.json"))
F="u_astk_u_strip_u_strip_g_ep_p_u_ep.g_ch[0].u_chain.valid_out"
def diff(x,y,p=""):
    if type(x)!=type(y): return [p]
    if isinstance(x,dict):
        r=[]
        for k in set(x)|set(y):
            r += [p+"/"+k] if k not in x or k not in y else diff(x[k],y[k],p+"/"+k)
        return r
    if isinstance(x,list):
        if len(x)!=len(y): return [p]
        return [q for i,(u,v) in enumerate(zip(x,y)) for q in diff(u,v,p+"/%d"%i)]
    return [] if x==y else [p]
d=diff(a,b); print("diff",len(d),d[:12])
m=copy.deepcopy(b); m["latency"]["lanes"][next(iter(m["latency"]["lanes"])) if isinstance(m["latency"]["lanes"],dict) else 0]["cycles"]+=1
print("mutant diff",len(diff(a,m)),[q for q in diff(a,m) if "latency" in q][:3])
