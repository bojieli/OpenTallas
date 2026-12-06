import collections,hashlib,json,re
from pathlib import Path
import pya
src=Path('/lane/hold/inputs/macros')
signed=Path('/lane/fullcheck/source/layout')
native=json.loads(Path('native.json').read_text())
all_changes=[]
for master in sorted({n.split('|')[0] for n in native}):
 lines=(src/(master+'.lef')).read_text().splitlines(True)
 groups=collections.defaultdict(list)
 area=None;layer=None; endport={}
 for i,line in enumerate(lines):
  a=line.split()
  if not a:continue
  if a[0]=='PIN':area=a[1]
  elif a[0]=='OBS':area='OBS'
  elif a[0]=='LAYER':layer=a[1]
  elif a[0]=='RECT':
   groups[area,layer].append((i,tuple(round(float(v)*1000) for v in a[1:5])))
  elif a==['END'] and area!='OBS':endport[area]=i
 geom=pya.Layout();geom.read(str(signed/(master+'.gds')))
 cell=geom.cell(master)
 assert cell
 factor=.001/geom.dbu
 occupied={}
 register={}
 extra=collections.defaultdict(list)
 for key,rects in native.items():
  m,pin,l=key.split('|')
  if m!=master:continue
  real=pya.Region()
  for r in rects:real.insert(pya.Box(*r))
  pins=pya.Region()
  for _,r in groups[pin,l]:pins.insert(pya.Box(*r))
  assert (pins-real).is_empty(),key
  connected=pya.Region()
  for poly in real.each_merged():
   if not (pya.Region(poly)&pins).is_empty():connected.insert(poly)
  if l not in occupied:
   occupied[l]=pya.Region(cell.begin_shapes_rec(geom.layer({'M4':40,'M5':50}[l],0))).merged()
  for i,r in groups['OBS',l]:
   b=pya.Box(*r)
   if not connected.bbox().overlaps(b):continue
   if not (pya.Region(b)-connected).is_empty():continue
   scaled=pya.Box(*[round(v*factor) for v in r])
   if not (pya.Region(scaled)-occupied[l]).is_empty():continue
   assert i not in register,(key,i)
   register[i]=key
   extra[endport[pin]].extend([f"      LAYER {l} ;\n",lines[i]])
   all_changes.append(dict(master=m,pin=pin,layer=l,rect=list(r),line=i))
 result=''.join((''.join(extra.get(i,[]))+s) for i,s in enumerate(lines) if i not in register)
 Path(master+'.lef').write_text(result)
 print(master,'reassigned',len(register),flush=True)
Path('changes.json').write_text(json.dumps(all_changes,indent=1))
