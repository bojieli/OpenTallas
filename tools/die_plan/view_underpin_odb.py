# openroad -python -exit odb_underpin.py ; env VR_DIR, LEF_DIR, IN_ODB, OUT_ODB : delete the redundant under-pin OBS copies from the DB's masters
import os, sys, glob, json
sys.path.insert(0, os.environ["VR_DIR"])
import view_eol_rule as V
import odb
db = odb.dbDatabase.create()
odb.read_db(db, os.environ["IN_ODB"])
dbu = db.getTech().getDbUnitsPerMicron()
rep = {}
for lef in sorted(glob.glob(os.environ["LEF_DIR"] + "/*.lef")):
    t = open(lef).read()
    drop = {(L, q) for L, _, _, _, q in V.underpin(V.parse(t))}
    if not drop:
        continue
    name = [l.split()[1] for l in t.splitlines() if l.startswith("MACRO ")][0]
    m = db.findMaster(name)
    if m is None:
        continue
    gone = []
    for b in m.getObstructions():
        L = b.getTechLayer()
        if L is None:
            continue
        r = tuple(round(v * 1000 / dbu) for v in (b.xMin(), b.yMin(), b.xMax(), b.yMax()))
        if (L.getName(), r) in drop:
            gone.append((b, (L.getName(), r)))
    for b, _ in gone:
        odb.dbBox.destroy(b)
    rep[name] = dict(wanted=len(drop), removed=len(gone), distinct=len({k for _, k in gone}))
odb.write_db(db, os.environ["OUT_ODB"])
print("UNDERPIN", json.dumps(rep))
