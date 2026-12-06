from pathlib import Path
import re
cells=set()
for p in Path("cts_paths.txt").read_text().split("Startpoint: ")[1:]:
    start=p.split()[0]
    active=False
    for ln in p.split("data arrival time")[0].splitlines():
        m=re.search(r"[\^v] (\S+)/(\S+) \((\S+)\)$",ln)
        if m is None: continue
        inst,pin,master=m.groups()
        if inst==start and pin not in ('CLK','ck','clk'): active=True
        if active and re.match(r'^(?:BUF|INV|AND|NAND|OR|NOR|AO|OA|XOR|XNOR)',master):
            cells.add(inst)
Path('moves.tcl').write_text(''.join('set inst [ot_postplace_db_terminal $blk findInst {'+n+'}]\n' for n in sorted(cells)))
Path('logic_moves.tcl').write_text('')
print(len(cells),"unique critical data gates")
