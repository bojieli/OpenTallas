# Invoke inside KLayout on the native DRC flow's merged parent GDS.
import json, re
import pya
layout = pya.Layout()
layout.read(in_gds)
tops = layout.top_cells()
seen = set()
names = set()
todo = list(tops)
while todo:
    cell = todo.pop()
    if cell.cell_index() in seen:
        continue
    seen.add(cell.cell_index())
    children = [inst.cell for inst in cell.each_inst()]
    todo.extend(children)
    if not children and cell.is_empty() and not (cell.name.startswith("VIA_") or cell.name.endswith("_DEF_FILL")):
        names.add(cell.name)
rom, sram_phy, logic = [], [], []
for name in sorted(names):
    lname = name.lower()
    if lname.startswith("ot_rom_"):
        rom.append(name)
    elif lname.startswith("ot_sram_") or re.search(r"(^|_)(phy|pma)(_|$)", lname):
        sram_phy.append(name)
    else:
        logic.append(name)
result=dict(top_cells=sorted(c.name for c in tops), reachable_cells=len(seen),
            permitted_empty_rom=rom, permitted_empty_sram_phy=sram_phy,
            other_empty_cells_requiring_fill_or_identification=logic)
with open(out_file, "w") as out:
    json.dump(result,out,indent=2)
