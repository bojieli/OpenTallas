#!/usr/bin/env python3
# read-only: net name classes of overflow markers in a box + pins near it. usage: hot.py <gen/unit dir> x0 y0 x1 y1
import sys,re,glob,os,json,collections
K=sys.argv[1].rstrip('/');x0,y0,x1,y1=[float(v) for v in sys.argv[2:6]]
c=[x for x in glob.glob(K+'/run/reports/asap7/*/base/congestion-*.rpt') if re.search(r'congestion-\d+\.rpt$',x)]
rp=sorted(c,key=os.path.getmtime)[-1]
txt=open(rp,errors='replace').read()
mk=re.findall(r'violation type: (\w+) congestion\n\tsrcs: ([^\n]*)\n\tcomment: capacity:(\d+) usage:(\d+) congestion:(\d+)\n\tbbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\)',txt)
cl={'H':collections.Counter(),'V':collections.Counter()};ov={'H':0,'V':0};n=0
def norm(s):
    s=s.replace('\\','')
    s=re.sub(r'\[\d+\]','[#]',s); s=re.sub(r'\d+','#',s)
    return s[:70]
for typ,srcs,cap,use,o,a,b,c_,d in mk:
    x=(float(a)+float(c_))/2;y=(float(b)+float(d))/2
    if not(x0<=x<=x1 and y0<=y<=y1): continue
    n+=1;ov[typ[0]]+=int(o)
    for s in srcs.split():
        cl[typ[0]][norm(s.replace('net:',''))]+=1
print('BOX',x0,y0,x1,y1,'markers',n,'ovf',ov)
for t in 'HV':
    print(' ',t,'top net classes:');
    for k,v in cl[t].most_common(14): print('     ',v,k)
try:
    d=json.load(open(K+'/pins.json'))
    b=collections.Counter()
    for p in d:
        if (p.get('face') in ('W','E') and y0-20<=p['y']<=y1+20) or (p.get('face') in('N','S') and x0-20<=p['x']<=x1+20): b[(p['face'],p['bus'])]+=1
    print('  pins within box span (+-20um):',dict(b))
except Exception as e: print('pins ERR',e)
