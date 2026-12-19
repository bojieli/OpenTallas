import json
p=json.load(open('por.json'));pt=p['partition_types'];top=p['die']['outline_um'][1]
def box(q):
    x,y=q['origin_um'][:2];w,h=pt[q['type']]['outline_um'][:2]
    if q.get('orient','R0') in('R90','R270','MXR90','MYR90'):w,h=h,w
    return [x,y,x+w,y+h]
B={q['name']:box(q) for q in p['partitions']}
T={q['name']:q['type'] for q in p['partitions']}
rows=[]
for n,a in B.items():
    t=T[n]
    if not t.startswith('svc_'): continue
    ov=lambda b:b[0]<a[2]-1e-6 and a[0]<b[2]-1e-6
    up=[b[1]-a[3] for m,b in B.items() if m!=n and ov(b) and b[1]>=a[3]-1e-6]
    dn=[a[1]-b[3] for m,b in B.items() if m!=n and ov(b) and b[3]<=a[1]+1e-6]
    gu=min(up) if up else top-a[3]; gd=min(dn) if dn else a[1]
    lat=8.64
    rows.append((t.replace('svc_','').replace('dsdv_svc_',''),n,round(gu,2),round(gd,2),int(gu//lat)*lat))
for r in sorted(rows): print(*r)
