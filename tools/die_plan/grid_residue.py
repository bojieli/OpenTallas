#!/usr/bin/env python3
"""grid_residue.py v2 BASE_PLAN.json GROWN_PLAN.json TYPE [TYPE...]
Flags coordinates in the grown type whose residue (mod 0.054 um site for x, mod 0.27 um row for y) was never present in the base type.
v2: (a) tolerance 1.5e-3 um on residues (growers round to 3 decimals); (b) *window_um lists are two ALONG-FACE scalars (lo,hi),
not an (x,y) pair: each element passes if its residue matches a base residue of that key mod 0.054 OR mod 0.27 (the v1 check judged the
x-axis end of a N/S window on the y grid and gave false positives).  Exit 1 if any class has new residues."""
import json,sys
TOL=1.5e-3
def walk(o,path,out):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,path+'/'+k,out)
    elif isinstance(o,list):
        if 2<=len(o)<=4 and all(isinstance(x,(int,float)) for x in o): out.append((path,o))
        else:
            for v in o: walk(v,path,out)
def res(v,p): r=v%p; return 0.0 if (p-r)<1e-9 else r
def near(r,S,p): return any(min(abs(r-s),p-abs(r-s))<=TOL for s in S)
def collect(t):
    out=[];walk(t,'',out);pts={};win={}
    for p,o in out:
        k=p.split('/')[-1]
        if k=='outline_um': continue
        if k.endswith('window_um'):
            for v in o[:2]:
                for pit in (0.054,0.27): win.setdefault((k,pit),set()).add(res(v,pit))
        else:
            for i,v in enumerate(o[:2]):
                pit=(0.054,0.27)[i]; pts.setdefault((k,'xy'[i],pit),set()).add(res(v,pit))
    return pts,win
def collect_new(t):
    out=[];walk(t,'',out);pts={};win=[]
    for p,o in out:
        k=p.split('/')[-1]
        if k=='outline_um': continue
        if k.endswith('window_um'): win.append((k,o[:2]))
        else:
            for i,v in enumerate(o[:2]):
                pit=(0.054,0.27)[i]; pts.setdefault((k,'xy'[i],pit),set()).add(res(v,pit))
    return pts,win
b=json.load(open(sys.argv[1]))['partition_types'];g=json.load(open(sys.argv[2]))['partition_types'];bad=0
for u in sys.argv[3:]:
    bp,bw=collect(b[u]);gp,gw=collect_new(g[u]);n=0
    print('==',u,b[u]['outline_um'],'->',g[u]['outline_um'])
    for k in sorted(gp):
        ex=sorted(r for r in gp[k] if not near(r,bp.get(k,set())|{0.0},k[2]))
        if ex: n+=1; print(' NEW residue',k,len(ex),[round(x,4) for x in ex[:6]])
    wb={}
    for k,o in gw:
        for v in o:
            if not (near(res(v,0.054),bw.get((k,0.054),set())|{0.0},0.054) or near(res(v,0.27),bw.get((k,0.27),set())|{0.0},0.27)):
                wb.setdefault(k,[]).append(round(v,4))
    for k,l in sorted(wb.items()): n+=1; print(' NEW residue',(k,'along-face'),len(l),l[:6])
    print(' classes with new residues:',n); bad+=n
sys.exit(1 if bad else 0)
