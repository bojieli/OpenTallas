#!/usr/bin/env python3
"""Registers of ot_s81sl_xs4 that survive synthesis merging, per XBPIPE<A> / RDHOP<H>, and default netlist identity.

  xs4_stage_count.py count A H [--rtl FILE]      flatten + opt_merge (keep_hierarchy honoured), then compare the port / read / centre
                                                 stage registers with the planned numbers; exit 1 on any difference
  xs4_stage_count.py identity [OTHER_FILE] [--control]
                                                 the two files without defines: every cell and net equal (names of automatic objects,
                                                 file names and line numbers ignored); exit 1 if not.  Without OTHER_FILE: the file as it
                                                 was before the stages (git BASE_REV).  --control: two swapped register bits must be found.
                                                 Repeat: python3 tools/s81_slice/xs4_stage_count.py identity --control  (yosys 0.68, YOSYS=)

Reason (12-25): the first form held each stage in a (* keep *) reg.  The read address / enable of a macro column is the same in all
three source banks, so opt_merge left 128 of the 384 read-port flops at A = 2 (one stage driving three far macros).
"""
import argparse, hashlib, json, os, re, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RTL = ROOT / 'rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs4.sv'
YOSYS = os.environ.get('YOSYS') or os.path.expanduser('~/.local/opentallas-tools/yosys-0.68/bin/yosys')
BASE_REV = 'd9673cca7f60188c5f07405e7b7f82d7ed12a3ff'      # main before PR #1236: ot_s81sl_xs4.sv without the port stages
FF = re.compile(r'\$_?\w*dff\w*')


def netlist(rtl, defines, passes):
    with tempfile.TemporaryDirectory(dir=os.environ.get('OT_CENSUS_TMP')) as d:
        d = Path(d)
        flags = ' '.join('-D' + x for x in ('SYNTHESIS', 'DSFD_PQ_STATIC_X2', *defines))
        (d / 'r.ys').write_text(f'read_verilog -sv -defer {flags} {ROOT}/rtl/common/ot_prefix.sv {ROOT}/rtl/v41rom/ot_v41_kreg.sv {rtl}\n'
                                f'hierarchy -top ot_s81sl_xs4\nproc\nflatten\nopt_expr\n{passes}\nopt_clean -purge\nwrite_json {d}/n.json\n')
        r = subprocess.run([YOSYS, '-q', '-s', str(d / 'r.ys')], capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError((r.stderr or r.stdout)[-600:])
        return json.loads((d / 'n.json').read_text())['modules']


def count(mods):
    """{instance path with indices as [*]: register bits}"""
    tot = Counter()

    def walk(n, pre):
        m, names = mods[n], {}
        for w, v in m['netnames'].items():
            for b in v['bits']:
                names.setdefault(b, []).append(w)
        for c, v in m['cells'].items():
            if v['type'] in mods:
                walk(v['type'], pre + c + '.')
            elif FF.fullmatch(v['type']):
                q = v['connections']['Q']
                w = min(names.get(q[0], ['?']), key=lambda s: ('g_st' not in s and 'g_rdq' not in s, len(s)))
                tot[re.sub(r'\[\d+\]', '[*]', pre + w)] += len(q)
                tot['ALL'] += len(q)
    walk('ot_s81sl_xs4', '')
    return tot


def expected(a, h):
    s = '.g_st[*].u_r.q'
    e = {f'g_bank[*].g_mac[*].u_hw{s}': 24 * 272 * a, f'g_bank[*].g_mac[*].u_hr{s}': 24 * 8 * a,
         f'g_bank[*].g_ex[*].u_hw{s}': 6 * 28 * a, f'g_bank[*].g_ex[*].u_hr{s}': 6 * 8 * a,
         'g_rdq[*].g_m[*].l': 24 * 256, 'g_rdq[*].g_m[*].h': 24 * 256, 'g_rdq[*].g_e[*].l': 6 * 20, 'g_rdq[*].g_e[*].h': 6 * 20,
         f'u_cq{s}': 192 * (a + h), f'u_ce{s}': 12 * (a + h), f'u_cb{s}': 768 * (a + h), f'u_cf{s}': 147 * (a + h)}
    if h:
        e.update({f'g_rdq[*].g_m[*].u_rh{s}': 24 * 256 * h, f'g_rdq[*].g_e[*].u_rh{s}': 6 * 20 * h})
    return e


def signature(mods):
    H = lambda o: hashlib.md5(repr(o).encode()).digest()
    auto = lambda s: re.sub(r'\$\d+', '$N', re.sub(r'\S*\.sv:[0-9.\-]+', 'F', s))
    out, n = {}, 0
    for mn, m in mods.items():
        col = {}
        groups = [(('p', k, v['direction']), v['bits']) for k, v in m['ports'].items()]
        groups += [(('n', auto(k), str(sorted((a, str(x)) for a, x in w['attributes'].items() if a != 'src'))), w['bits'])
                   for k, w in m['netnames'].items() if not k.startswith('$')]
        for t, bits in groups:
            for i, x in enumerate(bits):
                if not isinstance(x, str):
                    col.setdefault(x, []).append((t, i))
        col = {k: H(sorted(v)) for k, v in col.items()}
        cells = [(H((auto(c['type']), sorted(c['parameters'].items()),
                     sorted((a, auto(str(v))) for a, v in c['attributes'].items() if a != 'src'))), sorted(c['connections'].items()))
                 for c in m['cells'].values()]
        n += len(cells)
        for _ in range(12):
            cs = [H((h, [(q, [x if isinstance(x, str) else col.get(x, b'') for x in v]) for q, v in con])) for h, con in cells]
            seen = {}
            for s, (_h, con) in zip(cs, cells):
                for q, v in con:
                    for i, x in enumerate(v):
                        if not isinstance(x, str):
                            seen.setdefault(x, []).append(H((s, q, i)))
            col = {x: H((col.get(x, b''), sorted(seen.get(x, [])))) for x in set(col) | set(seen)}
        out[auto(mn)] = (H(sorted(cs)), H(sorted(col.values())))
    return out, n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('count'); c.add_argument('a', type=int); c.add_argument('h', type=int); c.add_argument('--rtl', default=RTL)
    i = sub.add_parser('identity'); i.add_argument('other', nargs='?'); i.add_argument('--control', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'count':
        d = [f'OT_S81SL_XS_XBPIPE{a.a}'] + ([f'OT_S81SL_XS_RDHOP{a.h}'] if a.h else [])
        got, bad = count(netlist(Path(a.rtl).resolve(), d, 'opt_merge')), 0
        for k, v in expected(a.a, a.h).items():
            bad += got[k] != v
            print(f'{"ok  " if got[k] == v else "BAD "} {got[k]:6d} of {v:6d}  {k}')
        print(f'XS4_STAGE_COUNT A={a.a} H={a.h} all_registers={got["ALL"]} {"FAIL" if bad else "PASS"}')
        return bad > 0
    return identity(a.other, a.control)


def identity(other, control):
    with tempfile.TemporaryDirectory(dir=os.environ.get('OT_CENSUS_TMP')) as d:
        if other is None:
            other = Path(d) / 'base.sv'
            other.write_bytes(subprocess.run(['git', '-C', str(ROOT), 'show', f'{BASE_REV}:{RTL.relative_to(ROOT)}'],
                                             check=True, capture_output=True).stdout)
        mods = netlist(Path(other).resolve(), [], 'opt_merge')
    (x, nx), (y, ny) = signature(netlist(RTL, [], 'opt_merge')), signature(mods)
    diff = [k for k in sorted(set(x) | set(y)) if x.get(k) != y.get(k)]
    ok = not diff and nx == ny and nx > 1000
    print(f'XS4_IDENTITY rtl={sha(RTL)} other={sha(other) if Path(other).exists() else BASE_REV[:12]} cells={nx}/{ny} '
          f'differing_modules={len(diff)} {"PASS" if ok else "FAIL"}')
    if control:                                                     # swap two data bits of one register: the comparison must see it
        c = next(c for m in mods.values() for c in m['cells'].values() if FF.fullmatch(c['type']) and len(set(map(str, c['connections']['D']))) > 1)
        v = c['connections']['D']; j = next(k for k in range(1, len(v)) if v[k] != v[0]); v[0], v[j] = v[j], v[0]
        z, _n = signature(mods); seen = z != y
        print(f'XS4_IDENTITY control (two data bits of one register swapped) {"found" if seen else "NOT FOUND"}')
        ok = ok and seen
    return not ok


def sha(f):
    return hashlib.sha256(Path(f).read_bytes()).hexdigest()[:12]


if __name__ == '__main__':
    sys.exit(main())
