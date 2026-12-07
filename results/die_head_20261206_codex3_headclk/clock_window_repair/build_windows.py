from pathlib import Path
import json
import os
import sys
import odb

sys.path.insert(0, '/out')
import region_drt

targets = ('ck_n8559', 'ck_pn8371_t_lep0N__clk_t9_6', 'ck_n8593')
records = []

def extents(rect):
    return (rect.xMin(), rect.yMin(), rect.xMax(), rect.yMax())

def intersect(a, b):
    return max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])

def pin_identity(net):
    return (
        sorted((it.getInst().getName(), it.getMTerm().getName()) for it in net.getITerms()),
        sorted(bt.getName() for bt in net.getBTerms()),
    )

for i, target in enumerate(targets):
    db = odb.dbDatabase.create()
    odb.read_db(db, '/out/source_clock.odb')
    block = db.getChip().getBlock()
    dbu = block.getDbUnitsPerMicron()
    tech = db.getTech()
    layers = {layer.getName(): layer for layer in tech.getLayers()}
    net = block.findNet(target)
    assert net is not None and net.getWire() is not None
    assert net.getGuides(), target
    terminals = pin_identity(net)
    bbox = [extents(guide.getBox()) for guide in net.getGuides()]
    bbox.extend(extents(it.getInst().getBBox()) for it in net.getITerms())
    bbox.extend(extents(bp.getBBox()) for bt in net.getBTerms() for bp in bt.getBPins())
    pad = 8 * dbu
    die = extents(block.getDieArea())
    win = intersect((min(r[0] for r in bbox) - pad, min(r[1] for r in bbox) - pad,
                     max(r[2] for r in bbox) + pad, max(r[3] for r in bbox) + pad), die)
    assert (win[2] - win[0]) * (win[3] - win[1]) < 0.12 * dbu * dbu * 1e6, (target, win)
    preserved = set()
    for other in list(block.getNets()):
        if other.getName() == target:
            continue
        if other.getWire() is not None:
            for layer_name, box, _, _ in region_drt.wire_shapes(odb, other, layers):
                rect = intersect(box, win)
                if rect[0] < rect[2] and rect[1] < rect[3]:
                    preserved.add((layer_name, rect))
        if other.getSigType() not in ('POWER', 'GROUND'):
            odb.dbNet.destroy(other)
    for name, rect in sorted(preserved):
        odb.dbObstruction_create(block, layers[name], *rect)
    odb.dbWire.destroy(net.getWire())

    directory = Path('/out') / f'net{i}'
    directory.mkdir(exist_ok=True)
    dst = directory / 'window.odb'
    os.environ['DRD_OUT'] = str(dst)
    os.environ['DRD_KEEP_MASTERS'] = '1'
    region_drt.cut(db, {'win': [v / dbu for v in win], 'name': f'HEADCLK_ECO{i}',
                        'like_full': True, 'gcell_um': 0.72})
    result = block.findNet(target)
    assert result is not None and pin_identity(result) == terminals, target
    assert result.getGuides(), target
    records.append({'target': target, 'window': str(dst), 'rect_um': [v / dbu for v in win],
                    'preserved_nearby_wire_rects': len(preserved), 'iterms': len(terminals[0]),
                    'bterms': len(terminals[1])})
    odb.dbDatabase.destroy(db)
Path('/out/windows.json').write_text(json.dumps(records, indent=2) + '\n')
print(json.dumps(records))
