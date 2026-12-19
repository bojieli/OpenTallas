#!/usr/bin/env python3
# read-only recount of a kit's congestion-10.rpt against its macro sites. usage: ovf.py <gen/unit dir> [report]
import sys,re,os,glob,collections,json
K=sys.argv[1].rstrip('/')
rp=sys.argv[2] if len(sys.argv)>2 else None
if not rp:
    c=sorted(glob.glob(K+'/run/reports/asap7/*/base/congestion-*.rpt'),key=os.path.getmtime)
    c=[x for x in c if re.search(r'congestion-\d+\.rpt$',x)]
    rp=c[-1] if c else None
cfg=open(K+'/config.mk').read()
def g(k):
    m=re.search(r'^\s*(?:override\s+)?export\s+'+k+r'\s*:?=\s*(.*)$',cfg,re.M); return m.group(1).strip() if m else None
print('KIT',K); print('RPT',rp, os.path.getsize(rp) if rp else None)
print('CFG',{k:g(k) for k in ['DIE_AREA','MAX_ROUTING_LAYER','PLACE_DENSITY','GLOBAL_ROUTE_ARGS','OT_MAXWIRE_UM','OT_GUTTER_BLOCK_UM','OT_LEF_STRICT','OT_GPL_SPARSE_UTIL','OT_DPL_NEGOTIATION','OT_GRT_ABORT_ITER_OVF']})
for f in ('stack13_kit.json','orfs_image.json','kit_plan.json'):
    p=K+'/'+f
    if os.path.exists(p):
        try:
            d=json.load(open(p))
            if f=='kit_plan.json': print('PLAN',{k:d.get(k) for k in ('plan_sha256','plan_sha','sha256','plan') if k in d})
            else: print(f,json.dumps(d)[:300])
        except Exception as e: print(f,'ERR',e)
pd=K+'/plandir/die_plan.json'
print('plandir',os.path.realpath(pd) if os.path.exists(pd) else None)
# trajectories
for lg in sorted(glob.glob(K+'/run/logs/asap7/*/base/5_1_grt*.log')):
    t=open(lg,errors='replace').read()
    it=re.findall(r'GRT-9130\] OT congestion iteration (\d+)/(\d+): 2D overflow (\d+) \(H (\d+) V (\d+)\)',t)
    ml=re.findall(r'GRT-0021\] Max routing layer: (\S+)',t)
    print('LOG',os.path.basename(lg),'maxlayer',ml[-1:] ,'iters',' '.join(f"{a}:{b}" for a,_,b,_,_ in it), 'lastHV',it[-1][3:] if it else None)
# macros
size={}
for lf in glob.glob(K+'/macros/*.lef'):
    t=open(lf,errors='replace').read()
    for m in re.finditer(r'MACRO\s+(\S+).*?SIZE\s+([\d.]+)\s+BY\s+([\d.]+)',t,re.S): size[m.group(1)]=(float(m.group(2)),float(m.group(3)))
inst2mod={}
try:
    for ln in open(K+'/bound_macro_paths.json'): pass
    d=json.load(open(K+'/bound_macro_paths.json'))
except Exception: d=None
rects=[]
mp=open(K+'/macro_place.tcl',errors='replace').read()
sites=re.findall(r'place_macro -macro_name \{([^}]+)\} -location \{([\d.]+) ([\d.]+)\} -orientation (\S+)',mp)
# module by name heuristics
def mod(n):
    if re.search(r'u_hc_g_h_\d+_u_c$|hcore',n): return 'attn_hcore'
    if 'u_hrow' in n: return 'sx_hrow'
    if 'tr_x' in n or re.search(r'u_tr',n): return 'tr_x'
    if 'merge' in n or 'u_mg' in n: return 'merge_h4'
    return None
# better: read module from 2_floorplan def? fall back to plan file
plan=None
for cand in (K+'/kit_plan.json',pd):
    if os.path.exists(cand):
        try: plan=json.load(open(cand)); break
        except Exception: pass
unit=os.path.basename(K)
T=None
if plan:
    T=(plan.get('partition_types') or {}).get(unit) or (plan if 'hard_cores' in plan else None)
if T:
    for c in T.get('hard_cores',[]):
        x,y=c['origin_um'];w,h=c['outline_um']; rects.append((x,y,x+w,y+h,c['module'].replace('ot_s81c_','').replace('ot_s81_','').replace('dsdv_svc_','').replace('ot_hdc_v41x_','')))
    for c in T.get('contents',[]):
        if 'origin_um' in c:
            x,y=c['origin_um'];w,h=c['outline_um']; rects.append((x,y,x+w,y+h,'sram'))
    print('MACROS from plan',len(rects),'outline',T.get('outline_um'),'macro_place sites',len(sites))
    # sanity: compare first hcore site with macro_place
    ps=sorted((round(float(a),1),round(float(b),1)) for _,a,b,_ in sites)
    pr=sorted((round(r[0],1),round(r[1],1)) for r in rects)
    off=sum(1 for a in pr if not any(abs(a[0]-b[0])<0.6 and abs(a[1]-b[1])<0.6 for b in ps))
    print('plan sites not found in macro_place (0.6um):',off,'of',len(pr))
else:
    print('NO PLAN TYPE; macros unknown')
if not rp: sys.exit()
txt=open(rp,errors='replace').read()
mk=re.findall(r'violation type: (\w+) congestion\n\tsrcs: ([^\n]*)\n\tcomment: capacity:(\d+) usage:(\d+) congestion:(\d+)\n\tbbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\)',txt)
tot=collections.Counter();under=collections.defaultdict(lambda:[0,0]);
W,H=[float(v) for v in g('DIE_AREA').split()[2:4]]
NX=12;NY=12
xp=[[0,0] for _ in range(NX)];yp=[[0,0] for _ in range(NY)]
face={'W':collections.Counter(),'E':collections.Counter(),'N':collections.Counter(),'S':collections.Counter()}
caph=collections.Counter()
permac=collections.Counter()
chan=collections.Counter()
import bisect
def find(x,y):
    for r in rects:
        if r[0]<=x<=r[2] and r[1]<=y<=r[3]: return r
    return None
def chanclass(x,y):
    # nearest macro left/right on this y and below/above on this x
    L=max([r[2] for r in rects if r[1]<=y<=r[3] and r[2]<=x],default=0.0)
    R=min([r[0] for r in rects if r[1]<=y<=r[3] and r[0]>=x],default=W)
    B=max([r[3] for r in rects if r[0]<=x<=r[2] and r[3]<=y],default=0.0)
    U=min([r[1] for r in rects if r[0]<=x<=r[2] and r[1]>=y],default=H)
    gx=R-L;gy=U-B
    edge = (L==0.0 or R==W)
    if gx<=20: return 'Vchan<=20'+('@edge' if edge else '')
    if gy<=20: return 'Hchan<=20'
    if gx<=50: return 'Vchan20-50'+('@edge' if edge else '')
    if gy<=50: return 'Hchan20-50'
    if gx<=110: return 'Vchan50-110'+('@edge' if edge else '')
    return 'open'
bins=[1,2,3,5,8,10,15,20,40,1e9]
for typ,srcs,cap,use,ov,x0,y0,x1,y1 in mk:
    ov=int(ov);x=(float(x0)+float(x1))/2;y=(float(y0)+float(y1))/2;d=0 if typ[0]=='H' else 1
    tot[typ[0]]+=ov
    xp[min(NX-1,int(x/W*NX))][d]+=ov;yp[min(NY-1,int(y/H*NY))][d]+=ov
    r=find(x,y)
    if r:
        under[r[4]][d]+=ov
        if r[4]=='attn_hcore' and d==0:
            dw=x-r[0];de=r[2]-x
            s,dd=('W',dw) if dw<=de else ('E',de)
            face[s][bins[bisect.bisect_left(bins,dd)]]+=ov
            permac[(round(r[0],1),round(r[1],1))]+=ov
            caph[int(cap)]+=ov
        if r[4]=='attn_hcore' and d==1:
            dn=r[3]-y;ds=y-r[1]
            s,dd=('N',dn) if dn<=ds else ('S',ds)
            face[s][bins[bisect.bisect_left(bins,dd)]]+=ov
    else:
        c=chanclass(x,y); under['~'+c][d]+=ov
T_=tot['H']+tot['V']
print('MARKERS',len(mk),'H',tot['H'],'V',tot['V'],'total',T_)
for k,v in sorted(under.items(),key=lambda kv:-sum(kv[1])): print(f"  under {k:22s} H {v[0]:7d} V {v[1]:7d}  {100*sum(v)/max(T_,1):5.1f}%")
print('  xprofile H:',[a for a,b in xp]); print('  xprofile V:',[b for a,b in xp]); print('  yprofile H:',[a for a,b in yp]); print('  yprofile V:',[b for a,b in yp])
for s in 'WENS': print('  hcore',s,'face dist(um)<=:',dict(sorted(face[s].items())),'sum',sum(face[s].values()))
print('  hcore H cap hist:',dict(sorted(caph.items())))
print('  top hcores H:',permac.most_common(6))
