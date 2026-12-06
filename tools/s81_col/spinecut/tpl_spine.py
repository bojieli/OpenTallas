import re,json,collections
exec(open('trace.py').read().replace("sys.argv[1] if len(sys.argv)>1 else '.'","'.'"))
mem={}
for t,f in (('BFTILE','ecut_bf13.json'),('ETILE10','ecut_10.json'),('ETILE11','ecut_11.json'),('ETILE12','ecut_12.json'),('ETILE14','ecut_14.json')):
    for n in json.load(open(f))['members']: mem.setdefault(n,[]).append(t)
dup=[n for n,v in mem.items() if len(v)>1]
spine=[n for n in insts if n not in mem]
mods=collections.Counter(insts[n]['mod'] for n in spine)
hard=[n for n in spine if not is_relay(n)]
print('instances',len(insts),'tile-member',len(mem),'in two tiles',len(dup),'spine',len(spine))
print('spine hard cores',sorted(hard)); print('spine relay modules',dict(mods.most_common(12)))
json.dump(dict(plan_netlist='REDESIGN-COL bftile/asbuilt/rtl/col_h9_r2__t1__clce45cab5__pvfd79e8b6_bound.sv',spine=sorted(spine),overlap=dup,tiles={t:sorted(n for n,v in mem.items() if t in v) for t in ('BFTILE','ETILE10','ETILE11','ETILE12','ETILE14')}),open('spine_members.json','w'),indent=1)
