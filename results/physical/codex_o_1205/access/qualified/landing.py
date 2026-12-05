import json,re
from pathlib import Path
import pya
o=Path('/out')
layout=pya.Layout();layout.read(str(o/'merged.gds'))
top=layout.top_cell();assert layout.dbu==.00025
u=4  # GDS units per integer nanometer
layers={'M2':20,'M3':30,'M4':40,'M5':50,'M6':60,'M7':70}
def region():return pya.Region()
def raw(r):return pya.Box(*(int(v)*u for v in r))
def boxes(s):
    return [raw([round(float(t)*1000) for t in r.split()]) for r in re.findall(r'RECT\s+([\d. -]+)\s*;',s)]
def emit(r,outward=False):
    result=[]
    for z in r.merged().decompose_trapezoids_to_region().each():
        assert z.is_box()
        b=z.bbox()
        if outward:
            xy=(b.left//u,b.bottom//u,-(-b.right//u),-(-b.top//u))
        else:
            xy=(-(-b.left//u),-(-b.bottom//u),b.right//u,b.top//u)
        if xy[2]>xy[0] and xy[3]>xy[1]:result.append(xy)
    return result
def lef_rects(rs):
    return ''.join('        RECT '+' '.join(f'{n*.001:.3f}' for n in r)+' ;\n' for r in rs)
prefix,obs=(o/'source.lef').read_text().split('  OBS\n',1)
nets=json.loads((o/'segments.json').read_text())
crop=region()
for name,body in re.findall(r'^  PIN (\S+)\n(.*?)^  END \1$',prefix,re.S|re.M):
    if name in nets:
        reach=6500 if 'DIRECTION OUTPUT' in body else 1700
        for b in boxes(body):crop.insert(b.enlarged(reach*u))
crop=crop.merged()
material={l:(pya.Region(top.begin_shapes_rec(layout.layer(n,0)))+pya.Region(top.begin_shapes_rec(layout.layer(n,251)))).merged() & crop for l,n in layers.items()}
pins={l:region() for l in layers}
windows=region()
by_pin={}
def revise(m):
    name,body=m.groups()
    if name not in nets:return m[0]
    info=nets[name]
    # Public geometry defines the reference terminal. Extend only onto a routed
    # segment the private ODB assigns to its own net, within 1.2 um of the terminal.
    shape={l:region() for l in layers}
    for l,txt in re.findall(r'(?ms)^      LAYER (\w+) ;\n(.*?)(?=^      LAYER|^    END)',body):
        if l not in shape:raise ValueError((name,l))
        for b in boxes(txt):shape[l].insert(b)
    loc=region()
    for geom in shape.values():loc+=geom
    assert not loc.is_empty(),name
    window=loc.sized((6000 if 'DIRECTION OUTPUT' in body else 1200)*u)
    windows.insert(window)
    counts={}
    for l in layers:
        owned=region()
        for level,*r in info['segments']:
            if level==l:owned.insert(raw(r))
        added=(owned&window)-shape[l]
        # Some nominal wire edges have finer GDS rounding. Intersect first,
        # and keep only inward rounded integer-nm geometry.
        added=added&material[l]
        for r in emit(added):shape[l].insert(raw(r))
        pins[l].insert(shape[l])
        counts[l]=round(added.area()*layout.dbu**2,8)
    by_pin[name]=counts
    h=body.split('    PORT\n',1)[0]+'    PORT\n'
    for l in shape:
        if not shape[l].is_empty():h+='      LAYER '+l+' ;\n'+lef_rects(emit(shape[l]))
    return '  PIN '+name+'\n'+h+'    END\n  END '+name
prefix=re.sub(r'^  PIN (\S+)\n(.*?)^  END \1$',revise,prefix,flags=re.S|re.M)
assert len(by_pin)==847
windows=windows.merged()
assert (windows.sized(200*u)-crop).is_empty()
summary={}
for l in layers:
    pat=r'(?ms)^    LAYER '+l+r' ;\n(.*?)(?=^    LAYER|^  END|\Z)'
    match=re.search(pat,obs)
    orig=region()
    for b in boxes(match[1]):orig.insert(b)
    orig=orig.merged(); ps=pins[l].merged()
    scope=windows & orig
    bare=material[l]-ps
    near=ps.sized(175*u)
    guard=(bare.sized(200*u)-near)+(bare.sized(64*u)&near)
    # Never release physical foreign metal. Port metal is visible to the router.
    wanted=(orig-scope)+((guard-ps)&scope)
    rs=emit(wanted,True)
    actual=region()
    for r in rs:actual.insert(raw(r))
    actual=actual.merged()
    opening=orig-actual
    assert ((opening&material[l])-ps).is_empty(),l
    assert (opening-windows).is_empty(),l
    summary[l]={'opened_um2':opening.area()*layout.dbu**2,'foreign_metal_exposed_um2':0,'rectangles':len(rs)}
    obs=obs[:match.start()]+'    LAYER '+l+' ;\n'+lef_rects(rs)+obs[match.end():]
(o/'armC_corridors.lef').write_text(prefix+'  OBS\n'+obs)
(o/'landing.json').write_text(json.dumps(dict(layers=summary,nets=len(by_pin),changed={n:v for n,v in by_pin.items() if any(v.values())}),indent=1))
print(summary,{n:by_pin[n] for n in ('clk_c0','clk_c1','clk_c2','so_row[11]')})
