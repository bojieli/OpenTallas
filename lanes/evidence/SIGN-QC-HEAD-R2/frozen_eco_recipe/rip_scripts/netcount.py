# openroad -python netcount.py ODB -> one JSON line: signal nets, wired, open (>=2 connections and no wire), names of open nets (first 20)
import json, sys
import odb
db = odb.dbDatabase.create()
odb.read_db(db, sys.argv[1])
blk = db.getChip().getBlock()
sig = wired = 0
opens = []
for n in blk.getNets():
    if n.isSpecial() or n.getSigType() in ("POWER", "GROUND"):
        continue
    conns = len(n.getITerms()) + len(n.getBTerms())
    if conns < 2:
        continue
    sig += 1
    if n.getWire() is not None:
        wired += 1
    else:
        opens.append(n.getName())
print("NETCOUNT " + json.dumps({"signal_nets": sig, "wired": wired, "open": len(opens), "open_names": opens[:20]}))
