import json,re,sys,collections
plan,rpt,typ=sys.argv[1:4]
p=json.load(open(plan));t=p['partition_types'][typ]
hc=[(h['origin_um'][0],h['origin_um'][1],h['origin_um'][0]+h['outline_um'][0],h['origin_um'][1]+h['outline_um'][1]) for h in t['hard_cores'] if h['module']=='ot_s81c_attn_hcore']
txt=open(rpt).read()
v=[(m.group(1),int(m.group(2)),float(m.group(3)),float(m.group(4))) for m in re.finditer(r'violation type: (\w+) congestion.*?congestion:(\d+)\s+bbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\)',txt,re.S)]
tot=sum(c for _,c,_,_ in v)
H=sum(c for d,c,_,_ in v if d=='Horizontal')
inb=collections.Counter();side=collections.Counter()
hh=0
for d,c,x,y in v:
    for a in hc:
        if a[0]-1<=x<=a[2]+1 and a[1]-1<=y<=a[3]+1:
            if d!='Horizontal': break
            hh+=c
            df=min(abs(x-a[0]),abs(x-a[2]));w='W' if abs(x-a[0])<abs(x-a[2]) else 'E'
            b='<=5' if df<=5 else '<=15' if df<=15 else '<=30' if df<=30 else '>30'
            inb[b]+=c;side[w]+=c
            break
print(typ,'total',tot,'H',H,'hcores',len(hc),'over-hcore H',hh,dict(inb),dict(side))
