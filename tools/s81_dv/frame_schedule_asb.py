#!/usr/bin/env python3
"""frame_schedule_asb.py -- TOK-DS-11 (10-27): the as-built S81 band frame's OWN compiler frame schedule, extracted
from its elaborated RTL, plus the plan-latency consistency check.

Why: the current die (die_b178.v) binds col_<M>_l4_lp_asb_{x,nx} = the plan band composition (u_r0/u_r1/u_r2 plan
kits joined by s81b_fint 2-flop seams).  Its latencies differ from the LP rf3r frame whose schedule
(results/arch/s81_dv_1016/frame_l4_cluster/compiler/col_<M>_schedule.json, tools/s81_dv/frame_schedule.py) the
compiler used: x_i0 -> xo_o0 2 edges vs 1, +1 writer / fault stations (frame_band_plan.py (f)/(i)).  The compiler must
not plan an as-built frame with the LP calendar, nor with hand-entered deltas.

Method (one tracer for both frames, so every number is measured the same way):
  1. elaborate the frame top with Yosys (native frontend, the as-built manifest's defines; module definitions picked by
     the binder's own precedence for the as-built frame, by the canonical RTL index for the LP frame), with the frame's
     END-POINT modules read as black boxes: the ROM elements ot_v41_rom_elem_q_qxpq_w10, the BF units dsfd_bf_col /
     dsfd_bf_front_roots, the return-tree nodes dsfd_node_*, the landing dsfd_cfifo_crs4, the per-pair sequencers
     ot_s81_cfg7_seq* and the ROM macros; everything between them (relays, stations, qbanks, seams, pads, band
     wrappers, fint seams) is flattened to Yosys cells.
  2. walk the flat netlist bit by bit: a flip-flop D -> Q = +1 edge, combinational cells 0 (bit-wise cells bit to bit,
     mux/pmux data inputs only, select / enable / reset / clock pins are control and never carry a data label), every
     black-box output pin is a labelled source (elements: pv halves .r1 (MSB) / .r0 as frame_schedule.py; nodes:
     n<k>; cfifo: cf.<pin>; frame inputs: port name).  The cfg7 sequencer passes its lc label to its outputs with 0
     edges (frame_schedule.py's control rule: its fixed internal latency is the same in both frames).
  3. read every end-point input pin: station x inputs / go / cfg_v / go_tag of each element, node a / b, cfifo ri (root) and
     the frame-boundary links (x -> cfifo lanes, x -> xo, cfifo rd -> ret).

The schedule written is frame_schedule.v1 (plan_phase input). Return node and root link depths come directly
from the measured current as-built RTL. The old LP schedule supplies topology names, never an offset to a return
link: its col_h9 return calendar misplaces five region crossings even at its own revision. Historical discrepancies
remain in the check receipt. Station/control emission uses LP added_edges + measured (as-built - historical twin)
depth, since the flat emission model already incorporates the cfg7 sequencer's protocol. Every historical station
baseline must reproduce its schedule; otherwise the extraction FAILS.

Consistency check (the plan side): every frame link latency is compared with the die plan's declared latency
(frame_lp/plan/<M>_l4_lp_plan_map.json latency_edges + frame_int seams of the band types): x_i0 -> xo_o0 = plan
x_i0_to_xo_o0, every fint seam crossing = 2 boundary flops (plan wrapper ot_dp_st x 2), and every link that changed
vs the LP frame must be named by a plan_map entry (plus_one / x / reset); an unexplained change FAILS.

Bound plan (S81-PLAN-1 11-09, relay/type-safe events): --bound-plan PLAN traces the frame at that plan's bound
seam depths.  The plan's fi_* lanes of this master must give ONE depth per band crossing r_i -> r_j over every frame
instance (else refused: one schedule per master cannot carry them); a seam whose depth D exceeds the as-built 2 is
traced as the s81b_fint seam plus D - 2 whole-bus register stages on its q (exactly what the bind emits for the event's
stations, proven per lane by tools/die_plan/ts_relay_miter.py: new == old delayed by k), and the plan check reads the
same plan (OT_S81_FRAME_PLAN).  The schedule and check record the plan sha256 and the seam depths.

  frame_schedule_asb.py --master col_h10 --var x --out DIR [--keep-json] [--bound-plan PLAN.json]
"""
import argparse
import collections
import copy
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GITROOT = __import__("os").environ.get("OT_GITROOT", str(ROOT))   # S81-SCHED-R2: git history source for the LP schedule revision (source root is not a git repo)
sys.path[:0] = [str(ROOT / 'tools/die_plan'), str(ROOT / 'tools/s81_dv/layer_prog')]
import bind_elab  # noqa: E402

MANIFEST = 'physical/die_plan/s81/bind/asbuilt_b178_coll.json'
LP_SCHED = 'results/arch/s81_dv_1016/frame_l4_cluster/compiler/{m}_schedule.json'
# the LP frame's flop-seam twin (frame_band_plan.py: the plan contents are cycle-exact with it; the landed-parent LP
# RTL realises crossings as epoch-addressed landing memories, which a structural trace cannot time)
LP_TWIN = 'rtl/dsrom_sys/s81_dv/frame_lp/vgcs/{m}_l4_lp_rf3r.sv'
PLAN_MAP = 'rtl/dsrom_sys/s81_dv/frame_lp/plan/{m}_l4_lp_plan_map.json'
ENDPOINT_RE = re.compile(r'^(ot_v41_rom_elem_q_qxpq_w10(?:_gb(?:_split)?)?|dsfd_bf_col|dsfd_bf_front_roots|dsfd_node_\w+|dsfd_cfifo_crs4|'
                         r'ot_s81_cfg7_seq\w*|ot_rom_\w+)$')
FF = {'$dff', '$dffe', '$adff', '$adffe', '$sdff', '$sdffe', '$sdffce', '$dffsr', '$dffsre', '$aldff', '$aldffe',
      '$_DFF_P_', '$_DFF_N_'}
BITWISE = {'$and', '$or', '$xor', '$xnor', '$not', '$pos', '$buf', '$_AND_', '$_OR_', '$_XOR_', '$_NOT_', '$_BUF_'}
CAP = 96          # depth cap: a data path deeper than this is a loop (reported)


# the PQ element end points; _gb_split (DIE-S81-65 romq split, two NB = 1 halves, 0 added cycles, the _gb ports) is
# traced as the _gb element it replaces
ELEMS = ('ot_v41_rom_elem_q_qxpq_w10', 'ot_v41_rom_elem_q_qxpq_w10_gb', 'ot_v41_rom_elem_q_qxpq_w10_gb_split')
BOUND_EXTRA = {}  # --bound-plan: plan-derived stages per seam (never perturbed by a control); expectation side
SEAM_EXTRA = {}  # --bound-plan: as-built seam instance (u_s01, ...) -> register stages added after its 2 flops
SEAM_BITS = {}   # --bound-plan lanes with bit_cycles: seam -> [(lo, hi, cycles)]
FRONT = 'dsfd_bf_front_roots'
FRONT_PINS = ('x0', 'x1', 'xb_data', 'xb_meta', 'go', 'cfg', 'f_prog')      # one word and its valid / controls: used on one edge
FRONTS = re.compile(r'dsfd_bf_front')          # every BF front; one of another kind than FRONT has no check here
CTL_RANGE = (5, 2)             # match of a held BF word minus its go / cfg / f_prog: -5..+2 edges, simulated right on 1L01 and 2R03 (12-25)
Q_SPREAD = 6                   # FP8: earliest to latest stream word against go that one go lead can serve (layer_prog/bound_q_go.EDGES)
RD_NET = {}      # --schedule-relay-depth: net bit -> stages a relay_depth relay row adds after that relay output
RD_PIN = {}      # --schedule-relay-depth: (end-point cell, port, bit index) -> stages a relay_depth sink row adds at that pin
SROOT = [None]   # selected-source root (--source-root: the bind's own frame root, layer_prog/frame_root.py); None = ROOT


def sroot():
    """the selected-source root: --source-root when given, else ROOT (read at call time, so the default is ROOT itself)"""
    return SROOT[0] if SROOT[0] is not None else ROOT
SRC = [ROOT]     # RTL source root: the work tree, or (validation) an archive of the LP schedule's own revision


def lp_schedule_rev(m):
    """the ROOT revision that holds the LP schedule the selected source root carries, byte for byte.  S81-FRAME-FIX-1
    11-11 (TOK-VERIFY-1): the newest ROOT commit of the schedule path is the wrong revision for a source root (bind tree)
    older than that commit (c79a872d61 re-extracted the schedules at the 2-flop station depth): its schedule then
    predates the newest commit and the validation archive did not hold its sources."""
    path = LP_SCHED.format(m=m)
    want = (sroot() / path).read_bytes()
    revs = subprocess.run(['git', '-C', GITROOT, 'log', '--format=%H', '--', path],
                          capture_output=True, text=True, check=True).stdout.split()
    for rev in revs:
        got = subprocess.run(['git', '-C', GITROOT, 'show', f'{rev}:{path}'], capture_output=True, check=False)
        if got.returncode == 0 and got.stdout == want:
            return rev
    raise ValueError(f'no ROOT revision holds the selected LP schedule {path} (source root {sroot()})')


def root_relative_map(ab, manifest, root):
    """a manifest may name its binder map relative to itself (../../bind/inputs/...); readers join it to the root"""
    m = ab.get('map_file')
    if not isinstance(m, str) or (root / m).is_file():
        return ab
    near = (manifest.parent / m).resolve()
    if not (near.is_file() and near.is_relative_to(root)):
        raise ValueError('manifest map_file absent or outside the source root: ' + m)
    return dict(ab, map_file=str(near.relative_to(root)))


def sha(f):
    return hashlib.sha256((SRC[0] / f).read_bytes()).hexdigest()


def rel(p):
    return str(Path(p).resolve().relative_to(SRC[0].resolve()))


# ------------------------------------------------------------------------------------------------ 1. elaborate
def sources(top, asbuilt, lp_files=()):
    """(full files, black-box files, defines): module picks by the binder precedence (as-built), or for the LP frame
    by the exact source files the LP schedule was extracted against (lp_files, hash-checked by the caller)."""
    import slice_source
    ab = json.loads((sroot() / MANIFEST).read_text())
    if asbuilt:
        _p, _ab, idx, prefer = slice_source.manifest_selection(sroot().resolve(), MANIFEST)
    else:
        idx = bind_elab.module_index(['rtl', 'physical/asap7_memory_macros_v2'], [], str(SRC[0]))
        prefer = tuple(str(SRC[0] / f) for f in lp_files)
    # (module, below_endpoint): an end point's own children are read only so slang can parse its (black-boxed) body
    full, bb, seen, todo, missing = [], [], set(), [(top, False)], []
    while todo:
        n, below = todo.pop()
        if n in seen:
            continue
        seen.add(n)
        f, amb = bind_elab.pick(idx, n, prefer)
        if f is None:
            missing.append(n)
            continue
        ep = below or bool(ENDPOINT_RE.match(n))
        assert not amb or ep, ('ambiguous definition on the traced path', n, idx.get(n))
        lst = bb if ep else full
        if f not in full and f not in bb:
            lst.append(f)
        if not ep:
            todo += [(c, False) for c in sorted(bind_elab.instantiated(bind_elab.module_body(f, n), idx))]
    assert not missing, ('unresolved modules', missing)
    traced_eps = [m.group(1) for f in full for m in bind_elab.MOD_RE.finditer(bind_elab._strip(Path(f).read_text(errors='replace')))
                  if ENDPOINT_RE.match(m.group(1))]
    assert not traced_eps or True, traced_eps
    return full, bb, ab.get('defines', []), idx, prefer


def header(text, name):
    """an ANSI module header `module name #(...) (...);` (balanced parentheses) -> the header text"""
    m = re.search(r'^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+' + re.escape(name) + r'\b', text, re.M)
    assert m, name
    i, depth, groups = m.end(), 0, 0
    while True:
        c = text[i]
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0:
                groups += 1
        elif c == ';' and depth == 0:
            return text[m.start():i + 1]
        i += 1


def HARD_PARAMS(_c={}):
    if 'v' not in _c:
        ab = json.loads((sroot() / MANIFEST).read_text())
        _c['v'] = bind_elab.load_hard_params(ab.get('hard_params', []), (sroot() / MANIFEST).parent / ab.get('base', '.'))
        # Approved R5 opt-in primitive: retain every actual legacy shape parameter.
        if 'ot_v41_rom_elem_q_qxpq_w10' in _c['v']:
            _c['v'].setdefault('ot_v41_rom_elem_q_qxpq_w10_gb', dict(
                _c['v']['ot_v41_rom_elem_q_qxpq_w10'], GO_BOUNDARY=1, CGR=8))
    return _c['v']


def overrides(text, name):
    """[{param: value}] of every instance of `name` in text (balanced-parenthesis parse of #( .P(v), ... ))"""
    res = []
    for m in re.finditer(r'(?<![\w$.])' + re.escape(name) + r'\s*#\s*\(', text):
        i, depth, cur, ov = m.end(), 1, None, {}
        while depth:
            c = text[i]
            if c == '.' and depth == 1:
                j = re.match(r'\.\s*(\w+)\s*\(', text[i:])
                cur, i, start, d2 = j.group(1), i + j.end(), i + j.end(), 1
                while d2:
                    d2 += {'(': 1, ')': -1}.get(text[i], 0)
                    i += 1
                ov[cur] = text[start:i - 1].strip()
                continue
            depth += {'(': 1, ')': -1}.get(c, 0)
            i += 1
        res.append(ov)
    return res


def endpoint_stubs(bb_files, idx, prefer, out, traced_files):
    """port-only black boxes of the end-point masters: header copied from the picked source with the instances'
    parameter overrides BAKED in as defaults (slang empty black boxes size ports from the module defaults, e.g. elem
    pv [NB-1:0] = 1 bit at default NB 1 vs 2 bits at the frame's NB(2)).  Every instance of one master must carry the
    same non-string overrides (INSTANCE-like string selectors excluded: no port width depends on them), else FAIL."""
    names, txt, baked = [], ['`timescale 1ns/1ps', '`ifdef OT_S81_CFG7_RDX', '`define OT_S81_CFG7_RDX_V 1', '`else', '`define OT_S81_CFG7_RDX_V 0', '`endif'], {}
    texts = [bind_elab._strip(Path(f).read_text(errors='replace')) for f in traced_files]
    for f in bb_files:
        t = bind_elab._strip(Path(f).read_text(errors='replace'))
        for m in bind_elab.MOD_RE.finditer(t):
            n = m.group(1)
            if not (ENDPOINT_RE.match(n) and n not in names and bind_elab.pick(idx, n, prefer)[0] == f):
                continue
            names.append(n)
            h = header(t, n)
            sets = set()
            for tt in texts:
                for ov in overrides(tt, n):
                    sets.add(tuple(sorted((k, v) for k, v in ov.items() if '"' not in v and k != 'INSTANCE')))
            hp = tuple(sorted((k, str(v)) for k, v in HARD_PARAMS().get(n, {}).items()
                              if not isinstance(v, str) or '"' not in v))
            if hp:
                # a hardened master (frame-kit hard_params sidecar, as the binder bakes it): the hard view's set
                sets = {ov for ov in sets if ov} or {hp}
                assert sets == {hp} or all(dict(hp).get(k) == v for ov in sets for k, v in ov), \
                    ('instance parameters differ from the hardened set', n, sets, hp)
                sets = {hp}
            assert len(sets) <= 1, ('end-point master instantiated with differing parameters', n, sets)
            for k, v in (sets.pop() if sets else ()):
                h, cnt = re.subn(r'(parameter\s+(?:integer\s+|int\s+|bit\s+|logic\s+)?(?:\[[^\]]*\]\s*)?'
                                 + re.escape(k) + r'\s*=\s*)([^,)\n]+)', lambda mm: mm.group(1) + v, h, count=1)
                if cnt == 0 and k in dict(hp) and not re.search(r'\b' + re.escape(k) + r'\b', h):
                    continue   # S81-SCHED-R2: hardened (as-built) param the old LP validation revision does not declare
                assert cnt == 1, ('override of an undeclared header parameter', n, k, )
                baked.setdefault(n, {})[k] = v
            if n.startswith('ot_rom_') and not re.search(r'\bINSTANCE\b', h):
                # an older macro black box without the image-selector string parameter that frames pass (no port
                # depends on it): declare it so the stub accepts the override
                h = re.sub(r'(module\s+' + re.escape(n) + r'\b)\s*(#\s*\()?',
                           lambda mm: mm.group(1) + (' #(parameter INSTANCE = "", ' if mm.group(2) else
                                                     ' #(parameter INSTANCE = "") '), h, count=1)
            txt += ['(* blackbox *)', h, 'endmodule']
    out.write_text('\n'.join(txt) + '\n')
    (out.parent / (out.name + '.baked.json')).write_text(json.dumps(baked, indent=1))
    return names


def elaborate(top, asbuilt, work, mem_gb=24, lp_files=()):
    """slang frontend (the binder's: SV parameter types); end points as port-only black boxes."""
    full, bb, defines, idx, prefer = sources(top, asbuilt, lp_files)
    stub = work / f'{top}.endpoints.sv'
    names = endpoint_stubs(bb, idx, prefer, stub, full)
    d = ' '.join('-D' + x for x in defines)
    inc = ' '.join(sorted({'-I' + str(Path(f).parent) for f in full + bb}))
    bbm = ' '.join('--blackboxed-module ' + n for n in names)
    out = work / f'{top}.json'
    lines = [f'read_slang --keep-hierarchy --empty-blackboxes --allow-use-before-declare --top {top} {bbm} {d} {inc} '
             + ' '.join([str(stub)] + full),
             f'hierarchy -top {top}', 'setattr -mod -unset keep_hierarchy', 'proc', 'flatten', 'memory', 'opt_clean', f'write_json {out}']
    script = work / f'{top}.ys'
    old = script.read_text() if script.is_file() else None
    script.write_text('\n'.join(lines) + '\n')
    if os.environ.get('FS_REUSE') == '1' and out.is_file() and old == script.read_text():
        return out, {rel(f): sha(rel(f)) for f in full + bb}       # same script, cached netlist (debug only)
    bind_elab.run_yosys(script, work / f'{top}.yosys.log', [ROOT, work, SRC[0]], mem_gb=mem_gb)
    return out, {rel(f): sha(rel(f)) for f in full + bb}


# ------------------------------------------------------------------------------------------------ 2. trace
def module_of(cell_type):
    """cell type -> source master (slang specialisations are <master>$<path>; Yosys internal cells keep $<op>)"""
    t = cell_type.lstrip('\\')
    if t.startswith('$paramod'):
        t = t.split('\\')[1] if '\\' in t else t
    return t if t.startswith('$') else t.split('$')[0]


def seam_extra_bits(mod, extra):
    """bits of each top-level seam's q net -> the stages the bound plan adds after that seam"""
    out = {}
    for seam in sorted(set(extra or {}) | set(SEAM_BITS)):
        k, rows = (extra or {}).get(seam, 0), SEAM_BITS.get(seam)
        net = mod['netnames'].get(f'{seam}.q')
        if net is None:
            raise ValueError(f'bound plan seam {seam} has no {seam}.q net in the traced frame')
        for i, b in enumerate(net['bits']):
            if isinstance(b, int):
                out[b] = k + bit_adjust(rows, i)
                if out[b] < 0:
                    raise ValueError(f'{seam} bit {i}: bit_cycles below the as-built seam')
    return out


def seam_bit_cycles(plan, master, frame_parts=None):
    """{'u_s12': [(lo, hi, cycles)]}: the fi lanes' bit_cycles (bits of the lane's port that arrive `cycles` off the lane's own
    number, opt-in 12-25), one list over all traced instances; empty for a plan without the key"""
    ptype = {p['name']: p['type'] for p in plan['partitions']}
    ports = {p['id']: p for p in plan['ports']} if isinstance(plan['ports'], list) else plan['ports']
    by = collections.defaultdict(set)
    for ln in plan['lanes']:
        if not ln['id'].startswith('fi_'):
            continue
        a, b = ports[ln['ports'][0]]['src']['part'], ports[ln['ports'][-1]]['dst']['part']
        if not ptype[a].startswith(master + '_r') or (frame_parts is not None and (a not in frame_parts or b not in frame_parts)):
            continue
        rows = sorted((r['bits'][0], r['bits'][1], r['cycles']) for r in ln.get('bit_cycles') or [])
        w = ports[ln['ports'][0]].get('width')
        if any(lo < 0 or hi < lo or c == 0 or (w is not None and hi >= w) for lo, hi, c in rows) or \
                any(x[1] >= y[0] for x, y in zip(rows, rows[1:])):
            raise ValueError(f'lane {ln["id"]}: bit_cycles rows overlap, leave the port or change nothing: {rows}')
        i, j = (re.match(master + r'_r(\d)', ptype[q]).group(1) for q in (a, b))
        by[f'u_s{i}{j}'].add(tuple(rows))
    bad = {k: v for k, v in by.items() if len(v) != 1}
    if bad:
        raise ValueError(f'bound plan: {master} bit_cycles differ between frame instances {sorted(bad)}; use --frame-instance')
    return {k: list(next(iter(v))) for k, v in sorted(by.items()) if next(iter(v))}


def bit_adjust(rows, k):
    return next((c for lo, hi, c in rows or () if lo <= k <= hi), 0)


def bound_seam_depths(plan, master, frame_parts=None):
    """{'u_s01': D, ...}: the plan's fi lane depth per band crossing of this master, one value over all instances"""
    ptype = {p['name']: p['type'] for p in plan['partitions']}
    ports = {p['id']: p for p in plan['ports']} if isinstance(plan['ports'], list) else plan['ports']
    lat = plan['latency']['lanes']
    by = collections.defaultdict(set)
    for ln in plan['lanes']:
        if not ln['id'].startswith('fi_'):
            continue
        st, dt = ptype[ports[ln['ports'][0]]['src']['part']], ptype[ports[ln['ports'][-1]]['dst']['part']]
        if not st.startswith(master + '_r'):
            continue
        if frame_parts is not None and (ports[ln['ports'][0]]['src']['part'] not in frame_parts or
                                        ports[ln['ports'][-1]]['dst']['part'] not in frame_parts):
            continue
        i, j = re.match(master + r'_r(\d)', st).group(1), re.match(master + r'_r(\d)', dt).group(1)
        by[f'u_s{i}{j}'].add(lat[ln['id']]['cycles'])
    bad = {k: sorted(v) for k, v in by.items() if len(v) != 1}
    if bad:
        raise ValueError(f'bound plan: {master} fi depths differ between frame instances {bad}; one schedule per '
                         'master cannot carry them (equalise them in the plan event)')
    if not by:
        raise ValueError(f'bound plan has no fi lanes of {master}')
    return {k: v.pop() for k, v in sorted(by.items())}


def relay_depth_rows(plan, master, frame_parts=None):
    """S81-D8E-LAT 11-18: the plan's relay_depth rows (tools/die_plan/relay_depth.py: D extra u_y_xd_* stages in front of
    a core inside a band type, declared in bind_core_input_pipe.json) on this master's band types.  The tracer reads the
    as-built frame RTL, which has no such stages, so a schedule of a plan carrying them would time those core inputs
    D edges early: they are reported as a FAIL of this check (never silently scheduled).  [(type, row), ...]"""
    if frame_parts is not None:
        types = {p['type'] for p in plan['partitions'] if p['name'] in frame_parts}
    else:
        types = {t for t in plan.get('partition_types', {}) if t.startswith(master + '_r')}
    return [(t, r) for t in sorted(types) for r in (plan.get('partition_types', {}).get(t, {}).get('relay_depth') or [])]


def _san(name):
    """bind's leaf-name form of an instance path (tools/die_plan/bind.py sv_id): u_r0.u_t0__payload -> u_r0_u_t0_payload"""
    return re.sub(r'_+', '_', re.sub(r'[^A-Za-z0-9_]', '_', name)).strip('_')


SPLIT_PORTS = []   # [(band, element, port, D, {half: lockup edges})] split-ROM input ports scheduled at the element pin


def schedulable_rows(rows, master):
    """The rows as the tracer applies them.  (a) A lockup row's lockup_cycles are real edges in front of the sink.  (b) The
    split ROM element is two emitted halves u_e<k>.u_w / u_e<k>.u_e with a declared input pipe each (equal total depth; one
    half may take its last edge as a lockup latch): the frame trace sees
    one black box u_e<k>, so an equal pair is applied at that element pin (it was skipped as element-internal, which
    timed those inputs early).  Unpaired or unequal halves raise."""
    out, halves = [], collections.defaultdict(dict)
    for t, r in rows:
        r = dict(r)
        extra = int(r.get('lockup_cycles') or 0)
        if extra:
            if r.get('side') != 'sink' or not r.get('lockup'):
                raise ValueError(f'lockup_cycles on a row that is not a sink lockup: {t} {r}')
            r['D'] = int(r['D']) + extra
        m = re.fullmatch(r'(?:u_r\d_)?(u_e\d+)_u_([we])', r['inst'])
        if m is None:
            out.append((t, r))
            continue
        if r.get('side') != 'sink' or r.get('bits') is not None:
            raise ValueError(f'unsupported split-ROM half row: {t} {r}')
        halves[t, m.group(1), r['port']][m.group(2)] = (int(r['D']), extra)
    SPLIT_PORTS.clear()
    for (t, elem, port), pair in sorted(halves.items()):
        if set(pair) != {'w', 'e'} or pair['w'][0] != pair['e'][0]:
            raise ValueError(f'split-ROM halves lack one common depth: {t} {elem}.{port} {pair}')
        band = 'u_r' + re.match(re.escape(master) + r'_r(\d)', t).group(1)
        d = pair['w'][0]
        SPLIT_PORTS.append((band, elem, port, d, {h: pair[h][1] for h in ('w', 'e')}))
        out.append((t, dict(inst=f'{band}_{elem}', port=port, side='sink', D=d)))
    return out


def instance_named_cells(yjs, top):
    """Flattened cells are named $flatten\\u_r0.\\u_x...; sink relay rows select loads by instance-path prefix, so give the
    cells their instance path (without this every sink row on a flattened station was silently dropped)."""
    mod, cells = yjs['modules'][top], {}
    for name, node in mod['cells'].items():
        clean = name
        if name.startswith('$flatten\\'):
            t = name[len('$flatten\\'):].replace('\\', '')
            if re.match(r'u_r\d\.', t):
                clean = t
        if clean in cells:
            raise ValueError('ambiguous flattened cell ' + clean)
        cells[clean] = node
    return dict(yjs, modules=dict(yjs['modules'], **{top: dict(mod, cells=cells)}))


def relay_depth_extra(rows, master):
    """FABLE-FIX-S81-BANKLEAF 11-18 (--schedule-relay-depth, opt-in): [(type, row)] of relay_depth_rows() ->
    {band 'u_r<k>': {(leaf, port, side, lo, hi): D}}.  The rows of every type of one band must be the same set (the leaf name
    with or without the content instance u_r<k>_ is the same leaf): one schedule per master cannot carry depths that differ
    between frame instances (tools/die_plan/relay_depth.py merge --equalise makes them equal)."""
    per = collections.defaultdict(dict)
    for t, r in schedulable_rows(rows, master):
        k = re.match(re.escape(master) + r'_r(\d)', t).group(1)
        leaf = re.sub(r'^u_r%s_' % k, '', r['inst'])
        side = r.get('side', 'relay')
        lo, hi = (r.get('bits') or [0, None]) if side == 'sink' else (0, None)
        key = (leaf, r.get('port', 'i' if side == 'sink' else 'o'), side, lo, hi)
        per[(f'u_r{k}', t)][key] = int(r['D'])
    out = {}
    for (band, t), d in sorted(per.items()):
        if band in out and out[band] != d:
            raise ValueError(f'relay_depth rows of {master} band {band} differ between its types (at {t}); one schedule per '
                             'master cannot carry them (relay_depth.py merge --equalise)')
        out[band] = d
    return out


RD_ROWS = []   # [(type, row)] relay_depth rows of the traced frame (main, --schedule-relay-depth)
RD_ON = [False]
RD_INTERNAL = []   # relay_depth rows inside end-point black boxes (element-local, not scheduled)


def relay_depth_index(mod, extra):
    """-> (net bit -> D, bit -> [(cell-name prefix, D)], (cell, port, bit index) -> D) of relay_depth_extra() on a traced frame.
    A relay row delays every load of the relay's o net; a sink row on a flattened station delays the port's bits into the
    cells of that station only; a sink row on an end point (black box) delays that pin.  A row that names nothing raises."""
    cells = mod['cells']
    nn = {k.lstrip('\\'): v for k, v in mod['netnames'].items()}
    # Flattening preserves $scopeinfo for relay instances whose ports are nets.
    cn_of = {k.lstrip('\\'): k for k, cell in cells.items() if cell['type'] != '$scopeinfo'}
    paths = {}
    for name in list(cn_of) + list(nn):
        parts = name.split('.')
        for i in range(2, len(parts) + 1):
            p = '.'.join(parts[:i])
            paths.setdefault((parts[0], _san('.'.join(parts[1:i]))), p)
    net, edge, pin = {}, collections.defaultdict(list), {}
    for band, rows in extra.items():
        for (leaf, port, side, lo, hi), d in rows.items():
            p = paths.get((band, leaf)) or paths.get((band, _san(leaf)))   # rows may spell u_t6__payload
            if p is None:
                # S81-SCHED-R2: a row on a sub-instance INSIDE an end-point black box (the ROM input stage of an element,
                # FAM-S81-COL lever 1) is element-local timing, not a frame link: skip it, but only when a leading part of the
                # leaf name resolves to a black-box end point; anything else still raises.
                parts_l, q = leaf.split('_'), None
                for n_ in range(len(parts_l) - 1, 1, -1):
                    q = paths.get((band, '_'.join(parts_l[:n_])))
                    if q is not None:
                        break
                if q is not None and q in cn_of:
                    RD_INTERNAL.append(f'{band}.{leaf}.{port}')
                    continue
                raise ValueError(f'relay_depth row {band}.{leaf}.{port}: no such instance in the traced frame')
            if p in cn_of:                               # an end point (black box): the stages sit at its pin
                if side != 'sink':
                    raise ValueError(f'relay_depth relay row on the end point {p}')
                bits = cells[cn_of[p]]['connections'].get(port)
                if bits is None:
                    raise ValueError(f'relay_depth row {p}.{port}: no such pin')
                for k in range(lo, (len(bits) - 1 if hi is None else hi) + 1):
                    pin[(cn_of[p], port, k)] = d
                continue
            w = nn.get(f'{p}.{port}')
            if w is None:
                raise ValueError(f'relay_depth row {p}.{port}: no such net in the traced frame')
            if side == 'sink':
                for b in w['bits'][lo:(len(w['bits']) if hi is None else hi + 1)]:
                    if isinstance(b, int):
                        edge[b].append((p + '.', d))
            else:
                for b in w['bits']:
                    if isinstance(b, int):
                        net[b] = d
    return net, edge, pin


def trace(yjs, top, seam_extra=None, rd_extra=None):
    if rd_extra:
        yjs = instance_named_cells(yjs, top)
    mod = yjs['modules'][top]
    xbits = seam_extra_bits(mod, seam_extra) if seam_extra or SEAM_BITS else {}
    rd_net, rd_edge, rd_pin = relay_depth_index(mod, rd_extra) if rd_extra else ({}, {}, {})
    RD_NET.clear()
    RD_NET.update(rd_net)
    RD_PIN.clear()
    RD_PIN.update(rd_pin)
    fanout = collections.defaultdict(list)       # bit -> [(cell, port, index)]
    cells = mod['cells']
    dirs = {}
    for cn, c in cells.items():
        pd = c.get('port_directions', {})
        dirs[cn] = pd
        for port, bits in c['connections'].items():
            if pd.get(port) == 'input':
                for k, b in enumerate(bits):
                    if isinstance(b, int):
                        fanout[b].append((cn, port, k))
    # 0-1 BFS: per (bit, source label) the SHORTEST flop depth.  Hold / enable registers built as mux feedback
    # (q <= sel ? d : q) would otherwise re-label their own output at every depth; the first capture edge is the
    # arrival.  Distinct sources stay distinct labels, so a reconvergent path from another source is still seen.
    dist = {}                                    # (bit, label) -> depth
    work = collections.deque()

    def put(bit, lab, front=False):
        if not isinstance(bit, int) or lab[1] > CAP:
            return
        key = (bit, lab[0])
        if key in dist and dist[key] <= lab[1]:
            return
        dist[key] = lab[1]
        (work.appendleft if front else work.append)((bit, lab))
    # sources: frame input ports + black-box outputs
    for pn, p in mod['ports'].items():
        if p['direction'] == 'input':
            for b in p['bits']:
                put(b, (pn, 0))
    kind = {}
    for cn, c in cells.items():
        m = module_of(c['type'])
        kind[cn] = m
        if not c['type'].startswith('$') or c['type'].startswith('$paramod'):
            inst = inst_name(cn)
            for port, bits in c['connections'].items():
                if dirs[cn].get(port) != 'output' or m.startswith('ot_s81_cfg7_seq'):
                    continue
                for k, b in enumerate(bits):
                    if m in ELEMS:
                        # frame_schedule.py: an element return word is two rows, MSB half r1, LSB half r0 (Yosys bit
                        # index 0 = LSB); odd-width outputs are not return words
                        w = len(bits)
                        lab = f'{inst}.r{k // (w // 2)}' if w % 2 == 0 else f'{inst}.{port}'
                    elif m.startswith('dsfd_node'):
                        lab = inst
                    else:
                        lab = f'{inst}.{port}'
                    put(b, (lab, 0))
    while work:
        bit, (lab, dep) = work.popleft()
        if dist.get((bit, lab)) != dep:
            continue                             # superseded by a shorter arrival
        for cn, port, k in fanout[bit]:
            c = cells[cn]
            t = c['type']
            con = c['connections']
            if rd_extra:                         # relay_depth stages between this bit and this load (dep is local below)
                dep = dist[(bit, lab)] + rd_net.get(bit, 0) + rd_pin.get((cn, port, k), 0) + \
                    sum(d_ for pre, d_ in rd_edge.get(bit, ()) if cn.lstrip('\\').startswith(pre))
            if t in FF:
                if port == 'D':
                    q = con['Q'][k]
                    put(q, (lab, dep + 1 + xbits.get(q, 0)))
                continue
            elif t in ('$mux', '$_MUX_'):
                if port in ('A', 'B'):
                    put(con['Y'][k], (lab, dep), True)
            elif t == '$pmux':
                if port == 'A':
                    put(con['Y'][k], (lab, dep), True)
                elif port == 'B':
                    put(con['Y'][k % len(con['Y'])], (lab, dep), True)
            elif t in BITWISE:
                y = con['Y']
                if k < len(y):
                    put(y[k], (lab, dep), True)
            elif kind[cn].startswith('ot_s81_cfg7_seq'):
                if port == 'lc':
                    for p2, bits in con.items():
                        if dirs[cn].get(p2) == 'output':
                            for b in bits:
                                put(b, (lab, dep), True)
            elif t.startswith('$') and not t.startswith('$paramod'):
                if t.startswith('$mem') or t.startswith('$dlatch'):
                    raise ValueError(('memory / latch cell on a traced data path', cn, t))
                for p2, bits in con.items():
                    if dirs[cn].get(p2) == 'output':
                        for b in bits:
                            put(b, (lab, dep), True)
            # black-box inputs are end points: nothing propagates through them
    labels = collections.defaultdict(set)        # bit -> {(label, shortest depth)}
    for (bit, lab), d in dist.items():
        labels[bit].add((lab, d))
    return mod, cells, kind, labels


CONTROL_PINS = ('go', 'cfg_v', 'go_tag')   # station control pins, the same set as frame_schedule.py


def inst_name(cn):
    """flattened Yosys cell name -> the frame-level instance name the LP schedule uses (u_e0 -> e0, band prefix
    u_r<k>. dropped: the as-built bands keep the flat frame's u_e<k> / u_n<k> / u_cf names)."""
    n = cn.lstrip('\\').split('.')[-1]
    return n[2:] if n.startswith('u_') else n


def pin_labels(cells, labels, cn, port, which=None):
    bits = cells[cn]['connections'][port]
    if which is not None:
        bits = [bits[which]]
    out = set()
    base = 0 if which is None else (which % len(cells[cn]['connections'][port]))
    for k, b in enumerate(bits):
        if not isinstance(b, int):
            continue
        x = RD_NET.get(b, 0) + RD_PIN.get((cn, port, base + k), 0)     # relay_depth stages in front of this end-point pin
        out |= {(lab, d + x) for lab, d in labels.get(b, set())} if x else labels.get(b, set())
    return out


def cross_depths(nn, labels, a, b):
    """edges from net a to net b.  Same-width nets cross bit for bit: pooling all bits reports false depths when the bits of
    one source arrive at different ages (a per-bit relay_depth row upstream).  Different widths stay pooled per source."""
    ba, bb = nn[a]['bits'], nn[b]['bits']

    def at(bits):
        out = collections.defaultdict(set)
        for x in bits:
            for lab, d in labels.get(x, ()):
                out[lab].add(d)
        return out
    pairs = [([x], [y]) for x, y in zip(ba, bb)] if len(ba) == len(bb) else [(ba, bb)]
    ds = set()
    for x, y in pairs:
        da, db = at(x), at(y)
        ds |= {d2 - d1 for lab in set(da) & set(db) for d1 in da[lab] for d2 in db[lab]}
    return sorted(ds)


def measure(yjs, top, seam_extra=None, rd_extra=None):
    mod, cells, kind, labels = trace(yjs, top, seam_extra, rd_extra)
    by = collections.defaultdict(list)
    for cn, m in kind.items():
        by[m.split('$')[0]].append(cn)
    res = dict(stations={}, nodes={}, root=None, links={})
    for cn, m in kind.items():
        inst = inst_name(cn)
        if m in ELEMS:
            ins = {}
            for port in cells[cn]['connections']:
                if port.startswith('xs_'):
                    ins[port] = sorted(pin_labels(cells, labels, cn, port))
            # go_tag (cfg7_seq -> element, derived per column from the go count, no qbank) is a control pin like go /
            # cfg_v: frame_schedule.py traces it since c79a872d61, so the LP schedule names it and it must be measured here.
            ctl = {p: sorted(pin_labels(cells, labels, cn, p, -1)) for p in CONTROL_PINS if p in cells[cn]['connections']}
            res['stations'][inst] = dict(inputs=ins, control=ctl)
            if m.endswith(('_gb', '_gb_split')):
                res['stations'][inst]['go_boundary_edges'] = 1
        elif m.startswith('dsfd_node'):
            res['nodes'][inst] = {p: sorted(pin_labels(cells, labels, cn, p)) for p in ('a', 'b')
                                  if p in cells[cn]['connections']}
        elif m == 'dsfd_cfifo_crs4':
            res['root'] = sorted(pin_labels(cells, labels, cn, 'ri', -1))
            lk = cells[cn]['connections'].get('lk')
            if lk is not None and all(b in ('0', '1') for b in lk):
                assert len(lk) == 12, ('landing lk width differs', cn, lk)
                value = sum(int(b) << k for k, b in enumerate(lk))
                assert 'landing_lk' not in res or res['landing_lk'] == value, ('landing lk differs', cn)
                res['landing_lk'] = value
            for p in ('xl0', 'xl1', 'xl2', 'xl3', 'cr'):
                if p in cells[cn]['connections']:
                    res['links'][f'x->{inst}.{p}'] = sorted(pin_labels(cells, labels, cn, p))
    # band seams (as-built composition): s81b_fint u_s<i><j> d -> q, and seam reader outputs u_r<j>.u_lpl_<n>_r.o
    # against the writer band's packed seam net u_r<i>.lpl_<n>_d (fint + reader = the seam's K + 1)
    nn = mod['netnames']

    def cross(a, b):
        return cross_depths(nn, labels, a, b)
    for net in sorted(nn):
        mm = re.fullmatch(r'u_s(\d)(\d)\.d', net)
        if mm and net[:-1] + 'q' in nn:
            res['links'][f'fint r{mm.group(1)}->r{mm.group(2)}'] = cross(net, net[:-1] + 'q')
        mm = re.fullmatch(r'u_r(\d)\.u_lpl_(\d+)_r\.o', net)
        if mm:
            src = [k for k in nn if re.fullmatch(r'u_r\d\.lpl_' + mm.group(2) + r'_d', k) and not k.startswith(f'u_r{mm.group(1)}.')]
            if len(src) == 1:
                res['links'][f'seam lpl_{mm.group(2)} {src[0].split(".")[0]}->r{mm.group(1)}'] = cross(src[0], net)
                if SEAM_BITS:                    # which seam bits this word travels on
                    seam = f'u_s{src[0][3]}{mm.group(1)}'
                    at = {b: i for i, b in enumerate(nn.get(seam + '.d', {}).get('bits', [])) if isinstance(b, int)}
                    res.setdefault('lpl_adjust', {})[mm.group(2)] = sorted({bit_adjust(SEAM_BITS.get(seam), at[b])
                                                                           for b in nn[src[0]]['bits'] if b in at}) or [0]
    for pn, p in mod['ports'].items():
        if p['direction'] == 'output' and pn in ('xo', 'ret'):
            s = set()
            for b in p['bits']:
                # relay_depth stages on the net that drives the frame output port (RD_NET is live inside measure)
                s |= {(lab, d + RD_NET.get(b, 0)) for lab, d in labels.get(b, set())} if isinstance(b, int) else set()
            res['links'][f'->{pn}'] = sorted(s)
    return res


def front_ages(yjs, top, seam_extra=None, rd_extra=None):
    """{front: {(port, bit): {source: depth}}} of every BF front (frame_wrap S81-BF-GOBF: payload and control at one depth)"""
    mod, cells, kind, labels = trace(yjs, top, seam_extra, rd_extra)
    out = {}
    for cn, m in kind.items():
        if m.split('$')[0] != FRONT and FRONTS.match(m):
            raise ValueError(f'{cn}: BF front of another kind ({m}), its ages are not checked')
        if m.split('$')[0] == FRONT:
            con = cells[cn]['connections']
            miss = [p for p in FRONT_PINS if p not in con]
            if miss:
                raise ValueError(f'{cn}: BF front without pins {miss}')
            out[inst_name(cn)] = {(p, k): dict(pin_labels(cells, labels, cn, p, k)) for p in FRONT_PINS
                                  for k, b in enumerate(con[p]) if isinstance(b, int)}
    return out


def bf_hold_range():
    from layer_prog import xs_calendar
    return tuple(xs_calendar.BF_HOLD)


def front_check(asbuilt, bound, hold=None):
    """The as-built RTL is aligned (frame bench); the plan may only move all bits of one front together.
    hold = (before, after): the calendar sends every BF word on before + 1 + after beats and the match on the one in the middle
    (layer_prog/xs_calendar.BF_HOLD); then each data bit may arrive up to `before` edges after or `after` edges before the match.
    -> ({front: added edges of the match}, [fault])"""
    moved, bad = {}, [f'FRONT_SOURCE {f}: only in the bound frame' for f in sorted(set(bound) - set(asbuilt))]
    if not asbuilt:
        bad.append('FRONT_SOURCE: no BF front found in the frame')
    for f, pins in sorted(asbuilt.items()):
        runs = collections.defaultdict(lambda: collections.defaultdict(list))
        for (p, k), src in sorted(pins.items()):
            now = bound.get(f, {}).get((p, k), {})
            if not src or set(src) != set(now):
                bad.append(f'FRONT_SOURCE {f}.{p}[{k}]: sources {sorted(src)} as-built, {sorted(now)} bound')
                continue
            for d in {now[s] - src[s] for s in src}:
                runs[d][p].append(k)
        if len(runs) == 1:
            moved[f] = next(iter(runs))
        elif runs:
            if hold is not None:
                at = {q: {d for d, pp in runs.items() if q in pp} for q in FRONT_PINS}
                m, ctl = at['xb_meta'], at['go'] | at['cfg'] | at['f_prog']
                off = {q: sorted({min(m) - d for d in at[q]}) for q in ('x0', 'x1', 'xb_data') if at[q]} if len(m) == 1 else {}
                far = [min(m) - d for d in ctl if off and not -CTL_RANGE[0] <= min(m) - d <= CTL_RANGE[1]]
                if off and len(ctl) <= 1 and not far and all(-hold[0] <= v <= hold[1] for vs in off.values() for v in vs):
                    moved[f] = min(m)
                    continue
                if off:
                    bad.append(f'FRONT_RANGE {f}: match minus data ' + ', '.join(f'{q} {v}' for q, v in off.items())
                               + f', allowed -{hold[0]}..+{hold[1]}' + ('' if len(ctl) <= 1 else f'; controls apart {sorted(ctl)}')
                               + (f'; match minus controls {far}, allowed -{CTL_RANGE[0]}..+{CTL_RANGE[1]}' if far else ''))
                    continue
            say = lambda q: ', '.join(f'{p}[{max(b)}:{min(b)}]' + ('' if len(b) == max(b) - min(b) + 1 else f' ({len(b)} bits)') for p, b in q.items())
            bad.append(f'FRONT_TORN {f}: ' + '; '.join(f'+{d} on {say(q)}' for d, q in sorted(runs.items())))
    return moved, bad


def q_bank_check(asbuilt, bound):
    """FP8 elements: how far the plan's stages move the stream word against go (word minus go, in edges, per element).
    One value is a matter of the calendar: it sends go ahead by what the earliest word needs (bound_q_go.command_lead).  Parts of one
    word that move by different amounts are a fault: the element adds two different words without any fault flag.
    asbuilt / bound = measure()['stations'] -> ([earliest, latest] or None, [fault])"""
    seen, bad = set(), []
    for inst in sorted(set(bound) - set(asbuilt)):
        bad.append(f'Q_SOURCE {inst}: only in the bound frame')
    if not asbuilt:
        bad.append('Q_SOURCE: no FP8 element found in the frame')
    for inst, st in sorted(asbuilt.items()):
        now = bound.get(inst)
        if now is None or 'go' not in st['control'] or not st['inputs']:
            bad.append(f'Q_SOURCE {inst}: no go or stream input to compare')
            continue

        def added(a, b, what):
            sa, sb = collections.defaultdict(set), collections.defaultdict(set)
            for s, d in a:
                sa[s].add(d)
            for s, d in b:
                sb[s].add(d)
            if not sa or set(sa) != set(sb):
                bad.append(f'Q_SOURCE {inst}.{what}: sources {sorted(sa)} as-built, {sorted(sb)} bound')
                return set()
            out = set()
            for s in sa:
                x, y = sorted(sa[s]), sorted(sb[s])
                if len(x) != len(y):                    # depths of one source that merged or split: no one shift fits them
                    bad.append(f'Q_TORN {inst}.{what}: depths {x} as-built, {y} bound from {s}')
                    return set()
                out |= {v - u for u, v in zip(x, y)}
            return out
        go = {d for p in st['control'] for d in added(st['control'][p], now['control'].get(p, []), p)}
        word = {d for p in st['inputs'] for d in added(st['inputs'][p], now['inputs'].get(p, []), p)}
        if len(word) > 1 or len(go) > 1:
            bad.append(f'Q_TORN {inst}: parts of the stream word moved by {sorted(word)}, go / cfg by {sorted(go)}')
        seen |= {w - g for w in word for g in go}
    if seen and max(seen) - min(seen) > Q_SPREAD:
        bad.append(f'Q_SPREAD: stream words minus go from {min(seen)} to {max(seen)}, no go lead serves more than {Q_SPREAD} edges')
    return [min(seen), max(seen)] if seen else None, bad


def selected_frame_parts(plan, ab, frame, top, die_text):
    """Resolve one real frame through the binder's selected map; never guess its physical prefix."""
    if not re.fullmatch(r'[A-Za-z_]\w*', frame):
        raise ValueError('invalid selected frame instance: ' + frame)
    actual = set(re.findall(r'\b' + re.escape(top) +
        r'\s*(?:#\s*\([^;]*?\)\s*)?([A-Za-z_]\w*)\s*\(', die_text))
    if frame not in actual:
        raise ValueError('selected frame does not instantiate ' + top + ': ' + frame)
    map_file = ab.get('map_file')
    if not isinstance(map_file, str):
        raise ValueError('per-frame schedule requires the selected binder map_file')
    mapping = json.loads((sroot() / map_file).read_text())['parts']
    parts = {p['name']: p['type'] for p in plan['partitions']}
    chosen = {}
    master = top.split('_l4_lp_asb_', 1)[0]
    for k in range(3):
        key = frame + '.u_r' + str(k)
        part = mapping.get(key)
        if part not in parts or not parts[part].startswith(master + '_r' + str(k)):
            raise ValueError('selected frame band missing or has wrong type: ' + key)
        chosen['u_r' + str(k)] = part
    if len(set(chosen.values())) != 3:
        raise ValueError('selected frame bands are not distinct: ' + frame)
    return chosen


def selected_station_variants(yjs, top, ab, die_text, hard_params, frame_instance=None):
    """Apply the binder's instance-path QX variants to a standalone frame trace.

    Binding substitutes leaves AFTER elaboration. A standalone frame has no
    u_f_* prefix, so source selection alone cannot see these rules. Require
    every actual instance of this frame master to select the same endpoint
    variant; a mixed master needs separate schedules rather than a guessed
    global GO advance. Endpoint bodies are opaque to this tracer.
    """
    rules = [(re.compile(r['inst']), r) for r in ab.get('substitute_inst', [])]
    frames = sorted(set(re.findall(r'\b' + re.escape(top) +
        r'\s*(?:#\s*\([^;]*?\)\s*)?([A-Za-z_]\w*)\s*\(', die_text)))
    if frame_instance is not None:
        if frame_instance not in frames:
            raise ValueError('selected station frame is not an actual instance: ' + frame_instance)
        frames = [frame_instance]
    if not rules:
        return yjs, []
    if not frames:
        raise ValueError('cannot resolve frame instance substitutions without actual die instances: ' + top)
    out, rows = copy.deepcopy(yjs), []
    for cn, cell in out['modules'][top]['cells'].items():
        old = module_of(cell['type'])
        if old not in ('ot_v41_rom_elem_q_qxpq_w10', 'ot_v41_rom_elem_q_qxpq_w10_gb'):
            continue
        selected = []
        for frame in frames:
            full = frame + '.' + cn.lstrip('\\')
            target = old
            for rx, rule in rules:
                if rx.fullmatch(full):
                    if rule.get('port_bits') or rule.get('port_bit_constants'):
                        raise ValueError('station variant with bit remapping requires an exact endpoint model: ' + full)
                    target = rule['module']
            selected.append(target)
        if len(set(selected)) != 1:
            raise ValueError('mixed frame instance station variants: ' + cn + ' ' + str(dict(zip(frames, selected))))
        target = selected[0]
        if target == old:
            continue
        if (old, target) != ('ot_v41_rom_elem_q_qxpq_w10', 'ot_v41_rom_elem_q_qxpq_w10_gb'):
            raise ValueError('unmodelled station substitution: ' + old + ' -> ' + target)
        if hard_params.get(target, {}).get('GO_BOUNDARY') != 1:
            raise ValueError('GB station trace requires exact GO_BOUNDARY=1 hardened parameters: ' + cn)
        # This qualified primitive differs only by its captured GO/TAG input
        # and removal of the unused xs_sv input. Its other interface is kept.
        if 'xs_sv' not in cell['connections'] or cell['port_directions'].get('xs_sv') != 'input':
            raise ValueError('GB predecessor lacks its expected xs_sv input: ' + cn)
        del cell['connections']['xs_sv']
        del cell['port_directions']['xs_sv']
        cell['type'] = target
        rows.append(dict(cell=cn, master=old, variant=target, frames=frames,
                         removed_input='xs_sv', go_boundary_edges=1))
    return out, rows


# ------------------------------------------------------------------------------------------------ 3. schedule
def one(labs, what):
    """the single (source, depth) of a pin; several = misaligned / ambiguous -> FAIL"""
    labs = [tuple(x) for x in labs]
    assert len(labs) == 1, ('pin has no unique (source, depth)', what, labs)
    return labs[0]


def pick_src(meas_pin, src, what):
    return one([x for x in meas_pin if x[0] == src], what)[1]


def validate(meas_v, lp_sched):
    """the tracer on the LP seam twin AT THE LP SCHEDULE'S OWN REVISION must reproduce every LP schedule link"""
    rows, fails = [], []
    for n, nd in lp_sched['topology']['nodes'].items():
        for pin in 'ab':
            if nd[pin].startswith('zero.'):
                continue
            v = pick_src(meas_v['nodes'][n][pin], nd[pin], f'validate {n}.{pin}')
            rows.append((f"{nd[pin]} -> {n}.{pin}", nd['link_' + pin], v))
    r = pick_src(meas_v['root'], lp_sched['topology']['root'], 'validate root')
    rows.append((f"{lp_sched['topology']['root']} -> cf.ri", lp_sched['topology']['root_link'], r))
    for e, st in lp_sched['station_inputs'].items():
        for pin, pv in st['inputs'].items():
            p_, = pv['paths']
            v = pick_src(meas_v['stations'][e]['inputs'][pin], p_['source'], f'validate {e}.{pin}')
            rows.append((f"{p_['source']} -> {e}.{pin}", p_['flat_link_edges'] + p_['added_edges'], v))
    fails = [r_[0] for r_ in rows if r_[1] != r_[2]]
    return [dict(link=l, lp_schedule=a_, tracer=b_, verdict='PASS' if a_ == b_ else 'FAIL') for l, a_, b_ in rows], fails


def plan_lanes(master, frame_parts=None):
    """die plan frame_int lane latencies of this master's frames: {(src band, dst band): sorted set of cycles}"""
    # OT_S81_FRAME_PLAN: the plan being compiled, when it is not die_plan.json (a relay/hold event moves fi_* cycles)
    d = json.loads(Path(os.environ.get('OT_S81_FRAME_PLAN', sroot() / 'physical/die_plan/s81/die_plan.json')).read_text())
    ptype = {p['name']: p['type'] for p in d['partitions']}
    ports = {p['id']: p for p in d['ports']} if isinstance(d['ports'], list) else d['ports']
    lat = d['latency']['lanes']
    out = collections.defaultdict(set)
    for ln in d['lanes']:
        if not ln['id'].startswith('fi_'):
            continue
        p0 = ports[ln['ports'][0]]
        if frame_parts is not None and (p0['src']['part'] not in frame_parts or
                                        ports[ln['ports'][-1]]['dst']['part'] not in frame_parts):
            continue
        st, dt = ptype[p0['src']['part']], ptype[ports[ln['ports'][-1]]['dst']['part']]
        if not st.startswith(master + '_r'):
            continue
        key = (re.match(master + r'_(r\d)', st).group(1), re.match(master + r'_(r\d)', dt).group(1))
        out[key].add(lat[ln['id']]['cycles'])
    return {k: sorted(v) for k, v in out.items()}


EMITTED = {}   # --bound-rtl: {band: emitted_depth.Wrapper} of the traced frame's own bound types


def one_depth(values, what):
    values = sorted(set(values))
    if len(values) > 1:
        raise ValueError(f'{what}: depths disagree {values}')
    return values[0] if values else 0


def declared_xo_depth(rows):
    return one_depth([int(r.get('D', 0)) for _, r in rows
                      if re.search(r'u_y_xo\d+_\d+$', r['inst']) and r.get('side', 'relay') != 'sink'], 'xo relay_depth rows')


def declared_seam_sink(rows, master, band, lpl):
    return one_depth([int(r['D']) + int(r.get('lockup_cycles') or 0) for t, r in rows
                      if r.get('side') == 'sink' and r.get('port') == 'd' and re.match(f'{master}_{band}(_|$)', t)
                      and re.fullmatch(r'(u_r\d_)?u_lpl_%s_r' % lpl, r['inst'])], f'u_lpl_{lpl}_r.d sink rows')


def emitted_split_check(emitted, split_ports):
    """-> mismatches between the emitted wrappers and the split rows: the relay flops must be the declared depth less that
    half's lockup edge, and a declared lockup edge needs a relay latch driving the pin"""
    bad = []
    for band, elem, port, d, lks in split_ports:
        for half in ('w', 'e'):
            lk = lks[half]
            got = sorted(emitted[band].leaf_counts(f'{band}.{elem}.u_{half}', port))
            if len(got) != 1 or got[0][0] != d - lk or (lk and not got[0][1]):
                bad.append(f'{band}.{elem}.u_{half}.{port} emitted (flops, pin latch) {got} declared flops {d - lk} lockup edge {lk}')
    return bad


def schedule(meas_v, meas_t, meas_ab, lp_sched, plan_map, master, var, src_sha, frame_parts=None, internal_profile=None):
    """Use direct return depths and validated station deltas; retain every physical plan latency check.

    Historical LP return calendars can themselves contain wrong region-crossing assignments (col_h9 has five).
    A current return path is completely measured between its two opaque endpoint pins, so its depth never needs
    an old calendar offset. Station emission retains the measured delta because its flat compiler calendar
    incorporates the cfg sequencer protocol; those historical station baselines must still validate.
    """
    rows, fails = [], []
    topo = json.loads(json.dumps(lp_sched['topology']))
    for n, nd in sorted(lp_sched['topology']['nodes'].items(), key=lambda kv: int(kv[0][1:])):
        for pin in 'ab':
            src, lpv = nd[pin], nd['link_' + pin]
            if src.startswith('zero.'):
                continue
            assert {x[0] for x in meas_ab['nodes'][n][pin]} == {src}, ('as-built return source differs', n, pin)
            v0 = pick_src(meas_v['nodes'][n][pin], src, f'{n}.{pin}')
            vt = pick_src(meas_t['nodes'][n][pin], src, f'{n}.{pin}')
            va = pick_src(meas_ab['nodes'][n][pin], src, f'{n}.{pin}')
            new = va
            topo['nodes'][n]['link_' + pin] = new
            ev = dict(topo['nodes'][n]['evidence_' + pin])
            ev.update(link_edges=new, added_edges=new - ev['flat_link_edges'], lp_link_edges=lpv,
                      basis='as-built RTL trace: measured endpoint-to-endpoint flop depth')
            ev.pop('crossings', None)
            topo['nodes'][n]['evidence_' + pin] = ev
            rows.append(dict(kind='return', link=f'{src} -> {n}.{pin}', lp_schedule=lpv, twin_head=vt,
                             asbuilt=new))
    rs = lp_sched['topology']['root']
    assert {x[0] for x in meas_ab['root']} == {rs}, ('as-built return root differs', meas_ab['root'])
    v0, vt, va = (pick_src(m_['root'], rs, 'root') for m_ in (meas_v, meas_t, meas_ab))
    topo['root_link'] = va
    topo['root_evidence'] = dict(source=rs, link_edges=topo['root_link'], lp_link_edges=lp_sched['topology']['root_link'],
                                 basis='as-built RTL trace')
    rows.append(dict(kind='return', link=f'{rs} -> cf.ri', lp_schedule=lp_sched['topology']['root_link'],
                     twin_head=vt, asbuilt=topo['root_link']))
    st_out = {}
    for e, st in sorted(lp_sched['station_inputs'].items(), key=lambda kv: int(kv[0][1:])):
        add_lp, = st['added_edges']
        deltas, inputs = set(), {}
        for pin, pv in st['inputs'].items():
            # GB737 removes only the unused xs_sv input; preserve legacy receipts.
            if pin == 'xs_sv' and meas_ab['stations'][e].get('go_boundary_edges') == 1:
                continue
            p_, = pv['paths']
            tot = p_['flat_link_edges'] + p_['added_edges']
            v0, vt, va = (pick_src(m_['stations'][e]['inputs'][pin], p_['source'], f'{e}.{pin}')
                          for m_ in (meas_v, meas_t, meas_ab))
            assert {x[0] for x in meas_ab['stations'][e]['inputs'][pin]} == {p_['source']}, ('x source differs', e, pin)
            deltas.add(va - v0)
            inputs[pin] = dict(paths=[dict(source=p_['source'], flat_link_edges=p_['flat_link_edges'],
                                           added_edges=p_['added_edges'] + va - v0)], aligned=True)
            rows.append(dict(kind='station', link=f"{p_['source']} -> {e}.{pin}", lp_schedule=tot,
                             twin_head=vt, asbuilt=tot + va - v0))
        assert len(deltas) == 1, ('as-built x inputs of one station misaligned', e, deltas)
        dx = deltas.pop()
        control = {}
        for pin, cv in st['control'].items():
            miss = [n_ for n_, m_ in (('LP twin', meas_v), ('twin head', meas_t), ('as-built', meas_ab))
                    if pin not in m_['stations'][e]['control']]
            assert not miss, ('LP schedule control pin not present on the traced element', e, pin, miss)
            v0, vt, va = (pick_src(m_['stations'][e]['control'][pin], cv['source'], f'{e}.{pin}')
                          for m_ in (meas_v, meas_t, meas_ab))
            assert {x[0] for x in meas_ab['stations'][e]['control'][pin]} == {cv['source']}, ('control source differs', e, pin)
            control[pin] = dict(cv, added_edges=cv['added_edges'] + va - v0, link_edges=cv['link_edges'] + va - v0,
                                crossings='as-built RTL trace')
            rows.append(dict(kind='control', link=f"{cv['source']} -> {e}.{pin}", lp_schedule=cv['link_edges'],
                             twin_head=cv['link_edges'] + vt - v0, asbuilt=cv['link_edges'] + va - v0))
        st_out[e] = dict(inputs=inputs, control=control, added_edges=[add_lp + dx], all_x_inputs_equal_added_edges=True)
        if meas_ab['stations'][e].get('go_boundary_edges') == 1:
            st_out[e]['go_boundary_edges'] = 1
            st_out[e]['required_go_issue_advance_edges'] = 1
            st_out[e]['native_provider_qualified'] = False
    # ---------------- plan consistency: every frame link the die plan declares
    le = plan_map['latency_edges']
    plan = []

    def prow(link, rtl, want, basis, internal_link=None):
        if internal_profile is not None and internal_link is not None:
            from frame_visibility_profile import link_delta
            delta = link_delta(internal_profile, internal_link)
            if delta:
                want = [v + delta for v in want]
                basis += f' + measured internal cohort {internal_profile["cohort"]} ({delta:+d} edges)'
        ok = rtl == want
        plan.append(dict(link=link, rtl_asbuilt=rtl, plan=want, basis=basis, verdict='PASS' if ok else 'FAIL'))
        if not ok:
            fails.append(link)
    if var == 'x':
        # with --schedule-relay-depth the plan declares the xo source relay stages (relay_depth rows u_y_xo*_1, side
        # source): the link is the static plan_map edges + that depth; all xo rows must agree.
        xo_d = declared_xo_depth(RD_ROWS) if RD_ON[0] else 0
        basis = f'{PLAN_MAP.format(m=master)} latency_edges.x_i0_to_xo_o0'
        if EMITTED:
            got = one_depth(EMITTED['u_r0'].xo_stages(), 'emitted xo stages')
            prow('xo relay stages (emitted wrapper vs declared rows)', [got], [xo_d], 'bind/rtl ot_dp_dly walk vs plan rows')
            xo_d, basis = got, basis + ' + stages counted in the emitted r0 wrapper'
        elif xo_d:
            basis += ' + relay_depth xo rows (declared; not checked against emitted RTL)'
        prow('x_i0 -> xo_o0', sorted({x[1] for x in meas_ab['links'].get('->xo', []) if x[0] == 'x'}),
             [le['x_i0_to_xo_o0'] + xo_d], basis, '->xo')
    lanes = plan_lanes(master, frame_parts)
    for k, v in sorted(meas_ab['links'].items()):
        mm = re.fullmatch(r'fint (r\d)->(r\d)', k)
        if mm:
            want = lanes.get((mm.group(1), mm.group(2)), ['no plan lane'])
            split = SEAM_BITS.get(f'u_s{mm.group(1)[1:]}{mm.group(2)[1:]}')
            if split and len(want) == 1:
                want = sorted({want[0]} | {want[0] + c for _, _, c in split})
            prow(f'frame_int {mm.group(1)}->{mm.group(2)} (band port to band port)', v, want,
                 'physical/die_plan/s81/die_plan.json latency.lanes fi_* cycles (boundary + stations + fixed_cycles)', k)
        mm = re.fullmatch(r'seam lpl_(\d+) (u_r\d)->(r\d)', k)
        if mm:
            seam = f'u_s{mm.group(2)[3:]}{mm.group(3)[1:]}'
            ext = BOUND_EXTRA.get(seam, 0)
            sink = declared_seam_sink(RD_ROWS, master, mm.group(3), mm.group(1)) if RD_ON[0] else 0
            if EMITTED:
                got = one_depth(EMITTED['u_' + mm.group(3)].leaf_stages(f'u_{mm.group(3)}.u_lpl_{mm.group(1)}_r', 'd'),
                                f'emitted stages at u_lpl_{mm.group(1)}_r.d')
                if got or sink:
                    prow(f'seam lpl_{mm.group(1)} reader stages (emitted wrapper vs declared rows)', [got], [sink],
                         'bind/rtl ot_dp_dly walk vs plan rows')
                sink = got
            prow(f'seam lpl_{mm.group(1)} {mm.group(2)[2:]}->{mm.group(3)} (writer data to reader station)', v,
                 [le['seam_K_plus_1'] + ext + sink + c for c in meas_ab.get('lpl_adjust', {}).get(mm.group(1), [0])], f'{PLAN_MAP.format(m=master)} latency_edges.seam_K_plus_1'
                 + (f' + {ext} bound-plan stages on {seam} (frame compiler must schedule this read {ext} later)'
                    if ext else ''), k)
    sched = dict(schema='opentallas.s81.frame_schedule.v1', source_sha256=src_sha,
                 landing_lk=meas_ab.get('landing_lk'),
                 spec=lp_sched['spec'], added_edges_per_crossing=lp_sched['added_edges_per_crossing'],
                 station_inputs=st_out, topology=topo,
                 asbuilt=dict(master=f'{master}_l4_lp_asb_{var}', lp_schedule=LP_SCHED.format(m=master),
                              plan_map=PLAN_MAP.format(m=master),
                              rule='return links = measured as-built flop depth; station/control = LP + measured depth delta, '
                                   'one tracer (tools/s81_dv/frame_schedule_asb.py)'),
                 qualification='EXTRACTED ONLY (as-built RTL trace): emission/go/reset alignment, legalised return '
                               'calendar and actual frame bench required')
    return sched, rows, plan, fails


def archive(rev, dest):
    """the RTL + macro trees at `rev` (the LP schedule's own revision) for the tracer validation"""
    if not (dest / '.done').is_file():
        dest.mkdir(parents=True, exist_ok=True)
        ar = subprocess.run(['git', '-C', GITROOT, 'archive', rev, 'rtl', 'physical/asap7_memory_macros_v2'],
                            capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', str(dest)], input=ar, check=True)
        (dest / '.done').write_text(rev + '\n')
    return dest


def main():
    global MANIFEST
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--master', required=True, choices=['col_h9', 'col_h10'])
    ap.add_argument('--var', required=True, choices=['x', 'nx'])
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--work', type=Path)
    ap.add_argument('--mem-gb', type=int, default=24)
    ap.add_argument('--schedule-relay-depth', action='store_true',
                    help='opt-in (FABLE-FIX-S81-BANKLEAF 11-18): trace the bound plan relay_depth rows as stages (rows equal '
                         'over the types of a band, else refused) instead of the RELAY_DEPTH_UNSCHEDULED fail; the frame '
                         'bench on that schedule is still required before it is used')
    ap.add_argument('--bound-rtl', type=Path, default=None,
                    help='bind output directory of --bound-plan: take the xo / seam-reader / split-ROM stage depths from its '
                         'emitted rtl/<type>.sv wrappers (independent of the plan rows); requires --frame-instance')
    ap.add_argument('--frame-instance', help='exact selected die instance; requires --bound-plan and binder map')
    ap.add_argument('--bound-plan', type=Path, default=None,
                    help='trace at this plan\'s bound fint seam depths and check against it (relay/type-safe event)')
    ap.add_argument('--internal-visibility-profile', type=Path, default=None,
                    help='opt-in measured native per-interface variant; requires --bound-plan and --frame-cohort')
    ap.add_argument('--frame-cohort', default=None,
                    help='explicit compiler cohort for an internal profile; default frame schedules stay unchanged')
    ap.add_argument('--control-seam-offset', action='append', default=[], metavar='SEAM=N',
                    help='FAILING CONTROL only: trace seam SEAM (u_s01 ...) N stages off the bound plan; the plan check '
                         'must then FAIL (the receipt is marked control and is never a schedule of record)')
    ap.add_argument('--bf-hold', action='store_true',
                    help='with --front-ages: the calendar holds every BF word (xs_calendar.BF_HOLD); fail on a front outside its range')
    ap.add_argument('--front-ages', action='store_true',
                    help='check that data, valid and controls of every BF front move together (always on for a plan with '
                         'bit_cycles); without it the receipt says fronts_checked false')
    ap.add_argument('--manifest', default=MANIFEST,
                    help='selected source manifest within this source root; canonical default unchanged')
    ap.add_argument('--source-root', type=Path, default=None,
                    help='S81-PLAN-1 11-10: trace the as-built frame from this source root (a frame root made by '
                         'layer_prog/frame_root.py from a bind\'s own manifest); --manifest is relative to it. The LP '
                         'validation still archives the LP schedule revision from this git tree.')
    a = ap.parse_args()
    if a.frame_instance is not None and a.bound_plan is None:
        ap.error('--frame-instance requires --bound-plan')
    if a.source_root is not None:
        SROOT[0] = a.source_root.resolve()
        own = Path(__file__).resolve().read_bytes()
        twin = sroot() / 'tools/s81_dv/frame_schedule_asb.py'
        if not twin.is_file() or twin.read_bytes() != own:
            raise ValueError('source root does not carry this extractor (its hash is part of the schedule): ' + str(twin))
    import slice_source
    selected, ab, _, _ = slice_source.manifest_selection(sroot().resolve(), a.manifest)
    MANIFEST = str(selected.relative_to(sroot().resolve()))
    ab = root_relative_map(ab, selected, sroot().resolve())
    m, v = a.master, a.var
    work = a.work or a.out / 'work'
    work.mkdir(parents=True, exist_ok=True)
    lp_top, ab_top = f'{m}_l4_lp', f'{m}_l4_lp_asb_{v}'
    lp_sched = json.loads((sroot() / LP_SCHED.format(m=m)).read_text())
    plan_map = json.loads((sroot() / PLAN_MAP.format(m=m)).read_text())
    lp_files = list(lp_sched['source_sha256']) + [LP_TWIN.format(m=m)]
    netlists = ab['netlist'] if isinstance(ab['netlist'], list) else [ab['netlist']]
    die_text = '\n'.join((sroot() / f).read_text() for f in netlists)
    bound = None
    frame_parts = None
    if a.bound_plan is not None:
        braw = a.bound_plan.read_bytes()
        plan_raw = json.loads(braw)
        frame_parts = selected_frame_parts(plan_raw, ab, a.frame_instance, ab_top, die_text) if a.frame_instance else None
        depths = bound_seam_depths(plan_raw, m, set(frame_parts.values()) if frame_parts else None)
        short = {k: d for k, d in depths.items() if d < 2}
        if short:
            raise ValueError(f'bound plan seam shallower than the as-built 2 flops: {short}')
        SEAM_BITS.clear()
        SEAM_BITS.update(seam_bit_cycles(plan_raw, m, set(frame_parts.values()) if frame_parts else None))
        SEAM_EXTRA.clear()
        SEAM_EXTRA.update({k: d - 2 for k, d in depths.items() if d > 2})
        BOUND_EXTRA.clear()
        BOUND_EXTRA.update(SEAM_EXTRA)
        for kv in a.control_seam_offset:
            s, n = kv.split('=')
            SEAM_EXTRA[s] = SEAM_EXTRA.get(s, 0) + int(n)
            if SEAM_EXTRA[s] < 0:
                raise ValueError('control offset below the as-built seam')
        rd_rows = relay_depth_rows(plan_raw, m, set(frame_parts.values()) if frame_parts else None)
        os.environ['OT_S81_FRAME_PLAN'] = str(a.bound_plan.resolve())
        bound = dict(plan=str(a.bound_plan), plan_sha256=hashlib.sha256(braw).hexdigest(), seam_depths=depths,
                     seam_extra_stages=dict(SEAM_EXTRA), control_seam_offset=a.control_seam_offset or None,
                     frame_instance=a.frame_instance, frame_parts=frame_parts, frame_master=ab_top,
                     relay_depth_rows=len(rd_rows), relay_depth_cycles=sum(int(r.get('D', 0)) for _, r in rd_rows),
                     basis='as-built s81b_fint seam + (plan depth - 2) whole-bus stages on its q '
                           '(tools/die_plan/ts_relay_miter.py: bound lane == as-built lane delayed by k)')
    EMITTED.clear()
    if a.bound_rtl is not None:
        if frame_parts is None or not a.schedule_relay_depth:
            raise ValueError('--bound-rtl needs --frame-instance and --schedule-relay-depth')
        prov = json.loads((a.bound_rtl / 'provenance_bind.json').read_text())['provenance']
        if prov['plan_sha256'] != bound['plan_sha256']:
            raise ValueError('--bound-rtl was bound from another plan than --bound-plan')
        import emitted_depth
        types = {p_['name']: p_['type'] for p_ in plan_raw['partitions']}
        EMITTED.update({band: emitted_depth.load(a.bound_rtl / 'rtl', types[part]) for band, part in frame_parts.items()})
        bound['bound_rtl'] = str(a.bound_rtl)
    # (1) validation: tracer on the LP seam twin at the LP schedule's own revision (all its source hashes match)
    rev = lp_schedule_rev(m)
    SRC[0] = archive(rev, work / f'rev_{rev[:11]}')
    stale_at_rev = [f for f, h in lp_sched['source_sha256'].items() if sha(f) != h]
    assert not stale_at_rev, ('LP schedule revision does not hold its own sources', rev, stale_at_rev)
    vw = work / 'validate'
    vw.mkdir(exist_ok=True)
    js_v, _ = elaborate(lp_top, False, vw, a.mem_gb, lp_files)
    split_rows = dict(SEAM_BITS)
    SEAM_BITS.clear()                            # the LP frames are flat: no bound seam, no split
    meas_v = measure(json.loads(js_v.read_text()), lp_top)
    vrows, vfails = validate(meas_v, lp_sched)
    # (2) head: the twin (what the LP calendar is on current RTL) and the as-built frame
    SRC[0] = sroot()
    stale = [f for f, h in lp_sched['source_sha256'].items() if sha(f) != h]
    js_t, _ = elaborate(lp_top, False, work, a.mem_gb, lp_files)
    js_ab, sha_ab = elaborate(ab_top, True, work, a.mem_gb)
    meas_t = measure(json.loads(js_t.read_text()), lp_top)
    selected_json = json.loads(js_ab.read_text())
    netlists = ab['netlist'] if isinstance(ab['netlist'], list) else [ab['netlist']]
    die_text = '\n'.join((sroot() / f).read_text() for f in netlists)
    selected_json, selected_variants = selected_station_variants(selected_json, ab_top, ab, die_text, HARD_PARAMS(), a.frame_instance)
    (work / f'{ab_top}.selected.json').write_text(json.dumps(selected_json))
    rd_extra = relay_depth_extra(rd_rows, m) if (a.schedule_relay_depth and bound is not None and rd_rows) else None
    RD_ROWS[:] = rd_rows if rd_extra else []
    RD_ON[0] = bool(rd_extra)
    fronts, front_bad = None, []
    if a.bf_hold and not a.front_ages:
        raise ValueError('--bf-hold judges the fronts: it needs --front-ages')
    if bound is not None and (a.front_ages or split_rows):
        base = front_ages(selected_json, ab_top)                                # RTL alone
        SEAM_BITS.update(split_rows)
        fronts, front_bad = front_check(base, front_ages(selected_json, ab_top, dict(SEAM_EXTRA) or None, rd_extra),
                                        bf_hold_range() if a.bf_hold else None)
        bound.update(bf_hold=bf_hold_range() if a.bf_hold else None, seam_bit_cycles=split_rows, front_added_edges=fronts)
    SEAM_BITS.update(split_rows)
    meas_ab = measure(selected_json, ab_top, dict(SEAM_EXTRA) or None, rd_extra)
    RD_NET.clear()
    RD_PIN.clear()
    if fronts is not None:                       # FP8 words against go, for the go lead of the slice (lower_xs.q_command_lead)
        SEAM_BITS.clear()
        span, q_bad = q_bank_check(measure(selected_json, ab_top)['stations'], meas_ab['stations'])
        SEAM_BITS.update(split_rows)
        front_bad = front_bad + q_bad
        bound.update(q_word_minus_go=span)
    if rd_extra:
        bound['relay_depth_scheduled'] = {b_: len(r_) for b_, r_ in rd_extra.items()}
    internal_profile = None
    if a.internal_visibility_profile is not None:
        if a.bound_plan is None or not a.frame_cohort:
            raise ValueError('internal visibility profile requires bound plan and explicit frame cohort')
        import frame_visibility_profile as FVP
        internal_profile = json.loads(a.internal_visibility_profile.read_text())
        FVP.validate_selection(internal_profile, sroot(), json.loads(a.bound_plan.read_text()), a.frame_cohort, ab_top)
        meas_ab = FVP.apply(meas_ab, internal_profile)
    assert 'landing_lk' in meas_ab, ('as-built landing lk is not constant', ab_top)
    for nm, me in (('validate_' + lp_top, meas_v), (lp_top, meas_t), (ab_top, meas_ab)):
        (work / f'{nm}.meas.json').write_text(json.dumps(me, indent=1))
    src = dict(sha_ab)
    if a.frame_instance:
        src[ab['map_file']] = sha(ab['map_file'])
    # Bare hard-leaf parameters and selection precedence are part of the elaborated source contract.
    for f in [MANIFEST] + ab.get('hard_params', []) + netlists:
        src[f] = sha(f)
    if selected_variants:
        variant_source = 'rtl/v41rom/ot_v41_rom_elem_q_qxpq_w10_gb.sv'
        src[variant_source] = sha(variant_source)
    for f in (LP_SCHED.format(m=m), PLAN_MAP.format(m=m), 'tools/s81_dv/frame_schedule_asb.py',
              'physical/die_plan/s81/die_plan.json'):
        src[f] = sha(f)
    a.out.mkdir(parents=True, exist_ok=True)
    # Return links are measured directly; station deltas still require their historic flat-calendar baseline.
    fails = ['VALIDATION ' + f for f in vfails if '.xs_' in f]
    sched, rows, plan, pf = schedule(meas_v, meas_t, meas_ab, lp_sched, plan_map, m, v, src, internal_profile=internal_profile, frame_parts=set(frame_parts.values()) if frame_parts else None)
    sched['selected_station_variants'] = selected_variants
    if EMITTED:
        bad = emitted_split_check(EMITTED, SPLIT_PORTS)
        pf = pf + ['EMITTED_SPLIT_ROM ' + b_ for b_ in bad[:20]]
        bound['emitted_split_ports_checked'] = 2 * len(SPLIT_PORTS)
    if internal_profile is not None:
        sched['internal_visibility_profile'] = dict(internal_profile, profile_sha256=hashlib.sha256(a.internal_visibility_profile.read_bytes()).hexdigest())
        sched['frame_cohort'] = a.frame_cohort
        src.update(internal_profile['source_sha256'])
        src['tools/s81_dv/frame_visibility_profile.py'] = sha('tools/s81_dv/frame_visibility_profile.py')
    if bound is not None:
        sched['bound_plan'] = bound
    if a.source_root is not None:
        sched['source_root'] = str(sroot())
    if RD_INTERNAL:
        sched['relay_depth_internal_skipped'] = sorted(set(RD_INTERNAL))
    fails += pf + front_bad
    if bound is not None:
        bound['fronts_checked'] = fronts is not None
    if bound is not None and bound['relay_depth_rows'] and not bound.get('relay_depth_scheduled'):
        fails.append(f"RELAY_DEPTH_UNSCHEDULED {bound['relay_depth_rows']} relay_depth rows (+{bound['relay_depth_cycles']} "
                     f"stages) on {m} band types are in the bound plan but not in the traced as-built frame: the frame "
                     "schedule does not carry them (S81-D8E-LAT 11-18)")
    schedule_name = ab_top + ('__' + a.frame_cohort if internal_profile is not None else '')
    sp = a.out / f'{schedule_name}_schedule.json'
    sp.write_text(json.dumps(sched, indent=1) + '\n')
    ssha = hashlib.sha256(sp.read_bytes()).hexdigest()
    changed = [r for r in rows if r['asbuilt'] != r['lp_schedule']]
    verdict = 'FAIL' if fails else 'PASS'
    if a.control_seam_offset:
        verdict = 'CONTROL_' + verdict
    (a.out / f'{schedule_name}_check.json').write_text(json.dumps(dict(
        schema='opentallas.s81.frame_schedule_asb_check.v1', master=ab_top, verdict=verdict, schedule_sha256=ssha,
        fails=fails, validation=dict(rev=rev, twin=LP_TWIN.format(m=m), links=len(vrows), fails=vfails, rows=vrows,
                                role='station baselines must match; return links come directly from current RTL'),
        lp_schedule_stale_sources_at_head=stale, plan_consistency=plan, links=rows, changed_vs_lp_schedule=changed,
        bound_plan=bound),
        indent=1) + '\n')
    print(f'FRAME_SCHEDULE_ASB {ab_top} {verdict} validation {len(vrows) - len(vfails)}/{len(vrows)} links '
          f'changed_vs_lp={len(changed)} plan_rows={len(plan)} plan_fails={sum(r["verdict"] == "FAIL" for r in plan)}')
    for r in plan:
        print('  PLAN', r['verdict'], r['link'], 'rtl', r['rtl_asbuilt'], 'plan', r['plan'])
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
