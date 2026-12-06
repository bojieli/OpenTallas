"""Make verified core geometry and ODB visible at their private container paths."""
import hashlib,json,os,sys
from pathlib import Path
kit=Path(sys.argv[1]).resolve(); name=sys.argv[2]
lane=Path('/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/inputs')
if Path('/srv/opentallas-scratch2/claude/CODEX3-SVCRT') not in kit.parents: raise SystemExit('private destination required')
g=lane/'gds'; target=kit/'macros'; meta=json.loads((g/f'{name}.gds.json').read_text())
def sha(x):
    h=hashlib.sha256()
    with x.open('rb') as f:
        for buf in iter(lambda:f.read(2**20),b''): h.update(buf)
    return h.hexdigest()
def link(a,b):
    if b.exists():
        if not b.samefile(a):raise SystemExit(f'different existing file {b}')
    else: os.link(a,b)
lef=target/f'{name}.lef'; gd=g/f'{name}.gds'; ob=g/'odb'/Path(meta['db']).name
gds_sha=sha(gd)
if (sha(lef),sha(ob))!=(meta['view_lef_sha256'],meta['db_sha256']) or meta.get('gds_sha256',gds_sha)!=gds_sha:
    raise SystemExit('Source or destination view SHA mismatch')
link(gd,target/gd.name); link(g/f'{name}.odb.sha',target/f'{name}.odb.sha')
(target/'odb').mkdir(exist_ok=True);link(ob,target/'odb'/ob.name)
receipt=target/f'{name}.gds.json'
source_receipt=target/f'{name}.gds.source.json'
if receipt.exists() and receipt.samefile(g/f'{name}.gds.json'):
    receipt.rename(source_receipt)
elif not source_receipt.exists():
    link(g/f'{name}.gds.json',source_receipt)
meta.update(gds_sha256=gds_sha,db=f'/work/macros/odb/{ob.name}',gds=f'/work/macros/{gd.name}')
if receipt.exists():
    if json.loads(receipt.read_text())!=meta: raise SystemExit('different existing receipt')
else:receipt.write_text(json.dumps(meta,indent=2)+'\n')
print(name,meta['gds_sha256'],meta['db_sha256'],meta['view_lef_sha256'])
