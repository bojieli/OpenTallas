"""Map recovered-clock leaf-driver names to their physical branch ancestors."""
import csv
import os
from pathlib import Path
import re
import odb

db = odb.dbDatabase.create()
odb.read_db(db, '/seed/5_2_route.odb')
block = db.getChip().getBlock()
with open('/seed/sinks_FF.tsv') as source:
    leafs = {row[1] for row in csv.reader(source, delimiter='\t')}

def upstream(inst):
    inputs = [pin for pin in inst.getITerms() if pin.isInputSignal()]
    if len(inputs) != 1:
        return None
    net = inputs[0].getNet()
    if net is None:
        return None
    drivers = [pin.getInst() for pin in net.getITerms() if pin.isOutputSignal()]
    return drivers[0] if len(drivers) == 1 else None

with open('/out/ancestors.tsv','w') as sink:
    for leaf in sorted(leafs):
        inst = block.findInst(leaf)
        names = []
        while inst:
            name = inst.getName()
            if name in names:
                raise ValueError(f'cycle from {leaf} at {name}')
            names.append(name)
            inst = upstream(inst)
        roots = [name for name in names if re.fullmatch(r'clkbuf_0_(?:rck_r[0-9]+(?:_regs)?|clk_t[0-9]+)',name)]
        sink.write('\t'.join((leaf, ','.join(roots), ','.join(names)))+'\n')
print('LEAVES',len(leafs))

