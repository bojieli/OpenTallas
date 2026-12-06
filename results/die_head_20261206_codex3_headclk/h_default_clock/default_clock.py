"""Use default routing rules on local clocks without changing the CTS netlist."""
import odb

db = odb.dbDatabase.create()
odb.read_db(db, '/input.odb')
block = db.getChip().getBlock()
count = 0
for net in block.getNets():
    if net.getSigType() != 'CLOCK' or net.getNonDefaultRule() is None:
        continue
    net.setNonDefaultRule(None)
    if net.getNonDefaultRule() is not None:
        raise ValueError(f'could not clear routing rule for {net.getName()}')
    count += 1
if count == 0:
    raise ValueError('expected non-default routing rules on the H clock nets')
print(f'H_DEFAULT_CLOCK removed local NDR on {count} clock nets', flush=True)
odb.write_db(db, '/out/4_cts.odb')
