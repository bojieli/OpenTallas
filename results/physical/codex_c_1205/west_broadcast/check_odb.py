"""Check the actual A/B/C broadcast port boxes against the physical kit's plan."""
import collections
import hashlib
import json
import os
import re
from pathlib import Path
from openroad import Design, Tech

env = os.environ
db_path = Path(env["ODB"])
tech = Tech()
design = Design(tech)
design.readDb(str(db_path))
block = design.getBlock()
units = block.getDbUnitsPerMicron()
chip = block.getDieArea()
bad = []
checked = collections.Counter()
for pin in json.loads(Path("/kit/pins.json").read_text()):
    match = re.fullmatch(r"(a_bt|a_be[01]?)_([io])",pin["bus"])
    if not match:
        continue
    bus, direction = match.groups()
    name = f"{pin['bus']}[{pin['bit']}]"
    port = block.findBTerm(name)
    expected_x = chip.xMin() if direction == "i" else chip.xMax()
    assert expected_x == round(units*pin["x"])
    expected_y = round(units*pin["y"])
    coords = [r for p in port.getBPins() for r in p.getBoxes()] if port else []
    if not any(r.getTechLayer().getName()==pin["layer"] and r.xMin()<=expected_x<=r.xMax()
               and (r.yMin()+r.yMax())==2*expected_y for r in coords):
        bad.append(name)
    checked[direction] += 1
assert dict(checked)=={"i":1591,"o":1591}
with db_path.open("rb") as handle:
    digest=hashlib.sha256()
    while chunk:=handle.read(1<<20):
        digest.update(chunk)
out={"database":db_path.name,"odb_sha256":digest.hexdigest(),"design":block.getName(),
     "pin_count":checked,"mismatched_pins":bad}
Path("/audit/pins.json").write_text(json.dumps(out,indent=2)+"\n")
if bad:
    raise SystemExit(f"{len(bad)} misplaced broadcast pins")
