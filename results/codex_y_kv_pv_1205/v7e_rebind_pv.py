"""Rebind the eight v7e PV-pair instances before global routing with OpenROAD -python.

Mount the kit at /work and the ABSTRACT-EXACT formed5 LEF and its receipt
at /view. Input is the original 4_cts.odb. The result is 4_cts.exact.odb.
The bound clock pin has been promoted to CLOCK in the historical CTS database.
"""
import hashlib, json
from pathlib import Path
import odb

source = Path('/view')
result = Path('/work/run/results/asap7/dp_kv3_pv_v7e/base')
name = 'kv3_pv_pair'
receipt = json.loads((source / 'receipt.json').read_text())
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
base = Path('/work/macros') / (name+'.lef')
view = source / (name+'.lef')
assert sha(base)==receipt['base_sha256'] and sha(view)==receipt['out_sha256']
assert set(receipt['layers'])=={'M4','M5'} and not receipt['pins_without_access']
db=odb.dbDatabase.create()
odb.read_db(db,str(result/'4_cts.odb'))
block=db.getChip().getBlock()
old=db.findMaster(name)
lib=odb.read_lef(db,str(view))
new=lib.findMaster(name)
assert new and new.getId()!=0
assert (old.getWidth(),old.getHeight(),old.getType())==(new.getWidth(),new.getHeight(),new.getType())
def pins(master):
    return {(t.getName(),str(t.getIoType()),str(t.getSigType())) for t in master.getMTerms()}
print("PIN_DIFFERENCES",sorted(pins(old)-pins(new))[:25],sorted(pins(new)-pins(old))[:25],len(pins(old)-pins(new)),flush=True)
expected_clock = 's1__clk[0]'
assert pins(old)-pins(new)=={(expected_clock,'INPUT','CLOCK')}
assert pins(new)-pins(old)=={(expected_clock,'INPUT','SIGNAL')}
new.findMTerm(expected_clock).setSigType('CLOCK')
assert pins(old)==pins(new)
def bounds(inst):
    b=inst.getBBox()
    return (b.xMin(),b.yMin(),b.xMax(),b.yMax(),str(inst.getOrient()),str(inst.getPlacementStatus()))
def nets(inst):
    return {t.getMTerm().getName():(t.getNet().getName() if t.getNet() else None) for t in inst.getITerms()}
targets=[i for i in block.getInsts() if i.getMaster().getName()==name]
assert len(targets)==8
before=len(list(old.getObstructions()))
after=len(list(new.getObstructions()))
assert after>before
for inst in targets:
    geometry=bounds(inst)
    wiring=nets(inst)
    assert inst.swapMaster(new),inst.getName()
    assert bounds(inst)==geometry and nets(inst)==wiring,inst.getName()
oldlib=old.getLib()
if hasattr(odb.dbMaster,'destroy'):
    odb.dbMaster.destroy(old)
elif len(list(oldlib.getMasters()))==1:
    odb.dbLib.destroy(oldlib)
else:
    raise RuntimeError('old master still visible to router')
assert sum(m.getName()==name for lib in db.getLibs() for m in lib.getMasters())==1
assert len(list(db.findMaster(name).getObstructions()))==after
odb.write_db(db,str(result/'4_cts.exact.odb'))
print('CODEX_Y_REBOUND',name,'instances',len(targets),'pin_count',len(pins(new)),'obs',before,after,flush=True)
