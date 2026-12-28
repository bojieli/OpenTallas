#!/usr/bin/env python3
# COUNT 27 Dec (OWNER: report routing errors, timing errors and DRC errors separately). usage: three.py OUTDIR  (runs on the hub)
import csv,os,re,sys,json,gzip,time,glob,collections
csv.field_size_limit(10**8)
out=sys.argv[1];H=os.path.expanduser('~/coord/');L=H+'lanes/';C='/srv/opentallas-scratch2/claude/COUNT/simout/kids/'
sys.path[:0]=['/srv/opentallas-scratch2/claude/rt/current/tools/fleet','/srv/opentallas-scratch2/claude/rt/current/tools']
import signed_store as ss
DIES=('S81','HEAD','QC','KV')
T=[t for t in csv.DictReader([x for x in open(L+'STAGE1-TALLY.tsv') if x[0]!='#'],delimiter='\t') if t['die'] in DIES and t['stage1']=='yes']
EX={}
for l in open(L+'SIGNED-EXCLUDE.tsv'):
    f=l.rstrip('\n').split('\t')
    if l[0]!='#' and len(f)>2: EX[(f[0],f[1])]=f[2]
ACK={f[2] for f in (l.rstrip('\n').split('\t') for l in open(L+'COUNT-DROP-ACK.tsv') if l[0]!='#') if len(f)>3 and f[1].startswith('signed')}
def drc_only(r): return r.startswith('KNOWN DEFECT 12-2') and 'M1/V1' in r and not re.search(r'supply|logic|fault proven|timing|slack|CLOSURE',r,re.I)
def record(t):
    rid=t['record'];f=os.path.realpath(H+'signed-store/records/%s/%s.json.gz'%(rid[:2],rid))
    if not rid or not os.path.exists(f): return None
    b=json.loads(gzip.decompress(open(f,'rb').read()));return ss.unblob(b['signoff_json']) if b.get('signoff_json') else b
# M1/V1 results by db sha12: dirty (rule counts) / clean (all four 0, deck b418, control PASS)
dirty={};clean=set()
def r16(path,deck_new):
    if not os.path.exists(path): return
    for l in open(path,errors='ignore'):
        m=re.search(r'([0-9a-f]{12})?.*?R16 \S+ M1\.S\.2=(\d+) M1\.S\.4-5=(\d+) M1\.S\.6=(\d+) V1\.S\.4=(\d+) .*?control=(\w+)',l)
        if not m or m.group(6)!='PASS': continue
        s=m.group(1) if m.group(1) else None
        for x in re.findall(r'\b[0-9a-f]{12}\b',l.split('R16')[0]):
            s=x
        if not s: continue
        n=[int(m.group(i)) for i in (2,3,4,5)]
        if any(n): dirty[s]='M1.S.2=%d S.4-5=%d S.6=%d V1.S.4=%d'%tuple(n)
        elif deck_new: clean.add(s)
r16(C+'s6b.out',True);r16(C+'census_b418.tsv',True);r16(C+'dirty27_b418.tsv',True);r16(C+'rings8_b418.tsv',True)
for x,v in (('vsw','4706c42b7f6b'),('ve_s','580992877762'),('vs','e9eef03d5cc3'),('attn_hcore','414ad3fffad2'),('vn_a','9b74efd8a1ec'),('vn_b','189cf45e83c6'),('ve_m','f36d07ae911b'),('egg','c2057cfc39b0')):
    dirty.setdefault(v,'M1.S.6 own markers (SF-S81-CSLICE, deck 0ebd6f97eb95)')
for f in glob.glob(L+'evidence/DRC-FIX/m1v1*/*.tsv'):
    R=open(f,errors='ignore').read().split('\n');h=R[0].lstrip('# ').split('\t')
    for l in R[1:]:
        g=dict(zip(h,l.split('\t')));s=(g.get('db_sha256') or g.get('db_sha12') or '')[:12]
        if not re.fullmatch(r'[0-9a-f]{12}',s): continue
        bad={k:g[k] for k in ('M1.S.2','M1.S.4-5','M1.S.6','V1.S.4') if (g.get(k) or '').isdigit() and int(g[k])}
        if bad: dirty.setdefault(s,'b19f census '+' '.join('%s=%s'%kv for kv in bad.items()))
CORES={(r['die'],r['unit']):r['cores'] for r in json.load(open(C+'cores.json')) if r['cores']}
core_db={}
for r in json.load(open(C+'cores.json')): core_db.setdefault(r['unit'],r['sha'][:12])
rows=[]
for t in T:
    k=(t['die'],t['unit']);s=t['odb_sha256'][:12]
    v=t['drc_router']
    try: router='clean' if float(v)==0 else 'errors'
    except ValueError: router='unknown'
    if t['router_drc'] and t['router_drc']!='yes' and 'router DRC' in t['router_drc']: router='errors'
    why=''
    r=EX.get(k,'')
    if t['signed']=='yes': timing='pass'
    else:
        timing='not-shown'
        if not r or drc_only(r):
            o=record(t);vd=(o or {}).get('verdict')
            if t['unit'] in ACK and r and (o is None or vd in ('SIGNED','LOCAL_PASS_NEEDS_PARENT')):
                timing='pass';why='restored: signature removed for DRC markers only'+(' (record not in store; it was counted signed)' if o is None else '')
    text=' '.join((t['record_drc'],t['mdrc_recheck'],t['die_obligation'],EX.get(k,'')))
    if s in dirty: drc,dw='dirty',dirty[s]
    elif re.search(r'record DRC rule FAIL|merged deck FAIL|DRC FAILS|M1/V1 (DRC )?markers|M1/V1-dirty',' '.join((t['record_drc'],t['mdrc_recheck'],EX.get(k,'')))): drc,dw='dirty','recorded DRC failure'
    elif s in clean and t['signed']=='yes' and t['record_drc'] in('','yes') and t['mdrc_recheck'] in('','yes'):
        cs=CORES.get(k,[]);bad=[c for c in cs if core_db.get(c) in dirty];unk=[c for c in cs if core_db.get(c) not in clean]
        if bad: drc,dw='dirty','dirty core '+bad[0]
        elif unk: drc,dw='unknown','core not checked: '+unk[0]
        else: drc,dw='clean','M1/V1 four rules 0 (b418, control) + signed DRC'
    else: drc,dw='unknown','M1/V1 not checked at this db with deck b418' if s not in clean else 'M1/V1 clean; other DRC not proven'
    rows.append((t['die'],t['unit'],s,router,timing,drc,(why+'; ' if why else '')+dw))
os.makedirs(out,exist_ok=True)
with open(out+'/THREE-NUMBERS.tsv','w') as f:
    f.write('# COUNT %s: per routed unit. router = router DRC of the exported route; timing = timing pass, merged/M1/V1 DRC not counted against it; drc = all DRC incl. M1.S.2, S.4-5, S.6, V1.S.4 (unchecked = unknown)\n# die\tunit\tdb_sha12\trouter\ttiming\tdrc\tnote\n'%time.strftime('%Y-%m-%d %H:%M'))
    for r in rows: f.write('\t'.join(r)+'\n')
md=['# Three numbers per die (%s PST, COUNT)'%time.strftime('%Y-%m-%d %H:%M'),'','| die | routed (exported) | router clean | router errors | router unknown | timing pass | DRC clean | DRC errors | DRC unknown |','|---|---|---|---|---|---|---|---|---|']
tot=collections.Counter()
for d in DIES+('all',):
    R=[r for r in rows if d=='all' or r[0]==d];c=lambda i,v: sum(r[i]==v for r in R)
    md.append('| %s | %d | %d | %d | %d | %d | %d | %d | %d |'%(d,len(R),c(3,'clean'),c(3,'errors'),c(3,'unknown'),c(4,'pass'),c(5,'clean'),c(5,'dirty'),c(5,'unknown')))
rs=sum(r[6].startswith('restored') for r in rows);rn=sum(r[6].startswith('record timing') for r in rows)
md+=['','Timing pass includes %d blocks whose signature had been removed for DRC markers only and %d unsigned blocks whose sign-off record passes setup TT and hold FF with no logic or other exclusion. The rest means no passing record is shown (includes never timed).'%(rs,rn),'DRC counts cover own wiring; a parent with a hard core is clean only if the core is. V1.M1.EN.1 is not counted (not ruled).']
open(out+'/THREE-NUMBERS.md','w').write('\n'.join(md)+'\n');print('\n'.join(md))
