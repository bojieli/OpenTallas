import json,sys,collections
T='/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/tree_closegate_1130/tools/die_plan'; sys.path.insert(0,T); sys.path.insert(0,T+'/..')
import count_align_bind as CAB
P='/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/tree_closegate_1130/physical/die_plan/qwen_kvsys/plan_of_record/plan_C2_LOCKUP_CLOSEGATE.json'
plan=json.load(open(P))
import os; os.chdir('/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/tree_closegate_1130')
res={}
for v in sys.argv[1:]:
    ca=json.load(open(f'/srv/opentallas-scratch2/claude/KV-DIE-1201/ca_{v}/count_align_bind.json'))
    print(v,'keys',list(ca)[:14],'parts',bool(ca.get('parts')),'ports',len(ca['ports']),'max depth',max(c['depth'] for c in ca['ports'].values()),'max lat',max(c.get('sched_lat',0) for c in ca['ports'].values()))
    sc=json.load(open('physical/die_plan/qwen_kvsys/plan_of_record/sidecar_a5t9_g6_static_io_pc_pv_1126.json'))['count_aligned']
    import clock_landings as CL
    ids={p['id'] for p in plan['ports']}
    print(' ports: F',len(ca['ports']),'sidecar',len(sc['ports']),'F not in plan',len(set(ca['ports'])-ids),'sidecar not in F',len(set(sc['ports'])-set(ca['ports'])),'F not in sidecar',len(set(ca['ports'])-set(sc['ports'])),'sample',sorted(set(ca['ports'])-set(sc['ports']))[:6])
    print(' sidecar start_tree',sc.get('start_tree'),'F regions',len(ca['regions']),'root',ca['root'],'sidecar root',sc['root'])
    fr=[p for p in ca['ports'] if sc['ports'].get(p,{}).get('freg')]
    print(' freg ports',len(fr),fr[:6])
    CL.check_ca_freg_declared=lambda *a,**k: None   # analysis only: strap names and widths do not depend on the freg declaration
    ca['ports']={k:v for k,v in ca['ports'].items() if k in sc['ports']}
    ch=sum(int(ca['ports'][p]['depth'])!=int(sc['ports'][p]['depth']) for p in ca['ports']); kk=sum(int(ca['ports'][p]['K'])!=int(sc['ports'][p]['K']) for p in ca['ports']); lat=__import__('collections').Counter(int(ca['ports'][p].get('sched_lat',0))-int(sc['ports'][p].get('sched_lat',0))+int(sc['ports'][p].get('freg',0)) for p in ca['ports']); print(' RESTRICTED to sidecar ports',len(ca['ports']),'depth differs',ch,'K differs',kk,'sched_lat delta hist',dict(lat))
    st=CAB.strap_ties(ca,plan)
    bad=collections.defaultdict(list); need=0
    for tn,t in st['types'].items():
        have={x['name']:int(x['width']) for x in plan['partition_types'][tn].get('count_straps',[])}
        for pin,w in t['straps'].items():
            need+=1
            if pin not in have: bad[tn].append(('MISSING',pin,w))
            elif have[pin]<int(w): bad[tn].append(('NARROW',pin,have[pin],w))
    extra=collections.Counter()
    for tn,t in st['types'].items():
        have={x['name'] for x in plan['partition_types'][tn].get('count_straps',[])}
        for pin in have-set(t['straps']): extra[pin.split('_k_')[0]]+=1
    print(' landed types',len(st['types']),'strap pins needed',need,'types lacking/narrow',len(bad),'built pins unused by this bind',dict(extra))
    for tn,l in list(bad.items())[:20]: print('  ',tn,len(l),l[:4])
    res[v]=dict(bad=dict(bad),types=len(st['types']),need=need)
json.dump(res,open('/tmp/kvint4_strapchk.json','w'),indent=1)
