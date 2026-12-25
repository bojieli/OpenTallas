#!/usr/bin/env python3
"""Does each `verilog_defines` entry of an S81 slice type change the hardware of THAT type (lane XS4-RTL 12-25)?

type_define_effect.py asks whether any source of the die reads a macro.  That is not enough: the c1x rows carried
OT_S81SL_XS_GFLOCAL / XBPIPE2, both read by ot_s81sl_xs, while c1x instantiates ot_s81sl_xs4 (through ot_s81sl_xgt_xo).
Here every pair (type, define) is judged on the type's own module tree, starting at the hard children and their instance
parameters in slice_type_masters.json (taken from bound RTL with `masters`; a generate arm can hang on a parameter):

  NOT_REACHED  no module in the tree reads the macro
  NO_CHANGE    a module reads it, but the elaborated tree is the same with and without it (all other defines kept)
  EFFECT       the elaborated tree differs; flop bits with / without are printed
  ELAB_ERROR   the tree does not elaborate with the row's defines (e.g. a count out of range)

  masters --bound RTL_DIR [--out F]     (re)write slice_type_masters.json from s81p_<type>.sv files
  check --plan P.json [--type T ...] [--no-elab] [--json F]    exit 1 unless every pair is EFFECT (--no-elab: reached)
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/die_plan'))
from type_define_effect import module_readers, strip  # noqa: E402

MASTERS = Path(__file__).with_name('slice_type_masters.json')
TYPES = re.compile(r'^(dsdv_slice_|gunit__|bk_sel__)')
# first folder that defines a module wins: the bind's port-fixed copies stand in front of the plain RTL
DIRS = ('physical/die_plan/s81/bind/source_modules/portfix178', 'rtl/dsrom_sys/s81_dv/slice', 'rtl/dsrom_sys/s81_dv', 'rtl')
STREAMERS = ('ot_s81sl_xs', 'ot_s81sl_xs4')
BASE_DEFINES = ('SYNTHESIS', 'DSFD_PQ_STATIC_X2')
YOSYS = os.environ.get('OT_YOSYS') or next((str(p) for p in [Path.home() / '.local/opentallas-tools/yosys-0.68/bin/yosys']
                                            if p.exists()), 'yosys')
FLOP = re.compile(r'^\$(?:_?S?DFF|_?ALDFF|a?l?s?dffs?r?e?$|dff|adff|sdff|aldff)', re.I)


class Index:
    def __init__(self, root=ROOT):
        self.root = Path(root)
        self.files = {}
        for d in DIRS:
            for f in sorted((self.root / d).rglob('*')) if (self.root / d).is_dir() else []:
                if f.suffix in ('.sv', '.v') and '/test/' not in str(f) and not f.name.startswith('tb_'):
                    for m in re.findall(r'(?m)^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+(\w+)', f.read_text(errors='replace')):
                        if not re.match(r'ot_(?:sram|rom)_\d', m):       # hard macros stay black boxes
                            self.files.setdefault(m, f)
        self.reads, self.kids = {}, {}

    def load(self, module):
        f = self.files[module]
        text = f.read_text(errors='replace')
        rd = module_readers(text)
        clean = strip(text)
        # file-level macros (`ifdef around `define) count for every module of the file, see module_readers
        for m in re.finditer(r'\bmodule\s+(\w+)(.*?)\bendmodule\b', clean, re.S):
            if self.files.get(m[1]) == f:
                self.reads[m[1]] = rd.get(m[1], set())
                self.kids[m[1]] = {w for w in re.findall(r'\b[A-Za-z_]\w*\b', m[2]) if w in self.files and w != m[1]}
                for used in re.findall(r'`([A-Za-z_]\w*)', m[2]):       # `define NAME module_name
                    for body in re.findall(r'`define\s+' + used + r'\b(.*)', clean):
                        self.kids[m[1]] |= {w for w in re.findall(r'\w+', body) if w in self.files}

    def tree(self, tops):
        seen, todo = set(), [t for t in tops if t in self.files]
        while todo:
            m = todo.pop()
            if m in seen:
                continue
            seen.add(m)
            if m not in self.kids:
                self.load(m)
            todo += self.kids.get(m, ())
        return seen


def elaborate(index, top, defines, params=()):
    """(signature, flop bits, x streamers) of top elaborated with exactly these defines and instance parameters"""
    mods = index.tree([top])
    files = list(dict.fromkeys(str(index.files[m]) for m in sorted(mods)))
    with tempfile.TemporaryDirectory(dir=os.environ.get('OT_CENSUS_TMP')) as d:
        out = Path(d) / 'n.json'
        flags = ' '.join('-D' + x for x in (*BASE_DEFINES, *defines))
        script = '\n'.join(f'read_verilog -sv -defer {flags} {f}' for f in files)
        chp = ''.join(f' -chparam {k} {v}' for k, v in params)
        script += f'\nhierarchy -top {top}{chp}\nproc\nopt_clean\nwrite_json {out}\n'
        (Path(d) / 'r.ys').write_text(script)
        r = subprocess.run([YOSYS, '-q', '-s', str(Path(d) / 'r.ys')], capture_output=True, text=True, cwd=index.root)
        if r.returncode:
            raise RuntimeError((r.stderr.strip() or r.stdout.strip())[-400:])
        net = json.loads(out.read_text())['modules']

    def name(n):
        return re.sub(r'\$paramod\$[0-9a-f]+', '$paramod', n)
    topname = next(n for n, m in net.items() if int(str(m.get('attributes', {}).get('top', '0')), 2))

    @lru_cache(maxsize=None)
    def walk(n):
        bits, sig, streamers = 0, Counter(), set()
        for c in net[n]['cells'].values():
            t = c['type']
            if t in net and not net[t].get('attributes', {}).get('blackbox'):
                b, s, x = walk(t); bits += b; sig['sub:' + s] += 1; streamers |= x
                base = re.sub(r'^\$paramod(?:\$[0-9a-f]+)?\\(\w+).*', r'\1', t)
                if base in STREAMERS:
                    streamers |= {base}
            else:
                if FLOP.match(t):
                    bits += len(c['connections']['Q'])
                sig[name(t) + json.dumps(c.get('parameters', {}), sort_keys=True)] += 1
        ports = json.dumps({k: (v['direction'], len(v['bits'])) for k, v in net[n]['ports'].items()}, sort_keys=True)
        # drivers of every cell input by driver kind: a rewired tree with equal cell counts still differs
        drv = {}
        for c in net[n]['cells'].values():
            for p, b in c['connections'].items():
                if c.get('port_directions', {}).get(p) == 'output':
                    drv.update({x: (name(c['type']), p, i) for i, x in enumerate(b)})
        for p, v in net[n]['ports'].items():
            if v['direction'] == 'input':
                drv.update({x: ('port', p, i) for i, x in enumerate(v['bits'])})
        wires = Counter()
        for c in net[n]['cells'].values():
            for p, b in c['connections'].items():
                if c.get('port_directions', {}).get(p) != 'output':
                    wires[hashlib.sha256(repr((name(c['type']), p, [drv.get(x, x) for x in b])).encode()).hexdigest()] += 1
        for p, v in net[n]['ports'].items():
            if v['direction'] == 'output':
                wires[repr((p, [drv.get(x, x) for x in v['bits']]))] += 1
        h = hashlib.sha256(repr((ports, sorted(sig.items()), sorted(wires.items()))).encode()).hexdigest()
        return bits, h, frozenset(streamers)
    bits, sig, streamers = walk(topname)
    return sig, bits, sorted(streamers)


def cached_elab(index, cache, top, defines, params):
    k = (top, tuple(sorted(defines)), params)
    if k not in cache:
        cache[k] = elaborate(index, top, k[1], params)
    return cache[k]


def judge(index, masters, tname, defines, elab=True, cache=None):
    """rows of one type: [{type, define, verdict, readers, flop_bits_with, flop_bits_without}]"""
    cache = {} if cache is None else cache
    if tname not in masters:
        raise ValueError(f'{tname}: no hard children on record; run `masters` on a bind that holds this type')
    tops = [t for t in masters[tname] if t in index.files]
    per_top = {t: index.tree([t]) for t in tops}
    rows = []
    for d in defines:
        readers = {t: sorted(m for m in ms if d in index.reads.get(m, ())) for t, ms in per_top.items()}
        readers = {t: r for t, r in readers.items() if r}
        row = dict(type=tname, define=d, readers=sorted({m for r in readers.values() for m in r}))
        if not readers:
            row['verdict'] = 'NOT_REACHED'
        elif not elab:
            row['verdict'] = 'REACHED'
        else:
            on_bits = off_bits = 0; differs = False
            try:
                for t in readers:
                    reach = {x for x in defines if any(x in index.reads.get(m, ()) for m in per_top[t])}
                    for prm in masters[tname][t]:             # one entry per distinct parameter set
                        prm = tuple(sorted(prm.items()))
                        on = cached_elab(index, cache, t, reach, prm)
                        try:
                            off = cached_elab(index, cache, t, reach - {d}, prm)
                        except RuntimeError:
                            off = ('needs ' + d, 0, [])       # the other defines need this one: it has an effect
                        differs |= on[0] != off[0]; on_bits += on[1]; off_bits += off[1]
                row.update(verdict='EFFECT' if differs else 'NO_CHANGE', flop_bits_with=on_bits, flop_bits_without=off_bits)
            except RuntimeError as e:
                row.update(verdict='ELAB_ERROR', error=str(e))
        rows.append(row)
    return rows


def streamer_of(index, masters, tname):
    return sorted(set(index.tree(masters.get(tname, ()))) & set(STREAMERS))


def bound_masters(rtl_dir, index):
    out = {}
    for f in sorted(Path(rtl_dir).glob('s81p_*.sv')):
        t = f.stem[len('s81p_'):]
        if TYPES.match(t):
            text = strip(f.read_text())
            kids = {}
            for m, prm in re.findall(r'(?m)^\s*([A-Za-z_]\w*)\s+(?:#\s*\((.*)\)\s*)?\\?[\w.\[\]$]+\s*\(\s*$', text):
                if m in index.files and not m.startswith('ot_dp_'):
                    d = {k: v for k, v in re.findall(r'\.(\w+)\(([^()]*)\)', prm) if not v.startswith('"')}
                    if d not in kids.setdefault(m, []):
                        kids[m].append(d)
            out[t] = kids
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest='cmd', required=True)
    m = sp.add_parser('masters'); m.add_argument('--bound', required=True); m.add_argument('--out', default=str(MASTERS))
    c = sp.add_parser('check'); c.add_argument('--plan', required=True); c.add_argument('--type', nargs='*')
    c.add_argument('--no-elab', action='store_true'); c.add_argument('--json'); c.add_argument('--masters', default=str(MASTERS))
    p.add_argument('--root', default=str(ROOT), help='source tree to judge')
    a = p.parse_args()
    index = Index(a.root)
    if a.cmd == 'masters':
        rec = bound_masters(a.bound, index)
        Path(a.out).write_text(json.dumps(rec, indent=1, sort_keys=True) + '\n')
        print(f'{len(rec)} types -> {a.out}')
        return 0
    masters = json.loads(Path(a.masters).read_text())
    types = json.loads(Path(a.plan).read_text())['partition_types']
    names = a.type or sorted(t for t in types if TYPES.match(t))
    rows, units, cache = [], {}, {}
    for t in names:
        units[t] = streamer_of(index, masters, t)
        r = judge(index, masters, t, types[t].get('verilog_defines') or [], not a.no_elab, cache)
        rows += r
        print(f"{t}: x buffer unit {', '.join(units[t]) or 'none'}" + ('' if r else '; no defines'))
        for x in r:
            n = f"; flop bits {x['flop_bits_without']} -> {x['flop_bits_with']}" if 'flop_bits_with' in x else ''
            print(f"   {x['verdict']:<12} {x['define']} read by {', '.join(x['readers'][:3]) or '-'}{' + %d more' % (len(x['readers']) - 3) if len(x['readers']) > 3 else ''}{n} {x.get('error', '')}", flush=True)
    bad = [x for x in rows if x['verdict'] not in ('EFFECT', 'REACHED')]
    if a.json:
        Path(a.json).write_text(json.dumps(dict(plan=str(a.plan), x_buffer_unit=units, rows=rows), indent=1) + '\n')
    print(f"SLICE_DEFINE_CENSUS {'FAIL' if bad else 'PASS'}: {len(bad)} of {len(rows)} (type, define) pairs change nothing or do not elaborate")
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
