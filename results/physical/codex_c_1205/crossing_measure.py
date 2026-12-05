"""OpenROAD Python measurement of the west-to-D pilot at a named ODB stage."""
import collections
import hashlib
import json
import os
import re
from pathlib import Path

from openroad import Design, Tech

odb_path = Path(os.environ["ODB"])
tech = Tech()
design = Design(tech)
design.readDb(str(odb_path))
block = design.getBlock()
units = block.getDbUnitsPerMicron()


def bounds(obj):
    rect = obj.getBBox()
    return (rect.xMin(), rect.yMin(), rect.xMax(), rect.yMax())


def gap(a, b):
    return (max(0, a[0]-b[2], b[0]-a[2]) + max(0, a[1]-b[3], b[1]-a[3])) / units


def summary(values):
    values.sort()
    return {"n": len(values), "max_um": values[-1], "p95_um": values[int(0.95*(len(values)-1))],
            "over_405_um": sum(v > 405 for v in values)}


ranks = collections.defaultdict(dict)
for inst in block.getInsts():
    name = inst.getName().replace("\\", "")
    match = re.search(r'u_bin[/.]q\[(\d+)\]\$_DFF', name)
    if match:
        ranks[0][int(match[1])] = inst
        continue
    match = re.search(r'u_lpad[/.]r\[(\d+)\]\[(\d+)\]\$_DFF', name)
    if match:
        ranks[1+int(match[1])][int(match[2])] = inst
        continue
    match = re.search(r'u_lpad[/.]q\[(\d+)\]\$_DFF', name)
    if match:
        ranks[5][int(match[1])] = inst
assert all(len(ranks[i]) >= 1559 for i in range(6)), {i: len(a) for i,a in ranks.items()}
macro = block.findInst("u_cl")
obstacles = {i.getName(): bounds(i) for i in block.getInsts() if i.getName().startswith("obs_")}
assert len(obstacles) == 16
legs = collections.defaultdict(list)
for bit in range(1559) if os.environ.get("PINS_ONLY") != "1" else ():
    pins = [macro.findITerm(f"q[{bit}]")]
    for rank in range(6):
        inst = ranks[rank][bit]
        pins.extend([inst.findITerm("D"), inst.findITerm("QN")])
    pins.append(block.findBTerm(f"a_bt_o[{bit}]"))
    for leg in range(7):
        legs[leg].append(gap(bounds(pins[2*leg]), bounds(pins[2*leg+1])))
sites = json.loads(Path(os.environ["SITES"]).read_text())
bad = []
checked = 0
for bus, bit, layer, _, y, face in sites:
    if bus != "i_ectl_Q_N_tN":
        continue
    term = block.findBTerm(f"i_ectl_tN_i[{bit}]")
    boxes = [rect for pin in term.getBPins() for rect in pin.getBoxes()]
    if not any(rect.getTechLayer().getName()==layer and rect.xMin()==0 and
               rect.yMin() <= round(y*units) <= rect.yMax() for rect in boxes):
        bad.append(bit)
    checked += 1
assert checked==1560
column_sites = json.loads(Path(os.environ["COLUMN"]).read_text())["pins"]
column_bad = []
column_count = 0
for ref in column_sites:
    match = re.fullmatch(r"a_bt_i\[(\d+)\]", ref["name"])
    if match is None:
        continue
    bit = int(match[1])
    term = block.findBTerm(f"a_bt_o[{bit}]")
    rects = [rect for pin in term.getBPins() for rect in pin.getBoxes()]
    if not any(rect.getTechLayer().getName() == ref["layer"] and
               rect.xMax() == block.getDieArea().xMax() and
               rect.yMin() <= round(ref["y"]*units) <= rect.yMax() for rect in rects):
        column_bad.append(bit)
    column_count += 1
assert column_count == 1559
digest = hashlib.sha256()
with odb_path.open("rb") as stream:
    for chunk in iter(lambda:stream.read(1 << 20), b""):
        digest.update(chunk)
report = {"column_sites_checked":column_count,"bad_column_bits":column_bad,"odb":odb_path.name,"sha256":digest.hexdigest(),"units_per_um":units,"obstacles_dbu":obstacles,
          "capture_dbu":bounds(macro),"input_sites_checked":checked,"bad_input_bits":bad,
          "direct_pin_box_manhattan_lower_bounds":[summary(legs[i]) for i in sorted(legs)]}
Path(os.environ["OUT"]).write_text(json.dumps(report,indent=2)+"\n")
