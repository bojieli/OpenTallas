from pathlib import Path
import json,re,sys
import pya
sys.path.insert(0,'/w')
import deck_helpers as deck
base=Path('/w')
raw=json.loads((base/'inputs.json').read_bytes())
par=deck.read_def('/pdef/routed.def','/out/k.lyt')
top=deck.top_cell(par,'v12e_clock_eight')
positions={(r['x'],r['y']):r for r in raw['pins']}
instances={}
for i in top.each_inst():
    if i.cell.name!='kv3_pv_pair':continue
    box=(i.cplx_trans*pya.DBox(0,0,380.16,190.08).to_itype(par.dbu)).to_dtype(par.dbu)
    xy=(round(box.left*1000),round(box.bottom*1000))
    assert xy in positions,(xy,str(i.cplx_trans),str(i.dbbox()),par.dbu)
    row=positions[xy]
    assert row['name'] not in instances
    instances[row['name']]=i.cplx_trans
assert set(instances)=={r['name'] for r in raw['pins']},str(instances.keys())
par.cell('kv3_pv_pair').clear()
deck.pins_to_drawing(par)
core=pya.Layout();core.read('/cores/kv3_pv_pair__25ada09fdd3b.gds')
assert core.dbu==par.dbu
dbu=core.dbu
master=core.cell('kv3_pv_pair')
filled=core.create_cell('CODEX_Y_EIGHT_PAIR_LAYOUT')
for tr in instances.values():filled.insert(pya.CellInstArray(master.cell_index(),tr))
def dbbox(x,y,z,w):return pya.DBox(x,y,z,w).to_itype(dbu)
pins_text=(base/'kv3_pv_pair.lef').read_text()
body=re.search(r'(?m)^  PIN s1__clk\[0\]\s*$(.*?)^  END s1__clk\[0\]',pins_text,re.S|re.M)[1]
assert 'LAYER M5' in body
target=dbbox(*map(float,re.search(r'RECT\s+([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)',body).groups()))
sramlef=Path('/inners/ot_sram_1r1w_32x128_m1.lef').read_text()
w,h=map(float,re.search(r'\sSIZE ([\d.]+) BY ([\d.]+)',sramlef).groups())
nested=[]
with open('/src/6_final.def') as f:
    for line in f:
        if line.startswith('END COMPONENTS'):break
        if ' ot_sram_1r1w_32x128_m1 ' not in line:continue
        m=re.search(r'\+ FIXED \( (\d+) (\d+) \) (\S+) ;',line);assert m and m[3] in ('N','S','FS','FN')
        x,y=int(m[1])/1000,int(m[2])/1000
        nested.append(dbbox(x,y,x+w,y+h))
assert len(nested)==8
layers=dict(M5=50,V5=55,M6=60,V6=65,M7=70,V7=75,M8=80)
regions={}
for name,number in layers.items():
    regions[name]=pya.Region(top.begin_shapes_rec(par.layer(number,0))).merged()
results={};cover=pya.Region()
for r in raw['pins']:
    tr=instances[r['name']]
    px,py=r['px']/1000,r['py']/1000
    window=dbbox(px-2,py-2,px+2,py+2)
    cover.insert(window)
    assert not any(window.overlaps(tr*b) for b in nested),r['name']
    info={}
    for name,number in layers.items():
        part=regions[name]&pya.Region(window)
        ix=core.layer(number,0)
        shapes=pya.Region(filled.begin_shapes_rec_overlapping(ix,window))&pya.Region(window)
        legal=pya.Region()
        if name=='M5':
            pin_ix=core.layer(number,251)
            actual=pya.Region(filled.begin_shapes_rec_overlapping(pin_ix,window))
            legal=actual&pya.Region(tr*target)
            assert not (part&legal).is_empty(),r['port']
        bad=deck.short_overlap(part,shapes,legal)
        info[name]=dict(routed_area_um2=round(part.area()*dbu*dbu,8),collision_polygons=bad.count(),
                        collision_bbox_um=None if bad.is_empty() else str(bad.bbox().to_dtype(dbu)))
    results[r['port']]=info
for name,region in regions.items():assert (region-cover).is_empty(),name
count=sum(v['collision_polygons'] for q in results.values() for v in q.values())
out=dict(scope='Parent eight-clock fixture vs actual pair GDS metal/vias, incl. pin shapes, grown one DBU. Only s1__clk[0] M5 landing subtracted. All parent M5–M8 wire and via shapes covered. This is a geometric short check; full merged DRC remains blocked by empty nested SRAM.',children=len(instances),empty_sram_per_pair=len(nested),empty_sram_bbox_intersections=0,window_half_width_um=2,dbu_um=dbu,collision_polygons=count,clocks=results)
(base/'closeup.json').write_text(json.dumps(out,indent=2)+'\n')
print('CODEX_Y_V12_CLOCK_SHORTS',count,'clocks',len(results),'empty_boxes_touched',0,flush=True)
# Uses the same coordinate-verified eight fixtures and the routed child GDS as closeup.py.
outdir=base/'local-deck'
outdir.mkdir(exist_ok=True)
windows=[]
for row in raw['pins']:
    px,py=row['px']/1000,row['py']/1000
    window=dbbox(px-6,py-6,px+6,py+6)
    tr=instances[row['name']]
    assert not any(window.overlaps(tr*b) for b in nested)
    windows.append(window)
jobs={}
for role in ('parent_only','macros_only','merged'):
    ly=pya.Layout();ly.dbu=dbu
    jobs[role]=(ly,ly.create_cell('CLOCK_WINDOWS'))
for role,ly,cell in [('parent_only',par,top),('macros_only',core,filled)]:
    for ix in ly.layer_indexes():
        info=ly.get_info(ix)
        if info.layer<0:continue
        for window in windows:
            shapes=pya.Region(cell.begin_shapes_rec_overlapping(ix,window))&pya.Region(window)
            if shapes.is_empty():continue
            for target_name in (role,'merged'):
                dst,dt=jobs[target_name]
                dt.shapes(dst.layer(info.layer,info.datatype)).insert(shapes)
for role,(ly,ct) in jobs.items():ly.write(str(outdir/(role+'.gds')))
print('CODEX_Y_LOCAL_DECK eight 12x12 um clock windows, zero intersections with missing SRAM boxes',flush=True)
