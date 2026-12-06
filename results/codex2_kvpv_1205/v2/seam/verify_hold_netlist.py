"""Hash every cell, functional pin connection and block terminal after collapsing audited HB4 buffers."""
import gzip
import hashlib
import json
import os
import re
from pathlib import Path
import odb

out = Path('/out')
stage = os.environ['CANDIDATE']
db = odb.dbDatabase.create()
odb.read_db(db,str(out/(stage+'.odb')))
block=db.getChip().getBlock()
changes = {'pg_legal':[], 'hold_legal':['changes.tsv'], 'margin_legal':['changes.tsv','margin-changes.tsv']}
aliases = {}
buffers = set()
for path in changes[stage]:
    for line in (out/path).read_text().splitlines():
        _,_,old,new,count = line.split('\t')
        net = block.findNet(new)
        for unused in range(int(count)):
            outputs = [t for t in net.getITerms() if t.getIoType()=='OUTPUT']
            driver, = outputs
            inst=driver.getInst()
            assert inst.getMaster().getName()=='HB4xp67_ASAP7_75t_R'
            assert driver.getMTerm().getName()=='Y' and len(list(net.getITerms()))==2
            prev=inst.findITerm('A').getNet()
            aliases[net.getName()]=old
            buffers.add(inst.getName())
            net=prev
        assert net.getName()==old
found={}
for corner in ['ff','tt']:
    rows=json.loads(Path(f'/work/postcts_gate_{corner}.libraries.json').read_text())['libraries']
    row,=[r for r in rows if 'INVBUF_RVT_' in r['path']]
    lib=Path(row['path'])
    assert hashlib.sha256(lib.read_bytes()).hexdigest()==row['sha256']
    src=gzip.open(lib,'rt').read()
    cell=re.search(r'\bcell\s*\(\s*"?HB4xp67_ASAP7_75t_R"?\s*\)\s*\{(.*?)(?=\n\s*cell\s*\(|\Z)',src,re.S).group(1)
    func=re.search(r'\bpin\s*\(\s*"?Y"?\s*\).*?\bfunction\s*:\s*"([^"]+)"',cell,re.S).group(1)
    assert func.strip('() ')=='A',func
    found[corner]=func
def nm(net):
    return '' if net is None else aliases.get(net.getName(),net.getName())
def update(s):
    h.update(s.encode());h.update(b'\0')
h=hashlib.sha256()
n=0;nt=0;np=0
for i in sorted(block.getInsts(),key=lambda obj:obj.getName()):
    if i.getName() in buffers:continue
    n+=1
    update(i.getName());update(i.getMaster().getName())
    for p in sorted(i.getITerms(),key=lambda v:v.getMTerm().getName()):
        if p.getSigType() in ['POWER','GROUND']:continue
        np+=1
        update(p.getMTerm().getName());update(nm(p.getNet()))
for p in sorted(block.getBTerms(), key=lambda v:v.getName()):
    nt+=1;update(p.getName());update(nm(p.getNet()));update(p.getIoType());update(p.getSigType())
result=dict(stage=stage,collapsed_buffers=len(buffers),non_eco_instances=n,functional_iterms=np,bterms=nt,sha256=h.hexdigest(),HB4_Y_function=found)
(out/(stage+'-fingerprint.json')).write_text(json.dumps(result,indent=2)+'\n')
if stage!='pg_legal':
    source=json.loads((out/'pg_legal-fingerprint.json').read_text())
    for key in ('non_eco_instances','functional_iterms','bterms','sha256'):
        assert source[key]==result[key],(key,source[key],result[key])
print('DIGITAL_FINGERPRINT_EQUAL',result,flush=True)
