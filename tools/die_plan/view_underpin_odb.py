#!/usr/bin/env python3
"""view_underpin_odb.py -- apply view_eol_rule.strip_underpin (C-VIEW-UNDERPIN-OBS) to a routed DB.  openroad -python -exit view_underpin_odb.py
env IN_ODB, OUT_ODB, LEF_DIR (the kit macros).  odb.dbBox.destroy on a master obstruction is a silent no-op (measured 12-04), so the corrected LEF is
read into a new library of the same DB and every instance is swapped to it (same master name, same pins); the swap is checked by obstruction count."""
import glob, json, os, sys, tempfile
from pathlib import Path
sys.path.insert(0, os.environ.get("VR_DIR") or str(Path(__file__).resolve().parent))
import view_eol_rule as V
import odb
db = odb.dbDatabase.create()
odb.read_db(db, os.environ["IN_ODB"])
block = db.getChip().getBlock()
tmp = tempfile.mkdtemp()
rep, bad = {}, []
for lef in sorted(glob.glob(os.environ["LEF_DIR"] + "/*.lef")):
    new_text, count = V.strip_underpin(Path(lef).read_text())
    n = sum(count.values())
    if not n:
        continue
    name = [l.split()[1] for l in new_text.splitlines() if l.startswith("MACRO ")][0]
    old = db.findMaster(name)
    if old is None:
        continue
    path = os.path.join(tmp, name + "__underpin.lef")
    Path(path).write_text(new_text)
    lib = odb.read_lef(db, path)
    new = lib.findMaster(name)
    before, after = len(list(old.getObstructions())), len(list(new.getObstructions()))
    insts = [i for i in block.getInsts() if i.getMaster().getName() == name]
    ok = all([i.swapMaster(new) for i in insts])
    lib0 = old.getLib()
    others = lib0.getName()
    # the router keys masters by NAME: the old, now unused master must leave the DB or it still shadows the corrected one
    if hasattr(odb.dbMaster, "destroy"):
        odb.dbMaster.destroy(old)
    elif len(list(lib0.getMasters())) == 1:
        odb.dbLib.destroy(lib0)
    else:
        sys.exit("UNDERPIN FAIL cannot remove old master %s from lib %s (%d masters)" % (name, others, len(list(lib0.getMasters()))))
    left = [m for l in db.getLibs() for m in l.getMasters() if m.getName() == name]
    if len(left) != 1:
        bad.append(name)
    rep[name] = dict(removed=n, obs_before=before, obs_after=after, swapped=len(insts), old_lib=others)
    if not ok or before - after != n:
        bad.append(name)
if bad:
    sys.exit("UNDERPIN FAIL %s %s" % (bad, rep))
odb.write_db(db, os.environ["OUT_ODB"])
print("UNDERPIN", json.dumps(rep))
