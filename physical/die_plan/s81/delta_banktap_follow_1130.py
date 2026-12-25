#!/usr/bin/env python3
"""S81-OWN-SEQHOST 11-30, class C-BANKTAP-INDEX: delta row on S81 FormG2 (plan 1875caac14b7).

The C-ISTATION-ORDER rows reversed the core-launched internal_stations chains (launch-first), which renumbers where
u_ist_<bus>_<k> sits; reset.bank_taps still named the old index, so tap -> station reset legs reached 848 um.  Each sink
k of a reversed row becomes n-1-k: same sites, same taps, 0 cycles, 0 flops.  seqhost__t1 10 legs > 405 um -> 0 (max 320),
gunit__t1 2 -> 0 (max 195).  eng__t1 is not in this row: swapping leaves 2 legs > 405 um there (its tap choice, not its
index).  Validated 11-30 on epyc8: apply_ops 0 stale, scoped strict bind 0 errors, kit_topology_dry 2/2, RTL diff = reset only.

usage: delta_banktap_follow_1130.py PLAN OPS_OUT [NEWPLAN_OUT]     then apply_ops.py PLAN OPS_OUT NEWPLAN
Reversed rows are listed in REV; run only on a plan whose rows are already launch-first."""
import json,re,sys,copy,hashlib
b=open(sys.argv[1],'rb').read();d=json.loads(b)
REV={'seqhost__t1':['sid_o0','unit_o1','xtier_o1','unit_o2','unit_o3','unit_o7','unit_o8','vid_o0'],'gunit__t1':['flt_o0']}
ops=[]
for tn,rev in REV.items():
    pt=d['partition_types'][tn];st={};n={}
    for e in pt['internal_stations']:
        c=str(e.get('conn',''))
        if c.startswith('bus:'):
            n[c[4:]]=len(e['regs_um'])
            for k,r in enumerate(e['regs_um']):st[f"u_ist_{c[4:]}_{k}"]=r
    T=pt['clock']['taps'];rows=pt['reset']['bank_taps'];new=copy.deepcopy(rows)
    for r in new:
        out=[]
        for s in r['sinks']:
            m=re.match(r'u_ist_(\w+?)_(\d+)$',s)
            if m and m.group(1) in rev:s=f"u_ist_{m.group(1)}_{n[m.group(1)]-1-int(m.group(2))}"
            out.append(s)
        r['sinks']=sorted(out)
    assert sorted(s for r in rows for s in r['sinks'])==sorted(s for r in new for s in r['sinks'])
    for nm,rr in (('before',rows),('after',new)):
        l=sorted((round(abs(T[r['tap']]['xy'][0]-st[s][0])+abs(T[r['tap']]['xy'][1]-st[s][1]),1) for r in rr for s in r['sinks'] if s in st),reverse=True)
        print(tn,nm,'legs',len(l),'max',l[0],'>405',sum(x>405 for x in l))
    ops.append({"op":"replace","path":f"/partition_types/{tn}/reset/bank_taps","old":rows,"value":new})
    pt['reset']['bank_taps']=new
json.dump({"row":"S81-OWN-SEQHOST-banktap-follow","class":"C-BANKTAP-INDEX","base_plan_sha256":hashlib.sha256(b).hexdigest(),"cycles":0,"ops":ops},open(sys.argv[2],'w'),indent=1)
if len(sys.argv)>3: json.dump(d,open(sys.argv[3],'w'))
