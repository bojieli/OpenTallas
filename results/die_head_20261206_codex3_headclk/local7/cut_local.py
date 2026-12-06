"""Cut the measured die clock paths to the three LEP pieces from the GRT ODB."""
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import odb

sys.path.insert(0, '/out')
import region_drt

tree = json.loads(Path('/work/clock/tree.json').read_text())
parents = tree['parent_of']
entry_cell = 'b284'
targets = [tap for tap in tree['taps'] if tap['part'] in {'lep0N', 'lep0N_h'}]
assert len(targets) == 220
db = odb.dbDatabase.create()
odb.read_db(db, '/source.odb')
block = db.getChip().getBlock()
root = block.findBTerm('root')
assert root is not None and root.getNet() is not None
core = set()
drivers = {}
for tap in targets:
    port = tap['port']
    term = block.findBTerm(port)
    if term is None or term.getNet() is None:
        raise ValueError(f'missing routed clock port {port}')
    match = [pin.getInst().getName()[3:] for pin in term.getNet().getITerms()
             if pin.getMTerm().getIoType() == 'OUTPUT' and pin.getInst().getName().startswith('ck_')]
    if len(match) != 1:
        raise ValueError(f'{port} has {len(match)} physical clock drivers')
    driver = match[0]
    expected = tap.get('driver', tree['node_buf'][str(tap['node'])])
    if driver != expected and parents.get(driver) != expected:
        raise ValueError(f'{port}: physical driver {driver} is not downstream of {expected}')
    drivers[port] = driver
Path('/out/drivers.json').write_text(json.dumps(drivers, indent=2) + '\n')
for tap in targets:
    cell = drivers[tap['port']]
    while cell not in core:
        core.add(cell)
        if cell == entry_cell:
            break
        if cell not in parents:
            raise ValueError(f'target {tap["port"]} has no path through {entry_cell}')
        cell = parents[cell]
branches = defaultdict(set)
for child, parent in parents.items():
    branches[parent].add(child)
loaded = core | set().union(*(branches[cell] for cell in core))
pin_sites = [tap['xy'] for tap in targets]
coords = [tree['sites'][cell] for cell in loaded] + pin_sites
window = [min(x for x, _ in coords) - 40, min(y for _, y in coords) - 40,
          max(x for x, _ in coords) + 40, max(y for _, y in coords) + 40]
names = set()
for cell in sorted(core):
    inst = block.findInst(f'ck_{cell}')
    if inst is None:
        raise ValueError(f'expected clock instance {cell} is absent')
    for pin in inst.getITerms():
        if pin.getNet() is not None:
            names.add(pin.getNet().getName())
for tap in targets:
    term = block.findBTerm(tap['port'])
    if term is None or term.getNet() is None or term.getNet().getName() not in names:
        raise ValueError(f'expected tap {tap["port"]} is not on the routed clock graph')
for net in list(block.getNets()):
    if net.getName() not in names:
        odb.dbNet.destroy(net)
for inst in list(block.getInsts()):
    name = inst.getName()
    if name.startswith('ck_') and name[3:] not in loaded:
        odb.dbInst.destroy(inst)
# The source stem is part of the local fixture. The 220 target tap shapes are unchanged.
entry = block.findInst(f'ck_{entry_cell}').findITerm('A')
entry_net = entry.getNet()
old_root = block.findBTerm('root')
if old_root is not None:
    odb.dbBTerm.destroy(old_root)
box = entry.getBBox()
center_x = (box.xMin() + box.xMax()) // 2
center_y = (box.yMin() + box.yMax()) // 2
x = 9 + round((center_x + 216 - 9) / 36) * 36
m2 = db.getTech().findLayer('M2')
m3 = db.getTech().findLayer('M3')
root_port = odb.dbBTerm_create(entry_net, 'root')
root_port.setIoType('INPUT')
root_port.setSigType('CLOCK')
root_pin = odb.dbBPin_create(root_port)
root_pin.setPlacementStatus('FIRM')
odb.dbBox_create(root_pin, m3, x - 9, center_y - 63, x + 9, center_y + 63)
for guide in list(entry_net.getGuides()):
    odb.dbGuide.destroy(guide)
rect = odb.Rect(center_x - 540, center_y - 540, x + 540, center_y + 540)
for layer in (m2, m3):
    odb.dbGuide_create(entry_net, layer, layer, rect, False)
# Restore real lower-layer tracks before clipping tracks to the coordinate window.
region_drt.restore_pin_tracks(odb, block, db.getTech(), block.getDbUnitsPerMicron())
os.environ['DRD_OUT'] = '/out/region.odb'
config = {'win': window, 'name': 'HEAD_LEP', 'like_full': True, 'gcell_um': 0.72}
Path('/out/cut_inputs.json').write_text(json.dumps({
    'window_um': window, 'root': f'ck_{entry_cell}', 'target_taps': len(targets),
    'clock_cells_on_paths': len(core), 'clock_cells_with_branch_loads': len(loaded),
    'clock_nets': len(names)}, indent=2) + '\n')
print('REGION', window, len(core), len(loaded), len(names), flush=True)
region_drt.cut(db, config)
