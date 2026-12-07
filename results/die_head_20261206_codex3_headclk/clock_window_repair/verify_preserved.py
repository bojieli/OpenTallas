from pathlib import Path
import hashlib
import json
import sys
import odb

sys.path.insert(0, '/out')
from region_drt import wire_shapes

targets = {'ck_n8559', 'ck_pn8371_t_lep0N__clk_t9_6', 'ck_n8593'}

def extents(rect):
    return rect.xMin(), rect.yMin(), rect.xMax(), rect.yMax()

def snapshot(path):
    db = odb.dbDatabase.create()
    odb.read_db(db, path)
    block = db.getChip().getBlock()
    layers = {layer.getName() for layer in db.getTech().getLayers()}
    insts = {inst.getName(): (inst.getMaster().getName(), inst.getLocation(), inst.getOrient())
             for inst in block.getInsts()}
    nets = {}
    routes = {}
    for net in block.getNets():
        name = net.getName()
        nets[name] = (
            sorted((it.getInst().getName(), it.getMTerm().getName()) for it in net.getITerms()),
            sorted((bt.getName(), sorted((box.getTechLayer().getName(), extents(box))
                                        for pin in bt.getBPins() for box in pin.getBoxes()))
                   for bt in net.getBTerms()),
        )
        routes[name] = sorted((layer, rect, kind) for layer, rect, kind, _ in wire_shapes(odb, net, layers))
    odb.dbDatabase.destroy(db)
    return insts, nets, routes

original = '/out/source_clock.odb'
repaired = '/out/combo_drt.odb'
prior = snapshot(original)
new = snapshot(repaired)
assert prior[:2] == new[:2], 'clock connectivity, ports, or placements changed'
changed = {name for name in prior[2] if prior[2][name] != new[2][name]}
assert changed == targets, sorted(changed)
scan = json.loads(Path('/out/clock_short_scan.json').read_text())
assert scan['shorts'] == 0
digest = hashlib.sha256()
with Path(repaired).open('rb') as stream:
    for chunk in iter(lambda: stream.read(1024 * 1024), b''):
        digest.update(chunk)
sha = digest.hexdigest()
coverage = json.loads(Path('/out/obstruction_coverage.json').read_text())
assert sha == coverage['routed_odb_sha256']
result = {'routed_odb_sha256': sha, 'all_layer_shorts': scan['shorts'],
          'changed_wire_nets': sorted(changed), 'preserved_wire_nets': len(new[2]) - len(changed),
          'preserved_instances': len(new[0]), 'preserved_net_connections': len(new[1])}
Path('/out/repair_geometry.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result))
