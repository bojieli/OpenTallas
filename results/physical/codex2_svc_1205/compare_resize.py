"""Compare placed cell origins and fixed macro geometry in the saved GP and resize stages."""
import collections
import pathlib
import re
import numpy as np
from collections import Counter
f=next(pathlib.Path('kit/run/results').rglob('ot_face_flops.txt'))
released={l.split('\t')[0] for l in f.open()}
def read(p):
 rows=[]; names=[]; classes=[]; coords=[]
 for line in pathlib.Path(p).open():
  n,s,t,*c=line.split()
  if t=='BLOCK':
   rows.append(tuple(map(int,c)))
  elif s not in {'FIRM','FIXED','LOCKED','COVER'} or (n in released and 'u_cland_' not in n):
   names.append(n);coords.append(tuple(map(int,c)))
   leaf=n.split('/')[-1].split('.')[-1]
   m=re.match(r'(wire|load_slew|fanout|rebuffer|max_cap|gain)(\d+)$',leaf)
   classes.append(m.group(1) if m else 'logic/other')
 v=np.array(coords,np.int32);d=np.zeros(len(names),np.int32)
 for x,y,X,Y in rows:
  d=np.maximum(d,np.minimum(np.minimum(v[:,2]-x,X-v[:,0]),np.minimum(v[:,3]-y,Y-v[:,1])))
 return names,classes,d
prev,pc,pd=read('gp/inst.tsv');seen=set(prev)
cur,cc,cd=read('fast/inst.tsv')
state=np.array([n not in seen for n in cur])
print('total gp_movable',len(prev),'resized_movable',len(cur),'new in resized',sum(state),'shared',sum(~state))
for dep in [0,1000,10000,25000,50000]:
 print('threshold_nm_gt',dep)
 for n,cl,d,m in [('GP',pc,pd,np.repeat(True,len(prev))),('3_4_new',cc,cd,state),('3_4_shared',cc,cd,~state)]:
  ix=np.flatnonzero((d>dep)&m)
  print(n,len(ix),dict(Counter(cl[i] for i in ix)))
gp_d=dict(zip(prev,pd))
movedin=[n for n,new,d in zip(cur,state,cd) if not new and d>0 and gp_d[n]<=0]
movedout=[n for n,new,d in zip(cur,state,cd) if not new and d<=0 and gp_d[n]>0]
print('shared crossing obstacle boundary at resize: into',len(movedin),'out',len(movedout))
print('new_instance_classes',dict(Counter(cl for cl,m in zip(cc,state) if m)))
