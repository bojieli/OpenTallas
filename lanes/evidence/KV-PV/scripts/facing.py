import re,sys,glob,os
K=sys.argv[1]; G=float(sys.argv[2]) if len(sys.argv)>2 else 40.0
M={}
for f in glob.glob(K+"/macros/**/*.lef",recursive=True):
    s=open(f).read()
    for m in re.finditer(r"^MACRO (\S+)\n(.*?)^END \1\b",s,re.S|re.M):
        b=m[2]; sz=re.search(r"SIZE ([\d.]+) BY ([\d.]+)",b); w,h=float(sz[1]),float(sz[2]); pins=[]
        for p in re.finditer(r"^\s*PIN (\S+)\n(.*?)^\s*END \1\s*$",b,re.S|re.M):
            if re.search(r"USE (POWER|GROUND)",p[2]): continue
            r=re.search(r"RECT\s+(?:MASK\s+\d+\s+)?([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)\s+([\d.-]+)",p[2])
            if r: pins.append(((float(r[1])+float(r[3]))/2,(float(r[2])+float(r[4]))/2))
        M[m[1]]=(w,h,pins)
# instance -> master from rtl
src="".join(open(f,errors="replace").read() for f in glob.glob(K+"/rtl/*bound.sv")+glob.glob(K+"/rtl/*part.sv"))
I=[]
for l in open(K+"/macro_place.tcl"):
    m=re.match(r"place_macro -macro_name \{(.+?)\} -location \{([\d.]+) ([\d.]+)\} -orientation (\S+)",l)
    if not m: continue
    n,x,y,o=m[1].replace("\\",""),float(m[2]),float(m[3]),m[4]
    base=n.split(".")[1]
    cand=[k for k in M if re.search(r"\b%s\b[^;(]*(#\s*\(.*?\)\s*)?\b%s\b"%(re.escape(k),re.escape(base)),src,re.S)]
    if "pdram" in n: cand=[k for k in M if k.startswith("ot_sram")]
    if not cand: cand=[k for k in M if (("pvg" in base and "pair" in k) or (base.endswith("_j") and "join" in k))]
    if not cand and "cland" in base:
        mm=re.search(r"(kv_cland_\w+)\s+(?:#\([^;]*?\)\s*)?%s\b"%re.escape(base),src)
        cand=[mm[1]] if mm and mm[1] in M else []
    if not cand: print("NOMASTER",n); continue
    w,h,pins=M[cand[0]]
    T=lambda p:(p[0],p[1]) if o=="R0" else (w-p[0],h-p[1]) if o=="R180" else (w-p[0],p[1]) if o=="MY" else (p[0],h-p[1])
    I.append((n.split("u_bound.")[1][:44],cand[0][:26],x,y,x+w,y+h,[(x+a,y+b) for a,b in map(T,pins)]))
def side(i,s,lo,hi):
    n,k,x0,y0,x1,y1,P=i; c=0
    for px,py in P:
        if s=="N" and y1-py<2 and lo<=px<=hi: c+=1
        if s=="S" and py-y0<2 and lo<=px<=hi: c+=1
        if s=="E" and x1-px<2 and lo<=py<=hi: c+=1
        if s=="W" and px-x0<2 and lo<=py<=hi: c+=1
    return c
out=[]
for a in I:
    for b in I:
        if a is b: continue
        ox=(max(a[2],b[2]),min(a[4],b[4])); oy=(max(a[3],b[3]),min(a[5],b[5]))
        if ox[1]>ox[0] and 0<=b[3]-a[5]<G: g=b[3]-a[5]; p,q=side(a,"N",*ox),side(b,"S",*ox); d="V"
        elif oy[1]>oy[0] and 0<=b[2]-a[4]<G: g=b[2]-a[4]; p,q=side(a,"E",*oy),side(b,"W",*oy); d="H"
        else: continue
        if p+q>100: out.append((-(p+q)/g,g,d,a[0],b[0],p,q,ox if d=="V" else oy))
for r in sorted(out): print("gap %.1f um %s %s | %s pins-in-span %d+%d span %.0f pins/um-of-gap %.0f"%(r[1],r[2],r[3],r[4],r[5],r[6],r[7][1]-r[7][0],-r[0]))
