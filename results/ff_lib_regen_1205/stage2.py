# LIB-INTEG: stage -> ot-run -> fetch -> remove own inputs, bounded footprint (6 modules in flight ~ 30 GB over 3 hosts)
import json,os,subprocess,sys,concurrent.futures as cf,hashlib,threading,itertools,queue
S=os.path.dirname(os.path.abspath(__file__))
W='/srv/opentallas-scratch2/claude/LIB-INTEG'
OUT=S+'/regen_out2'; os.makedirs(OUT,exist_ok=True)
jobs=json.load(open(S+'/jobs.json'))
if len(sys.argv)>1: jobs=[j for j in jobs if any(a in j['id'] for a in sys.argv[1:])]
slots=queue.Queue()
for h in ['epyc8','epyc7','epyc9']*2: slots.put(h)
def sh(c,**k): return subprocess.run(c,shell=True,executable='/bin/bash',**k)
done=set()
for h in ['epyc8','epyc7','epyc9']:
    sh(f"ssh -o ConnectTimeout=90 {h} 'mkdir -p {W}/regen2' && scp -q {S}/hostkit/* {h}:{W}/",check=True)
def clocks_sdc(p):
    """the create_clock commands with ports of a record's 6_final.sdc (continuation lines joined)"""
    out=[]; buf=''
    for line in open(p):
        line=line.rstrip('\n')
        if buf or line.startswith('create_clock'):
            if line.endswith('\\'):
                buf+=line[:-1]+' '
            else:
                buf+=line
                if 'get_ports' in buf: out.append(buf)
                buf=''
    assert out, p
    return '\n'.join(out)+'\n'
def one(j):
    i=j['id']
    if os.path.exists(f"{OUT}/{i}/compare.json"): return
    h=slots.get()
    try:
        R=f"{W}/regen2/{i}"
        sh(f"ssh -o ConnectTimeout=90 {h} 'mkdir -p {R}/base {R}/macros'",check=True)
        for src,dst,comp in ((j['base']+'/6_final.spef.zst','base/6_final.spef.zst',False),(j['old_tt'],'old_tt.lib',True),(j['base']+'/6_final.odb','base/6_final.odb',True)):
            if comp: sh(f"set -o pipefail; zstd -q -T4 -3 -c '{src}' | ssh -o ConnectTimeout=90 {h} 'zstd -q -d -f -o {R}/{dst}'",check=True)
            else: sh(f"scp -q '{src}' {h}:{R}/{dst}",check=True)
        open(f'{S}/{i}.clocks.sdc','w').write(clocks_sdc(j['base']+'/6_final.sdc'))
        sh(f"scp -q {S}/{i}.clocks.sdc {h}:{R}/clocks.sdc",check=True)
        if 'rom_elem' in i: sh(f"scp -q {S}/rom/*.lib {h}:{R}/macros/",check=True)
        x=hashlib.sha256()
        with open(j['base']+'/6_final.odb','rb') as f:
            for b in iter(lambda:f.read(1<<22),b''): x.update(b)
        r=sh(f"ssh {h} sha256sum {R}/base/6_final.odb",capture_output=True,text=True,check=True)
        assert r.stdout.split()[0]==x.hexdigest()
        json.dump(dict(j,host=h,odb_sha256=x.hexdigest()),open(f'{S}/{i}.job2.json','w'))
        print('launch',h,i,flush=True)
        r=sh(f"ssh -o ConnectTimeout=90 -o ServerAliveInterval=60 {h} 'cd {W} && ot-run --mem 48 --threads 2 --hosts {h} --dir {W} -- bash {W}/one2.sh {i} {j['mod']} 2>&1'",capture_output=True,text=True)
        d=f"{OUT}/{i}"; os.makedirs(d,exist_ok=True)
        open(d+'/otrun.log','w').write(r.stdout+r.stderr)
        [sh(f'scp -q {h}:{R}/{f} {d}/',check=False) for f in ('regen_TT.log','regen_FF.log','time_TT.txt','time_FF.txt','compare.log','clocks.sdc','out_ff.lib.gz.sha256')]
        ok=all([sh(f'scp -q {h}:{R}/{f} {d}/',check=False).returncode==0 for f in ('out_ff.lib.gz','compare.json')])
        json.dump(dict(j,host=h,odb_sha256=x.hexdigest(),rc=r.returncode,ok=ok),open(d+'/job.json','w'),indent=1)
        # own scratch only
        sh(f"ssh {h} 'rm -f {R}/base/6_final.odb {R}/base/6_final.spef {R}/base/6_final.spef.zst {R}/old_tt.lib {R}/out_tt.lib; [ -s {R}/out_ff.lib.gz ] && rm -f {R}/out_ff.lib'",check=False)
        print('done' if ok else 'FAILED',h,i,r.stdout.strip().splitlines()[-4:],flush=True)
    except Exception as e:
        print('FAIL',h,i,repr(e),flush=True)
    finally: slots.put(h)
with cf.ThreadPoolExecutor(6) as ex: list(ex.map(one,jobs))
print('STAGE DONE')
