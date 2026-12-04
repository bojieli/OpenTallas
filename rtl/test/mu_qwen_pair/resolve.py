#!/usr/bin/env python3
"""resolve the source files of the compute face from its top: recursive module -> defining file (one file per module,
preference order below). usage: resolve.py ROOT TOP [TOP...]"""
import re, sys, os
from pathlib import Path
R = Path(sys.argv[1])
def strip(t):
    t = re.sub(r'/\*.*?\*/', ' ', t, flags=re.S); t = re.sub(r'//[^\n]*', ' ', t)
    return re.sub(r'`ifdef SYNTHESIS.*?`else', ' ', t, flags=re.S)
defs = {}
for base in ['rtl', 'physical/asap7_memory_macros', 'physical/asap7_memory_macros_v2']:
    for dp, dn, fn in os.walk(R / base):
        if '/test' in dp: continue
        for f in fn:
            if f.endswith(('.sv', '.v')):
                p = Path(dp) / f
                txt = p.read_text(errors='ignore')
                for m in re.findall(r'\bmodule\s+(\w+)', strip(txt)):
                    if p not in defs.setdefault(m, []): defs[m].append(p)
files, seen, todo, amb = [], set(), list(sys.argv[2:]), {}
while todo:
    m = todo.pop(0)
    if m in seen: continue
    seen.add(m)
    c = defs[m]
    pref = sorted(c, key=lambda p: (p.stem != m, 'synth' in str(p), 'physical/' in str(p) and 'memory' not in str(p), len(str(p)), str(p)))
    f = pref[0]
    if len(c) > 1: amb[m] = [str(x.relative_to(R)) for x in pref]
    if f in files: continue
    files.append(f)
    t = strip(f.read_text(errors='ignore'))
    for mod in re.findall(r'\bmodule\s+(\w+)', t): seen.add(mod)
    for w in set(re.findall(r'\b((?:ot|qfd|qkd)_\w+)\s*(?:#\s*\(|\s+\w+\s*(?:\[[^\]]*\]\s*)?\()', t)):
        if w in defs and w not in seen: todo.append(w)
for f in files: print(f.relative_to(R))
for k, v in amb.items(): print('AMB', k, v, file=sys.stderr)
