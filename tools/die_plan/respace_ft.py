#!/usr/bin/env python3
"""respace_ft.py PLAN_IN PLAN_OUT REPORT.json [--limit 380] [--target 360] [--types T,T] [--selftest]
Derived from hub ~/coord/lanes/evidence/RECIPES/respace_ft/respace_ft.py (sha256 64678cccc89d92ea018acff52b8385d13ce198c7a78305878e531a1fed88a0fc).
Edits vs that file: `if __name__ == "__main__"` guard; no windows_rederive / hard-coded epyc7 path; a type is changed ONLY if
named in an explicit --types (without --types: report only, nothing is written, PLAN_OUT and REPORT are not touched).
Plan data only. For every ft slot of every type named in --types whose longest leg (window centre -> s0 -> ... -> sN -> window centre, Manhattan,
type frame) exceeds --limit, rebuild regs_um on the dog-leg route in-window -> (mid lane) -> out-window with spacing <= --target,
count raised where needed (never lowered). Stations are kept off macro rects + halo and >= MINSEP from every other station of the type.
Pins/windows are unchanged. bit_sites_um of a respaced slot are dropped (the kit re-sites the bit columns at each regs_um station).
Output: new plan + report (old/new stage count, longest leg, added cycles per slot)."""
import json,sys,math,copy
from pathlib import Path
MINSEP=8.64; HALO_DEF=10.8
man=lambda a,b:abs(a[0]-b[0])+abs(a[1]-b[1])
def fp(face,win,w,h):
    c=(win[0]+win[1])/2
    return {"N":(c,h),"S":(c,0.0),"E":(w,c),"W":(0.0,c)}[face]
def legs(slot,w,h):
    pts=[fp(slot["in_face"],slot["in_window_um"],w,h)]+[tuple(x) for x in slot["regs_um"]]+[fp(slot["out_face"],slot["out_window_um"],w,h)]
    return [man(a,b) for a,b in zip(pts,pts[1:])]
def macro_rects(ty):
    halo=(ty.get("macro_under_ft") or {}).get("halo_um",HALO_DEF); out=[]
    for c in ty.get("contents",[]):
        if "lef" in c and c.get("origin_um") and c.get("outline_um"):
            x,y=c["origin_um"]; a,b=c["outline_um"]
            if c.get("orient","R0") in ("R90","R270","MXR90","MYR90"): a,b=b,a
            out.append((x-halo,y-halo,x+a+halo,y+b+halo))
    return out
def on_macro(p,rects): return any(r[0]<p[0]<r[2] and r[1]<p[1]<r[3] for r in rects)
def route(slot,w,h):
    a=fp(slot["in_face"],slot["in_window_um"],w,h); b=fp(slot["out_face"],slot["out_window_um"],w,h)
    vert=slot["in_face"] in "NS"
    if vert:
        ym=h/2; return [a,(a[0],ym),(b[0],ym),b]
    xm=w/2; return [a,(xm,a[1]),(xm,b[1]),b]
def along(poly,s):
    for p,q in zip(poly,poly[1:]):
        L=man(p,q)
        if s<=L+1e-9 or q is poly[-1]:
            t=0 if L==0 else min(1,s/L); return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
        s-=L
    return poly[-1]
def check_slot(slot,w,h,rects,others,limit):
    iss=[]
    L=legs(slot,w,h)
    if max(L)>limit+1e-6: iss.append("leg %.0f > %.0f"%(max(L),limit))
    for i,p in enumerate(slot["regs_um"]):
        if on_macro(p,rects): iss.append("station %d on macro/halo"%i)
        if any(man(p,o)<MINSEP for o in others): iss.append("station %d closer than %.2f to another"%(i,MINSEP))
    if len(slot["regs_um"])!=slot["stations"]: iss.append("stations != len(regs_um)")
    return iss
def respace(slot,w,h,rects,others,limit,target):
    poly=route(slot,w,h); Lp=sum(man(p,q) for p,q in zip(poly,poly[1:]))
    n=max(int(slot["stations"]),math.ceil(Lp/target)-1)
    for nn in range(n,n+20):
        sp=Lp/(nn+1); pts=[]; ok=True
        for i in range(1,nn+1):
            s=sp*i; best=None
            for d in [0]+[k*MINSEP/2*sg for k in range(1,40) for sg in(1,-1)]:
                p=along(poly,min(max(s+d,0),Lp))
                p=(round(p[0],3),round(p[1],3))
                if not on_macro(p,rects) and all(man(p,o)>=MINSEP for o in others+pts): best=p; break
            if best is None: ok=False; break
            pts.append(best)
        if not ok: continue
        t=copy.deepcopy(slot); t["regs_um"]=[list(p) for p in pts]; t["stations"]=len(pts)
        if max(legs(t,w,h))<=limit: return t
    return None
class Refused(Exception):
    pass
def lane_fit(raw):
    """{lane: [reasons]} of the lanes whose STORED latency row (stations / cycles) does not fit the live ft stations of the plan
    (adv_ist_price.judge = the ISTPRICE rule; a bind then dies on 'native stations exceed priced lane depth').  A plan without lanes: {}."""
    if not raw.get("lanes"): return {}
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    import schema, adv_ist_price as A, lane_asbuilt_latency as LA
    P=schema.Plan(copy.deepcopy(raw),Path("respace_ft.json"))
    return {lid:A.judge(row,st,land,depth,bnd) for lid,row,st,land,depth,bnd in A.lane_rows(P,LA,schema,raw["partition_types"]) if row and A.judge(row,st,land,depth,bnd)}
def require_lane_fit(before,after,changed):
    """REFUSE when the respaced station counts make a lane's priced cycles stale or short (10 -> 15 stations with unchanged lane cycles)"""
    try:
        b=lane_fit(before); a=lane_fit(after)
    except Exception as e:
        raise Refused("respace_ft: REFUSED: cannot verify the lane cycles of the respaced plan (%s: %s). Nothing was written."%(type(e).__name__,str(e)[:150]))
    bad={l:w for l,w in a.items() if b.get(l)!=w}
    if bad:
        raise Refused("respace_ft: REFUSED: lane cycles do not fit the new station count (%s): %s. Reprice the lane latency first "
                      "(plan_gate_pre.py reprice / latency table refresh) and rerun. Nothing was written."
                      %("; ".join("%s.%s stations %d -> %d"%(t,n,o,nw) for t,n,o,nw in changed),
                        " | ".join("lane %s: %s"%(l,"; ".join(w)) for l,w in sorted(bad.items()))))
def run(d,limit,target,only):
    """respace the slots of the types in `only` (mutates d); only empty: report the slots over the limit, d unchanged"""
    T=d["partition_types"]; rep=dict(limit=limit,mode="respace" if only else "report-only",types={})
    before=copy.deepcopy(d) if only else None; changed=[]
    miss=sorted(only-set(T))
    if miss: raise SystemExit("respace_ft: --types names no plan type: %s"%miss)
    for t,ty in T.items():
        if (only and t not in only) or not ty.get("ft_slots"): continue
        w,h=ty["outline_um"]; rects=macro_rects(ty); tr=dict(slots={},fail=[])
        for s in ty["ft_slots"]:
            if not s.get("regs_um") or not s.get("in_window_um") or not s.get("out_window_um"): continue
            old=len(s["regs_um"]); lo=max(legs(s,w,h))
            if lo<=limit: continue
            if not only:
                tr["slots"][s["name"]]=dict(old_stages=old,old_longest=round(lo,1)); continue
            others=[tuple(p) for s2 in ty["ft_slots"] if s2 is not s for p in (s2.get("regs_um") or [])]
            new=respace(s,w,h,rects,others,limit,target)
            if new is None: tr["fail"].append(s["name"]); continue
            for k in ("bit_sites_um","bit_site_cell_um"): new.pop(k,None)
            s.clear(); s.update(new); changed.append((t,s["name"],old,new["stations"]))
            tr["slots"][s["name"]]=dict(old_stages=old,new_stages=new["stations"],old_longest=round(lo,1),new_longest=round(max(legs(new,w,h)),1),added_cycles=new["stations"]-old)
        if tr["slots"] or tr["fail"]: rep["types"][t]=tr
    if changed: require_lane_fit(before,d,changed)
    return rep
def main(a=None):
    a=sys.argv[1:] if a is None else a; opt=lambda n,d:a[a.index(n)+1] if n in a else d
    if len(a)<3: raise SystemExit(__doc__)
    limit=float(opt("--limit",380)); target=float(opt("--target",360))
    only=set(opt("--types","").split(",")) - {""}
    d=json.load(open(a[0]))
    try: rep=run(d,limit,target,only)
    except Refused as e: raise SystemExit(str(e))
    rep["plan_in"]=a[0]
    if only:
        json.dump(d,open(a[1],"w"),separators=(",",":")); json.dump(rep,open(a[2],"w"),indent=1)
    else:
        print("respace_ft: no --types: REPORT ONLY, nothing written (PLAN_OUT/REPORT untouched)")
    for t,tr in rep["types"].items():
        if only: print(t,"slots",len(tr["slots"]),"added cycles",sum(v["added_cycles"] for v in tr["slots"].values()),"max new leg",max([v["new_longest"] for v in tr["slots"].values()] or [0]),"FAIL",tr["fail"])
        else: print(t,"slots over %g:"%limit,len(tr["slots"]),"max leg",max([v["old_longest"] for v in tr["slots"].values()] or [0]))
    if "--selftest" in a: selftest(d,limit,only)
    return rep
def selftest(d,limit,only):
    T=d["partition_types"]; bad=0
    for t,ty in T.items():
        if (only and t not in only) or not ty.get("ft_slots"): continue
        w,h=ty["outline_um"]; rects=macro_rects(ty)
        for s in ty["ft_slots"]:
            if not s.get("regs_um") or len(s["regs_um"])<3 or not s.get("in_window_um"): continue
            c=copy.deepcopy(s); del c["regs_um"][len(c["regs_um"])//2]; c["stations"]-=1
            if max(legs(c,w,h))>limit and not check_slot(c,w,h,rects,[],limit): print("CONTROL1 NOT RED",t,s["name"]); bad+=1
            if rects:
                c=copy.deepcopy(s); r=rects[0]; c["regs_um"][0]=[(r[0]+r[2])/2,(r[1]+r[3])/2]
                if not any("macro" in x for x in check_slot(c,w,h,rects,[],1e9)): print("CONTROL2 NOT RED",t,s["name"]); bad+=1
            break
    print("selftest controls red" if not bad else "selftest FAILED",bad)
if __name__=="__main__": main()
