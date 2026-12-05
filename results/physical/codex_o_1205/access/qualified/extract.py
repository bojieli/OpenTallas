import json,odb
from pathlib import Path
db=odb.dbDatabase.create()
odb.read_db(db,'/wing.odb')
block=db.getChip().getBlock()
assert block.getDbUnitsPerMicron()==1000
def rect(b):
    return [b.xMin(),b.yMin(),b.xMax(),b.yMax()]
out={}
for term in block.getBTerms():
    if term.getSigType() in ('POWER','GROUND'):continue
    net=term.getNet()
    n=term.getName()
    out[n]={'net':net.getName(),'segments':[],'pins':[]}
    for pin in term.getBPins():
        for b in pin.getBoxes():out[n]['pins'].append([b.getTechLayer().getName(),*rect(b)])
    wire=net.getWire()
    if not wire:continue
    it=odb.dbWireDecoder()
    it.begin(wire)
    prev=None
    while True:
        op=it.next()
        if op==it.END_DECODE:break
        if op in (it.PATH,it.SHORT,it.VWIRE):
            prev=None
        elif op==it.JUNCTION:
            prev=tuple(wire.getCoord(it.getJunctionValue()))
        elif op in (it.POINT,it.POINT_EXT):
            pt=tuple(it.getPoint())
            if prev is not None and pt!=prev:
                shape=odb.dbShape()
                wire.getShape(it.getJunctionId(),shape)
                lay=shape.getTechLayer().getName()
                if lay in ('M2','M3','M4','M5','M6','M7'):out[n]['segments'].append([lay,*rect(shape.getBox())])
            prev=pt
Path('/out/segments_m2plus.json').write_text(json.dumps(out,separators=(',',':')))
for n in ('clk_c0','clk_c2','so_row[11]'):print(n,out[n])
print('NETS',len(out))
