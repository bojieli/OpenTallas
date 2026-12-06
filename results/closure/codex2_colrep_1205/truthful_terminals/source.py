import collections, json,sys
from pathlib import Path
import odb
sys.path.insert(0,'/lane/fullcheck/source/tool')
from merged_net_witness_odb import block_of
rows=json.loads(Path("events.json").read_text())
data={}
for master in sorted({r["master"] for r in rows}):
 block=block_of("/lane/merged/cores/"+master+".odb")
 assert block.getDbUnitsPerMicron()==1000
 for ev in [r for r in rows if r["master"]==master]:
  pin=ev["pin"][0][1]
  k=f"{master}|{pin}|{ev['layer']}"
  if k in data:continue
  b=block.findBTerm(pin)
  assert b and b.getNet().getName() in ev['pin'][0][2]
  target=ev['layer']
  rects=[]
  def add(r,dx=0,dy=0):
   l=r.getTechLayer()
   if l and l.getName()==target:
    rects.append([r.xMin()+dx,r.yMin()+dy,r.xMax()+dx,r.yMax()+dy])
  for bp in b.getBPins():
   for r in bp.getBoxes():add(r)
  w=b.getNet().getWire()
  itr,path,sh=odb.dbWirePathItr(),odb.dbWirePath(),odb.dbWirePathShape()
  if w:
   itr.begin(w)
   while itr.getNextPath(path):
    while itr.getNextShape(sh):
     s=sh.shape
     if s.isVia():
      via=s.getTechVia() or s.getVia()
      for box in via.getBoxes():add(box,*s.getViaXY())
     else:add(s)
  data[k]=rects
Path('native.json').write_text(json.dumps(data))
print('BTERMS',len(data),'rectangles',sum(map(len,data.values())))
