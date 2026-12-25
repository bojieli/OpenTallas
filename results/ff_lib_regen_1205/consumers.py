import json,re,os
E='/home/ubuntu/signed-export-1114'
l=json.load(open('l39.json'))
stale_sha={r['ff_sha'][:12]:r for r in l if r['ratio']>0.9}
mods={r['mod'] for r in l if r['ratio']>0.9}
kit={}
for line in open('kithash.txt'):
    sha,p=line.split(); kit[p]=sha
out=[]
for o in json.load(open('cons.json')):
    r=json.load(open(f"{E}/{o['dir']}/signoff.json"))
    c=r['corners']['ff']
    models={m['master']:m.get('liberty_sha256') for m in (c.get('clock_endpoint_coverage') or {}).get('models') or []}
    ch={m['master']:(m.get('libs') or {}).get('ff') for m in (r.get('children') or {}).get('masters') or []}
    for x in o['hit']:
        m=re.sub(r'_(ff|bc|BC|FF)\.lib(\.gz)?$','',os.path.basename(x))
        s=models.get(m) or ch.get(m); src='record' if s else None
        if not s and x in kit: s=kit[x]; src='kit-file-now'
        if s: s=s[:12]
        state='UNKNOWN' if not s else ('STALE' if (s in stale_sha or s in ('55201f936f5e',)) else 'not-in-stale-set')
        out.append(dict(dir=o['dir'],rec=o['rec'],verdict=o['verdict'],gen=o['gen'][:10],host=o['host'],mod=m,consumed=s,src=src,state=state,ff=o['ff']))
json.dump(out,open('cons2.json','w'),indent=1)
for x in out: print(x['dir'][:70].ljust(70),x['rec'],x['verdict'][:6],x['gen'],x['mod'][-14:],x['consumed'],x['src'],x['state'])
