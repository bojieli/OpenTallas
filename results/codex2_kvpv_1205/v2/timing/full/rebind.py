import hashlib
import json
from pathlib import Path
import odb

root = Path('/out')
kit = root / 'kit'
results = kit / 'run/results/asap7/dp_kv3_pv_v2/base'
db = odb.dbDatabase.create()
odb.read_db(db, str(root / (root / 'selected-input.sha256').read_text().split()[1]))
block = db.getChip().getBlock()

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def terms(master):
    return {t.getName(): (str(t.getIoType()), str(t.getSigType())) for t in master.getMTerms()}

def snapshot(inst):
    b = inst.getBBox()
    pins = {t.getMTerm().getName(): (t.getNet().getName() if t.getNet() else None)
            for t in inst.getITerms()}
    return (b.xMin(), b.yMin(), b.xMax(), b.yMax(), str(inst.getOrient()),
            str(inst.getPlacementStatus()), pins)

instances = {}
for inst in block.getInsts():
    instances.setdefault(inst.getMaster().getName(), []).append(inst)
# Remove the inherited global-routing and DRT pin-access catalog from our private
# in-memory copy. The exact macro views require fresh access point assignment.
assert len(block.getNets()) > 300000
old_guide_nets = 0
old_guide_count = 0
for n in block.getNets():
    guides = n.getGuides()
    if guides:
        old_guide_nets += 1
        old_guide_count += len(guides)
        n.clearGuides()
assert old_guide_count > 1000000 and old_guide_nets > 100000, (old_guide_count, old_guide_nets)
assert not any(n.getGuides() for n in block.getNets())
max_index = max(i.getPinAccessIdx() for i in block.getInsts())
for i in block.getInsts():
    i.setPinAccessIdx(-1)
for targets in instances.values():
    m = targets[0].getMaster()
    for term in m.getMTerms():
        for pin in term.getMPins():
            for k in range(max(16,max_index+1)):
                pin.clearPinAccess(k)
# clearPinAccess frees pin-owned access points. Retrieve the survivors only now.
for ap in list(block.getAccessPoints()):
    odb.dbAccessPoint.destroy(ap)
assert len(block.getAccessPoints()) == 0
print("KVPV_FULL_FRESH",old_guide_nets,old_guide_count,"guides erased", "max_access_index", max_index, flush=True)
six = "net255867 net255888 net255849 net458863 net458859 net458866".split()
def ranges():
    result={}
    for nn in six:
        n = block.findNet(nn)
        assert n and str(n.getSigType())=="SIGNAL", nn
        result[nn]=[odb.dbIntProperty.find(n,k).getValue() for k in ("ot_grt_min_layer","ot_grt_max_layer")]
    assert all(v==[6,8] for v in result.values()),result
    return result
before_ranges = ranges()
proof = {}
for receipt in sorted((root / 'views').glob('*/receipt.json')):
    r = json.loads(receipt.read_text())
    view, = receipt.parent.glob('*.lef')
    name = view.stem
    base = root / 'original_views' / (name + '.lef')
    assert digest(base) == r['base_sha256'] and digest(view) == r['out_sha256'], name
    assert not r.get('pins_without_access') and r['verdict'] == 'OK', (name, r['verdict'])
    old = db.findMaster(name)
    lib = odb.read_lef(db, str(view))
    new = lib.findMaster(name)
    assert (old.getWidth(),old.getHeight(),str(old.getType())) == (new.getWidth(),new.getHeight(),str(new.getType())), name
    a, b = terms(old), terms(new)
    assert a.keys() == b.keys(), name
    clocks = []
    for p, (io,use) in a.items():
        if b[p] != (io,use):
            assert use == 'CLOCK' and b[p] == (io,'SIGNAL'), (name,p,a[p],b[p])
            new.findMTerm(p).setSigType('CLOCK')
            clocks.append(p)
    assert terms(old) == terms(new), name
    targets = instances[name]
    before, after = len(old.getObstructions()), len(new.getObstructions())
    for i in targets:
        snap = snapshot(i)
        assert i.swapMaster(new) and snapshot(i) == snap, i.getName()
    oldlib = old.getLib()
    if hasattr(odb.dbMaster,'destroy'):
        odb.dbMaster.destroy(old)
    elif len(oldlib.getMasters()) == 1:
        odb.dbLib.destroy(oldlib)
    else:
        raise ValueError('cannot release old master '+name)
    assert sum(m.getName()==name for lib in db.getLibs() for m in lib.getMasters())==1
    proof[name]={'instances':len(targets),'pins':len(a),'clock_classes_restored':clocks,
                 'obs_before':before,'obs_after':after,'layers':r['layers'],
                 'base_sha256':r['base_sha256'],'out_sha256':r['out_sha256']}
    print('CODEX2_KVPV_VIEW', name, proof[name], flush=True)
assert len(proof) == 3 and ranges() == before_ranges
assert {n:v["instances"] for n,v in proof.items()} == {"kv3_pv_pair":8, "ot_qwen_tp8_pv_join_t":2, "kv_cland_w259_ns_fce84":4}
(root / 'structural_inputs.json').write_text(json.dumps({"old_guided_nets":old_guide_nets,"old_guides":old_guide_count,"new_guides":0,"new_access_points":0,"named_ranges":before_ranges},indent=2)+"\n")
odb.write_db(db, str(results / '4_cts.odb'))
(root / 'bound.json').write_text(json.dumps(proof,indent=2)+'\n')
