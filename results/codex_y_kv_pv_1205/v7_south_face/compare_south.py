import collections,csv,json
from pathlib import Path
from hashlib import sha256
base=Path('/dev/shm/CODEX-Y/v7')
wanted={r['net'] for r in csv.DictReader((base/'face/targets.tsv').open(),delimiter='\t')}
def read(d):
 result={};cur=None
 with (base/d/'run/results/asap7/dp_kv3_pv_v7/base/route.guide').open() as f:
  for line in f:
   s=line.strip()
   if s=='(':continue
   if s==')':cur=None;continue
   if ' ' not in s:
    cur=s if s in wanted else None
    if cur:result[cur]=set()
   elif cur:
    a,b,c,d,layer=s.split();result[cur].add((int(a),int(b),int(c),int(d),layer))
 return result
a,b=read('inc'),read('face-way');assert set(a)==wanted==set(b)
def measure(g):
 c=collections.Counter();south=collections.Counter();total=collections.Counter()
 for shapes in g.values():
  for x,y,u,v,l in shapes:
   c[l]+=1
   south[l]+=(u-x)*max(0,min(v,20000)-max(y,0))/1e6
   total[l]+=(u-x)*(v-y)/1e6
 return {'rectangles':dict(c),'south_0_20um_sum_rect_area_um2':{l:round(n,2) for l,n in south.items()},'all_sum_rect_area_um2':{l:round(n,2) for l,n in total.items()}}
record={'scope':'whole v7 native incremental GRT ECO on placed data buffers, historical DRT marker subset, guide rectangle area sums can overlap','before':measure(a),'after':measure(b),'nets':len(a),'changed':sum(a[n]!=b[n] for n in a)}
(base/'face-way/south_guides.json').write_text(json.dumps(record,indent=2)+'\n')
print('compared',len(a),'changed',record['changed'],'south M2 guide area',record['before']['south_0_20um_sum_rect_area_um2']['M2'],record['after']['south_0_20um_sum_rect_area_um2']['M2'])
