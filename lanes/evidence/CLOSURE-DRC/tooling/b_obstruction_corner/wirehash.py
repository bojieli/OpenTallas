"""per-net wire fingerprint (QC-DRC-REPAIR2, same definition as S81 t15_wirehash: sha1 of the raw dbWire stream). env ODB, OUT"""
import odb, os, hashlib
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["ODB"]); blk = db.getChip().getBlock()
with open(os.environ["OUT"], "w") as f:
    for n in blk.getNets():
        if n.isSpecial(): continue
        w = n.getWire()
        if not w: f.write(f"{n.getName()}\tNOWIRE\n"); continue
        h = hashlib.sha1(); k = w.length()
        for i in range(k): h.update(f"{w.getOpcode(i)},{w.getData(i)};".encode())
        f.write(f"{n.getName()}\t{k}\t{h.hexdigest()}\n")
