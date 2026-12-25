#!/usr/bin/env python3
"""module-closure file list for a tb: closure.py ROOT TOP FIXEDFILE... -> prints files (fixed files first)"""
import re, sys, os, collections
root, top, fixed = sys.argv[1], sys.argv[2], sys.argv[3:]
modre = re.compile(r'^\s*module\s+(?:automatic\s+)?(\w+)', re.M)
defs = collections.defaultdict(list)
for dp, dn, fn in list(os.walk(os.path.join(root, 'rtl')))+list(os.walk(os.path.join(root,'physical/asap7_memory_macros_v2'))):
    if 'p192' in dp or '/test' in dp or '/formal' in dp or '/dft' in dp or '/hbm_accel' in dp or '/gpu' in dp: continue
    for f in fn:
        if f.endswith(('.sv', '.v')):
            p = os.path.join(dp, f)
            try: t = open(p, errors='ignore').read()
            except Exception: continue
            for m in modre.findall(t): defs[m].append(p)
fixedmods = {}
for p in fixed:
    for m in modre.findall(open(p).read()): fixedmods[m] = p
pref = ['asap7_memory_macros_v2', 'rtl/physical', 'static_kv_20261014', 'static_embedding_20261014', 'kv_plan_leaves', 'rtl/lib', 'rtl/common', 'emb_hbm', 'q5_20261009', 'host_20261013', 'kv_die_2026', 'mu_qwen']
def choose(m):
    c = defs.get(m, [])
    if not c: return None
    for k in pref:
        for p in c:
            if k in p: return p
    return None
tokre = re.compile(r'^\s*([A-Za-z_]\w*)\s*(?:#\s*\(|\w+\s*\()', re.M)
files = list(fixed); seen = set(fixedmods); work = []
for p in fixed: work.append(open(p).read())
need = collections.deque(); done_files = set(fixed)
wordre = re.compile(r'\b[A-Za-z_]\w*\b')
def scan(txt):
    txt = re.sub(r'//[^\n]*', '', txt); txt = re.sub(r'/\*.*?\*/', '', txt, flags=re.S)
    for m in set(wordre.findall(txt)):
        if m in seen or m not in defs: continue
        p = choose(m)
        if p is None: continue
        need.append((m, p)); seen.add(m)
for t in work: scan(t)
while need:
    m, p = need.popleft()
    if p in done_files: continue
    done_files.add(p); files.append(p)
    t = open(p, errors='ignore').read()
    for mm in modre.findall(t): seen.add(mm)
    scan(t)
pk = {}
for dp, dn, fn in os.walk(os.path.join(root, 'rtl')):
    if '/test' in dp: continue
    for f in fn:
        if f.endswith(('.sv','.v')):
            p=os.path.join(dp,f)
            try: t=open(p,errors='ignore').read()
            except Exception: continue
            for m in re.findall(r'^\s*package\s+(\w+)', t, re.M): pk.setdefault(m, p)
pf=[]
for _ in range(3):
    for p in files+pf:
        for m in re.findall(r'(\w+)::', open(p,errors='ignore').read()):
            if m in pk and pk[m] not in pf and pk[m] not in files: pf.append(pk[m])
print('\n'.join(pf+files))
