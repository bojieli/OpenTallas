import re,sys,json,glob,os
K=sys.argv[1]
exec(open("facing.py").read().split("out=[]")[0].replace("float(sys.argv[2]) if len(sys.argv)>2 else 40.0","40.0"))
O=sys.argv[2]
old={}
for l in open(O):
    m=re.match(r"place_macro -macro_name \{(.+?)\} -location \{([\d.]+) ([\d.]+)\}",l)
    if m: old[m[1].replace("\\","").split("u_bound.")[1][:44]]=(float(m[2]),float(m[3]))
def inside(x0,y0,x1,y1,boxes): return [b[0] for b in boxes if b[1]-0.01<=x0 and x1<=b[3]+0.01 and b[2]-0.01<=y0 and y1<=b[4]+0.01]
new=[(i[0],i[2],i[3],i[4],i[5]) for i in I]
ob=[(i[0],old[i[0]][0],old[i[0]][1],old[i[0]][0]+i[4]-i[2],old[i[0]][1]+i[5]-i[3]) for i in I if i[0] in old]
hits={}
for f in glob.glob(K+"/*.tcl")+glob.glob(K+"/*.txt")+glob.glob(K+"/*.json"):
    b=os.path.basename(f)
    if b in("macro_place.tcl","landing_contract.json","preflight.json","audit_pins.json","pins.json","plan_pins.json","budget.json","bound_native_reset.json") or b.startswith("kit_preflight"): continue
    s=open(f,errors="replace").read()
    for m in re.finditer(r"\{\s*([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*\}",s):
        x0,y0,x1,y1=map(float,m.groups())
        w,h=x1-x0,y1-y0
        if 1.3<w<2.9 and 0.7<h<0.95:
            n=inside(x0,y0,x1,y1,new)
            if n: hits.setdefault(b,[]).append((x0,y0,x1,y1,n[0][:24],bool(inside(x0,y0,x1,y1,ob)),s[max(0,m.start()-70):m.start()].split("\n")[-1].strip()))
for b,v in hits.items():
    print(b,len(v),"also-under-a-macro-in-PLAN-placement",sum(h[5] for h in v))
    for h in v[:16]: print("   ",h[:5],"plan_too" if h[5] else "NEW",h[6][-60:])
