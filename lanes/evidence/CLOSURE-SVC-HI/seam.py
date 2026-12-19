#!/usr/bin/env python3
# seam windows of the svc_hi split pairs in the plan, in each piece's type frame, vs hard cores near the cut face
import json,sys
p=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-svchi/plan.json'))
parts={r['name']:r for r in p['partitions']};TT=p['partition_types']
def ty(part,ydie):
    r=parts[part];H=TT[r['type']]['outline_um'][1]
    fy=r.get('orient','R0') in('MX','R180')
    y=ydie-r['origin_um'][1]
    return H-y if fy else y
def facex(part):
    # which type-frame face is the seam on: return x of the shared edge in type frame for E/W seam
    return None
pairs=[('svc_5','svc_5_rs'),('svc_11','svc_11_rs'),('svc_9_att','svc_9'),('svc_13_att','svc_13'),('svc_1','svc_1_rs'),('svc_7','svc_7_rs'),('svc_15','svc_15_rs'),('svc_3_att','svc_3')]
want=sys.argv[2:]
for a,b in pairs:
    ps=[q for q in p['ports'] if {q['src']['part'],q['dst']['part']}=={a,b}]
    if not ps: print('==',a,b,'no ports'); continue
    ra,rb=parts[a],parts[b]
    print('==',a,ra['type'][4:],ra['origin_um'],ra.get('orient'),TT[ra['type']]['outline_um'],'|',b,rb['type'][4:],rb['origin_um'],rb.get('orient'),TT[rb['type']]['outline_um'],'ports',len(ps),'bits',sum(q['width'] for q in ps))
    for q in sorted(ps,key=lambda q:q['window_um'][0]):
        w=q['window_um'];L=w[1]-w[0]
        ya=sorted((ty(a,w[0]),ty(a,w[1])))
        print(f"   {q['id'][:34]:34s} face {q.get('face')} {q['src']['part']}.{q['src']['bus']} -> {q['dst']['part']}.{q['dst']['bus']} w={q['width']:5d} die[{w[0]:9.2f},{w[1]:9.2f}] len {L:7.1f} {q['width']/L:5.2f}/um  {a}-frame y[{ya[0]:7.1f},{ya[1]:7.1f}] {q.get('layers')} {'SEG' if q.get('segments') else ''}")
    lo=max(ra['origin_um'][1],rb['origin_um'][1]);hi=min(ra['origin_um'][1]+TT[ra['type']]['outline_um'][1],rb['origin_um'][1]+TT[rb['type']]['outline_um'][1])
    used=sum(q['window_um'][1]-q['window_um'][0] for q in ps)
    print(f"   shared span die y[{lo:.2f},{hi:.2f}] = {hi-lo:.1f} um; windows use {used:.1f} um; uniform density would be {sum(q['width'] for q in ps)/(hi-lo):.2f}/um")
