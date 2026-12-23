# grow.py v5 = v4 (SVC-LO-RTL, sha e73d3979) + sink_bins_file shift copy (S81-START-PROVIDER) - grow one partition type of a die plan (private unit builds, DO_NOT_COUNT).
# usage: python3 -I grow.py BASE_PLAN.json TYPE FX FY OUT_PLAN.json [--mode=extend|anchored|stretch] [--anchor-x=low|high] [--anchor-y=low|high] [--allow-unmoved]
#   anchors are DIE-frame edges that stay in place; converted to the type frame through the orientation of the type's instances in the plan (R0/MY/MX/R180; mixed orientations -> refused, exit 4).
# --mode=extend (the one for blocks that must meet routed neighbours): NO scaling. Everything (cores, contents, taps, FT sites, landing stages, bands) keeps its distance to the anchor corner (pure translation by the growth on a high anchor, none on a low one); only the outline grows;
#   pins/windows/landing pins/edge taps/bands attached to a MOVING face follow that face, along-face coordinates keep their distance to the anchor. Grid residues are kept (translation by multiples of 8.64). Prints GROW-ORIGIN-SHIFT = where the partition origin must move in the die frame (high anchor: origin -= growth).
# --mode=anchored: pins/windows/FT sites near a face keep distance to the anchor; interior content stretches (spread). --mode=stretch (default, v3.1 behaviour): everything stretched, windows too (only for faces whose neighbours are not routed).
# visible skips (GROW-SKIP lines, exit 3 if a skipped entry carries unmoved coordinates, --allow-unmoved overrides) and output text format as in v3.1.
# test: anchored_test.py OLD NEW TYPE --mode=extend --anchor-x=.. --anchor-y=..  (die-frame along-face coordinates of all face items equal old, distance to own face equal, interior items shifted by exactly the anchor shift).
import json,sys,hashlib,copy
base,unit,fx,fy,out=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
ARGS=sys.argv[6:]
ALLOW_UNMOVED="--allow-unmoved" in ARGS
def _opt(name,default):
    for a in ARGS:
        if a.startswith(name+"="): return a.split("=",1)[1]
    return default
MODE=_opt("--mode","stretch")                    # stretch (v3.1 behaviour) | anchored (v4)
AX=_opt("--anchor-x","low"); AY=_opt("--anchor-y","low")      # DIE frame: which die edge stays where it is
FACE_ANCHOR={}                                   # optional per DIE face override of the along-face anchor: --face-anchor=E:high,W:low
for _p in _opt("--face-anchor","").split(","):
    if ":" in _p: FACE_ANCHOR[_p.split(":")[0]]=_p.split(":")[1]
FT_NEAR=float(_opt("--ft-near","150"))          # ft_slot sites closer than this to a face follow that face's anchor, the rest spreads
FACE_TOL=float(_opt("--face-tol","30"))          # a landing pin / edge tap this close to a face is face-attached
assert MODE in("stretch","anchored","extend") and AX in("low","high") and AY in("low","high"),"bad --mode/--anchor-x/--anchor-y"
raw=open(base).read(); d=json.loads(raw)
KW={}   # output form: the base file's own text format when it is one of the known ones (S81-OUTLINE-FIT v3), else default json.dumps
for _kw in ({},{"separators":(",",":")},{"indent":1,"sort_keys":True},{"indent":1},{"sort_keys":True},{"indent":2,"sort_keys":True},{"indent":2}):
    if json.dumps(d,**_kw)==raw: KW=_kw; break
t=d["partition_types"][unit]; W,H=t["outline_um"]; W2,H2=round(round(W*fx/8.64)*8.64,2),round(round(H*fy/8.64)*8.64,2)   # outline on the 8.64 strap lattice
E=12.0
ORIENTS=sorted({p.get("orient","R0") for p in d.get("partitions",[]) if p.get("type")==unit}) or ["R0"]
if MODE in("anchored","extend"):
    for o in ORIENTS:
        if o not in("R0","MY","MX","R180"): print("GROW-REFUSE orientation",o,"not handled in anchored mode"); sys.exit(4)
    FLIPS={(o in("MY","R180"),o in("MX","R180")) for o in ORIENTS}
    if len(FLIPS)!=1:
        print("GROW-REFUSE instances of",unit,"have orientations",ORIENTS,"-> different type-frame anchors; anchored growth cannot fit both"); sys.exit(4)
    FLIPX,FLIPY=next(iter(FLIPS))
    AHX=(AX=="high")!=FLIPX; AHY=(AY=="high")!=FLIPY      # type-frame anchor edge is the HIGH one (x=W / y=H)
    TX=(W2-W) if AHX else 0.0; TY=(H2-H) if AHY else 0.0   # extend: everything keeps its distance to the anchor corner
    MFX="W" if AHX else "E"; MFY="S" if AHY else "N"       # the two moving faces
    DIE_OF={"E":"W" if FLIPX else "E","W":"E" if FLIPX else "W","N":"S" if FLIPY else "N","S":"N" if FLIPY else "S"}   # type face -> die face (own inverse)
def m(v,L,L2):
    if L2==L: return v
    if v<=E: return v
    if v>=L-E: return round(v+(L2-L),3)
    return round(v+(L2-L)*(v-E)/(L-2*E),3)
SITE=0.054; ROW=0.27
GX=[1.08,0.54,0.108,0.054]; GY=[1.08,0.54,0.27]           # points: cap at 1.08 (distinct points stay distinct when slope>=1)
CGX=[8.64,4.32,2.16]+GX; CGY=[8.64,4.32,2.16]+GY           # cores/outline/bands: also the die strap lattice
def onv(u,g): return abs(u-round(u/g)*g)<2e-3
def snap(old,new,grids,base):
    r=old-round(old/base)*base              # keep the old residue against the site (x) / row (y) grid exactly
    u=old-r
    for g in grids:
        if onv(u,g): return round(round((new-r)/g)*g+r,4)
    return round(round((new-r)/base)*base+r,4)
DENSE={'bit_sites_um','reach_fix_sinks','sink_sites_um','regs_um'}
def sx(v,dense=False): return snap(v,m(v,W,W2),GX if dense else CGX,SITE)
def sy(v,dense=False): return snap(v,m(v,H,H2),GY if dense else CGY,ROW)
mx,my=sx,sy
def wx(v): return snap(v,m(v,W,W2),CGY,ROW)      # x-ends of a N/S window: kept on the row residue as well (a multiple of the site)
mx_raw=lambda v:m(v,W,W2); my_raw=lambda v:m(v,H,H2)
PT={"bit_sites_um","local_taps_um","pin_um","pin_xy_um","regs_um","sites_um","tap_um","xy","xy_um","root","outs"}
STRETCH={"rect_um","band_tap_windows_um","tap_windows_um"}   # both corners mapped
KEEP={"tap_reserved_um","origin_rect_um","rects_um"}         # corner 0 mapped, size kept
cnt={}
def isn(v): return isinstance(v,(int,float)) and not isinstance(v,bool)
def num(l,n): return isinstance(l,list) and len(l)==n and all(isn(x) for x in l)
def pt(p,key=''):
    d=key in DENSE
    return [sx(p[0],d),sy(p[1],d)]+p[2:]


def rshift(v,s):
    """v+s rounded to the decimals v already carries (at least 4, at most 6): a 6-decimal base value must not lose digits, or the die-frame sum differs from the peer type that keeps them"""
    t=repr(float(v)); d=len(t.split(".")[1]) if "." in t and "e" not in t else 4
    return round(v+s,max(4,min(6,d)))
if MODE=="extend":
    def sx(v,dense=False): return rshift(v,TX)
    def sy(v,dense=False): return rshift(v,TY)
    def wx(v): return rshift(v,TX)
    mx,my=sx,sy
    mx_raw=lambda v:v+TX
    my_raw=lambda v:v+TY
DW,DH=W2-W,H2-H
def face_of(x,y,tol=1e9):
    d_={"W":x,"E":W-x,"S":y,"N":H-y}; f=min(d_,key=d_.get)
    return (f,d_[f]) if d_[f]<=tol else (None,d_[f])
def _anchor_high(tface):
    """type-frame along-face anchor of a TYPE face: True = distance to the type high edge of the along axis is kept"""
    dface=DIE_OF[tface]; a=FACE_ANCHOR.get(dface) or (AY if tface in("E","W") else AX)
    flip=FLIPY if tface in("E","W") else FLIPX
    return (a=="high")!=flip
def face_xy(f,x,y):
    """pure translation: normal coordinate follows the face, along coordinate follows the anchor"""
    if f in("E","W"): return [x+(DW if f=="E" else 0), y+(DH if _anchor_high(f) else 0)]
    return [x+(DW if _anchor_high(f) else 0), y+(DH if f=="N" else 0)]
def face_win(f,a,b):
    sft=(DH if f in("E","W") else DW) if _anchor_high(f) else 0
    return [rshift(a,sft),rshift(b,sft)]
FACECNT={}
def face_point(p,key,tol):
    f,dist=face_of(p[0],p[1],tol)
    if f is None: FACECNT["interior:"+key]=FACECNT.get("interior:"+key,0)+1; return None
    FACECNT[key+":"+f]=FACECNT.get(key+":"+f,0)+1
    q=face_xy(f,p[0],p[1]); return [round(q[0],4),round(q[1],4)]+p[2:]
def ext_xy(p,tol):
    f,dist=face_of(p[0],p[1],tol)
    if f is None: return [round(p[0]+TX,4),round(p[1]+TY,4)]+p[2:], False
    if f==MFX: x=p[0]+(DW if f=="E" else 0); y=p[1]+TY      # attached to a moving face: follows it
    elif f==MFY: y=p[1]+(DH if f=="N" else 0); x=p[0]+TX
    else: x=p[0]+TX; y=p[1]+TY
    return [round(x,4),round(y,4)]+p[2:], True
def ext_rect(r):
    x0,y0,x1,y1=r
    for f,dd in (("W",x0),("E",W-x1),("S",y0),("N",H-y1)):
        if dd<=E:
            if f==MFX: a=(DW if f=="E" else 0); b=TY
            elif f==MFY: b=(DH if f=="N" else 0); a=TX
            else: a=TX; b=TY
            return [round(x0+a,4),round(y0+b,4),round(x1+a,4),round(y1+b,4)]
    return [round(x0+TX,4),round(y0+TY,4),round(x1+TX,4),round(y1+TY,4)]
def face_rect(r):
    x0,y0,x1,y1=r
    for f,dd in (("W",x0),("E",W-x1),("S",y0),("N",H-y1)):
        if dd<=E:
            a=face_xy(f,x0,y0); b=face_xy(f,x1,y1)
            # corners translate together (depth preserved); along-face length kept
            sx_=a[0]-x0; sy_=a[1]-y0
            FACECNT["band_rect:"+f]=FACECNT.get("band_rect:"+f,0)+1
            return [round(x0+sx_,4),round(y0+sy_,4),round(x1+sx_,4),round(y1+sy_,4)]
    return None
def facepath(path,key):
    return (path.startswith("/clock/landing_contract/pins/") and key=="xy_um") or \
           (path.startswith("/clock/landing_contract/collector_local_sources/") and key in("xy_um","pin_xy_um")) or \
           (path.startswith("/clock/edge_clocks/") and key=="tap_um")
def bandrect(path,key): return key=="rect_um" and any(s_ in path for s_ in ("/bands/","/band_fixed_um/","/band/"))
def walk(o,key,path):
    if isinstance(o,dict):
        for k,v in list(o.items()):
            if k in("hard_cores","buses","ft_slots","contents","dead_inputs") and path=="": continue
            o[k]=walk(v,k,path+"/"+k)
        return o
    if isinstance(o,list):
        if o and num(o,len(o)) :
            if MODE=="extend":
                if len(o)==2 and facepath(path,key):
                    q,_=ext_xy(o,FACE_TOL); cnt["ext:"+key]=cnt.get("ext:"+key,0)+1; return q
                if len(o)==4 and bandrect(path,key): cnt["ext:band_rect"]=cnt.get("ext:band_rect",0)+1; return ext_rect(o)
            if MODE=="anchored":
                if len(o)==2 and facepath(path,key):
                    q=face_point(o,key,FACE_TOL)
                    if q is not None: cnt["face:"+key]=cnt.get("face:"+key,0)+1; return q
                if len(o)==4 and bandrect(path,key):
                    q=face_rect(o)
                    if q is not None: cnt["face:band_rect"]=cnt.get("face:band_rect",0)+1; return q
            if key in PT and len(o)==2: cnt[key]=cnt.get(key,0)+1; return pt(o,key)
            if key in STRETCH and len(o)==4: cnt[key]=cnt.get(key,0)+1; return [mx(o[0]),my(o[1]),mx(o[2]),my(o[3])]
            if key in KEEP and len(o)==4:
                cnt[key]=cnt.get(key,0)+1; a,b=mx(o[0]),my(o[1]); return [a,b,round(a+o[2]-o[0],3),round(b+o[3]-o[1],3)]
            if key=="sink_sites_um" and len(o)==3: cnt[key]=cnt.get(key,0)+1; return pt(o,key)
            return o
        if o and all(isinstance(x,list) and x and all(isn(y) for y in x) for x in o) and key in PT|{"reach_fix_sinks"}:
            cnt[key]=cnt.get(key,0)+len(o); return [pt(x,key) for x in o]
        return [walk(x,key,path) for x in o]
    return o

COORD_KEYS=PT|STRETCH|KEEP|{"window_um","in_window_um","out_window_um","origin_um","sink_sites_um","reach_fix_sinks","bit_sites_um","regs_um"}
SKIPPED=[]
def _coords(o,key=""):
    out=[]
    if isinstance(o,dict):
        for k,v in o.items():
            if k in ("lef","lib","contents"): continue
            out+=_coords(v,k)
    elif isinstance(o,list):
        if o and all(isn(x) for x in o):
            if key in COORD_KEYS: out.append((key,o))
        else:
            for v in o: out+=_coords(v,key)
    return out
def skipped(kind,entry,missing,keys=None):
    c=[x for x in _coords(entry) if keys is None or x[0] in keys]
    SKIPPED.append(c)
    print("GROW-SKIP %s type=%s name=%s missing=%s coordinates_left_unmoved=%d %s"%(kind,unit,entry.get("name") or entry.get("inst") or "?",missing,len(c),json.dumps(c[:3])[:200]))
# non-core clock etc.
for k in list(t):
    if k in("hard_cores","buses","ft_slots","contents","dead_inputs","outline_um"): continue
    t[k]=walk(t[k],k,"/"+k)
# bands: stretched rects inside dicts keyed rect_um were handled by walk (key rect_um)
for h in t.get("hard_cores",[]):
    if "outline_um" not in h or "origin_um" not in h: skipped("hard_core",h,"origin_um/outline_um"); continue
    w,hh=h["outline_um"]; o=h["origin_um"]
    if h.get("orient","R0") in("R90","R270","MXR90","MYR90"): w,hh=hh,w
    cx,cy=mx_raw(o[0]+w/2),my_raw(o[1]+hh/2); h["origin_um"]=[snap(o[0],cx-w/2,CGX,SITE),snap(o[1],cy-hh/2,CGY,ROW)]

def move_box(c):
    if "origin_um" not in c or "outline_um" not in c:
        if c.get("lef"): skipped("content_macro",c,"origin_um/outline_um")
        return
    w,hh=c["outline_um"]; o=c["origin_um"]
    if c.get("orient","R0") in("R90","R270","MXR90","MYR90"): w,hh=hh,w
    cx,cy=mx_raw(o[0]+w/2),my_raw(o[1]+hh/2); c["origin_um"]=[snap(o[0],cx-w/2,CGX,SITE),snap(o[1],cy-hh/2,CGY,ROW)]
for c in t.get("contents",[]) or []:
    move_box(c)
    for p in c.get("physical_parts",[]) or []: move_box(p)
for b in t.get("buses",[]):
    if not b.get("face"): skipped("bus",b,"face",{"window_um"}); continue
    if "window_um" not in b: skipped("bus",b,"window_um",set()); continue
    if MODE=="extend":
        sft=TY if b["face"] in("E","W") else TX; b["window_um"]=[rshift(b["window_um"][0],sft),rshift(b["window_um"][1],sft)]; continue
    if MODE=="anchored": b["window_um"]=face_win(b["face"],b["window_um"][0],b["window_um"][1]); continue
    ax=my if b.get("face") in ("E","W") else wx
    if b.get("face") and "window_um" in b: b["window_um"]=[ax(b["window_um"][0]),ax(b["window_um"][1])]
for s in t.get("ft_slots",[]):
    for side,kw in (("in","in_face"),("out","out_face")):
        if not s.get(kw) or (side+"_window_um") not in s: skipped("ft_slot",s,kw+"/"+side+"_window_um",{side+"_window_um"}); continue
        if MODE=="extend":
            sft=TY if s[kw] in("E","W") else TX; s[side+"_window_um"]=[rshift(s[side+"_window_um"][0],sft),rshift(s[side+"_window_um"][1],sft)]; continue
        if MODE=="anchored": s[side+"_window_um"]=face_win(s[kw],s[side+"_window_um"][0],s[side+"_window_um"][1]); continue
        ax=my if s[kw] in ("E","W") else wx
        s[side+"_window_um"]=[ax(s[side+"_window_um"][0]),ax(s[side+"_window_um"][1])]
    if "bit_sites_um" not in s: skipped("ft_slot",s,"bit_sites_um",set())
    if "regs_um" not in s: skipped("ft_slot",s,"regs_um",set())
    def ftpt(p,key):
        if MODE=="extend": return ext_xy(p,FT_NEAR)[0]
        if MODE=="anchored":
            q=face_point(p,"ft:"+key,FT_NEAR)
            if q is not None: return q
        return pt(p,key)
    if s.get("bit_sites_um"): s["bit_sites_um"]=[[ftpt(p,"bit_sites_um") for p in g] if (g and isinstance(g[0],list)) else ftpt(g,"bit_sites_um") for g in s["bit_sites_um"]]
    if s.get("regs_um"): s["regs_um"]=[ftpt(p,"regs_um") for p in s["regs_um"]]
# v5 (S81-START-PROVIDER 12-23, COORD: KV pv_v1n moved 393 taps by 760.32 um but clock.sink_bins_file stayed, 848 of 5169 sinks beyond the radius):
# a type with clock.sink_bins_file gets a shifted COPY of that file (new sha, written next to OUT_PLAN as <stem>.moved_<sha12>.json, the plan names it);
# only --mode=extend is a pure translation. Other modes, an unreadable file, or a type frame that is not a pure translation -> GROW-FAIL exit 3.
import os
def _bins_path(rel):
    cands=[rel] if os.path.isabs(rel) else []
    bd=os.path.dirname(os.path.abspath(base))
    if not os.path.isabs(rel):
        cands+=[os.path.join(bd,rel)]
        if "sink_bins/" in rel: cands+=[os.path.join(bd,"sink_bins",rel.split("sink_bins/",1)[1])]
        cands+=[rel]
    for c in cands:
        if os.path.isfile(c): return c
    return None
_ck=t.get("clock") or {}
if _ck.get("sink_bins_file"):
    _rel=_ck["sink_bins_file"]; _src=_bins_path(_rel)
    if MODE!="extend":
        print("GROW-SKIP sink_bins_file type=%s name=%s missing=extend-mode coordinates_left_unmoved=1 mode=%s"%(unit,_rel,MODE)); SKIPPED.append([("sink_bins_file",[0.0])])
    elif _src is None:
        print("GROW-SKIP sink_bins_file type=%s name=%s missing=readable-file coordinates_left_unmoved=1"%(unit,_rel)); SKIPPED.append([("sink_bins_file",[0.0])])
    elif TX or TY:
        _b=json.load(open(_src)); _b["bins"]=[[round(float(r[0])+TX,6),round(float(r[1])+TY,6)]+list(r[2:]) for r in _b["bins"]]
        _data=(json.dumps(_b,sort_keys=True,separators=(",",":"))+"\n").encode(); _sha=hashlib.sha256(_data).hexdigest()
        _name=os.path.splitext(os.path.basename(_rel))[0]+".moved_%s.json"%_sha[:12]
        open(os.path.join(os.path.dirname(os.path.abspath(out)),_name),"wb").write(_data); _ck["sink_bins_file"]=_name
        print("GROW-SINK-BINS %s -> %s sha256=%s shift=(%s,%s) bins=%d"%(_rel,_name,_sha,TX,TY,len(_b["bins"])))
    else: print("GROW-SINK-BINS %s unchanged (no translation)"%_rel)
t["outline_um"]=[W2,H2]
out_s=json.dumps(d,**KW); open(out,"w").write(out_s)
print(unit,[W,H],"->",[W2,H2],cnt,hashlib.sha256(out_s.encode()).hexdigest()[:12])

n_unmoved=sum(len(c) for c in SKIPPED)
print("GROW-SKIP-SUMMARY skipped_entries=%d unmoved_coordinate_lists=%d allow_unmoved=%s"%(len(SKIPPED),n_unmoved,ALLOW_UNMOVED))
if n_unmoved and not ALLOW_UNMOVED:
    print("GROW-FAIL: skipped entries still carry coordinates that were NOT moved (the v1 fault); plan written to %s anyway, do NOT bind it. Override with --allow-unmoved after reading the GROW-SKIP lines."%out); sys.exit(3)

if MODE in("anchored","extend"):
    print("GROW-%s orientations=%s die-anchor x=%s y=%s type-frame shift tx=%s ty=%s ft_near=%s face_tol=%s"%(MODE.upper(),ORIENTS,AX,AY,TX if MODE=="extend" else "-",TY if MODE=="extend" else "-",FT_NEAR,FACE_TOL))
    print("GROW-ORIGIN-SHIFT (die frame, joint plan): dx=%s dy=%s  (a high anchor means the block grows towards the low side: its origin moves by -growth)"%(-(DW) if AX=="high" else 0, -(DH) if AY=="high" else 0))
    print("GROW-FACE-COUNTS",json.dumps(FACECNT,sort_keys=True))
