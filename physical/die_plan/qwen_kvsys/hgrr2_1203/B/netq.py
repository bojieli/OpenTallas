"""netlist queries on a dump.tcl dump of a placed DB (KV-HGRR2 part B anchors)"""
import gzip, os, pickle, re, sys, collections
def load(t):
    base=os.environ.get('OT_NETQ_DIR','.')   # holds data/<tag>/{inst,net}.tsv.gz (dump.tcl output, gzipped) and an/
    p=f'{base}/an/{t}.pkl'
    try: return pickle.load(open(p,'rb'))
    except FileNotFoundError: pass
    inst={}
    for ln in gzip.open(f'{base}/data/{t}/inst.tsv.gz','rt'):
        n,m,x,y=ln.rstrip('\n').split('\t'); inst[n.replace('\\','')]=(m,float(x),float(y))
    drv=collections.defaultdict(list); lod=collections.defaultdict(list)  # inst -> [(pin, [(inst,pin)])]
    for ln in gzip.open(f'{base}/data/{t}/net.tsv.gz','rt'):
        d,l=ln.rstrip('\n').split('\t') if '\t' in ln else (ln,'')
        D=[tuple(s.replace('\\','').rsplit(' ',1)) for s in d.split(',') if s]
        L=[tuple(s.replace('\\','').rsplit(' ',1)) for s in l.split(',') if s]
        for di,dp in D:
            drv[di].append((dp,L))
        for li,lp in L:
            lod[li].append((lp,D))
    G=(inst,dict(drv),dict(lod))
    pickle.dump(G,open(p,'wb'),protocol=4)
    return G
def isend(inst,n):
    if n=='PIN': return True
    m=inst.get(n,('?',0,0))[0]
    return 'DFF' in m or not m.endswith(('_R','_L','_SL','_SRAM'))
def cone(G,start,back,maxn=4000):
    inst,drv,lod=G
    tab=lod if back else drv
    seen={start}; q=[(start,0)]; ends=[]
    first=True
    while q:
        n,d=q.pop()
        for pin,others in tab.get(n,[]):
            if n==start and back and re.match(r'(CLK|RESETN|SETN)$',pin): continue
            for o,op in others:
                if o=='PIN': ends.append(('PIN '+op,op,d)); continue
                if o in seen: continue
                seen.add(o)
                if isend(inst,o): ends.append((o,op,d))
                elif len(seen)<maxn: q.append((o,d+1))
    return ends
def find(G,rx): 
    r=re.compile(rx); return [n for n in G[0] if r.search(n)]
def xy(G,n): m=G[0][n]; return (m[1],m[2])
def cen(pts):
    if not pts: return None
    xs=sorted(p[0] for p in pts); ys=sorted(p[1] for p in pts); k=len(pts)//2
    return (round(xs[k]),round(ys[k]))
def summ(G,ends,top=8):
    c=collections.defaultdict(list)
    for o,op,d in ends:
        if o.startswith('PIN'): c['PIN'].append((0,0)); continue
        k=re.sub(r'\[\d+\]','[]',re.sub(r'\$_\w+$','',o))
        if 'DFF' not in G[0][o][0]: k+=':'+re.sub(r'\[\d+\]','[]',op)
        c[k].append(xy(G,o))
    return sorted(((len(v),k[-75:],cen(v)) for k,v in c.items()),reverse=True)[:top]
