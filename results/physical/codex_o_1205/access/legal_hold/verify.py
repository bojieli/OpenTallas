import odb,json
from pathlib import Path
def open_block(path):
 d=odb.dbDatabase.create();odb.read_db(d,path);return d,d.getChip().getBlock()
d0,b0=open_block('/before.odb');d1,b1=open_block('/after.odb')
old={n.getName() for n in b0.getNets()}
par={}
def root(n):
 while n in par:
  parent=par[n]
  if parent in par:par[n]=par[parent]
  n=parent
 return n
def union(a,b):
 a,b=root(a),root(b)
 assert a!=b
 if b in old:a,b=b,a
 assert b not in old
 par[b]=a
def net(t):
 n=t.getNet()
 return n.getName() if n else None
extra=0;pg=0
for i in b1.getInsts():
 if not i.getName().startswith(('codex_external_hold_','codex_residual_hold_')):continue
 assert i.getMaster().getName()=='HB4xp67_ASAP7_75t_R'
 union(net(i.findITerm('A')),net(i.findITerm('Y')))
 for s in ('VDD','VSS'):
  assert net(i.findITerm(s))==s;pg+=1
 extra+=1
assert extra==2792 and len(list(b0.getInsts()))+extra==len(list(b1.getInsts()))
pins=0
for i in b0.getInsts():
 j=b1.findInst(i.getName())
 assert j and j.getMaster().getName()==i.getMaster().getName()
 for t in i.getITerms():
  p=t.getMTerm().getName()
  assert root(net(j.findITerm(p)))==net(t),(i.getName(),p)
  pins+=1
ports=0
for t in b0.getBTerms():
 u=b1.findBTerm(t.getName())
 assert u and root(net(u))==net(t)
 ports+=1
out={'old_iterms_checked':pins,'bterms_checked':ports,'added_noninverting_buffers':extra,'added_supply_connections':pg,'connectivity_mismatches':0}
print(out);Path('/out/result.json').write_text(json.dumps(out,indent=2)+'\n')
