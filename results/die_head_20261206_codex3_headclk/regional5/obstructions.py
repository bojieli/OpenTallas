"""Limit the DRT obstruction index to guide neighborhoods and verify the coverage."""
import hashlib
import json
import sys
from pathlib import Path

import odb

sys.path.insert(0, '/out')
from region_drt import wire_shapes

def bbox(box):
    return box.xMin(), box.yMin(), box.xMax(), box.yMax()

def tiles(box, pitch, margin=0):
    x0, y0, x1, y1 = box
    for y in range((y0 - margin) // pitch, (y1 + margin) // pitch + 1):
        for x in range((x0 - margin) // pitch, (x1 + margin) // pitch + 1):
            yield x, y

def load(path):
    db = odb.dbDatabase.create()
    odb.read_db(db, path)
    return db, db.getChip().getBlock()

def prepare():
    db, block = load('/out/region.odb')
    dbu = block.getDbUnitsPerMicron()
    pitch = 8 * dbu
    mask = set()
    for net in block.getNets():
        for guide in net.getGuides():
            mask.update(tiles(bbox(guide.getBox()), pitch, 12 * dbu))
    if not mask:
        raise ValueError('no physical route guide neighborhood')
    kept = removed = 0
    for ob in list(block.getObstructions()):
        if any(key in mask for key in tiles(bbox(ob.getBBox()), pitch)):
            kept += 1
        else:
            odb.dbObstruction.destroy(ob)
            removed += 1
    data = {'pitch_dbu': pitch, 'guide_expansion_um': 12, 'coverage_guard_um': 2,
            'kept_obstructions': kept, 'removed_obstructions': removed,
            'tiles': sorted(mask)}
    Path('/out/obstruction_scope.json').write_text(json.dumps(data) + '\n')
    print(f'Routing scope {len(mask)} bins, {kept} obstruction rectangles retained, '
          f'{removed} outside scope', flush=True)
    odb.write_db(db, '/out/region_scoped.odb')

def verify():
    db, block = load('/out/combo_drt.odb')
    scope = json.loads(Path('/out/obstruction_scope.json').read_text())
    mask = {tuple(pair) for pair in scope['tiles']}
    pitch = scope['pitch_dbu']
    margin = scope['coverage_guard_um'] * block.getDbUnitsPerMicron()
    layers = {layer.getName() for layer in db.getTech().getLayers()}
    checked = 0
    for net in block.getNets():
        for layer, box, kind, _ in wire_shapes(odb, net, layers):
            if not all(key in mask for key in tiles(box, pitch, margin)):
                raise ValueError(f'routed shape left the verified obstruction scope: '
                                 f'{net.getName()} {layer} {kind} {box}')
            checked += 1
    if not checked:
        raise ValueError('no routed wire shapes verified')
    digest = hashlib.sha256()
    with Path('/out/combo_drt.odb').open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    sha = digest.hexdigest()
    result = {'routed_shapes': checked, 'adjacent_clearance_um': scope['coverage_guard_um'],
              'routed_odb_sha256': sha}
    Path('/out/obstruction_coverage.json').write_text(json.dumps(result) + '\n')
    print(f'All {checked} clock routing shapes stayed inside the obstruction index scope plus guard')

if Path('/out/combo_drt.odb').exists():
    verify()
else:
    prepare()
