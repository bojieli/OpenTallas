#!/usr/bin/env python3
"""rb_wait_check.py --tree TREE --files LIST [--netlist DIE.v] [--width W] [--finish-core-expect N]

Do all 16 S81 slices the die netlist selects really contain the per-leaf rstd wait (ot_s81sl_rbw, OT_S81SL_RBWAIT) and, on request, the
delivery / return stages of the finish core?  The defines are silent: a wrapper file without the module, or an ot_s81dv_norm.sv that does not know
the names, elaborates without a message.  So every slice master is elaborated from the files that will be bound, once without and once
with the new defines, and the added register bits are counted.  Stops (exit 1) unless every slice has exactly one ot_s81sl_rbw, adds
exactly 40 + 10 W bits for it (140 at W = 10), and, only with --finish-core-expect N, exactly N bits for OT_S81DV_XF_DLV5 / _RLV5 / _EOQ /
_ECQ.  N is 13023 with ot_s81dv_norm.sv
1ff88d4bfeab (memories counted as registers, equal registers not merged).  Without N the finish core is not elaborated and the result
says so.

LIST: an asbuilt JSON (its "files", in order; "prefer" decides doubles) or a text file with one path a line; paths relative to TREE.
"""
import argparse, collections, concurrent.futures, json, os, pathlib, re, shutil, subprocess, sys, tempfile

RBW = 'OT_S81SL_RBWAIT'
NORM = ['OT_S81DV_XF_DLV5', 'OT_S81DV_XF_RLV5', 'OT_S81DV_EOQ', 'OT_S81DV_ECQ']
SLICES = ['s_%d%s' % (c, r) for c in range(8) for r in 'NS']
LEAFSTOP = {'ot_s81sl_xrt1', 'ot_s81sl_xrt3', 'ot_s81sl_leaf', 'ot_s81sl_eg', 'ot_s81sl_rly'}   # not elaborated: unchanged by the defines
CHILDREN = re.compile(r'^\s*(?:\(\*.*?\*\)\s*)?([A-Za-z_]\w*)\s*(?:#\s*\(|[A-Za-z_]\w*\s*\()', re.M)


def modules(path):
    s = re.sub(r'//[^\n]*|/\*.*?\*/', '', path.read_text(errors='replace'), flags=re.S)
    out = {}
    for m in re.finditer(r'(?:^|\s)module\s+(\w+)(.*?)\bendmodule\b', s, re.S):
        out[m[1]] = m[2]
    return out


class Index:
    def __init__(self, tree, listing):
        self.tree = pathlib.Path(tree); p = pathlib.Path(listing)
        if p.suffix == '.json':
            a = json.loads(p.read_text()); files = [f if isinstance(f, str) else f['path'] for f in a['files']]; prefer = a.get('prefer', [])
        else:
            files = [l.strip() for l in p.read_text().splitlines() if l.strip() and not l.startswith('#')]; prefer = []
        self.where = collections.defaultdict(list); self.body = {}
        for f in files:
            q = self.tree / f
            if q.suffix not in ('.v', '.sv') or not q.is_file(): continue
            for m, b in modules(q).items(): self.where[m].append(f); self.body[m, f] = b
        self.prefer = set(prefer)

    def file(self, m):
        w = list(dict.fromkeys(self.where.get(m, [])))
        if len(w) > 1:
            p = [f for f in w if f in self.prefer] or w
            if len({self.body[m, f] for f in p}) > 1: raise SystemExit(f'STOP: module {m} has different definitions in {p}')
            return p[0]
        return w[0] if w else None

    def closure(self, top):
        """modules on the way to and below ot_s81dv_xfin / ot_s81sl_rbw / the fault register; everything else stays a black box"""
        kids = {}; todo = [top]
        while todo:
            m = todo.pop()
            if m in kids or m in LEAFSTOP: continue
            f = self.file(m)
            if not f: continue
            kids[m] = {c for c in CHILDREN.findall(self.body[m, f]) if c in self.where}; todo += kids[m]
        want = {'ot_s81dv_xfin', 'ot_s81sl_rbw', 'ot_s81sl_sflt'}; keep = set()
        def below(m):
            if m in kids and m not in keep: keep.add(m); [below(c) for c in kids[m]]
        for m in want: below(m)
        memo = {}
        def leads(m, path=()):
            if m in memo: return memo[m]
            if m in path or m not in kids: return False
            memo[m] = 'ot_s81dv_xfin' in kids[m] or any(leads(c, path + (m,)) for c in kids[m]); return memo[m]
        return keep | {m for m in kids if leads(m)}, 'ot_s81dv_xfin' in kids or top == 'ot_s81dv_xfin'


def masters(netlist):
    s = pathlib.Path(netlist).read_text(errors='replace'); out = {}
    for m in re.finditer(r'^\s*(ot_s81sl_slice\w*)\b([^;]*?)\bu_(s_\d[NS])\s*\(', s, re.M): out[m[3]] = m[1]
    if sorted(out) != sorted(SLICES): raise SystemExit(f'STOP: {len(out)} of 16 slices found in {netlist}')
    return out


COMMENT = re.compile(r'//[^\n]*|/\*.*?\*/', re.S)
MODULE = re.compile(r'(?:\(\*[^)]*\*\)\s*)*\bmodule\s+(\w+)\b.*?\bendmodule\b', re.S)


def blackbox_free(src, keep):
    """the text of one source with only the modules of KEEP (directives between modules stay)"""
    return MODULE.sub(lambda m: m[0] if m[1] in keep else '', COMMENT.sub('', src))


def count(yosys, tree, files, keep, top, defines, work):
    """(register bits below TOP, instances of ot_s81sl_rbw, instances of ot_s81dv_xfin left as a black box)"""
    d = pathlib.Path(tempfile.mkdtemp(dir=work)); names = []
    for i, f in enumerate(files):
        s = (pathlib.Path(tree) / f).read_text(errors='replace'); q = d / f'{i}_{pathlib.Path(f).name}'; q.write_text(blackbox_free(s, keep)); names.append(str(q))
    D = ' '.join('-D' + x for x in defines)
    ys = (f'read_verilog -sv {D} {" ".join(names)}; hierarchy -top {top}; proc; opt_clean; memory_collect; memory_map; opt_clean; '    # small memories count as registers
          f'simplemap t:$dff t:$adff t:$dffe t:$adffe t:$sdff t:$sdffe t:$aldff t:$aldffe; tee -q -o {d}/stat stat -json')
    r = subprocess.run([yosys, '-q', '-p', ys], capture_output=True, text=True)
    if r.returncode: raise SystemExit(f'STOP: {top} does not elaborate: {(r.stderr or r.stdout)[-700:]}')
    s = (d / 'stat').read_text(); j = json.loads(s[s.index('{'):]); mods = {k.lstrip('\\'): v['num_cells_by_type'] for k, v in j['modules'].items()}
    if top not in mods: raise SystemExit(f'STOP: {top} missing in the elaborated design')
    memo = {}
    def walk(m):
        if m in memo: return memo[m]
        t = [0, 0, 0]
        for k, n in mods[m].items():
            k = k.lstrip('\\')
            if k.startswith('$mem'): raise SystemExit(f'STOP: {m}: memory {k} left, its bits are not counted')
            if re.match(r'\$\w*dff\w*$', k): raise SystemExit(f'STOP: {m}: register cell {k} not mapped to bits')
            if re.match(r'\$_\w*DFF\w*_$', k): t[0] += n
            elif k in mods: t = [x + n * y for x, y in zip(t, walk(k))]
            if k == 'ot_s81sl_rbw': t[1] += n
            if k == 'ot_s81dv_xfin': t[2] += n
        memo[m] = t; return t
    return walk(top)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--tree', required=True); ap.add_argument('--files', required=True)
    ap.add_argument('--netlist', default='physical/die_plan/s81/bind/asbuilt/die_j6_h8_gp1076.v', help='relative to TREE')
    ap.add_argument('--finish-core-defines', default=','.join(NORM)); ap.add_argument('--finish-core-expect', type=int, default=None, help='also check the finish core: added register bits a slice')
    ap.add_argument('--width', type=int, default=10, help='bits a leaf of the wait field'); ap.add_argument('--jobs', type=int, default=4); ap.add_argument('--work', default=None, help='folder for the elaboration files; they stay there')
    a = ap.parse_args(argv)
    yosys = shutil.which('yosys') or os.path.expanduser('~/.local/opentallas-tools/bin/yosys')
    rbx = 40 + 10 * a.width   # 5 waits, 5 counters, 5 valids, 32 data, 2 selects, 1 fault
    fc = a.finish_core_expect is not None; nd = [x for x in a.finish_core_defines.split(',') if x] if fc else []
    ix = Index(a.tree, a.files); M = masters(pathlib.Path(a.tree) / a.netlist); res = {}
    xk = {m for m in ix.closure('ot_s81dv_xfin')[0]} | {'ot_s81dv_xfin'}; xf = sorted({ix.file(m) for m in xk})
    SETS = (('off', []), ('rbw', [RBW]), ('all', nd + [RBW]))
    def sets(files, keep, top):
        """one elaboration for each different set of defines the files name at all (a define no file names cannot change the text)"""
        text = '\n'.join((pathlib.Path(a.tree) / f).read_text(errors='replace') for f in files); done = {}
        use = {n: tuple(x for x in d if re.search(r'`\w+\s+' + x + r'\b|`' + x + r'\b', text)) for n, d in SETS}
        for u in dict.fromkeys(use.values()): done[u] = pool.submit(count, yosys, a.tree, files, keep, top, list(u), a.work)
        return {n: done[u] for n, u in use.items()}
    def one(top):
        if top == 'ot_s81dv_xfin': return top, sets(xf, xk, top)
        keep, ok = ix.closure(top); keep = (keep - xk) | {top}
        if not ok: raise SystemExit(f'STOP: no ot_s81dv_xfin below {top}')
        return top, sets(sorted({ix.file(m) for m in keep}), keep, top)
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as pool:
        futs = dict(one(top) for top in ['ot_s81dv_xfin'] * fc + sorted(set(M.values())))
        res = {t: {n: f.result() for n, f in c.items()} for t, c in futs.items()}
    if not fc: res['ot_s81dv_xfin'] = {n: (0, 0, 0) for n, _ in SETS}
    bad = 0; print('slice\tmaster\tu_rbw\tregisters without' + ('' if fc else ' (finish core left out)') + '\t+ wait\t+ finish core\tverdict')
    for s in SLICES:
        (o, i0, x0), (r, i1, x1), (n, i2, x2) = ([p + q * (i == 0) for i, (p, q) in enumerate(zip(res[M[s]][k], res['ot_s81dv_xfin'][k]))] for k in ('off', 'rbw', 'all'))
        v = [] if (i0, i1, i2) == (0, 1, 1) else [f'ot_s81sl_rbw instances {i0}/{i1}/{i2}, not 0/1/1']
        if (x0, x1, x2) != (1, 1, 1): v.append(f'ot_s81dv_xfin instances {x0}/{x1}/{x2}, not one with default parameters')
        if r - o != rbx: v.append(f'wait adds {r - o}, not {rbx}')
        if fc and n - r != a.finish_core_expect: v.append(f'finish-core defines add {n - r}, not {a.finish_core_expect}')
        bad += bool(v); print(s, M[s], i2, o, r - o, n - r if fc else 'not checked', 'STOP ' + '; '.join(v) if v else 'ok', sep='\t')
    print(f'RB_WAIT_CHECK {"FAIL" if bad else "PASS"}: {16 - bad} of 16 slices, one ot_s81sl_rbw and {rbx} registers each; finish core count: {"checked" if fc else "not checked"}'); return 1 if bad else 0


if __name__ == '__main__': sys.exit(main())
