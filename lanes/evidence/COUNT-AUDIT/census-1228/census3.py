# COUNT 27 Dec (COORD): M1.S.6 census of every SIGNED record with deck b418059d58de + planted control. runs on intel2; resumable.
import csv,json,os,gzip,sys,re,glob,shlex,subprocess,collections,concurrent.futures as cf
csv.field_size_limit(10**8)
H=os.path.expanduser('~/coord/');D='/srv/opentallas-scratch2/claude/COUNT/simout/kids/';W='/srv/opentallas-scratch2/claude/COUNT-s6c'
sys.path.insert(0,'/srv/opentallas-scratch2/claude/rt/current/tools/fleet');sys.path.insert(0,'/srv/opentallas-scratch2/claude/rt/current/tools')
import signed_store as ss
OUT=D+'census_b418.tsv';HOSTS=['epyc7','epyc13','epyc10','epyc8','epyc14','epyc9','intel3','intel2']
done=set()
if os.path.exists(OUT): done={l.split('\t')[2] for l in open(OUT) if 'control=PASS' in l}
for l in open(D+'s6b.py'):
    pass
# closest to clean first: DRC unknown in the three-number table; timing pass + router clean, then router clean, then the rest
TN={(f[0],f[1]):f for f in (l.rstrip('\n').split('\t') for l in open(H+'lanes/THREE-NUMBERS.tsv') if l[0]!='#')}
T=[t for t in csv.DictReader([x for x in open(H+'lanes/STAGE1-TALLY.tsv') if x[0]!='#'],delimiter='\t') if TN.get((t['die'],t['unit']),[0]*6)[5]=='unknown' and t['odb_sha256'][:12] not in done]
rank=lambda t:(0 if TN[(t['die'],t['unit'])][3:5]==['clean','pass'] else 1 if TN[(t['die'],t['unit'])][3]=='clean' else 2, t['die'], t['unit'])
P=collections.defaultdict(list)
want={t['odb_sha256'][:12]:t for t in T}
led=json.load(open(os.path.expanduser('~/.local/state/ot-auto-export/ledger.json')))['units']
for k,v in led.items():
    x=str(v.get('odb_sha') or '')[:12];m=re.match(r'([a-z0-9]+):(/.*?\.odb)',k)
    if x in want and m: P[x].append(tuple(m.groups()))
for t in T:
    s=t['odb_sha256'][:12];rid=t['record'];f=os.path.realpath(H+'signed-store/records/%s/%s.json.gz'%(rid[:2],rid))
    if os.path.exists(f):
        try:
            b=json.loads(gzip.decompress(open(f,'rb').read()));o=ss.unblob(b['signoff_json']) if b.get('signoff_json') else b
            p=(o.get('inputs') or {}).get('odb')
            if p: P[s]+= [(h,p) for h in HOSTS]
        except Exception: pass
for f in glob.glob(H+'lanes/*.tsv')+glob.glob(H+'lanes/evidence/*/*.tsv'):
    if os.path.getsize(f)>3e7: continue
    for l in open(f,errors='ignore'):
        for h,p in re.findall(r'\b((?:epyc\d+|intel\d))[:\t](/[^\s;,\t]+\.odb)',l):
            for x in re.findall(r'[0-9a-f]{12,64}',l):
                if x[:12] in want: P[x[:12]].append((h,p))
for x in want:
    for f in glob.glob(H+'lanes/evidence/*/*%s*/*.odb'%x)+glob.glob('/srv/opentallas-scratch2/claude/*/*%s*/*.odb'%x): P[x].append(('intel2',f))
# which candidate paths exist, per host
cand=collections.defaultdict(set)
for s,v in P.items():
    for h,p in v: cand[h].add(p)
def exist(h):
    r=subprocess.run(['ssh','-o','ConnectTimeout=20','-o','BatchMode=yes',h,"python3 -I -c 'import os,sys,json;print(json.dumps([p for p in json.load(sys.stdin) if os.path.isfile(p)]))'"],input=json.dumps(sorted(cand[h])),capture_output=True,text=True,timeout=300)
    try: return h,set(json.loads(r.stdout))
    except Exception: return h,set()
with cf.ThreadPoolExecutor(8) as ex: E=dict(ex.map(exist,list(cand)))
ssh=lambda h,c: subprocess.run(['ssh','-o','ConnectTimeout=20','-o','BatchMode=yes','-o','ServerAliveInterval=30',h,c],capture_output=True,text=True)
RH=['epyc7','epyc13','epyc10','epyc8','epyc14','intel3']
for h in RH:
    subprocess.run('ssh -n %s "mkdir -p %s && cp -r /srv/opentallas-scratch2/claude/COUNT-s6b/{short.lydrc,unit16.sh,plant16.py,count16.py,gk} %s/" || (ssh -n epyc7 "tar -C /srv/opentallas-scratch2/claude/COUNT-s6b -c short.lydrc unit16.sh plant16.py count16.py gk" | ssh %s "tar -x -C %s")'%(h,W,W,h,W),shell=True)
def emit(t,s,res):
    open(OUT,'a').write('\t'.join([t['die'],t['unit'],s,res])+'\n');print(t['die'],t['unit'],s,res,flush=True)
def one(i_t):
    i,t=i_t;s=t['odb_sha256'][:12];d=W+'/'+s;n=t['unit']
    order=[(h,p) for h,p in dict.fromkeys(P.get(s,[])) if p in E.get(h,())]
    for k in range(len(RH)):
        h=RH[(i+k)%len(RH)]
        if ssh(h,'test -d %s'%W).returncode==0: break
    have=ssh(h,'sha256sum %s/in.odb 2>/dev/null | cut -c1-12'%d).stdout.strip()==s
    for a,p in ([] if have else order):
        if ssh(a,'sha256sum %s | cut -c1-12'%shlex.quote(p)).stdout.strip()!=s: continue
        ssh(h,'mkdir -p '+d)
        subprocess.run('ssh -n %s %s | ssh %s "cat > %s/in.odb"'%(a,shlex.quote('cat '+shlex.quote(p)),h,d),shell=True)
        have=ssh(h,'sha256sum %s/in.odb | cut -c1-12'%d).stdout.strip()==s
        if have: break
    if not have: return emit(t,s,'NO-DB tried=%d'%len(order))
    for mem in (32,64):
        c="export OT_LANE=COUNT; cd / && ~/.local/bin/ot-run --hosts %s --strict-host --dir %s --mem %d --threads 4 --disk 4 -- docker run --rm --network none --memory %dg --cpus 4 -u $(id -u):$(id -g) -v %s:/w openroad/orfs:asap7lock bash /w/unit16.sh %s COUNT:%s > %s/run.log 2>&1; grep -h '^R16\\|^R20' %s/run.log"%(h,W,mem,mem-1,W,s,n,d,d)
        out=ssh(h,c).stdout.strip() or 'NO-RESULT'
        if 'STOP deck' not in out: break
    emit(t,s,out.replace('\n',' | ')+' host=%s deck=b418059d58de'%h)
T.sort(key=rank)
print('CENSUS units',len(T),'with a path',sum(1 for t in T if any(p in E.get(h,()) for h,p in P.get(t['odb_sha256'][:12],[]))),flush=True)
with cf.ThreadPoolExecutor(24) as ex: list(ex.map(one,enumerate(T)))
print('CENSUS-DONE')
