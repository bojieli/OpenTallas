import pickle,collections
PB=pickle.load(open("/srv/opentallas-scratch2/claude/HEAD-SEAMTRIM/perbit.pkl","rb"))
P=collections.defaultdict(list)
for r in PB:
    d=r["det"].get("ff")
    if d: P[d["fit"],d["fport"]].append(r)
for p,l in sorted(P.items()):
    if min(x["m"]["ff"][0] for x in l)>=0: continue
    need=-min(x["m"]["ff"][0] for x in l)
    # die-tap alignment: gain only on bits whose data tap differs from the forwarded-clock tap
    die=-min(x["m"]["ff"][0]+max(0,x["det"]["ff"]["hi"]) for x in l)
    sametap=[x["m"]["ff"][0] for x in l if x["det"]["ff"]["dtap"]==x["det"]["ff"]["ftap"]]
    st=min(x["m"]["tt"][1] for x in l); kinds=collections.Counter(x["k"][4] for x in l); cls=sorted({(x["k"][0],x["k"][2],x["k"][3],x["k"][4]) for x in l})
    print(p[0],p[1],"need",round(need,1),"need_after_die_align",round(die,1),"sametap_worst",round(min(sametap),1) if sametap else None,"minTTs_all",round(st,1),"kinds",dict(kinds),"classes",len(cls),"posFFmin",)
