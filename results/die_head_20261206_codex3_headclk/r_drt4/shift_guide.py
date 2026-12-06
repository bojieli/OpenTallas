import hashlib
import json
from pathlib import Path

import odb

TARGET = 'u_ist_o_h2r1_p_0/net113399'
OLD = (313500, 796860, 508440, 797430)
NEW = (313500, 795720, 508440, 796290)


def open_db(path):
    db = odb.dbDatabase.create()
    odb.read_db(db, path)
    return db, db.getChip().getBlock()


def box_coords(box):
    return box.xMin(), box.yMin(), box.xMax(), box.yMax()


def record(guide):
    return guide.getLayer().getName(), *box_coords(guide.getBox())


def other_guide_fingerprint(block):
    digest = hashlib.sha256()
    count = 0
    for net in sorted(block.getNets(), key=lambda net: net.getName()):
        if net.getName() == TARGET:
            continue
        guides = sorted(record(guide) for guide in net.getGuides())
        if guides:
            count += len(guides)
            digest.update(repr((net.getName(), guides)).encode())
            digest.update(b'\n')
    return count, digest.hexdigest()


db, block = open_db('/in/initial.odb')
net = block.findNet(TARGET)
if net is None or block.getDbUnitsPerMicron() != 1000:
    raise ValueError('unexpected source database')
guide_old = [g for g in net.getGuides() if record(g) == ('M6', *OLD)]
if len(guide_old) != 1:
    raise ValueError(f'expected one long M6 guide, found {len(guide_old)}')
old_records = sorted(record(g) for g in net.getGuides())
old_ports = sorted((t.getInst().getName(), t.getMTerm().getName(), box_coords(t.getBBox()))
                   for t in net.getITerms())
old_others = other_guide_fingerprint(block)
old = guide_old[0]
layer = old.getLayer()
odb.dbGuide_create(net, layer, old.getViaLayer(), odb.Rect(*NEW), False)
odb.dbGuide.destroy(old)

odb.write_db(db, '/out/5_1_grt.odb')
reopened, routed_block = open_db('/out/5_1_grt.odb')
patched = routed_block.findNet(TARGET)
new_records = sorted(record(g) for g in patched.getGuides())
new_ports = sorted((t.getInst().getName(), t.getMTerm().getName(), box_coords(t.getBBox()))
                   for t in patched.getITerms())
assert new_ports == old_ports, 'pin geometry changed'
assert new_records == sorted([entry for entry in old_records if entry != ('M6', *OLD)]
                             + [('M6', *NEW)]), 'unexpected guide changes on target'
assert other_guide_fingerprint(routed_block) == old_others, 'another net guide changed'
receipt = {'net': TARGET, 'layer': 'M6', 'old_box_dbu': OLD, 'new_box_dbu': NEW,
           'pins_dbu': new_ports, 'unchanged_guides': old_others[0],
           'unchanged_guide_hash': old_others[1]}
Path('/out/guide_shift.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt), flush=True)
