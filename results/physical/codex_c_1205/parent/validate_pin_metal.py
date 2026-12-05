"""Compare per-cell material after including the packed top-level pin metal."""
import glob
import json
import os
import pya
from pathlib import Path
name=os.environ["MASTER"]
old,=glob.glob("/pack/"+name+"__*.gds")
new=os.environ["REEXPORT"]
a=pya.Layout()
a.read(old)
b=pya.Layout()
b.read(new)
assert a.dbu==b.dbu and a.top_cell().name==b.top_cell().name==name
def hierarchy(db):
    return {c.name:sorted((x.cell.name,str(x.trans),str(x.a),str(x.b),x.na,x.nb) for x in c.each_inst()) for c in db.each_cell()}
assert hierarchy(a)==hierarchy(b)
layers=sorted({(i.layer,i.datatype) for db in (a,b) for i in db.layer_infos()})
def metal(db,cell,l,dt):
    i=db.find_layer(l,dt)
    return pya.Region(cell.shapes(i)) if i is not None else pya.Region()
changed={}
for l,dt in layers:
    for cell in a.each_cell():
        r0=metal(a,cell,l,dt)
        r1=metal(b,b.cell(cell.name),l,dt)
        delta=r0 ^ r1
        if not delta.is_empty():
            changed[(l,dt,cell.name)]=[delta.count(),delta.area()*a.dbu**2]
        if dt==0:
            r0+=metal(a,cell,l,251)
        else:
            assert delta.is_empty()
        assert (r0 ^ r1).is_empty(), (name,cell.name,l,dt)
out=dict(master=name,same_hierarchy=True,same_after_pin_metal=True,blanket_drawing_differences=[list(k)+v for k,v in changed.items()])
Path("/out/"+name+".pin_metal.json").write_text(json.dumps(out,indent=2)+"\n")
