from pathlib import Path
import json,re,pya
root=Path('/w')
core=pya.Layout();core.read('/cores/kv3_pv_pair__25ada09fdd3b.gds')
cell=core.cell('kv3_pv_pair')
bounds=pya.DBox(189.3,93.6,191.7,96.5).to_itype(core.dbu)
out={}
for name,num in [('M5',50),('V5',55),('M6',60),('V6',65),('M7',70)]:
    clipped=pya.Region(cell.begin_shapes_rec_overlapping(core.layer(num,0),bounds))&pya.Region(bounds)
    rects=[];nonrect=0
    for poly in clipped.each():
        if not poly.is_box():nonrect+=1;continue
        r=poly.bbox().to_dtype(core.dbu)
        rects.append([round(v,6) for v in (r.left,r.bottom,r.right,r.top)])
    out[name]={'rects':rects,'nonrect':nonrect}
out['dbu_um']=core.dbu
(root/'access_raw.json').write_text(json.dumps(out,indent=2)+'\n')
print('CODEX_Y_LOCAL_SHAPES',{k:(len(v['rects']),v['nonrect']) for k,v in out.items() if isinstance(v,dict)},flush=True)
