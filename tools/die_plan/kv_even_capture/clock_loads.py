"""Trace clock ports through the exact hard-core ODB used by a corridor stream."""
import collections
import hashlib
import json
import os
from pathlib import Path

import odb

db = odb.dbDatabase.create()
path = Path(os.environ["CHILD_DB"])
odb.read_db(db, str(path))
block = db.getChip().getBlock()
ports = {}
for port in block.getBTerms():
    name = port.getName()
    if "__clk" not in name:
        continue
    todo = [port.getNet()]
    seen = set()
    loads = collections.Counter()
    while todo:
        net = todo.pop()
        if net is None or net.getName() in seen:
            continue
        seen.add(net.getName())
        for term in net.getITerms():
            if term.getIoType() != "INPUT":
                continue
            inst = term.getInst()
            master = inst.getMaster().getName()
            if master.startswith(("BUF", "INV", "HB")):
                todo.extend(t.getNet() for t in inst.getITerms() if t.getIoType() == "OUTPUT")
            else:
                loads[master + "/" + term.getMTerm().getName()] += 1
    ports[name] = dict(direct=len(port.getNet().getITerms()), nets=len(seen), loads=dict(loads))
summary = dict(master=block.getName(), odb_sha256=hashlib.sha256(path.read_bytes()).hexdigest(), ports=ports)
Path("/work", block.getName() + ".json").write_text(json.dumps(summary, indent=2)+"\n")
print("CLOCK_LOADS", block.getName(), {n: sum(v["loads"].values()) for n, v in ports.items()})
