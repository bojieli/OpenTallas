import sys,collections,re
f=sys.argv[1]; BIN=float(sys.argv[2]) if len(sys.argv)>2 else 43.2
MAXL=int(sys.argv[3]) if len(sys.argv)>3 else 11
cells={}; macros={}; tracks={}; die=None; nets=[]; pins={}
for ln in open(f,errors='replace'):
    t=ln.rstrip('\n').split('\t'); k=t[0]
    if k=='C':
        x0,y0,x1,y1=map(float,t[4:8]); cells[t[1]]=((x0+x1)/2,(y0+y1)/2,(x1-x0)*(y1-y0),t[3],t[8] if len(t)>8 else '',x0,y0,x1,y1)
    elif k=='MC': macros[t[1]]=(float(t[2]),float(t[3]))
    elif k=='T': tracks[t[1]]=(t[2],float(t[3]))
    elif k=='D': die=list(map(float,t[1:5]))
    elif k=='P': pins[t[1]]=(float(t[6]),float(t[7]),t[2])
    elif k=='N': nets.append(t[2:])
W,H=die[2],die[3]; nx=int(W/BIN)+1; ny=int(H/BIN)+1
print("die",die,"cells",len(cells),"nets",len(nets))
print("tracks",tracks)
for i in macros:
    c=cells.get(i)
    if c: print("MACRO",i,c[3],"bbox",round(c[5],1),round(c[6],1),round(c[7],1),round(c[8],1),c[4][:70])
def pos(p):
    p=p.split(':')[0]
    if p[0]=='i':
        if p[1:] in macros: return macros[p[1:]]
        c=cells.get(p[1:])
        return (c[0],c[1]) if c else None
    if p[0]=='p':
        q=pins.get(p[1:]); return (q[0],q[1]) if q else None
    return None
dens=collections.Counter(); bufd=collections.Counter(); nbuf=0
for i,c in cells.items():
    if i in macros: continue
    b=(int(c[0]/BIN),int(c[1]/BIN)); dens[b]+=c[2]
    if c[3].startswith('BUF') or c[3].startswith('HB'):
        bufd[b]+=c[2]; nbuf+=1
print("buffers",nbuf,"std area",round(sum(dens.values())),"buf area",round(sum(bufd.values())))
Hd=collections.Counter(); Vd=collections.Counter()
xc=collections.Counter(); yc=collections.Counter()
grp=collections.Counter(); grpn=collections.Counter()
hp_tot=0
def gname(pl):
    for p in pl:
        p=p.split(':')[0]
        if p[0]=='i':
            c=cells.get(p[1:])
            if c and c[4]:
                n=c[4]
                n=re.sub(r'\\?\[\d+\\?\]','[#]',n); n=re.sub(r'\d+','#',n)
                parts=n.split('/')
                s=parts[0] if len(parts)>1 else re.sub(r'_+#_*$','',n)
                return s[:60]
    return '?'
long_hist=collections.Counter()
for pl in nets:
    pts=[q for q in (pos(p) for p in pl) if q]
    if len(pts)<2: continue
    xs=[q[0] for q in pts]; ys=[q[1] for q in pts]
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    w=x1-x0; h=y1-y0; hp=w+h; hp_tot+=hp
    long_hist[min(int(hp/100),20)]+=1
    if hp>200:
        g=gname(pl); grp[g]+=hp; grpn[g]+=1
    bx0,bx1,by0,by1=int(x0/BIN),int(x1/BIN),int(y0/BIN),int(y1/BIN)
    nbx=bx1-bx0+1; nby=by1-by0+1
    hh=(w/nbx)/nby; vv=(h/nby)/nbx
    for bx in range(bx0,bx1+1):
        for by in range(by0,by1+1):
            Hd[(bx,by)]+=hh; Vd[(bx,by)]+=vv
    for cx in range(bx0+1,bx1+1): xc[cx]+=1
    for cy in range(by0+1,by1+1): yc[cy]+=1
print("HPWL total um",round(hp_tot),"nets by hpwl/100um",sorted(long_hist.items()))
def cap(d): return sum(1/p for l,(dd,p) in tracks.items() if dd==d and l[1:].isdigit() and 2<=int(l[1:])<=MAXL)
ch,cv=cap('HORIZONTAL'),cap('VERTICAL')
print("tracks/um H",round(ch,1),"V",round(cv,1),"(M2..M%d, no derate, no macro/PG blockage)"%MAXL)
print("X-CUTS (nets crossing / H tracks over full height):")
print(' '.join("%d:%.2f"%(cx*BIN,xc[cx]/(ch*H)) for cx in range(1,nx)))
print("Y-CUTS (nets crossing / V tracks over full width):")
print(' '.join("%d:%.2f"%(cy*BIN,yc[cy]/(cv*W)) for cy in range(1,ny)))
def show(title,D,c):
    print(title)
    vals=[]
    for by in range(ny-1,-1,-1):
        row=''
        for bx in range(nx):
            r=D[(bx,by)]/(c*BIN*BIN); vals.append(r)
            row+= '.' if r<0.2 else (str(min(9,int(r*5))) if r<2 else '#')
        print("%5d %s"%(by*BIN,row))
    vals.sort(); n=len(vals)
    print(" ratio p50 %.2f p90 %.2f p99 %.2f max %.2f; bins>1.0: %d of %d; >0.7: %d"%(vals[n//2],vals[int(n*.9)],vals[int(n*.99)],vals[-1],sum(v>1 for v in vals),n,sum(v>0.7 for v in vals)))
show("H demand/cap map (digit = ratio*5, so 5 = 1.0; # >= 2)",Hd,ch)
show("V demand/cap map",Vd,cv)
print("cell density map (digit=util*10)")
for by in range(ny-1,-1,-1):
    print("%5d %s"%(by*BIN,''.join('.' if dens[(bx,by)]/(BIN*BIN)<0.05 else str(min(9,int(dens[(bx,by)]/(BIN*BIN)*10))) for bx in range(nx))))
print("buffer-area share map (digit=buf util*10)")
for by in range(ny-1,-1,-1):
    print("%5d %s"%(by*BIN,''.join('.' if bufd[(bx,by)]/(BIN*BIN)<0.05 else str(min(9,int(bufd[(bx,by)]/(BIN*BIN)*10))) for bx in range(nx))))
print("TOP long-net groups (hpwl>200um): group, nets, total hpwl um")
for g,v in grp.most_common(45): print("  %-62s %7d %10d"%(g,grpn[g],v))
