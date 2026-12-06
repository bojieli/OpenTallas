import hashlib
import json
from pathlib import Path
import odb

root = Path('/out')
kit = root / 'kit'
results = kit / 'run/results/asap7/dp_kv3_pv_v2/base'
db = odb.dbDatabase.create()
odb.read_db(db, str(results / '4_cts.stock.odb'))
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
proof = {}
for receipt in sorted((root / 'views').glob('*/receipt.json')):
    r = json.loads(receipt.read_text())
    view, = receipt.parent.glob('*.lef')
    name = view.stem
    base = kit / 'macros' / (name + '.lef')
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
assert len(proof) == 3
odb.write_db(db, str(results / '4_cts.odb'))
(root / 'bound.json').write_text(json.dumps(proof,indent=2)+'\n')
