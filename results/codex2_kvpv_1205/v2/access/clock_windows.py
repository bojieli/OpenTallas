"""Clip routed parent, real pair and union at the eight verified physical V2 clock taps."""
import json
import re
import sys
from pathlib import Path
import pya

sys.path.insert(0, '/w')
import deck_helpers as deck

root = Path('/w')
rows = json.loads((root/'inputs.json').read_text())['pins']
parent = deck.read_def('/w/routed.def','/w/k.lyt')
top = deck.top_cell(parent,'v2_clock_eight')
positions = {(r['x'], r['y']): r for r in rows}
data = []
core_path = Path('/merge/pack/kv3_pv_pair__6216df818b34.gds')
core = pya.Layout()
core.read(str(core_path))
assert core.dbu == parent.dbu
dbu = parent.dbu
box = lambda *args: pya.DBox(*args).to_itype(dbu)
master = core.cell('kv3_pv_pair')
filled = core.create_cell('ACTUAL_CLOCK_PAIRS')
sram = 'ot_sram_1r1w_32x128_m1'
empty = core.cell(sram)
assert empty is not None and empty.is_empty()
nested = [i.cplx_trans for i in master.each_inst() if i.cell.name == sram]
assert len(nested) == 8
sramlef = Path('/merge/inner',sram+'.lef').read_text()
w,h = map(float,re.search(r'\sSIZE ([\d.]+) BY ([\d.]+)',sramlef).groups())
sram_outline = box(0,0,w,h)
hardcores = []
for i in top.each_inst():
    if i.cell.name != 'kv3_pv_pair':
        continue
    tr = i.cplx_trans
    b = (tr*box(0,0,380.16,190.08)).to_dtype(dbu)
    r = positions[round(b.left*1000),round(b.bottom*1000)]
    px,py = r['px']/1000,r['py']/1000
    win = box(px-6,py-6,px+6,py+6)
    assert not any(win.overlaps(tr*(t*sram_outline)) for t in nested),r['port']
    # Require tap to fall close to the actual M5 clock rectangle.
    clk = tr*box(190.464,94.800,190.512,95.280)
    assert not (pya.Region(clk)&pya.Region(box(px-2,py-2,px+2,py+2))).is_empty()
    data.append((r,win))
    hardcores.append(dict(inst=r['name'],master=master.name,bbox=[b.left,b.bottom,b.right,b.top]))
    filled.insert(pya.CellInstArray(master.cell_index(),tr))
assert len(data)==len({r['port'] for r,win in data})==8
parent.cell('kv3_pv_pair').clear()
deck.pins_to_drawing(parent)
out = root/'local-deck'
out.mkdir(exist_ok=True)
jobs = {}
for role in ('parent_only','macros_only','merged'):
    ly = pya.Layout()
    ly.dbu = dbu
    jobs[role] = (ly,ly.create_cell('CLOCK_WINDOWS'))
areas = {}
for role,src,cell in [('parent_only',parent,top),('macros_only',core,filled)]:
    for ix in src.layer_indexes():
        info = src.get_info(ix)
        if info.layer < 0:
            continue
        for r,win in data:
            shapes = pya.Region(cell.begin_shapes_rec_overlapping(ix,win)) & pya.Region(win)
            if shapes.is_empty():
                continue
            if info.datatype==0:
                areas.setdefault(role,{}).setdefault(r['port'],{})[str(info.layer)] = shapes.area()*dbu*dbu
            for dst_role in (role,'merged'):
                dst,dcell=jobs[dst_role]
                dcell.shapes(dst.layer(info.layer,info.datatype)).insert(shapes)
for role,(ly,cell) in jobs.items():
    ly.write(str(out/(role+'.gds')))
(root/'window_geometry.json').write_text(json.dumps(dict(
    window_um=12,empty_sram_instances=8*len(nested),empty_sram_window_intersections=0,
    windows={r['port']:str(win.to_dtype(dbu)) for r,win in data},layer_areas_um2=areas),indent=2)+'\n')
(root/'parent_cells.json').write_text(json.dumps(dict(filled={master.name:str(core_path)},
    hard_core_insts=hardcores,empty_allowed=[],nested_empty={master.name:[sram]},
    missing=[master.name+'>'+sram],dbu=dbu),indent=2)+'\n')
# Report explicit parent PG metal crossing each window. Hierarchical vias are already
# included in the clipped GDS and all-layer short scan, but have no top-level shape here.
tagged={}
for row,win in data:
    layers={}
    for ix in parent.layer_indexes():
        info=parent.get_info(ix)
        if info.datatype != 0 or info.layer not in (19,20,30,40,50,60,70,80,90):
            continue
        counts={}
        for shape in top.shapes(ix).each_overlapping(win):
            if not (shape.is_box() or shape.is_polygon() or shape.is_path()):
                continue
            net=str(shape.property(1))
            counts[net]=counts.get(net,0)+1
        if counts:
            layers[str(info.layer)]=counts
    tagged[row['port']]=layers
(root/'parent_net_windows.json').write_text(json.dumps(tagged,indent=2)+'\n')
