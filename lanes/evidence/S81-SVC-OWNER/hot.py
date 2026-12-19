import json,re,sys,collections
rpt,typ=sys.argv[1],sys.argv[2]
p=json.load(open('por.json'));t=p['partition_types'][typ]
W,H=t['outline_um']
macros=[]
for h in t['hard_cores']:
    x,y=h['origin_um'];w,hh=h['outline_um'];macros.append((x,y,x+w,y+hh,h['module']))
for k in ('hard',):
    pass
txt=open(rpt).read()
v=[]
for m in re.finditer(r'violation type: (\w+) congestion.*?congestion:(\d+)\s+bbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\)',txt,re.S):
    v.append((m.group(1),int(m.group(2)),float(m.group(3)),float(m.group(4))))
tot=sum(c for _,c,_,_ in v)
CH=20.0
cls=collections.Counter();mod=collections.Counter()
for d,c,x,y in v:
    inside=[m for m in macros if m[0]<=x<=m[2] and m[1]<=y<=m[3]]
    if inside: cls['over-macro']+=c; mod[inside[0][4]]+=c
    elif any(m[0]-CH<=x<=m[2]+CH and m[1]-CH<=y<=m[3]+CH for m in macros): cls['channel(<20um of macro)']+=c
    else: cls['open']+=c
print('violations',len(v),'total',tot,'type',typ,'outline',W,H,'macros',len(macros))
for k,c in cls.items(): print(k,c,round(100*c/tot,1))
print('over-macro by module',mod.most_common(4))
bins=collections.Counter()
for d,c,x,y in v: bins[(int(x//43),int(y//43))]+=c
top=bins.most_common(12);print('bins',len(bins),'top12 share',round(100*sum(c for _,c in top)/tot,1),top[:4])
dirs=collections.Counter()
for d,c,x,y in v: dirs[d]+=c
print(dict(dirs))
