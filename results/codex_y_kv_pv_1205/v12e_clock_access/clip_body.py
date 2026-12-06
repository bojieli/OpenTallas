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
