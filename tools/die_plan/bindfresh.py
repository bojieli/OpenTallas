"""SVC-HI bindfresh.py BOUND TREE [PLAN] : exit 0 only if the bind has no open bit (whole die: 0 unbound / 0 undriven; one-type bind: see scoped()) and EVERY as-built source that exists in TREE has TREE's current checksum (old elaborations bind without an error; PVSO 12-25)."""
import hashlib,json,os,re,sys
B,T=sys.argv[1],os.path.realpath(sys.argv[2]); bad=[]
r=json.load(open(B+'/bind_report.json')); pr=r.get('proof')
S81=r.get('die') in (None,'s81')                               # a bind that names no die is judged by the strict S81 rules
def find(o,k):
    if isinstance(o,dict):
        for a,v in o.items():
            if a==k: yield v
            yield from find(v,k)
    elif isinstance(o,list):
        for v in o: yield from find(v,k)
num=lambda v:len(v) if isinstance(v,(list,dict)) else v
def scoped():
    """COORD 12-25: a one-type bind (known from the bind's OWN records, never from the caller) stops on every open bit of the built types, on a neighbour's open end of a
    wire to them, and on every open bit it cannot attribute; open bits of types it did not build are listed and written to BOUND/bind_open_elsewhere.json."""
    rec=lambda f:json.load(open(B+'/'+f)); e=[]; po=r.get('probe_only'); pf=os.path.exists(B+'/BIND_PROBE_ONLY.json')
    if not pf and not po: return None                          # whole-die bind: the strict rule below
    try:
        p=rec('BIND_PROBE_ONLY.json'); em=set(p['emitted'])
        if not isinstance(po,dict) or any(p.get(k)!=po.get(k) for k in ('requested','emitted','skipped','of')): return ['SCOPE the two one-type records differ or one is missing']
        if not em or p['skipped']+len(em)!=p['of'] or set(p['requested'])!=em or not p['skipped']: return ['SCOPE record not that of a one-type bind']
        ab=[]                                                   # the bind's own record names the module (S81 s81p_TYPE, KV TYPE_part); its file must be listed there, exist and hold that module
        for t in sorted(em):
            m=(r['types'].get(t) or {}).get('module'); f='%s/rtl/%s.sv'%(B,m)
            if not isinstance(m,str) or not re.fullmatch(r'\w+',m) or m+'.sv' not in {os.path.basename(x) for x in r['files']} or not os.path.isfile(f) or not re.search(r'(?m)^\s*module\s+%s\b'%m,open(f,errors='replace').read()): ab.append(t)
        if ab: e.append('SCOPE no module written for %s'%ab)
        o=rec('bind_open_inputs.json'); L=r['lanes']; lat=rec('bind_latency.json')['buses']
        if o.get('schema')!='opentallas.bind_open_inputs.v1': return ['SCOPE schema of bind_open_inputs.json']
        pl=rec('provenance_bind.json')['provenance']['plan']; raw=open(pl if os.path.isabs(pl) else T+'/'+pl,'rb').read()
        if hashlib.sha256(raw).hexdigest()!=r['plan_sha256']: return ['SCOPE plan file changed since the bind']
        P=json.loads(raw)
        if (P.get('die') or {}).get('name')!=r.get('die'): return ['SCOPE die of the bind record %s is not the die of its plan'%r.get('die')]
        ty={q['name']:q['type'] for q in P['partitions']}; mine={q for q,t in ty.items() if t in em}
        if {ty.get(q) for q in mine}!=em: return ['SCOPE built type has no partition in the plan']
        ud=o['undriven']; nu=sum(len(x['bits']) for x in ud); pairs=L['unplanned_pairs']; up=sum(pairs.values())
        if any(x['n']!=len(x['bits']) for x in ud) or not nu==o['n_undriven']==pr['undriven']: e.append('OPEN %s undriven bits, only %s attributed to a type'%(pr['undriven'],nu))
        if up!=L['unplanned_bits'] or pr['unbound']!=pr['undriven']+up: e.append('OPEN %s unbound bits, only %s attributed'%(pr['unbound'],nu+up))
        if pr.get('multiply_bound'): e.append('OPEN %s multiply bound bits'%pr['multiply_bound'])
        if len(o['unjudged'])>=5000: e.append('OPEN list of inputs not judged is cut at 5000')
        near={}                                                 # partition -> lanes between it and a built partition
        for b in lat:
            for a,z in ((b['src'],b['dst']),(b['dst'],b['src'])):
                if a in mine and z not in mine: near.setdefault(z,[]).append(b)
        far={(x['module'],x['port']) for x in ud if x['absent'] and x['partition'] not in near and x['partition'] not in mine}      # ports open away from the built type too: a gap of the service itself, not our wire
        other=[]
        for x in ud:
            t,q=x['type'],x['partition']
            if ty.get(q)!=t: e.append('OPEN %s.%s: type %s and partition %s do not fit the plan'%(x['path'],x['port'],t,q)); continue
            if t in em: e.append('OPEN %s.%s %d bit(s) of the built type %s'%(x['path'],x['port'],x['n'],t)); continue
            if not x['absent']: e.append('OPEN %s %s.%s %d bit(s), partly driven port: a word may be forwarded from the built type'%('neighbour '+q if q in near else q,x['path'],x['port'],x['n'])); continue
            if q in near:                                       # neighbour: listed only if no wire reaches the port, the same port is open away from the built type too, and every lane to it is complete
                if (x['module'],x['port']) not in far: e.append('OPEN neighbour %s %s.%s %d bit(s), open only beside the built type'%(q,x['path'],x['port'],x['n'])); continue
                k=[b['lane'] for b in near[q] if b['width']!=b['planned_width'] or b['bound_stages']!=b['plan_cycles']]
                if k: e.append('OPEN neighbour %s %s.%s %d bit(s), lanes to it not complete %s'%(q,x['path'],x['port'],x['n'],k[:4])); continue
            other.append(dict(type=t,partition=q,pin=x['path']+'.'+x['port'],bits=x['n'],why='undriven',beside_built_type=q in near))
        for a,n in sorted(pairs.items()):
            s_,d_=a.split('->')
            if s_ in mine or d_ in mine: e.append('OPEN unplanned crossing %s %d bit(s) at the built type'%(a,n))
            elif s_ not in ty or d_ not in ty: e.append('OPEN unplanned crossing %s: partition not in the plan'%a)
            else: other.append(dict(type=ty[d_],partition=a,pin='crossing without a plan lane',bits=n,why='unbound',beside_built_type=False))
        for k in ('rule_cells','nested'):                       # not in the counts above: missing inputs of transport cells and inside leaf bodies
            for x in o[k]:
                w=json.dumps(x)
                if not isinstance(x,dict) or not (x.get('type') or x.get('partition')): e.append('OPEN %s entry without a type %s'%(k,w[:120]))
                elif x.get('type') in em or x.get('partition') in mine: e.append('OPEN %s of the built type %s'%(k,w[:160]))
        for k in ('unjudged','nested_unjudged'):
            m=[x for x in o[k] if isinstance(x,str) or x.get('type') in em or x.get('partition') in mine]
            if m: print('NOT JUDGED %s: %d, first %s'%(k,len(m),json.dumps(m[:3])[:300]))
        used={b['lane'] for b in lat}; un=[]
        pt={q['id']:[q[z]['part'] for z in ('src','dst') if isinstance(q.get(z),dict)] for q in P['ports']}
        for l in P['lanes']:
            if l['id'] in used: continue
            x=(l['id'],); ends=sorted({v for q in l['ports'] for v in pt[q]})
            if any(v in mine for v in ends): un.append((x[0],ends))
        dead=[u for u in un if any(y['partition'] in u[1] for y in other)]
        if un: print('PLAN LANES of the built type that carry nothing',len(un),un[:4])
        if dead: e.append('OPEN neighbour has an open port and a planned lane that carries nothing %s'%dead[:3])
        c={}
        for x in other: c.setdefault(x['type'],[0,[]]); c[x['type']][0]+=x['bits']; c[x['type']][1].append(x['pin'])
        print('ONE-TYPE BIND built',sorted(em),'partitions',sorted(mine),'| open bits on types NOT built',sum(v[0] for v in c.values()),'on',len(c),'types (listed, not stopped)')
        for t in sorted(c): print('  ELSEWHERE',t,c[t][0],c[t][1][:3])
        json.dump(dict(schema='opentallas.bind_open_elsewhere.v1',built=sorted(em),plan_sha256=r['plan_sha256'],note='open bits on types this one-type bind did not build; still open items of the die',
                       bits=sum(v[0] for v in c.values()),entries=other,stops=e),open(B+'/bind_open_elsewhere.json','w'),indent=1)
        return e
    except Exception as x: return ['SCOPE record missing or unreadable: %s %s'%(type(x).__name__,str(x)[:160])]
sc=scoped()
if sc is None:
    for k in ('unbound','undriven'):
        v=[num(x) for x in find(pr,k)]; print(k,v)
        if not v or any(v): bad.append(k)
else: print('unbound',pr.get('unbound'),'undriven',pr.get('undriven'),'(whole die)'); bad+=sc
n=0; svc=[]; miss=[]; out=[]
def walk(o):
    if isinstance(o,dict):
        p=o.get('path') or o.get('file'); h=o.get('sha256') or o.get('sha')
        if isinstance(p,str) and isinstance(h,str): yield p,h
        for a,v in o.items():
            if isinstance(v,str) and len(v)==64 and '.' in a: yield a,v
            else: yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
for p,h in set(walk(json.load(open(B+'/asbuilt_sources.json')))):
    q=p if os.path.isabs(p) else T+'/'+p
    if os.path.isabs(p) and not p.startswith(T+'/'):      # recorded in another tree: judge by TREE's own copy of the same relative path
        for m in ('/rtl/','/physical/','/s81_svc_r5_hi4_sources/','/s81_svc_r8_j8_sources/','/results/'):
            if m in p and os.path.isfile(T+m+p.split(m,1)[1]): q=T+m+p.split(m,1)[1]; break
        else: out.append(p)
    if not os.path.isfile(q): miss.append(p); continue
    n+=1; ok=hashlib.sha256(open(q,'rb').read()).hexdigest()==h
    if os.path.basename(p)=='dsdv_svc_sx.sv': svc.append((q,ok))
    if not ok: bad.append('OLD '+p)
print('sources compared',n,'not found',len(miss),miss[:3],'outside the tree',len(out),out[:2],'dsdv_svc_sx.sv',svc)
if S81 and not svc: bad.append('dsdv_svc_sx.sv not listed')      # this source exists only in S81's service block
if not n: bad.append('no source compared')
if len(sys.argv)>3:      # lane cycles of the released PLAN against what was bound
    raw=open(sys.argv[3],'rb').read(); sh=hashlib.sha256(raw).hexdigest(); L=json.loads(raw)['latency']['lanes']; U=json.load(open(B+'/bind_latency.json'))['buses']
    d=[(u['lane'],u.get('plan_cycles'),u.get('bound_stages'),L.get(u['lane'],{}).get('cycles')) for u in U]
    if sc is not None:                                      # one-type bind: the crossings without a plan lane were judged above by their ends, they have no released cycles
        up=[u for u in U if '%s->%s'%(u['src'],u['dst']) in r['lanes']['unplanned_pairs'] and u['lane'] not in L]; print('crossings without a plan lane, judged above',len(up))
        d=[(u['lane'],u.get('plan_cycles'),u.get('bound_stages'),L.get(u['lane'],{}).get('cycles')) for u in U if u not in up]
    if not S81:                                             # reset lines of the other dies: one bit, no lane number and so no released cycles. Known by their source pin, and all of them or none:
        spine=(r.get('lanes') or {}).get('reset_spine_bits') or {}; g={}      # their number per pin must be the one the bind counted on its reset spine. Planned (at the bind) must equal bound.
        for i,u in enumerate(U):
            b=u.get('source_bits') or []
            if u['lane'] is None and u.get('width')==1 and len(b)==1 and b[0][0]=='leaf' and '.'.join(b[0][1:3]) in spine: g.setdefault('.'.join(b[0][1:3]),[]).append(i)
        rs={i for k,v in g.items() if len(v)==spine[k] and len({(U[i]['dst'],U[i].get('bus_in')) for i in v})==len(v) for i in v}
        late=[(U[i]['dst'],U[i].get('plan_cycles'),U[i].get('bound_stages')) for i in sorted(rs) if type(U[i].get('plan_cycles')) is not int or U[i]['plan_cycles']!=U[i].get('bound_stages')]
        print('reset lines without a lane number',len(rs),{k:len(v) for k,v in g.items()},'planned and bound differ',len(late),late[:4])
        if late: bad.append('RESET LINES %d'%len(late))
        d=[(u['lane'],u.get('plan_cycles'),u.get('bound_stages'),L.get(u['lane'],{}).get('cycles')) for i,u in enumerate(U) if i not in rs and not (sc is not None and u in up)]
    x=[q for q in d if not q[1]==q[2]==q[3]]; mi=sorted(set(L)-{q[0] for q in d})
    print('lanes compared',len(d),'different (lane, plan at bind, bound, released)',len(x),x[:8],'in plan only',len(mi),mi[:5],'plan sha equal',r.get('plan_sha256')==sh)
    print('rsv__svc_0__svc_1',[q[1:] for q in d if q[0]=='rsv__svc_0__svc_1'])
    if x or not d: bad.append('LANES %d'%len(x))
    if r.get('plan_sha256')!=sh: bad.append('PLAN sha')
def columns():
    """XGO-FRAME 12-26 (COORD): a column whose frame takes parts of one x word on different edges.  It stops the bind made for that column (one-type bind); in a
    whole-die bind it is a warning, the column itself meets the stop at bind.py kit-rtl.  Plan as in the call, else the bind's own (relative = in TREE)."""
    whole=sc is None
    em=[t for t in ((r.get('probe_only') or {}).get('emitted') or []) if not whole] or (list(r.get('types') or []) if whole else [])
    em=[t for t in em if str(t).startswith('col_h')]
    if not em: return []
    try:
        pl=sys.argv[3] if len(sys.argv)>3 else json.load(open(B+'/provenance_bind.json'))['provenance']['plan']
        P=json.load(open(pl if len(sys.argv)>3 or os.path.isabs(pl) else T+'/'+pl))
        sys.path.insert(0,os.path.dirname(os.path.realpath(__file__))); import xgo_frame_check as X
        e=X.build_gate(P,T,[t for t in P['partition_types'] if any(t==x or x.startswith(t+'__') for x in em)] or em)
    except Exception as x: e=['XGO-FRAME columns not judged: %s %s'%(type(x).__name__,str(x)[:160])]
    if whole and e:
        print('BIND_FRESH WARN %d column finding(s), no stop for other types: %s'%(len(e),e[:4])); return []
    return e
bad+=columns()
print('BIND_FRESH OK' if not bad else 'BIND_FRESH FAIL %d: %s'%(len(bad),bad[:12])); sys.exit(bool(bad))
