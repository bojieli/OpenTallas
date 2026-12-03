#!/usr/bin/env python3
"""frame_station_depth_check.py -- S81-CALVIEW (12-03): the register depth of every S81 column-frame pass-through station must be
the same in the three places that describe it, per output port:

  view      the hard-core view the die plan BINDS (hard_cores[].lib directory)
  rtl       the current RTL of the master, elaborated by yosys with the plan kit's parameters
  calendar  station_depth stored in results/.../compiler/col_h*_schedule.json AND the live value frame_schedule.py uses
            (station_depth.step)

Why: dc23a738f3 (10-24) made the stations 2 flops deep.  The RTL, the calendar and the re-hardened cores followed; the die plan
kept binding the 10-16 one-flop timing view physical/s81_die_views/frame_restub_1019 of ot_s81_sstn_base566 (and later paired it
with the LEF / GDS of the two-flop signed core).  Nothing compared them.

A Liberty ETM does not state a register depth (clk->q on the output and setup on the input fit any depth >= 1), so the view depth
is DERIVED, in this order; with neither the result is MISSING, never a pass:
  1. <view dir>/station_depth.json: depths traced on the signed gate netlist of the view's database, bound to the sha256 of every
     <master>*.lib in the directory (write it with the `sidecar` command);
  2. the source commit the view names (insertion.json base `...-<commit>/routes/`, SOURCE.json source_event `...@<commit>`,
     SOURCE.txt `Copy of <dir>` with byte-identical libs): the RTL of that commit is elaborated.  The clock-sink count the view
     states (insertion.json tt.all.n / signoff.json corners.tt.insertion_all.n) must equal the flop count of the CURRENT RTL.

  frame_station_depth_check.py check [--tree T] [--plan P.json] [--kit-sv F.sv ...] [--types GLOB,..] [--json OUT]
  frame_station_depth_check.py sidecar --module M --netlist 6_final.v --view-dir D --netlist-origin H:PATH --db-sha SHA --db-basis TEXT
Exit 0 every row agrees; 1 a mismatch or missing / unreadable source; 2 usage.
Blocking in plan_gate_pre.py as class STNVIEWDEPTH (latency / netlist), only for types that hold a station."""
import argparse
import collections
import fnmatch
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import station_depth as SD  # noqa: E402

CLASS = 'STNVIEWDEPTH'
SIDECAR = 'station_depth.json'
SIDECAR_SCHEMA = 'opentallas.s81.station_view_depth.v1'
# master -> {output port: the input port that feeds it}
PORTS = {
    'ot_s81_sstn_base566': {'xa': 'xai', 'xb': 'xbi', 'cc': 'cci'},
    'ot_s81_sstn_payload536': {'o': 'i'},
    'dsfd_rstg': {'o': 'i'},
    'dsfd_qbank_N': {'d_r0': 'e_r0', 'd_r1': 'e_r1', 'd_st': 'e_st'},
    'dsfd_qbank_S': {'o_cfg': 'i_cfg', 'o_go': 'i_go', 'o_x0': 'i_x0', 'o_x1': 'i_x1'},
}
# master -> the RTL file(s) that elaborate it (from station_depth.RTL_FILES); read alone so that an older source commit, which
# lacks later files of that list, still elaborates
MASTER_RTL = {
    'ot_s81_sstn_base566': ['rtl/dsrom_sys/s81_static_net/ot_s81_sstn_base566.sv'],
    'ot_s81_sstn_payload536': ['rtl/dsrom_sys/s81_static_net/ot_s81_sstn_payload536.sv'],
    'dsfd_rstg': ['rtl/dsrom_sys/s81_static_net/gen/dsfd_rstg.sv'],
    'dsfd_qbank_N': ['rtl/dsrom_sys/s81_fill2/gen19b/dsfd_qbank_N.sv'],
    'dsfd_qbank_S': ['rtl/dsrom_sys/s81_fill2/gen19b/dsfd_qbank_S.sv'],
}
SCHEDULE = 'results/arch/s81_dv_1016/frame_l4_cluster/compiler/{frame}_schedule.json'
KIT_SV = 'rtl/dsrom_sys/s81_dv/frame_lp/plan/{frame}_l4_lp_plan_kit.sv'
DEFAULT_PLAN = 'physical/die_plan/s81/die_plan.json'
OUTPINS = ('Y', 'H', 'L', 'Q', 'QN')


class Missing(Exception):
    """a source that cannot be read or interpreted"""


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _bits(name, rng):
    if not rng:
        return [name]
    hi, lo = (int(x) for x in rng.strip('[]').split(':'))
    return ['%s[%d]' % (name, i) for i in range(lo, hi + 1)]


# ------------------------------------------------------------------------------------------------ graph trace (RTL and netlist)
def trace(driver, in_port_of, out_bits, ports):
    """driver: net -> (register edges 0|1, [source nets]); in_port_of: input bit -> port name; out_bits: port -> [nets]
    -> {out port: depth}; every bit path of a port must come from its one input port with one register count"""
    memo, result = {}, {}

    def walk(root):
        stack, active = [(root, False)], set()
        while stack:
            n, ready = stack.pop()
            if n in memo:
                continue
            if n in in_port_of:
                memo[n] = frozenset({(in_port_of[n], 0)})
                continue
            if n not in driver:
                if isinstance(n, str) and (n in ('0', '1', 'x', 'z') or n.startswith("1'")):
                    memo[n] = frozenset()
                    continue
                raise Missing('undriven net %r' % (n,))
            w, src = driver[n]
            if ready:
                acc = set()
                for s in src:
                    acc |= {(p, d + w) for p, d in memo[s]}
                memo[n] = frozenset(acc)
                active.discard(n)
                continue
            if n in active:
                raise Missing('feedback loop through net %r: depth not defined' % (n,))
            active.add(n)
            stack.append((n, True))
            for s in src:
                if s in active:
                    raise Missing('feedback loop through net %r: depth not defined' % (s,))
                if s not in memo:
                    stack.append((s, False))
        return memo[root]

    for out, inp in ports.items():
        if out not in out_bits:
            raise Missing('no output port %s' % out)
        found = set()
        for bit in out_bits[out]:
            r = walk(bit)
            if not r:
                raise Missing('output %s bit %r has no input source (constant)' % (out, bit))
            other = {p for p, _ in r} - {inp}
            if other:
                raise Missing('output %s depends on %s, expected only %s' % (out, sorted(other), inp))
            found |= {d for _, d in r}
        if len(found) != 1:
            raise Missing('output %s: register depth not unique over its bits: %s' % (out, sorted(found)))
        result[out] = found.pop()
    return result


def netlist_depths(path, master):
    """flat ASAP7 gate netlist -> ({port: depth}, flop count)"""
    try:
        t = Path(path).read_text()
    except OSError as e:
        raise Missing('netlist unreadable: %s' % e)
    t = re.sub(r'/\*.*?\*/|//[^\n]*', '', t, flags=re.S)
    mods = re.findall(r'^\s*module\s+(\w+)', t, re.M)
    if mods != [master]:
        raise Missing('netlist modules %s, expected exactly %s' % (mods, master))
    norm = lambda n: n.strip().lstrip('\\').strip()
    drv, flops = {}, 0
    for m in re.finditer(r'^\s*([A-Za-z0-9_]+_ASAP7_75t_[A-Z]+)\s+(\\\S+\s|\S+)\s*\((.*?)\);', t, re.S | re.M):
        cell, name, body = m.groups()
        pins = {p: norm(n) for p, n in re.findall(r'\.(\w+)\(([^()]*)\)', body)}
        outs = [k for k in pins if k in OUTPINS]
        if not outs:
            continue
        if len(outs) != 1 or cell.startswith(('DHL', 'DLL', 'ICG', 'SDF')):
            raise Missing('unsupported cell %s %s' % (cell, name))
        seq = cell.startswith('DFF')
        flops += seq
        if pins[outs[0]] in drv:
            raise Missing('net %s has two drivers' % pins[outs[0]])
        drv[pins[outs[0]]] = (int(seq), [pins['D']] if seq else [v for k, v in pins.items() if k != outs[0]])
    for lhs, rhs in re.findall(r'^\s*assign\s+(.+?)\s*=\s*(.+?);', t, re.M):
        drv[norm(lhs)] = (0, [norm(rhs)])
    in_port_of, out_bits = {}, {}
    for d, rng, nm in re.findall(r'^\s*(input|output)\s+(\[\d+:\d+\])?\s*(\w+)\s*;', t, re.M):
        if d == 'input':
            in_port_of.update({b: nm for b in _bits(nm, rng)})
        else:
            out_bits[nm] = _bits(nm, rng)
    if not flops:
        raise Missing('netlist has no flip-flop')
    return trace(drv, in_port_of, out_bits, PORTS[master]), flops


def find_yosys():
    for y in (os.environ.get('OT_YOSYS'), shutil.which('yosys'), str(Path.home() / '.local/opentallas-tools/bin/yosys'),
              str(Path.home() / 'src-tools/yosys/build/yosys')):
        if y and os.access(y, os.X_OK):
            return y
    raise Missing('no yosys (set OT_YOSYS): the RTL depth cannot be elaborated')


def rtl_depths(root, master, params=()):
    """elaborate `master` from the station RTL files of `root` with yosys -> ({port: depth}, flop bits)"""
    files = [Path(root) / f for f in MASTER_RTL[master]]
    gone = [str(f) for f in files if not f.is_file()]
    if gone:
        raise Missing('RTL missing: %s' % ', '.join(gone[:3]))
    yosys = find_yosys()
    with tempfile.TemporaryDirectory(prefix='stnd-') as td:
        out = Path(td) / 'n.json'
        ys = ['read_verilog -sv -DSYNTHESIS ' + ' '.join('"%s"' % f for f in files)]
        ys += ['chparam -set %s %s %s' % (k, v, master) for k, v in params]
        ys += ['hierarchy -check -top %s' % master, 'proc', 'flatten', 'opt_expr', 'opt_clean', 'techmap', 'opt_clean',
               'write_json "%s"' % out]
        r = subprocess.run([yosys, '-q', '-p', '; '.join(ys)], capture_output=True, text=True, timeout=600)
        if r.returncode or not out.is_file():
            raise Missing('yosys elaboration of %s failed: %s' % (master, (r.stderr or r.stdout).strip()[-300:]))
        mod = json.loads(out.read_text())['modules'][master]
    drv, flops = {}, 0
    for name, c in mod['cells'].items():
        typ, con, dirs = c['type'], c['connections'], c.get('port_directions') or {}
        if typ == '$scopeinfo':
            continue
        if not typ.startswith('$_') or 'LATCH' in typ or typ.startswith('$_SR_'):
            raise Missing('%s: unsupported cell %s %s after techmap' % (master, typ, name))
        outs = [p for p, d in dirs.items() if d == 'output']
        if len(outs) != 1:
            raise Missing('%s: cell %s has no single output' % (master, name))
        seq = 'DFF' in typ
        flops += seq
        src = con['D'] if seq else [b for p, bs in con.items() if p != outs[0] for b in bs]
        drv[con[outs[0]][0]] = (int(seq), list(src))
    in_port_of = {b: p for p, d in mod['ports'].items() if d['direction'] == 'input' for b in d['bits'] if not isinstance(b, str)}
    out_bits = {p: d['bits'] for p, d in mod['ports'].items() if d['direction'] == 'output'}
    return trace(drv, in_port_of, out_bits, PORTS[master]), flops


# ------------------------------------------------------------------------------------------------ the bound view
def _json(path):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError) as e:
        raise Missing('unreadable %s: %s' % (path, e))


def _git_dir(tree):
    for d in (os.environ.get('OT_GIT_DIR'), str(tree), str(Path.home() / 'OpenTallas')):
        if d and Path(d).is_dir() and subprocess.run(['git', '-C', d, 'rev-parse', '--git-dir'], capture_output=True).returncode == 0:
            return d
    raise Missing('no git repository to read the view source commit (set OT_GIT_DIR)')


def rtl_at_commit(tree, commit, master):
    gd = _git_dir(tree)
    with tempfile.TemporaryDirectory(prefix='stnc-') as td:
        for f in MASTER_RTL[master]:
            r = subprocess.run(['git', '-C', gd, 'show', '%s:%s' % (commit, f)], capture_output=True, timeout=300)
            if r.returncode:
                raise Missing('git show %s:%s failed in %s' % (commit, f, gd))
            p = Path(td) / f
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(r.stdout)
        return rtl_depths(td, master)


def _source_commit(tree, vdir, master, seen=()):
    """-> (commit, how) the view names as the source of its database, else Missing"""
    if (vdir / 'insertion.json').is_file():
        base = str(_json(vdir / 'insertion.json').get('base') or '')
        m = re.search(r'-([0-9a-f]{9,40})/routes/', base)
        copy = vdir / 'SOURCE.txt'
        if copy.is_file():
            c = re.search(r'Copy of (\S+?)/?\s', copy.read_text() + ' ')
            if c:
                src = Path(tree) / c.group(1)
                for lib in sorted(vdir.glob('*.lib')):
                    if not (src / lib.name).is_file() or sha(src / lib.name) != sha(lib):
                        raise Missing('SOURCE.txt says copy of %s but %s differs or is absent there' % (c.group(1), lib.name))
        if m:
            return m.group(1), 'insertion.json base commit'
    if (vdir / 'SOURCE.json').is_file():
        m = re.search(r'@([0-9a-f]{7,40})\b', str(_json(vdir / 'SOURCE.json').get('source_event') or ''))
        if m:
            return m.group(1), 'SOURCE.json source_event commit'
    raise Missing('view states no depth: no %s and no source commit (insertion.json / SOURCE.json)' % SIDECAR)


def view_sinks(vdir):
    """the clock-sink (register) count the view itself states, or None"""
    for name, keys in (('insertion.json', ('tt', 'all', 'n')), ('signoff.json', ('corners', 'tt', 'insertion_all', 'n')),
                       ('signoff.json', ('core_latency', 'measured', 'tt', 'n'))):
        if (vdir / name).is_file():
            d = _json(vdir / name)
            for k in keys:
                d = d.get(k) if isinstance(d, dict) else None
            if isinstance(d, int):
                return d
    return None


def view_depths(tree, lib, master):
    """-> dict(depth={port: n}, method, sinks) for the view directory of the bound liberty `lib`"""
    path = Path(lib) if os.path.isabs(lib) else Path(tree) / lib
    if not path.is_file():
        raise Missing('bound view liberty absent: %s' % lib)
    vdir = path.parent
    sinks = view_sinks(vdir)
    if (vdir / SIDECAR).is_file():
        d = _json(vdir / SIDECAR)
        if d.get('schema') != SIDECAR_SCHEMA or d.get('module') != master or not d.get('netlist_sha256'):
            raise Missing('%s/%s: wrong schema / module, or no netlist sha' % (vdir, SIDECAR))
        libs = sorted(vdir.glob(master + '*.lib'))
        for f in libs:
            if (d.get('view_lib_sha256') or {}).get(f.name) != sha(f):
                raise Missing('%s/%s does not cover the current bytes of %s' % (vdir, SIDECAR, f.name))
        if path.name not in {f.name for f in libs}:
            raise Missing('%s/%s: bound liberty %s is not a %s*.lib' % (vdir, SIDECAR, path.name, master))
        if sinks is not None and sinks != d.get('flops'):
            raise Missing('view states %d clock sinks, its netlist sidecar %s' % (sinks, d.get('flops')))
        dep = d.get('depth') or {}
        if set(PORTS[master]) - set(dep):
            raise Missing('%s/%s lacks ports %s' % (vdir, SIDECAR, sorted(set(PORTS[master]) - set(dep))))
        return dict(depth={p: dep[p] for p in PORTS[master]}, method='netlist sidecar %s' % d['netlist_sha256'][:12],
                    sinks=d['flops'], from_netlist=True)
    commit, how = _source_commit(tree, vdir, master)
    dep, flops = rtl_at_commit(tree, commit, master)
    return dict(depth=dep, method='%s %s' % (how, commit[:11]), sinks=sinks, from_netlist=False, commit_flops=flops)


# ------------------------------------------------------------------------------------------------ calendar
def calendar_depths(tree, frame, master, schedule=None):
    """-> ({port: stored}, {port: live}) for the frame (col_h9 ...)"""
    p = Path(schedule) if schedule else Path(tree) / SCHEDULE.format(frame=frame)
    stored = (_json(p).get('station_depth') or {}).get(master)
    if not stored:
        raise Missing('%s has no station_depth for %s' % (p, master))
    old = os.environ.get('OT_S81_FRAME_SOURCE_ROOT')
    os.environ['OT_S81_FRAME_SOURCE_ROOT'] = str(Path(tree).resolve())
    try:
        live = {o: SD.step(master, o)[1] for o in PORTS[master]}
    except Exception as e:  # noqa: BLE001 - the calendar's own depth function failing is a missing source
        raise Missing('station_depth.step(%s) failed: %s' % (master, e))
    finally:
        if old is None:
            del os.environ['OT_S81_FRAME_SOURCE_ROOT']
        else:
            os.environ['OT_S81_FRAME_SOURCE_ROOT'] = old
    return {o: stored.get(o) for o in PORTS[master]}, live


# ------------------------------------------------------------------------------------------------ instances
def kit_instances(path):
    """[(inst, master, params)] of the station masters in a frame plan kit (comments and attributes removed)"""
    try:
        t = Path(path).read_text()
    except OSError as e:
        raise Missing('plan kit unreadable: %s' % e)
    t = re.sub(r'/\*.*?\*/|//[^\n]*|\(\*[^)]*?\*\)', ' ', t, flags=re.S)
    out = []
    pat = r'(?<![\w.])(%s)\b\s*(#\s*\(((?:[^()]|\([^()]*\))*)\))?\s*([A-Za-z_]\w*)\s*\(' % '|'.join(PORTS)
    for m in re.finditer(pat, t):
        if re.search(r'\bmodule\s*$', t[:m.start()][-20:]):
            continue
        params = ()
        if m.group(2):
            found = re.findall(r'\.(\w+)\s*\(\s*(\d+)\s*\)', m.group(3))
            if len(found) != m.group(3).count('.'):
                raise Missing('%s %s: parameter override not literal: %s' % (m.group(1), m.group(4), m.group(3)))
            params = tuple(found)
        out.append((m.group(4), m.group(1), params))
    return sorted(set(out))


def plan_instances(plan):
    """{type name: [(inst, master, lib)]} for every column-frame (col_h<n>...) partition type of the plan holding a station core"""
    out = {}
    types = plan.get('partition_types') or {}
    for tn, t in (types.items() if isinstance(types, dict) else ((x.get('name'), x) for x in types)):
        rows = [(h.get('inst'), h['module'], h.get('lib')) for h in (t.get('hard_cores') or []) if h.get('module') in PORTS]
        if rows and frame_of(str(tn)):
            out[tn] = rows
    return out


class Evaluator:
    def __init__(self, tree, schedule_dir=None):
        self.tree, self.schedule_dir, self.memo = Path(tree), schedule_dir, {}

    def _once(self, key, fn):
        if key not in self.memo:
            try:
                self.memo[key] = (fn(), None)
            except Missing as e:
                self.memo[key] = (None, str(e))
        return self.memo[key]

    def rows(self, frame, inst, master, lib, params=()):
        """one row per output port: view / rtl / calendar depth and the status"""
        if lib:
            view, ve = self._once(('view', lib, master), lambda: view_depths(self.tree, lib, master))
        else:
            view, ve = None, 'the plan binds no view liberty'
        rtl, re_ = self._once(('rtl', master, params), lambda: rtl_depths(self.tree, master, params))
        if frame:
            sch = str(Path(self.schedule_dir) / ('%s_schedule.json' % frame)) if self.schedule_dir else None
            cal, ce = self._once(('cal', frame, master), lambda: calendar_depths(self.tree, frame, master, sch))
        else:
            cal, ce = None, 'no frame calendar: type name is not col_h<n>...'
        out = []
        for port in PORTS[master]:
            v = view['depth'][port] if view else None
            r = rtl[0][port] if rtl else None
            cs, cl = (cal[0][port], cal[1][port]) if cal else (None, None)
            why = [x for x in (ve and 'view: ' + ve, re_ and 'rtl: ' + re_, ce and 'calendar: ' + ce) if x]
            status = 'OK'
            if None in (v, r, cs, cl):
                status = 'MISSING'
            if len({x for x in (v, r, cs, cl) if x is not None}) > 1:
                status = 'MISMATCH'
                why.append('depths differ')
            if view and rtl and not view['from_netlist'] and view['sinks'] is not None and view['sinks'] != rtl[1]:
                status = 'MISMATCH'
                why.append('view states %d clock sinks, current RTL has %d flop bits' % (view['sinks'], rtl[1]))
            out.append(dict(frame=frame, inst=inst, master=master, port=port, lib=lib, view=v,
                            view_method=view['method'] if view else None, rtl=r, calendar_schedule=cs, calendar_live=cl,
                            status=status, why='; '.join(why)))
        return out


def frame_of(name):
    m = re.match(r'(col_h\d+)(?=_|$)', name)
    return m.group(1) if m else None


def plan_findings(plan, tree, scope=None, schedule_dir=None, rows_out=None):
    """PRE lines: one `FAIL STNVIEWDEPTH <type>: ...` per type in scope that holds a station and disagrees anywhere"""
    ev, out, n = Evaluator(tree, schedule_dir), [], 0
    for tn, insts in sorted(plan_instances(plan or {}).items()):
        if scope is not None and tn not in scope:
            continue
        n += 1
        bad = collections.OrderedDict()
        for master, lib in sorted({(m, l) for _, m, l in insts}, key=str):
            params = ()
            rs = ev.rows(frame_of(tn), '*', master, lib, params)
            if rows_out is not None:
                rows_out.extend(dict(r, type=tn, instances=sum(1 for _, m, l in insts if (m, l) == (master, lib))) for r in rs)
            for r in rs:
                if r['status'] != 'OK':
                    key = (r['status'], master, os.path.dirname(lib or '?'), r['why'])
                    bad.setdefault(key, []).append('%s view=%s rtl=%s cal=%s/%s' % (
                        r['port'], r['view'], r['rtl'], r['calendar_schedule'], r['calendar_live']))
        if bad:
            out.append('FAIL %s %s: %s' % (CLASS, tn, ' | '.join(
                '%s %s [%s] view %s (%s)' % (st, m, ', '.join(p), d, why) for (st, m, d, why), p in bad.items())))
    if n:
        out.append('LIST %s judged %d type(s) holding a station, %d failing' % (CLASS, n, sum(x.startswith('FAIL ') for x in out)))
    return out


def touched_inherited(inherited, plan, base):
    """the PRE-DIFF-inherited STNVIEWDEPTH lines of types the row TOUCHES (type definition differs from the base): these still
    block (OWNER 11-29: latency / netlist checks block on touched types; an old defect is not a licence to rebuild on it)"""
    a, b = (plan or {}).get('partition_types') or {}, (base or {}).get('partition_types') or {}
    out = []
    for x in inherited:
        w = x.split()
        if len(w) > 2 and w[0] == 'FAIL' and w[1] == CLASS:
            tn = w[2].rstrip(':')
            if a.get(tn) != b.get(tn):
                out.append(x)
    return out


def kit_rows(tree, plan, kits, schedule_dir=None):
    """one row per station instance and port of each frame plan kit, against every view the plan binds for that master"""
    libs = collections.defaultdict(set)
    for tn, insts in plan_instances(plan).items():
        for _, master, lib in insts:
            libs[(frame_of(tn), master)].add(lib)
    ev, rows = Evaluator(tree, schedule_dir), []
    for kit in kits:
        frame = frame_of(Path(kit).name)
        insts = kit_instances(kit)
        if not insts:
            raise Missing('%s: no station instance found' % kit)
        for inst, master, params in insts:
            for lib in sorted(libs.get((frame, master)) or [None], key=str):
                rows += [dict(r, kit=str(kit)) for r in ev.rows(frame, inst, master, lib, params)]
    return rows


def write_sidecar(module, netlist, view_dir, origin, db_sha, db_basis):
    dep, flops = netlist_depths(netlist, module)
    vdir = Path(view_dir)
    libs = sorted(vdir.glob(module + '*.lib'))
    if not libs:
        raise Missing('no %s*.lib in %s' % (module, vdir))
    sinks = view_sinks(vdir)
    if sinks is not None and sinks != flops:
        raise Missing('view states %d clock sinks, this netlist has %d flip-flops: not the view database' % (sinks, flops))
    doc = dict(schema=SIDECAR_SCHEMA, module=module, depth=dep, flops=flops, netlist_sha256=sha(netlist), netlist_origin=origin,
               db_sha256=db_sha, db_basis=db_basis, view_lib_sha256={f.name: sha(f) for f in libs},
               method='frame_station_depth_check.py netlist trace: DFF D->Q crossings from each output bit to its input port')
    (vdir / SIDECAR).write_text(json.dumps(doc, indent=1) + '\n')
    return doc


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('check')
    c.add_argument('--tree', default=str(HERE.parents[1]))
    c.add_argument('--plan', help='die plan (default <tree>/%s)' % DEFAULT_PLAN)
    c.add_argument('--kit-sv', nargs='*', help='frame plan kits (default col_h9 and col_h10); per-instance table')
    c.add_argument('--types', help='plan mode: judge only these types (comma separated globs); implies no kit table')
    c.add_argument('--plan-only', action='store_true', help='every type of the plan that holds a station, no kit table')
    c.add_argument('--schedule-dir', help='directory holding col_h*_schedule.json')
    c.add_argument('--json')
    s = sub.add_parser('sidecar')
    for a in ('module', 'netlist', 'view-dir', 'netlist-origin', 'db-sha', 'db-basis'):
        s.add_argument('--' + a, required=True)
    a = ap.parse_args(argv)
    try:
        if a.cmd == 'sidecar':
            print(json.dumps(write_sidecar(a.module, a.netlist, a.view_dir, a.netlist_origin, a.db_sha, a.db_basis), indent=1))
            return 0
        tree = Path(a.tree).resolve()
        pp = Path(a.plan) if a.plan else tree / DEFAULT_PLAN
        plan = _json(pp)
        if a.types or a.plan_only:
            names = list(plan_instances(plan))
            scope = None if not a.types else {n for g in a.types.split(',') for n in names if fnmatch.fnmatchcase(n, g)}
            rows = []
            lines = plan_findings(plan, tree, scope, a.schedule_dir, rows)
            if not rows:
                raise Missing('no type in scope holds a station: nothing was checked')
            print('\n'.join(lines))
        else:
            kits = a.kit_sv or [tree / KIT_SV.format(frame=f) for f in ('col_h9', 'col_h10')]
            rows = kit_rows(tree, plan, kits, a.schedule_dir)
            print('%-8s %-16s %-23s %-6s %4s %3s %9s  %-8s view' % ('frame', 'instance', 'master', 'port', 'view', 'rtl', 'cal s/l', 'status'))
            for r in rows:
                print('%-8s %-16s %-23s %-6s %4s %3s %9s  %-8s %s' % (
                    r['frame'], r['inst'], r['master'], r['port'], r['view'], r['rtl'],
                    '%s/%s' % (r['calendar_schedule'], r['calendar_live']), r['status'], os.path.dirname(r['lib'] or '-')))
            for w in sorted({'%s %s %s: %s' % (r['status'], r['master'], os.path.dirname(r['lib'] or '-'), r['why'])
                             for r in rows if r['status'] != 'OK'}):
                print(w)
    except Missing as e:
        print('FAIL %s-UNCHECKED %s' % (CLASS, e))
        return 1
    bad = collections.Counter(r['status'] for r in rows)
    print('%s %s plan=%s rows=%s' % (CLASS, 'PASS' if set(bad) == {'OK'} else 'FAIL', pp, dict(bad)))
    if a.json:
        Path(a.json).write_text(json.dumps(rows, indent=1) + '\n')
    return 0 if set(bad) == {'OK'} else 1


if __name__ == '__main__':
    sys.exit(main())
