# repair_gate.py gate5 helper.  openroad -python repair_gate_netcount.py ODB [NETS.txt] -> one NETCOUNT JSON line:
# signal nets (non-special, non-PG, >= 2 connections), wired, open (no wire), names of open nets (first 20); with NETS.txt also the
# names absent from the database and the names present without a wire.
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
rep = {"signal_nets": sig, "wired": wired, "open": len(opens), "open_names": opens[:20]}
if len(sys.argv) > 2:
    names = [x.strip() for x in open(sys.argv[2]) if x.strip()]
    missing, unwired = [], []
    for nm in names:
        n = blk.findNet(nm)
        if n is None:
            missing.append(nm)
        elif n.getWire() is None:
            unwired.append(nm)
    rep.update({"nets_listed": len(names), "nets_missing": len(missing), "nets_unwired": len(unwired),
                "nets_missing_names": missing[:20], "nets_unwired_names": unwired[:20]})
print("NETCOUNT " + json.dumps(rep))
