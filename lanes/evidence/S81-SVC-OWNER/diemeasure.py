import json,sys
for f in sys.argv[1:]:
    p=json.load(open(f)); o=p['die']['outline_um']
    pa=p['partitions']
    def rect(q):
        for k in ('origin_um','xy_um','origin'):
            if k in q: return q[k]
    mr=mt=0;n=0
    pt=p["partition_types"]
    for q in pa:
        try:
            x,y=q['origin_um'][:2]; w,h=pt[q["type"]]["outline_um"][:2]
            if q.get("orient","R0") in ("R90","R270","MXR90","MYR90"): w,h=h,w
        except Exception:
            continue
        n+=1;mr=max(mr,x+w);mt=max(mt,y+h)
    print(f[:20],'die.outline',o,'partitions',n,'maxright',round(mr,2),'maxtop',round(mt,2))
