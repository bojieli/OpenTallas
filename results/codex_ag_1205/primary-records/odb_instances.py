import collections
import hashlib
import json
from pathlib import Path
import odb
root = Path("/work")
for want, unit in json.loads((root / "odb-extra.json").read_text()).items():
    path = root / "export" / unit["export"]
    with path.open("rb") as src:
        h = hashlib.sha256()
        for block in iter(lambda: src.read(4 << 20), b""):
            h.update(block)
    assert h.hexdigest() == want, path
    db = odb.dbDatabase.create()
    db = odb.read_db(db, str(path)) or db
    counts = collections.Counter(i.getMaster().getName() for i in db.getChip().getBlock().getInsts() if i.getMaster().isBlock())
    (root / "instances" / (want + ".json")).write_text(json.dumps(dict(odb=want, instances=counts)))
    odb.dbDatabase.destroy(db)
