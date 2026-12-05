import json,odb
from pathlib import Path
db=odb.dbDatabase.create();odb.read_db(db,'/wing.odb')
b=db.getChip().getBlock()
d=json.loads(Path('/out/segments_m2plus.json').read_text())
for name in ('clk_c0','clk_c1','clk_c2'):
    term,=b.findNet(name).getITerms()
    inst=term.getInst()
    assert inst.getOrient()=='R0' and term.getMTerm().getName()=='clk'
    ox,oy=inst.getOrigin()
    for pin in term.getMTerm().getMPins():
        for z in pin.getGeometry():
            assert z.getTechLayer().getName()=='M5'
            r=['M5',ox+z.xMin(),oy+z.yMin(),ox+z.xMax(),oy+z.yMax()]
            d[name]['segments'].append(r)
            print(name,inst.getName(),r)
Path('/out/segments_m2plus_nested.json').write_text(json.dumps(d,separators=(',',':')))
