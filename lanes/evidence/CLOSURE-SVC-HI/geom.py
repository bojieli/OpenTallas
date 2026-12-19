import json,sys,collections
p=json.load(open('/tmp/claude-svchi/plan.json'))
pt=p['partition_types']
def rects(t):
    out=[]
    for c in t.get('hard_cores',[]):
        x,y=c['origin_um'];w,h=c['outline_um']
        if c.get('orient') in('R90','R270'): w,h=h,w
        out.append((x,y,x+w,y+h,c['module'],'core'))
    for c in t.get('contents',[]):
        if 'origin_um' in c and 'outline_um' in c:
            x,y=c['origin_um'];w,h=c['outline_um']
            out.append((x,y,x+w,y+h,c['module'],'mem'))
    return out
def gaps(rs,W,axis):
    iv=sorted((r[0+axis],r[2+axis]) for r in rs)
    free=[];cur=0
    for a,b in iv:
        if a>cur+1e-6: free.append((round(cur,2),round(a,2)))
        cur=max(cur,b)
    if cur<W-1e-6: free.append((round(cur,2),round(W,2)))
    return free
if __name__=='__main__':
  for k in sorted(pt):
    if 'svc' not in k: continue
    t=pt[k];W,H=t['outline_um'];rs=rects(t)
    ma=sum((r[2]-r[0])*(r[3]-r[1]) for r in rs)
    mods=collections.Counter(r[4].replace('ot_s81c_','').replace('ot_s81_','').replace('dsdv_svc_','') for r in rs)
    bits=collections.Counter()
    for b in t.get('buses',[]): bits[b.get('face','?')]+=b.get('width',0)
    fx=gaps(rs,W,0); fy=gaps(rs,H,1)
    print(f"{k[4:]:38s} {W:8.2f}x{H:8.2f} macro {ma/(W*H):.3f} n={len(rs)} bits {dict(bits)}")
    print("    mods",dict(mods))
    print("    free-x",[(a,b,round(b-a,1)) for a,b in fx])
    print("    free-y",[(a,b,round(b-a,1)) for a,b in fy][:16])
