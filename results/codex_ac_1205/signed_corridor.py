import hashlib
import json
import math
import re
from pathlib import Path
import pya
base = Path('/base')
root = Path('/work')
for gds in sorted(root.glob('*.gds')):
    master = gds.name.split('__')[0]
    original = base / (master + '.lef')
    source = original.read_text()
    receipt = json.loads(gds.with_suffix('.gds.json').read_text())
    assert receipt['view_lef_sha256'] == hashlib.sha256(original.read_bytes()).hexdigest()
    layout = pya.Layout()
    layout.read(str(gds))
    top = layout.cell(master)
    assert top is not None
    unit = layout.dbu
    scale = round(0.001 / unit)
    assert abs(scale * unit - 0.001) < 1e-9
    um = lambda u: round(u/unit)
    whole = pya.Box(0, 0, um(216), um(216))
    window = pya.Region(pya.Box(0, um(96), um(216), um(120)))
    window += pya.Region(pya.Box(um(96), 0, um(120), um(216)))
    window.merge()
    head, obs = source.split('  OBS\n')
    records = {}
    for layer, number in [('M4',40), ('M5',50)]:
        real = pya.Region()
        for li in layout.layer_indexes():
            if layout.get_info(li).layer == number:
                real += pya.Region(top.begin_shapes_rec(li))
        real = (real & window).merged()
        assert real.area() > 0
        pins = pya.Region()
        selected = False
        for line in head.splitlines():
            fields = line.strip().split()
            if fields[:1] == ['LAYER']:
                selected = fields[1] == layer
            if selected and fields[:1] == ['RECT']:
                pins.insert(pya.Box(*[um(float(x)) for x in fields[1:5]]))
        # Every rectangle rounds outward to the parent's 1 nm database grid.
        # The only holes in covered real metal are the original conducting pin shapes.
        wanted = ((real.sized(um(.048)) & window) - pins).merged()
        wanted += pya.Region(whole) - window
        rects = set()
        cover = pya.Region()
        for shape in wanted.merged().decompose_trapezoids_to_region().each():
            bb = shape.bbox()
            rect = (bb.left//scale,bb.bottom//scale,-(-bb.right//scale),-(-bb.top//scale))
            rects.add(rect)
            cover.insert(pya.Box(*[a*scale for a in rect]))
        uncovered = real - (cover + pins)
        assert uncovered.is_empty(), (master, layer, uncovered.area())
        pattern = r'(    LAYER '+layer+r' ;\n)(?:     RECT [^\n]*\n)+'
        match = re.search(pattern, obs)
        assert match and 'RECT  0 0 216 216 ;' in match[0] and match[0].count('RECT') == 1
        geometry = ''.join('     RECT  '+' '.join(f'{a/1000:.3f}' for a in r)+' ;\n' for r in sorted(rects))
        obs = obs[:match.start()]+match[1]+geometry+obs[match.end():]
        records[layer] = dict(rectangles=len(rects), real_in_window_um2=real.area()*unit*unit, uncovered_um2=0)
    dest = root / (master + '.lef')
    dest.write_text(head+'  OBS\n'+obs)
    print(master,records,flush=True)
    (root/(master+'.json')).write_text(json.dumps(dict(layers=records, source_sha256=receipt['view_lef_sha256'],
        lef_sha256=hashlib.sha256(dest.read_bytes()).hexdigest(), gds=gds.name),indent=2)+'\n')
