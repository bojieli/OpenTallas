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
targets = [tap for tap in tree['taps'] if tap['part'] in {'lep0N', 'lep0N_h', 'lep0N_w'}]
assert len(targets) == 311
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
        if cell not in parents:
            assert cell == 'b0'
            break
        cell = parents[cell]
branches = defaultdict(set)
for child, parent in parents.items():
    branches[parent].add(child)
loaded = core | set().union(*(branches[cell] for cell in core))
pin_sites = [tap['xy'] for tap in targets]
coords = [tree['sites'][cell] for cell in loaded] + pin_sites
window = [min(x for x, _ in coords) - 40, min(y for _, y in coords) - 40,
          max(x for x, _ in coords) + 40, max(y for _, y in coords) + 40]
names = {root.getNet().getName()}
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
# Restore real lower-layer tracks before clipping tracks to the coordinate window.
region_drt.restore_pin_tracks(odb, block, db.getTech(), block.getDbUnitsPerMicron())
os.environ['DRD_OUT'] = '/out/region.odb'
config = {'win': window, 'name': 'HEAD_LEP', 'like_full': True, 'gcell_um': 0.72}
Path('/out/cut_inputs.json').write_text(json.dumps({
    'window_um': window, 'root': 'ck_b0', 'target_taps': len(targets),
    'clock_cells_on_paths': len(core), 'clock_cells_with_branch_loads': len(loaded),
    'clock_nets': len(names)}, indent=2) + '\n')
print('REGION', window, len(core), len(loaded), len(names), flush=True)
region_drt.cut(db, config)
