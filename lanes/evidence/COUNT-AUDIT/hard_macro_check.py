# COUNT: hard macros inside the counted db of the DRC-clean candidates. usage: blk.py unit...  (hub)
import os,sys,csv,json,gzip,subprocess,shlex,hashlib
csv.field_size_limit(10**8)
H=os.path.expanduser('~/coord/');W='/srv/opentallas-scratch2/claude/COUNT/simout/blk/';os.makedirs(W,exist_ok=True)
sys.path[:0]=['/srv/opentallas-scratch2/claude/rt/current/tools/fleet','/srv/opentallas-scratch2/claude/rt/current/tools']
import signed_store as ss
T={t['unit']:t for t in csv.DictReader([x for x in open(H+'lanes/STAGE1-TALLY.tsv') if x[0]!='#'],delimiter='\t') if t['die']!='HBM'}
open(W+'b.tcl','w').write('read_db /i.odb\nforeach i [[ord::get_db_block] getInsts] { set m [$i getMaster]; if {[$m isBlock]} { incr n([$m getName]) } }\nputs "BLOCKS [array get n]"\nexit\n')
sha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
for u in sys.argv[1:]:
    t=T[u];s=t['odb_sha256'];d=W+s[:12]+'.odb';rid=t['record'];f=os.path.realpath(H+'signed-store/records/%s/%s.json.gz'%(rid[:2],rid))
    if not (os.path.exists(d) and sha(d)==s):
        b=json.loads(gzip.decompress(open(f,'rb').read()));o=ss.unblob(b['signoff_json']) if b.get('signoff_json') else b;p=o['inputs']['odb']
        for h in ['intel2','epyc7','epyc13','epyc10','epyc8','epyc14','intel3','epyc9']:
            c=['bash','-c',('cat %s'%shlex.quote(p)) if h=='intel2' else 'ssh -n -o ConnectTimeout=15 %s %s'%(h,shlex.quote('cat '+shlex.quote(p)))]
            r=subprocess.run(c,stdout=open(d,'wb'),stderr=subprocess.DEVNULL)
            if r.returncode==0 and sha(d)==s: break
    if sha(d)!=s: print(u,s[:12],'NO-DB');continue
    r=subprocess.run(['docker','run','--rm','--network','none','--memory','12g','-v',d+':/i.odb:ro','-v',W+'b.tcl:/b.tcl:ro','openroad/orfs:asap7lock','/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad','-no_init','-exit','/b.tcl'],capture_output=True,text=True)
    print(u,s[:12],next((l for l in r.stdout.split('\n') if l.startswith('BLOCKS')),'FAIL '+r.stdout[-200:]),flush=True)
