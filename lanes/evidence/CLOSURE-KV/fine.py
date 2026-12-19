"""fine RUDY excess by region + congestion report histogram. args: geom.tsv congestion.rpt MAXL [bin]"""
import sys,collections,re
f=sys.argv[1]; rpt=sys.argv[2]; MAXL=int(sys.argv[3]); BIN=float(sys.argv[4]) if len(sys.argv)>4 else 5.76
CO=43.2
cells={}; macros={}; tracks={}; die=None; nets=[]; pins={}; obs={}
for ln in open(f,errors='replace'):
    t=ln.rstrip('\n').split('\t'); k=t[0]
    if k=='C':
        x0,y0,x1,y1=map(float,t[4:8]); cells[t[1]]=((x0+x1)/2,(y0+y1)/2,x0,y0,x1,y1,t[3],t[8] if len(t)>8 else '')
    elif k=='MC': macros[t[1]]=(float(t[2]),float(t[3]))
    elif k=='T': tracks[t[1]]=(t[2],float(t[3]))
    elif k=='D': die=list(map(float,t[1:5]))
    elif k=='P': pins[t[1]]=(float(t[6]),float(t[7]))
    elif k=='O': obs[t[1]]=set(x for x in t[2:] if x.startswith('M'))
    elif k=='N': nets.append(t[2:])
W,H=die[2],die[3]; nx=int(W/BIN)+1; ny=int(H/BIN)+1
def lay(d,lo,hi): return sum(1/p for l,(dd,p) in tracks.items() if dd==d and l[1:].isdigit() and lo<=int(l[1:])<=hi)
DER=0.75  # PG/track derate ESTIMATE
capH=[[lay('HORIZONTAL',2,MAXL)*DER]*ny for _ in range(nx)]
capV=[[lay('VERTICAL',2,MAXL)*DER]*ny for _ in range(nx)]
overm=set()
for i in macros:
    c=cells.get(i)
    if not c: continue
    ob=obs.get(c[6],set(['M1','M2','M3','M4','M5']))
    top=max([int(l[1:]) for l in ob if l[1:].isdigit()] or [5])
    for bx in range(int(c[2]/BIN),int(c[4]/BIN)+1):
        for by in range(int(c[3]/BIN),int(c[5]/BIN)+1):
            if bx<nx and by<ny:
                capH[bx][by]=lay('HORIZONTAL',top+1,MAXL)*DER; capV[bx][by]=lay('VERTICAL',top+1,MAXL)*DER; overm.add((bx,by))
def pos(p):
    p=p.split(':')[0]
    if p[0]=='i':
        if p[1:] in macros: return macros[p[1:]]
        c=cells.get(p[1:]); return (c[0],c[1]) if c else None
    if p[0]=='p': return pins.get(p[1:])
    return None
Hd=collections.Counter(); Vd=collections.Counter()
for pl in nets:
    pts=[q for q in (pos(p) for p in pl) if q]
    if len(pts)<2: continue
    xs=[q[0] for q in pts]; ys=[q[1] for q in pts]
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    bx0,bx1,by0,by1=int(x0/BIN),int(x1/BIN),int(y0/BIN),int(y1/BIN)
    nbx=bx1-bx0+1; nby=by1-by0+1
    if nbx*nby>20000: continue
    hh=((x1-x0)/nbx)/nby; vv=((y1-y0)/nby)/nbx
    for bx in range(bx0,bx1+1):
        for by in range(by0,by1+1):
            Hd[(bx,by)]+=hh; Vd[(bx,by)]+=vv
# excess in track-um per coarse bin
exH=collections.Counter(); exV=collections.Counter(); em=0; eo=0
for (bx,by),d in Hd.items():
    e=d/BIN-capH[bx][by]*BIN  # tracks demanded across bin minus tracks available
    if e>0:
        exH[(int(bx*BIN/CO),int(by*BIN/CO))]+=e
        if (bx,by) in overm: em+=e
        else: eo+=e
for (bx,by),d in Vd.items():
    e=d/BIN-capV[bx][by]*BIN
    if e>0:
        exV[(int(bx*BIN/CO),int(by*BIN/CO))]+=e
        if (bx,by) in overm: em+=e
        else: eo+=e
tH=sum(exH.values()); tV=sum(exV.values())
print("RUDY excess (track units, fine bin %.2f um, derate %.2f, M2..M%d): H %d V %d ; over-macro %d other %d"%(BIN,DER,MAXL,tH,tV,em,eo))
tot=collections.Counter()
for k,v in exH.items(): tot[k]+=v
for k,v in exV.items(): tot[k]+=v
T=tH+tV or 1
print("top coarse bins (x,y origin um): share of RUDY excess")
acc=0
for (bx,by),v in tot.most_common(25):
    acc+=v; print("  (%4d,%4d) H %6d V %6d  %.1f%% cum %.1f%%"%(bx*CO,by*CO,exH[(bx,by)],exV[(bx,by)],100*v/T,100*acc/T))
cnx=int(W/CO)+1; cny=int(H/CO)+1
print("RUDY excess map (digit = log-ish: 1:>0.1% 3:>1% 5:>3% 9:>10% of total)")
def dg(v):
    s=100*v/T
    return '.' if s<0.1 else '1' if s<0.3 else '2' if s<1 else '3' if s<2 else '5' if s<5 else '7' if s<10 else '9'
for by in range(cny-1,-1,-1): print("%5d %s"%(by*CO,''.join(dg(tot[(bx,by)]) for bx in range(cnx))))
# report histogram
rh=collections.Counter(); n=0; kind=None; cong=0; kc=collections.Counter()
try:
    for ln in open(rpt,errors='replace'):
        if ln.startswith('violation type'): kind=ln.split(':')[1].strip()[0]
        elif 'comment:' in ln:
            m=re.search(r'congestion:(\d+)',ln); cong=int(m.group(1)) if m else 0
        elif 'bbox' in ln:
            m=re.findall(r'-?\d+\.\d+',ln); x,y=float(m[0]),float(m[1])
            rh[(int(x/CO),int(y/CO))]+=cong; kc[kind]+=cong; n+=1
    RT=sum(rh.values()) or 1
    print("REPORT markers",n,"sum congestion",RT,dict(kc))
    for by in range(cny-1,-1,-1): print("%5d %s"%(by*CO,''.join(('.' if rh[(bx,by)]*100/RT<0.1 else '1' if rh[(bx,by)]*100/RT<0.3 else '2' if rh[(bx,by)]*100/RT<1 else '3' if rh[(bx,by)]*100/RT<2 else '5' if rh[(bx,by)]*100/RT<5 else '7' if rh[(bx,by)]*100/RT<10 else '9') for bx in range(cnx))))
    acc=0
    for (bx,by),v in rh.most_common(12):
        acc+=v; print("  rpt (%4d,%4d) %6d %.1f%% cum %.1f%%"%(bx*CO,by*CO,v,100*v/RT,100*acc/RT))
except FileNotFoundError: print("no report")
