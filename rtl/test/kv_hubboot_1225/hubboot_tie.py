#!/usr/bin/env python3
"""hubboot_tie.py UNDRIVEN_LOG SUB.sv: every net of the cut without a driver gets a constant 0 (Verilator's UNDRIVEN list)."""
import re
import sys
from pathlib import Path

tie = []
for ln in Path(sys.argv[1]).read_text().splitlines():
    m = re.search(r"/sub\.sv:[\d:]* (?:Signal is|Bits of signal are) not driven: '(\w+)'(?:\[([\d:,]+)\])?", ln)
    if m:
        tie += [f"  assign {m[1]}{'[' + p + ']' if p else ''} = '0;" for p in (m[2] or '').split(',')]
p = Path(sys.argv[2])
s = p.read_text()
if not tie or s.count('\nendmodule\npackage hbv;') != 1:
    sys.exit('no undriven list, or not a cut file')
p.write_text(s.replace('\nendmodule\npackage hbv;', '\n' + '\n'.join(tie) + '\nendmodule\npackage hbv;'))
print(len(tie), 'nets tied')
