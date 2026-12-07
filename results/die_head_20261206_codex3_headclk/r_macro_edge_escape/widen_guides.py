import hashlib
import json
from pathlib import Path
import odb

database = odb.dbDatabase.create()
odb.read_db(database, '/work/5_1_grt.odb')
block = database.getChip().getBlock()
macro = block.findInst('u_rg3.u_pair')
nets = {it.getNet().getName() for it in macro.getITerms() if it.getNet()}
low, high = 509580, 510150
new_high = low + 10 * (high - low)

def descriptor(net, guide):
    box = guide.getBox()
    via = guide.getViaLayer()
    return (net.getName(), guide.getLayer().getName(), via.getName() if via else None,
            box.xMin(), box.yMin(), box.xMax(), box.yMax(),
            guide.isCongested(), guide.isConnectedToTerm(), guide.isJumper())

def target(desc):
    return (desc[0] in nets and desc[1] == 'M6' and desc[4] == low
            and desc[6] == high and desc[5] - desc[3] >= 11400)

def snapshot():
    return sorted(descriptor(n, g) for n in block.getNets() for g in n.getGuides())

before = snapshot()
changes = {}
for name in sorted(nets):
    n = block.findNet(name)
    for old in list(n.getGuides()):
        desc = descriptor(n, old)
        if not target(desc):
            continue
        box = odb.Rect(desc[3], desc[4], desc[5], new_high)
        updated = odb.dbGuide_create(n, old.getLayer(), old.getViaLayer(), box, old.isCongested())
        updated.setIsConnectedToTerm(old.isConnectedToTerm())
        updated.setIsJumper(old.isJumper())
        new = descriptor(n, updated)
        assert new[:6] == desc[:6] and new[6] == new_high and new[7:] == desc[7:]
        changes[desc] = new
        odb.dbGuide_destroy(old)
assert len(changes) == 44 and any(d[0] == 'net124926' for d in changes)
after = snapshot()
assert after == sorted(changes.get(d,d) for d in before)
receipt = dict(original_guides=len(before), modified_guides=len(changes),
               original_span_dbu=high-low, modified_span_dbu=new_high-low,
               all_other_guides_preserved=True, affected_nets=sorted({d[0] for d in changes}),
               guide_sha256_before=hashlib.sha256(repr(before).encode()).hexdigest(),
               guide_sha256_after=hashlib.sha256(repr(after).encode()).hexdigest())
Path('/work/guide_receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
odb.write_db(database, '/result/5_1_grt.odb')
print(json.dumps(receipt))
