#!/usr/bin/env python3
"""Cheap kit admission checks before an expensive synthesis/route allocation.

Runs the existing SDC/FF-binding, cast-form, master-slice and staged-file checks.
This is a static gate; RTL elaboration, netlist LEC/face/fanout, PG and routed
corner checks remain mandatory later stages, and are not reported as passed here.
"""
import hashlib
import math
import os
import argparse
import bisect
import functools
import json
import re
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sdc_lint
try:
    import view_eol_rule
except ImportError:          # an older kit whose kit_preflight.py was refreshed by kit_flow_refresh without the new sibling: that check is skipped, loudly
    view_eol_rule = None
import rtl_lint
import kit_contract
import re

# Inputs consumed by make must survive removal of the generator worktree.
INPUT_VARS = ('VERILOG_FILES', 'VERILOG_INCLUDE_DIRS', 'SYNTH_INCLUDE_DIRS',
              'SDC_FILE', 'ADDITIONAL_LEFS', 'ADDITIONAL_LIBS', 'ADDITIONAL_GDS',
              'PRE_SYNTH_TCL', 'POST_SYNTH_TCL', 'PRE_FLOORPLAN_TCL',
              'POST_FLOORPLAN_TCL', 'PRE_CTS_TCL', 'POST_CTS_TCL',
              'POST_GLOBAL_ROUTE_TCL', 'LAYER_PARASITICS_FILE', 'SET_RC_TCL')
REQUIRED = ('config.mk', 'constraint.sdc', 'sdc_lint.json', 'pins.json',
            'lec.py', 'rtl_lint.py', 'face_guard.py', 'signoff.py')


# DIE-HEAD-7 10-28: the HEAD r2 hd_tile kit staged ot_dp_clk_landing.sv without ot_meso_fifo.sv (ot_meso_ring u_ring)
# and passed preflight, then failed RTL_LINT in the container.  Static closure check: every module instantiated in a
# staged source is defined by a staged source (incl. *_bb.v blackbox headers), by a staged macro liberty
# (macros/*.lib*) or is an ASAP7 platform cell name (rtl_lint checks those cells against the platform liberty).
_INST = re.compile(r"(^|;|\bbegin\b(?:\s*:\s*\w+\b)?|\bend\b(?:\s*:\s*\w+\b)?|\belse\b|\bgenerate\b|\))\s*"
                   r"([A-Za-z_][\w$]*)\s+(?:#\s*\(|(\\\S+|[A-Za-z_][\w$]*)\s*(?:\[[^\]]*\]\s*)?\()", re.M)
_BLOCK = re.compile(r"\b(begin|end)\b")
_ROUTINE = re.compile(r"\b(?:function|task)\s+(?:automatic\s+|static\s+)?(?:[\w$:]+\s*(?:\[[^\]]*\]\s*)*)*?"
                      r"([A-Za-z_][\w$]*)\s*[(;]")
_TYPEDEF = re.compile(r"\btypedef\b[^;]*?([A-Za-z_][\w$]*)\s*;")
_SV_WORDS = set("""module macromodule interface endmodule input output inout wire reg logic bit byte int integer
    shortint longint real time genvar parameter localparam assign always always_ff always_comb always_latch initial
    final if else for foreach while do repeat forever case casez casex unique priority default begin end generate
    endgenerate function endfunction task endtask return typedef struct union enum packed signed unsigned const var
    automatic static import export package endpackage wait disable fork join assert assume cover property sequence
    tri tri0 tri1 wand wor supply0 supply1 posedge negedge or and not nand nor xor xnor buf bufif0 bufif1 notif0
    notif1 pullup pulldown string void type let defparam specify endspecify""".split())
_PLATFORM_CELL = re.compile(r"[A-Za-z_]\w*_ASAP7_75t_[A-Za-z0-9_]+$")


def _strip_src(text):
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    text = re.sub(r"//[^\n]*", "", text)
    text = re.sub(r'"(?:\\.|[^"\\\n])*"', '""', text)
    # QC-A0-KITS-3 10-28: an attribute is (* ... *); the event control @(*) is NOT one (the old pattern matched its
    # "(*" and ate the text up to the next "*)", dropping every module in between from the closure census).
    return re.sub(r"\(\*(?!\s*\)).*?\*\)", " ", text, flags=re.S)


def _cond_before(text, i):
    """True when the `begin` at i opens a generate if/else/case branch body."""
    j = len(text[:i].rstrip())
    if j and text[j - 1] == ')':
        depth, k = 0, j - 1
        while k >= 0:
            depth += {')': 1, '(': -1}.get(text[k], 0)
            if depth == 0:
                break
            k -= 1
        return re.search(r"\bif\s*$", text[:k]) is not None
    return re.search(r"(\belse|:)\s*$", text[:j]) is not None and not re.search(r"\bbegin\s*:\s*$", text[:j])


@functools.lru_cache(maxsize=8)
def _block_state(text):
    """(end offsets of the begin/end tokens, any-guarded-branch-open after each token) for one module body, computed
    ONCE per body (QC-A0-KITS-3 10-28: the per-instance rescan was O(body) per instance -- the 15.6 MB mapped rawleaf
    netlist spent ~0.09 s per instance in preflight, about 1.5-2 h in total)."""
    ends, state, stack = [], [], []
    for m in _BLOCK.finditer(text):
        if m.group(1) == 'begin':
            stack.append(_cond_before(text, m.start()))
        elif stack:
            stack.pop()
        ends.append(m.end())
        state.append(any(stack))
    return ends, state


def _guarded(text, pos):
    """True when `pos` sits under a generate if/else/case branch (a guarded instance elaborates only when its branch
    is live, e.g. the closed-view refusal instances; rtl_lint's hierarchy -check still covers the live ones).
    Same answer as replaying every begin/end token wholly before `pos` (finditer(text, 0, pos))."""
    ends, state = _block_state(text)
    k = bisect.bisect_right(ends, pos)
    return state[k - 1] if k else False


_PP = re.compile(r"`(ifdef|ifndef|elsif|else|endif|define|undef)\b[ \t]*([A-Za-z_]\w*)?")


def _preprocess(text, defines):
    """drop `ifdef/`ifndef/`elsif/`else branches not taken for `defines` (updated by `define/`undef in order)."""
    out, pos, stack = [], 0, []          # stack rows: [taking, any branch taken, parent taking]
    def live():
        return all(r[0] for r in stack)
    for m in _PP.finditer(text):
        if live():
            out.append(text[pos:m.start()])
        d, name = m.group(1), m.group(2)
        if d in ('ifdef', 'ifndef'):
            t = (name in defines) == (d == 'ifdef')
            stack.append([t, t])
        elif d == 'elsif' and stack:
            t = not stack[-1][1] and name in defines
            stack[-1][0] = t
            stack[-1][1] = stack[-1][1] or t
        elif d == 'else' and stack:
            stack[-1][0] = not stack[-1][1]
            stack[-1][1] = True
        elif d == 'endif' and stack:
            stack.pop()
        elif d == 'define' and name and live():
            defines.add(name)
        elif d == 'undef' and name and live():
            defines.discard(name)
        # `else/`endif take no name: code after them on the same line stays (S81 seqhost dsdv_sh_lk names its
        # host instance as "`endif u_h (...)"; KIT-WAVE-7 10-31)
        pos = m.end(1) if d in ('else', 'endif') else m.end()
    if live():
        out.append(text[pos:])
    return ''.join(out)


_MODSPAN = re.compile(r"\b(?:module|macromodule|interface)\s+(?:automatic\s+|static\s+)?([A-Za-z_][\w$]*)(.*?)"
                      r"\b(?:endmodule|endinterface)\b", re.S)


_INCLUDE = re.compile(r'`include\s+"([^"]+)"')


def missing_includes(kit, cfg, defines):
    """live `include "x" lines of the staged sources that resolve neither next to the including file nor under
    VERILOG_INCLUDE_DIRS / SYNTH_INCLUDE_DIRS (RISK-SWEEP-2 10-28: HEAD hd_serdes lacked 3 s81_link .svh)."""
    dirs = []
    for v in cfg.get('VERILOG_INCLUDE_DIRS', []) + cfg.get('SYNTH_INCLUDE_DIRS', []):
        p = Path(v)
        dirs.append(kit / v[len('/work/'):] if v.startswith('/work/') else p)
    errors, todo, seen = [], [p for p in rtl_lint._kit_sources(kit) if p.is_file()], set()
    while todo:
        p = todo.pop()
        if p in seen:
            continue
        seen.add(p)
        text = _preprocess(re.sub(r"/\*.*?\*/|//[^\n]*", " ", p.read_text(errors='replace'), flags=re.S), set(defines))
        for inc in _INCLUDE.findall(text):
            hit = next((d / inc for d in [p.parent] + dirs if (d / inc).is_file()), None)
            if hit is None:
                errors.append(f'`include "{inc}" in {p.name} resolves neither beside it nor in the include dirs')
            else:
                todo.append(hit)
    return errors


def unresolved_modules(kit):
    """['module M instantiated in F has no definition ...'] for every module type instantiated (unguarded) in the
    hierarchy reachable from DESIGN_NAME that no staged source, blackbox header or macro liberty defines and that is
    not an ASAP7 platform cell; [] when the closure is complete.  Sources are read as the flow reads them: SYNTHESIS +
    VERILOG_DEFINES `ifdef branches; modules nothing reachable instantiates are not elaborated (yosys -defer)."""
    kit = Path(kit)
    cfg = rtl_lint.config(kit)
    top = cfg.get('DESIGN_NAME', [])
    defines = {'SYNTHESIS'} | {re.sub(r'^-D', '', v).split('=')[0] for v in cfg.get('VERILOG_DEFINES', [])}
    mods, errors = {}, []                 # module -> (file, {instantiated type})
    for p in rtl_lint._kit_sources(kit):
        if not p.is_file():
            errors.append(f'source {p} missing')
            continue
        text = _strip_src(_preprocess(_strip_src(p.read_text(errors='replace')), defines))
        for mm in _MODSPAN.finditer(text):
            body, uses = mm.group(2), set()
            local = set(_ROUTINE.findall(body)) | set(_TYPEDEF.findall(body))
            for m in _INST.finditer(body):
                kind, name, inst = m.group(1), m.group(2), m.group(3)
                if name in _SV_WORDS or name in local or (inst and inst in _SV_WORDS):
                    continue
                if kind in ('else', ')') or _guarded(body, m.start(2)):
                    continue      # guarded by a generate condition: left to rtl_lint hierarchy -check
                uses.add(name)
            mods.setdefault(mm.group(1), (p.name, uses))
    macros = sorted((kit / 'macros').glob('*.lib*')) if (kit / 'macros').is_dir() else []
    cells = rtl_lint.liberty_cells(macros) if macros else set()
    errors += missing_includes(kit, cfg, defines)
    if len(top) == 1 and top[0] not in mods and top[0] not in cells:
        errors.append(f'top {top[0]} (DESIGN_NAME) is not defined by any VERILOG_FILES source')
    seen, todo, missing = set(), list(top[:1]), {}
    while todo:
        m = todo.pop()
        if m in seen:
            continue
        seen.add(m)
        if m in cells:
            continue          # S81-FAILS-1118: a hard macro with a macros/ liberty is a black box; a behavioural body of it (dsdv_eng_rr_h0 in dsdv_eng_rr_split.sv) is never elaborated
        if m in mods:
            f, uses = mods[m]
            for u in sorted(uses):
                if u in mods:
                    todo.append(u)
                elif u not in cells and not _PLATFORM_CELL.match(u):
                    missing.setdefault(u, f)
    errors += [f'module {u} instantiated in {f} has no definition in VERILOG_FILES, no *_bb blackbox and no '
               f'macros/ liberty cell' for u, f in sorted(missing.items())]
    return errors



def _plan_doc(plan_dir):
    for name in ('die_plan.json', 'plan_c.json'):
        f = Path(plan_dir) / name
        if f.is_file():
            return json.loads(f.read_text())
    return None


def _plan_cells(kit, plan_dir):
    """cells.py estimate of the kit's type from the plan directory: (cells, basis, type entry), or None."""
    try:
        import cells
        raw = _plan_doc(plan_dir)
        tn = json.loads((Path(kit)/'budget.json').read_text())['type']
        est, _ = cells.estimate(raw, plan_dir)
        n, basis = est[tn]
        return n, basis, raw['partition_types'].get(tn) or {}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def plan_pins_source(kit, plan_dir=None):
    """KIT-OPS-1 11-12 (DIE-HBM-101 18:1x, wbq g1): a core kit frozen with plan_pins_source = another type's pin table (the g0
    table, pitch 0.096, instead of the g1 vC5 table, 0.192) builds every later result on the wrong pins.  When freeze.json
    records plan_pins_source and the plan is reachable: the kit's module (narrowed to its partition type when freeze names one
    the plan has) must list that file as a hard_cores[].pins_file, and the file's bytes must still hash to
    plan_pins_source_sha256.  -> errors ([] when freeze.json has no plan_pins_source or there is no plan to compare with)."""
    import hashlib
    kit = Path(kit)
    fz = kit / 'freeze.json'
    if not fz.is_file() or not plan_dir:
        return []
    F = json.loads(fz.read_text())
    src = F.get('plan_pins_source')
    if not src:
        return []
    plan = _plan_doc(plan_dir)
    if plan is None:
        return []
    module = F.get('module') or F.get('design')
    types = plan.get('partition_types') or {}
    narrow = next((t for t in (F.get('canonical_type'), F.get('type')) if t and t in types), None)
    want = set()
    for tname, t in types.items():
        if narrow and tname != narrow:
            continue
        for h in (t or {}).get('hard_cores') or []:
            if h.get('pins_file') and (not module or h.get('module') == module):
                want.add(h['pins_file'])
    if not want:
        return []                                  # the plan names no pin table for this module: not this check's class
    norm = lambda f: str((Path(plan_dir) / f).resolve()) if not Path(f).is_absolute() else str(Path(f).resolve())
    if norm(src) not in {norm(f) for f in want}:
        return [f'freeze plan_pins_source {src} is not the plan pins_file of {module}'
                + (f' in type {narrow}' if narrow else '') + f' ({", ".join(sorted(want))}): the kit was built on another pin table']
    sha = F.get('plan_pins_source_sha256')
    f = Path(norm(src))
    if sha and f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() != sha:
        return [f'plan pins_file {src} changed since the kit froze (sha256 {sha[:12]} recorded): the kit pins are stale']
    return []


# R-CLOCK-5 (HOLD-TAP-1 11-13, RULEBOOK-1113): an early core tap port clk_c<k> drives ONE hard-core clock pin, CTS skips
# a single-sink net, so the port -> pin leg is one unbuffered wire.  S81 ot_s81sl_leaf__t41 (wave 7073a6b4a59): 9 of the
# 16 u_vp.g_ln[k].u_l core taps sat on ANOTHER ln core's site, 283-1,054 um from their own core; the leg delay follows the
# distance (35 um -> 0 ps, 1,054 um -> 470 ps), the core captured 729 ps after the tap target 250 and the post-CTS FF
# hold gate stopped the kit at -432 ps after place + CTS (8 leaf types on 11-13).  The check reads the kit's own files
# (core_taps.txt, io.tcl, macro_place.tcl, macros/*.lef) and fails the kit in seconds instead.
CORE_TAP_REACH_UM = 300.0     # blocks: >= ~150 ps of unbuffered clock leg (t41: 383 um 155 ps, 486 um 196 ps, 939 um 470 ps)
CORE_TAP_NOTE_UM = 100.0      # named in the message (t41: 135-178 um = 35-82 ps); correct taps measure 0-50 um
_PLACE_PIN = re.compile(r'place_pin -pin_name (\S+) .*?-location \{([-\d.]+) ([-\d.]+)\}')
_PLACE_MACRO = re.compile(r'place_macro -macro_name \{([^}]+)\} -location \{([-\d.]+) ([-\d.]+)\}(?: -orientation (\S+))?')
_LEF_SIZE = re.compile(r'MACRO\s+(\S+).*?\bSIZE\s+([\d.]+)\s+BY\s+([\d.]+)', re.S)


def core_tap_reach_rows(kit):
    """[(port, core inst, distance um from the port to the core outline, nearest other macro or '')] of the kit's early
    core taps; [] when the kit has none or a file is missing (nothing to judge)."""
    kit = Path(kit)
    taps, io, mp = kit/'core_taps.txt', kit/'io.tcl', kit/'macro_place.tcl'
    if not (taps.is_file() and io.is_file() and mp.is_file()):
        return []
    pins = {m.group(1): (float(m.group(2)), float(m.group(3))) for m in _PLACE_PIN.finditer(io.read_text())}
    sizes = {}
    for lef in sorted((kit/'macros').glob('*.lef')) if (kit/'macros').is_dir() else []:
        for m in _LEF_SIZE.finditer(lef.read_text(errors='replace')):
            sizes.setdefault(m.group(1), (float(m.group(2)), float(m.group(3))))
    masters = {}
    cfg = kit/'bound_macro_paths.json'
    if cfg.is_file():
        for row in json.loads(cfg.read_text()).get('rows', []):
            if row.get('physical_inst') and row.get('physical_master'):
                masters[row['physical_inst']] = row['physical_master']
    cl = kit/'core_latency.json'
    if cl.is_file():
        # HEAD-97 11-13: a kit without bound_macro_paths.json still names each hard core's module in core_latency.json;
        # without it the core box had size 0 (its origin point), so the distance was measured to the core's corner
        # (hd_lep0N: 437-989 um reported, 40-120 um real)
        try:
            for row in json.loads(cl.read_text()).get('rows', []):
                if row.get('inst') and row.get('module'):
                    masters.setdefault(row['inst'], row['module'])
        except (ValueError, AttributeError):
            pass
    boxes = {}
    placements = list(_PLACE_MACRO.finditer(mp.read_text()))
    # A single placed hard macro backed by one LEF master is unambiguous
    # even in wrapper kits that have no bound core inventory.
    lone_master = next(iter(sizes)) if len(placements) == len(sizes) == 1 else None
    for m in placements:
        inst, x, y, orient = m.group(1).replace('\\', ''), float(m.group(2)), float(m.group(3)), m.group(4) or 'R0'
        w, h = sizes.get(masters.get(inst, lone_master), (0.0, 0.0))
        if orient in ('R90', 'R270', 'MXR90', 'MYR90'):
            w, h = h, w
        boxes[inst] = (x, y, x+w, y+h)
    def dist(p, b):
        return max(b[0]-p[0], 0.0, p[0]-b[2]) + max(b[1]-p[1], 0.0, p[1]-b[3])
    by_port = {}
    for line in taps.read_text().splitlines():
        f = line.split()
        if len(f) >= 2 and not line.startswith('#'):
            by_port.setdefault(f[0], []).append(f[1].replace('\\', ''))
    rows = []
    for port, insts in sorted(by_port.items()):
        own = [(dist(pins[port], boxes[i]), i) for i in insts if port in pins and i in boxes]
        if not own:
            continue
        if len(insts) != 1:
            continue        # a tap of several clock pins (core group / all pins of a core) gets a CTS tree: not this check
        d, inst = min(own)
        others = [(dist(pins[port], b), i) for i, b in boxes.items() if i not in insts]
        near = min(others)[1] if others and min(others)[0] < d else ''
        rows.append((port, inst, round(d, 1), near))
    return rows


def core_tap_reach(kit, limit=None):
    """errors: early core tap ports farther than the reach limit from their own hard core (config.mk
    `export OT_CORE_TAP_REACH_UM = N` overrides the default; 0 turns the check off)."""
    if limit is None:
        limit = CORE_TAP_REACH_UM
        cfg = Path(kit)/'config.mk'
        m = re.search(r'(?m)^export OT_CORE_TAP_REACH_UM\s*:?=\s*([\d.]+)\s*$', cfg.read_text()) if cfg.is_file() else None
        if m:
            limit = float(m.group(1))
    if limit <= 0:
        return []
    rows = core_tap_reach_rows(kit)
    far = [r for r in rows if r[2] > limit]
    if not far:
        return []
    noted = [r for r in rows if CORE_TAP_NOTE_UM < r[2] <= limit]
    out = [f'core tap {port} is {d:g} um from its core {inst} (limit {limit:g}): one unbuffered clock wire'
           + (f'; it sits at {near}' if near else '') + ' -- fix the plan tap xy / core site binding (R-CLOCK-5)'
           for port, inst, d, near in far]
    if noted:
        out.append(f'{len(noted)} more core taps are {CORE_TAP_NOTE_UM:g}-{limit:g} um from their core: '
                   + ' '.join(f'{r[0]}={r[2]:g}' for r in noted))
    return out


# FABLE-FIX-S81-RINGS 11-16 (FABLE-PD-S81-0117 lever 3b, COORD r268): an S81 kit whose landing ring of >= 256 bits is not
# flops-only (plan band without ring_place=ff, or a landing_placement.tcl tag without +ff) packs the whole ring FIRM in
# netlist order and fails GRT inside the band (13 of 13 leaf kits, 38k-250k overflow).  A certain tool failure, so it
# is an error here.  Only S81 kits are judged (freeze.json die s81): KV still has hub types on the old form (KV-102 rows).
# FABLE-FIX-HEAD-LEP0N 11-22 (LEP-RINGFF-1): HEAD kits (die s81_head) are judged too.  The hd_lep0N W|E split re-compose ran
# band_ring='all' with ring_ff_min_bits=0; hd_lep0N_w coll_i1 / coll_i2 lost ring_place=ff, passed preflight and placed
# with the whole coll_i2 ring FIRM in a 12.96 x 531 um sliver (TT setup -495.73 at place).  Every other HEAD ring band of
# >= 256 bits carries ring_place=ff (r18e plan census: 0 missing besides those two).
RING_FF_DIES = ('s81', 's81_head')
RING_FF_MIN_BITS = 256
def ring_ff(kit, min_bits=RING_FF_MIN_BITS):
    kit = Path(kit)
    lc_path, tcl_path = kit/'landing_contract.json', kit/'landing_placement.tcl'
    if not lc_path.is_file():
        return []
    freeze = kit/'freeze.json'
    if not freeze.is_file() or json.loads(freeze.read_text()).get('die') not in RING_FF_DIES:
        return []
    bands = (json.loads(lc_path.read_text()).get('bands') or {})
    tags = {}
    if tcl_path.is_file():
        for m in re.finditer(r'\{\S+\s+\{[^}]*\}\s+ring:([^@+}\s]+)([^}\s]*)\}', tcl_path.read_text()):
            tags.setdefault(m.group(1), []).append(m.group(2))
    errors = []
    for bus, b in sorted(bands.items()):
        if bus.startswith('monitor_') or not isinstance(b, dict) or not b.get('rect_um') or b.get('hard_core'):
            continue
        width = int(b.get('width') or 0)
        if width < min_bits:
            continue
        if b.get('ring_place') != 'ff':
            errors.append(f'landing ring {bus} ({width} bits) has no ring_place=ff in landing_contract.json: the whole '
                          f'ring would be placed FIRM in netlist order (compose --band-ring ff)')
        elif bus in tags and not all('+ff' in t for t in tags[bus]):
            errors.append(f'landing ring {bus} ({width} bits): landing_placement.tcl tag ring:{bus}{tags[bus][0]} has no +ff')
    return errors


def reset_tree_coherence(kit):
    """Match generated relay placement keys to the actual staged wrapper q nets.

    A moved macro can change reset-tree numbering while --kit-rtl retains an
    older wrapper. Matching instance counts alone cannot detect that mismatch.
    """
    tree = kit / 'reset_tree.tcl'
    if not tree.is_file():
        return []
    rows = re.findall(r'^rtr_place\s+(\w+)\s+\{\*(u_[rs]rl_\d+)\[\./\]\*\}',
                      tree.read_text(), re.M)
    loose = re.findall(r'^rtr_place\s+(\w+)\s+\{\*?(u_[rs]rl_\d+)(?!\d)(?!\[\./\]\*\})[^}]*\}', tree.read_text(), re.M)
    if not rows and not loose:
        return []
    cfg = rtl_lint.config(kit)
    top = cfg.get('DESIGN_NAME', [])
    if len(top) != 1:
        return ['relay placement requires exactly one DESIGN_NAME']
    bodies = []
    for path in rtl_lint._kit_sources(kit):
        if not path.is_file():
            continue  # staged_inputs/module_closure report missing sources
        text = _strip_src(path.read_text())
        bodies += re.findall(r'\bmodule\s+' + re.escape(top[0]) + r'\b(.*?)\bendmodule\b',
                             text, re.S)
    if len(bodies) != 1:
        return [f'relay placement requires one staged top {top[0]}, found {len(bodies)}']
    errors = []
    # a loosely globbed row (`{*u_rrl_188*}`) was never looked at; it stays ignored unless it names a dedicated out relay
    # (q on rst_o_<k>), where the pattern is part of the contract (d)
    for key, inst in loose:
        ms = re.findall(r'\b[A-Za-z_]\w*\s+' + re.escape(inst) + r'\s*\((.*?);', bodies[0], re.S)
        oq = re.findall(r'\.q\s*\(\s*(rst_o_\d+)\s*\)', ms[0]) if len(ms) == 1 else []
        if oq:
            errors += _out_relay_coherence(inst, key, oq[0], bodies[0], tree.read_text())
    for key, inst in rows:
        matches = re.findall(r'\b[A-Za-z_]\w*\s+' + re.escape(inst) + r'\s*\((.*?);',
                             bodies[0], re.S)
        q = re.findall(r'\.q\s*\(\s*(\w+)\s*\)', matches[0]) if len(matches) == 1 else []
        if len(q) == 1 and q[0] != key and re.fullmatch(r'rst_o_\d+', q[0]):
            errors += _out_relay_coherence(inst, key, q[0], bodies[0], tree.read_text())
            continue
        if q != [key]:
            errors.append(f'{inst}: reset_tree.tcl key {key}, staged RTL q {q or "MISSING/AMBIGUOUS"}; regenerate a coherent wrapper/tree')
    return errors


def _relay_pins(body, inst):
    """(cell, {pin: expr}) of the ONE instance `inst` in a module body, else None."""
    ms = list(re.finditer(r'\b([A-Za-z_]\w*)\s+' + re.escape(inst) + r'\s*\((.*?)\)\s*;', body, re.S))
    if len(ms) != 1:
        return None
    pins = dict(re.findall(r'\.(\w+)\s*\(\s*([^()]*?)\s*\)', ms[0].group(2)))
    return ms[0].group(1), pins


def _out_relay_coherence(inst, key, out, body, tree_text):
    """A dedicated registered reset-OUT relay (reset_tree.py, DIE-S81-27): `inst` drives the port `out` (rst_o_<k>) and a
    sibling `inst_t` carries the tap net `key` for in-type loads.  The row key then names the tap net, not inst's q.
    Accepted ONLY when all four hold; any other mismatch is the old error:
      (a) `out` is an output port of the type;
      (b) the sibling `inst_t` exists once, same cell, q == key;
      (c) both have the same inputs (every pin except q: clk, d, ...);
      (d) the tcl names exactly these two instances and nothing else: one `rtr_place key {*inst[./]*} x y` row and one
          `rtr_place_opt key:copy {*inst_t[./]*} x y` row at the same site, no other row mentions inst (a row of
          u_rrl_1880 is not one: the name must not continue with a digit).  The anchor `[./]` after the name is what keeps
          u_rrl_188 from covering u_rrl_1880 or u_rrl_188_t, and the exact-string comparison of the pattern enforces it."""
    bad = lambda why: [f'{inst}: reset_tree.tcl key {key}, staged RTL q [\'{out}\'] is not a coherent dedicated out relay: {why}; '
                       f'regenerate a coherent wrapper/tree']
    if not re.search(r'\boutput\s+(?:wire\s+|reg\s+|logic\s+)?(?:\[[^\]]*\]\s*)?' + re.escape(out) + r'\b', body):
        return bad(f'{out} is not an output port of the type (a)')
    a, b = _relay_pins(body, inst), _relay_pins(body, inst + '_t')
    if a is None or b is None:
        return bad(f'sibling {inst}_t missing or ambiguous (b)')
    if b[0] != a[0] or b[1].get('q') != key or a[1].get('q') != out:
        return bad(f'sibling {inst}_t must be the same cell with q == {key} (b)')
    ina = {k: v for k, v in a[1].items() if k != 'q'}
    inb = {k: v for k, v in b[1].items() if k != 'q'}
    if not ina or ina != inb or 'clk' not in ina or 'd' not in ina:
        return bad(f'{inst} and {inst}_t differ in their inputs {ina} vs {inb} (c)')
    rows = [m.groups() for m in re.finditer(r'^(rtr_place(?:_opt)?)\s+(\S+)\s+\{([^}]*)\}\s+(\S+)\s+(\S+)',
                                           tree_text, re.M) if re.search(re.escape(inst) + r'(?!\d)', m.group(3))]
    want = [('rtr_place', key, '*' + inst + '[./]*'), ('rtr_place_opt', key + ':copy', '*' + inst + '_t[./]*')]
    if sorted((r[0], r[1], r[2]) for r in rows) != sorted(want) or len({(r[3], r[4]) for r in rows}) != 1:
        return bad(f'tcl rows naming {inst} are {[r[:3] for r in rows]}, want exactly {want} at one site (d)')
    return []


# ---- landing band legal-site preflight (KV-R 11-16, KV-HUB-WO class f5fa4d600f) ---------------------------------------
CLAND_FAMILY_W_UM = 1.188   # widest master of the drive family the placer reserves per landing cell (cland_family_w)
CLAND_ROW_H_UM = 0.27


def cland_band_sites(kit, family_w=CLAND_FAMILY_W_UM, row_h=CLAND_ROW_H_UM):
    """Fail when a literal-local-reset landing band has no row with a free x gap >= the placer's family width once the FIRM ft-station
    cells (ft_bit_sites.tcl explicit sites) are in place.  A comb of ft flops landed FIRM first (1.08 um DFF every 2.16 um) leaves
    1.08 um gaps, no 1.188 um cell fits, and global_place dies with 'OT_CLAND no legal nonoverlapping row/site in reserved band'
    (kv3_hub_Wo, 8 min into place).  Static twin of the place-time dry pass: rows are assumed full width (only FIRM ft cells
    block), so a band that passes here can still fail on a macro, but a band that fails here always fails at place."""
    kit = Path(kit)
    lp, fs = kit/'landing_placement.tcl', kit/'ft_bit_sites.tcl'
    if not lp.is_file() or not fs.is_file():
        return []
    sizes = {m.group(1): (float(m.group(2)), float(m.group(3)))
             for m in re.finditer(r'dict set ff_bit_site_cells \{(\w+)\} \{([\d.]+) ([\d.]+)\}', fs.read_text())}
    cells = []
    for m in re.finditer(r'dict set ff_bit_sites \{(\w+),\d+,\d+\} \{(-?[\d.]+) (-?[\d.]+)\}', fs.read_text()):
        w, h = sizes.get(m.group(1), (None, None))
        if w:
            cells.append((float(m.group(2)), float(m.group(3)), w, h))
    errors = []
    seen = set()
    for m in re.finditer(r'\{(u_cland_\S+)\s+\{(-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+)\}\s+literal-local-reset\}', lp.read_text()):
        name, (x0, y0, x1, y1) = m.group(1), map(float, m.groups()[1:])
        if name in seen:
            continue
        seen.add(name)
        near = [c for c in cells if c[0] < x1 and c[0] + c[2] > x0 and c[1] < y1 and c[1] + c[3] > y0]
        r0, r1 = int(math.ceil(y0 / row_h - 1e-6)), int(math.floor(y1 / row_h + 1e-6))
        best = 0.0
        for r in range(r0, r1):
            blocked = sorted((max(x0, c[0]), min(x1, c[0] + c[2])) for c in near if c[1] < (r + 1) * row_h - 1e-6 and c[1] + c[3] > r * row_h + 1e-6)
            at = x0
            for lo, hi in blocked:
                best = max(best, lo - at)
                at = max(at, hi)
            best = max(best, x1 - at)
        if best < family_w - 1e-6:
            errors.append(f'{name}: landing band {x0:g},{y0:g} {x1:g},{y1:g} has no free gap >= {family_w:g} um in any of its '
                          f'{max(0, r1 - r0)} rows after {len(near)} FIRM ft-station cells (best gap {best:.3f} um): the placer would '
                          f'die with "no legal nonoverlapping row/site in reserved band"; move the raw-branch stage to a comb-free strip')
    return errors


# SVC-KIT 12-05 (census C-CLAND-RING-SITE-DENSITY, S81 svc_hi t3): ring reserve the placer itself MEASURED when it refused a band
# ("OT_CLAND BAND FAIL ... reserve need N um2, band area M um2").  A kit whose plan still gives that ring less band area is a stale
# plan: it would synthesize and floorplan for an hour and die in global_place.  (type, band instance, measured need um2)
CLAND_MEASURED_NEED = (("svc_hi_dsdv_svc_rs__t3", "u_cland_attnh_i0", 8979.8),)


def cland_measured_need(kit, table=CLAND_MEASURED_NEED):
    kit = Path(kit)
    lp = kit/'landing_placement.tcl'
    if not lp.is_file():
        return []
    rows = [(inst, need) for tn, inst, need in table if kit.name == tn]
    if not rows:
        return []
    text = lp.read_text()
    errors = []
    for inst, need in rows:
        rects = {tuple(map(float, m.groups())) for m in re.finditer(
            r'\{%s\s+\{(-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+)\}\s+ring:' % re.escape(inst), text)}
        area = sum((x1 - x0) * (y1 - y0) for x0, y0, x1, y1 in rects)
        if rects and area < need:
            errors.append(f'{inst}: ring band area {area:.1f} um2 in {len(rects)} rect(s) is below the {need:g} um2 the placer measured '
                          f'for this ring: it would die with "no legal nonoverlapping row/site in reserved band"; generate from a '
                          f'plan that carries the grown band (S81 formG2e or later)')
    return errors


RETIRED_GRT_STOP = re.compile(r"gstop=timecap|OT_GRT_TIMECAP|OT_GRT_EARLY(?!_SETTLE)|GRT_NO_PROGRESS|grt_early_stop")


def _generated_bc_abstract(kit, config):
    """Only recognize the generated parent route/finish branch and its exact input form."""
    kit = kit.absolute()
    runner = kit.parent / 'run_kit.sh'
    digest = kit / 'abstract_runner.sha256'
    if kit.is_symlink() or any(os.path.lexists(kit / n) for n in ('run_kit.sh', 'run_kit_kv.sh')):
        return False
    if any(p.is_symlink() or not p.is_file() for p in (runner, digest)) or not os.access(runner, os.X_OK):
        return False
    try:
        data = runner.read_bytes()
        if digest.read_bytes() != (hashlib.sha256(data).hexdigest() + '\n').encode():
            return False
        expected = ('  if [ \\$rc = 0 ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; '
                    "then if grep -q '^export BC_LIB_FILES' /work/config.mk; "
                    'then \\$M do-generate_abstract \\"CORNERS=tc bc\\"; '
                    'else \\$M do-generate_abstract; fi; rc=\\$?; fi; \\')
        if [ln for ln in data.decode().splitlines() if 'do-generate_abstract' in ln] != [expected]:
            return False
        lines = [ln for ln in config.splitlines() if 'BC_LIB_FILES' in ln]
        if len(lines) != 1 or not re.fullmatch(
                r'export BC_LIB_FILES = \$\(BC_NLDM_LIB_FILES\)(?: /work/macros/[\w.+-]+_ff\.lib(?:\.gz)?)*', lines[0]):
            return False
        for name in lines[0].split()[4:]:
            lib = kit / name[6:]
            if not lib.is_file() or not lib.stat().st_size:
                return False
        return True
    except (OSError, UnicodeError):
        return False


def no_bc_corner(kit):
    """COUNT-AUDIT-1700 (report only, never fails a kit): a kit whose config.mk has no bc corner in CORNERS and whose abstract step does not pass
    CORNERS=tc bc writes only <mod>_typ.lib, so the signed view lacks <mod>_ff.lib (autopilot INCOMPLETE view, 11 QC types 11-24).  -> advisory lines"""
    cfg = kit / 'config.mk'
    if not cfg.is_file():
        return []
    text = cfg.read_text(errors='replace')
    m = re.findall(r'^\s*(?:override\s+)?export\s+CORNERS\s*[:?]?=\s*(.*)$', text, re.M)
    if m and 'bc' in m[-1].lower().split():
        return []
    for sh in sorted(kit.glob('*.sh')):
        for ln in sh.read_text(errors='replace').splitlines():
            if 'do-generate_abstract' in ln and re.search(r'CORNERS=\\?"?tc\s+bc', ln, re.I) and not ln.lstrip().startswith('#'):
                return []
    if _generated_bc_abstract(kit, text):
        return []
    return ['config.mk CORNERS has no bc corner (%s) and no abstract step passes CORNERS=tc bc: generate_abstract writes <mod>_typ.lib only, '
            'the signed view will lack <mod>_ff.lib (INCOMPLETE)' % (m[-1].strip() if m else 'unset')]


def retired_grt_stop(kit):
    """COORD 11-17 (KV-ABSPIN kv3_hgi_v2 kit GRT killed by an OT_GRT_STOP timecap, rc 137): GRT early stops and the post-route time cap were DELETED 11-14 (OWNER); a kit
    carries its own copy of grt183_make.sh, so one generated from an older tree still stops GRT.  A kit whose copy still has a retired stop, or whose config.mk sets a positive
    OT_GRT_POST_MAX_S / any OT_GRT_STOP*, fails: regenerate it with current tools (tools_refresh the die tree).  A hung GRT is the 2 h hung-job watchdog's (CPU-checked)."""
    errors = []
    f = kit / 'grt183_make.sh'
    if f.is_file():
        for n, ln in enumerate(f.read_text(errors='replace').splitlines(), 1):
            if ln.strip() and not ln.lstrip().startswith('#') and RETIRED_GRT_STOP.search(ln):
                errors.append(f'grt183_make.sh:{n}: retired GRT stop in a kit copy ({ln.strip()[:90]}); regenerate the kit with current tools')
                break
    cfgmk = kit / 'config.mk'
    if cfgmk.is_file():
        for ln in cfgmk.read_text(errors='replace').splitlines():
            m = re.match(r'\s*export\s+(OT_GRT_STOP\w*|OT_GRT_POST_MAX_S)\s*[:?]?=\s*(\S+)', ln)
            if m and (m.group(1) != 'OT_GRT_POST_MAX_S' or m.group(2) not in ('0', '')):
                errors.append(f'config.mk sets {m.group(1)} = {m.group(2)}: GRT stops are retired')
    return errors


# C-POROUS-VIEW-EOL-STALL (OWNER-approved static check, 11-29): EVERY staged macro LEF of EVERY kit is judged by view_eol_rule (an obstruction line end of
# the merged OBS within the 48 nm keep-out of a M4/M5 signal pin end: DRT can never clear it).  It replaces the col / leaf pin counts and the measured-sha
# lists: those refused views that route clean (crs4 daea3c41, 1182 "pins") and missed views that stall.  Fails every measured staller (M5 counts equal half
# the in-kit marker counts) and is silent on all 56 macro views found in routed-clean kits on the fleet.
VIEW_EOL_PINS_TOLERATED = 2          # per kit: up to 2 failing pins (<= 4 marks, not a stall; S81 sstn 564bcdbc: 1 pin, 2 marks) are reported, not refused;
                                     # every measured staller has 3 or more


def col_view_eol(kit):
    """refuse a kit that stages macro views with more than VIEW_EOL_PINS_TOLERATED failing pins (OT_KIT_VIEW_EOL_MAX overrides)"""
    kit = Path(kit)
    if not (kit / 'macros').is_dir():
        return []
    if view_eol_rule is None:
        print('KIT_PREFLIGHT SKIP col_view_eol: view_eol_rule.py is not staged in this kit', flush=True)
        return []
    total, detail = 0, []
    for lef in sorted((kit / 'macros').glob('*.lef')):
        got = view_eol_rule.summary(lef.read_text(errors='replace'))
        if got:
            total += sum(got.values())
            detail.append(f'macros/{lef.name}=' + ','.join(f'{L}:{n}' for L, n in got.items()))
    if 0 < total <= int(os.environ.get('OT_KIT_VIEW_EOL_MAX', VIEW_EOL_PINS_TOLERATED)):
        print(f'KIT_PREFLIGHT ADVISORY col_view_eol: {total} signal pins with a line end in the keep-out, not refused: {" ".join(detail)}', flush=True)
    elif total:
        return [f'{total} signal pins of the staged macro views have an obstruction line end inside the pin keep-out (Lef58EolKeepOut, detailed route cannot '
                f'reach DRC 0): {" ".join(detail)}; write a corrected view with tools/die_plan/view_eol_rule.py fix IN OUT (porous rows: porous_views.py eolfix) '
                f'or bind a view that passes view_eol_rule.py check (C-POROUS-VIEW-EOL-STALL)']
    return []


# HOOK-SIBLINGS-1124 (COORD: kv3_hub_Wo_1124080816 died at CTS, clock_taps.tcl could not read /work/tap_landing_seam.tcl after hours of synth
# and place): every staged tcl hook's `source <sibling>.tcl` ([file dirname [info script]]) and literal `source /work/<name>.tcl` must name a
# file staged in the kit.  A source guarded by file exists / catch is skipped; one under an env flag (::env(X)) that config.mk does not set
# to 1 is reported as advisory (it never runs in this kit), every other missing one refuses the kit.
_HOOK_SIB = re.compile(r'^\s*source\s+\[file join \[file dirname (?:\[file normalize )?\[info script\]\]?\]\s+([\w.\-]+\.tcl)\]\s*(?:;|$)')
_HOOK_WORK = re.compile(r'^\s*source\s+/work/([\w.\-]+\.tcl)\s*(?:;|$)')


def hook_sources(kit, advisory=None):
    kit = Path(kit)
    on = set()
    if (kit/'config.mk').is_file():
        on = set(re.findall(r'^\s*export\s+(\w+)\s*[:?]?=\s*1\s*$', (kit/'config.mk').read_text(errors='replace'), re.M))
    errors = []
    for f in sorted(kit.glob('*.tcl')):
        lines = f.read_text(errors='replace').splitlines()
        for i, ln in enumerate(lines):
            m = _HOOK_SIB.match(ln) or _HOOK_WORK.match(ln)
            if not m or (kit/m.group(1)).is_file():
                continue
            ctx = '\n'.join(lines[max(0, i-3):i+1])
            if 'file exists' in ctx or 'file readable' in ctx or 'catch' in ln:
                continue
            msg = f'{f.name}:{i+1} sources {m.group(1)}, which is not staged in the kit; regenerate the kit with current tools'
            flags = re.findall(r'::env\((\w+)\)', ctx)
            if flags and not any(x in on for x in flags):
                if advisory is not None:
                    advisory.append(msg + f' (advisory: {"/".join(dict.fromkeys(flags))} not set in config.mk)')
                continue
            errors.append(msg)
    return errors


def hook_files(kit):
    """HOOK-FILES 12-25 (KV-PV): a kit named /work/rowless_block_pre.tcl and two siblings in PRE_GLOBAL_PLACE_TCL / PRE_DETAIL_PLACE_TCL / POST_DETAIL_PLACE_TCL, none of them
    staged; INPUT_VARS lists only some hooks, so it started and would have failed at placement.  Every exported *_TCL variable is checked here."""
    try:
        import kit_hooks_check
        unstaged = kit_hooks_check.unstaged
    except (ImportError, AttributeError):          # a kit whose kit_preflight.py was refreshed without its sibling: refuse, never a silent pass
        return ['kit_hooks_check.py is missing beside kit_preflight.py or older than it: hook files NOT checked (re-stage the kit tools)']
    return [f'{var} names /work/{name}, which is not in the kit' for var, name in unstaged(kit)]


_RL_STOCK_WRAP = re.compile(r'^\s*rename\s+(?:::)?check_placement\s+(?!["{])\S', re.M)


def rowless_hook(kit):
    """ROWLESS-OLD-HOOK 12-25 (PVSO t1): hand copies of the first rowless_block_release.tcl ("v2 18:50Z") lay a blockage over every run of
    fixed cells and leave them for the POST_DETAIL_PLACE hook, but ORFS runs check_placement before that hook: 3_5 ends in DPL-0033 with
    0 overlaps, and 277,404 blockages stay in 3_5_place_dp-failed.odb.  The version line does not tell the copies apart (the repaired v3
    names v2 as well), so the hook's code is asked: a hook that makes such blockages must also record them and wrap check_placement."""
    kit = Path(kit)
    out = []
    for f in sorted(kit.glob('*rowless*release*.tcl')):
        code = '\n'.join(ln for ln in f.read_text(errors='replace').splitlines() if not ln.lstrip().startswith('#'))
        if 'OT_ROWLESS_FIXED' not in code or 'dbBlockage_create' not in code:
            continue
        lacks = [w for w, ok in (('the record of its blockages (ot_rowless_fixed)', 'ot_rowless_fixed' in code),
                                 ('their removal before check_placement', bool(_RL_STOCK_WRAP.search(code)))) if not ok]
        if not lacks:
            continue
        msg = (f'{f.name}: old copy of the row-less hook without {" and ".join(lacks)}; detailed placement would stop with its own blockages in the '
               'database. Take the three hooks from tools/die_plan/rowless_block_*.tcl.tmpl (gen.py writes them)')
        done = [p for p in kit.glob('run/results/*/*/*/3_place.odb') if p.stat().st_size]
        if done:                                   # placement is finished with this hook: nothing of it runs again, and a new hook file would redo placement
            print(f'KIT_PREFLIGHT NOTE rowless_hook: {msg}; not stopped, {done[0].name} exists', flush=True)
            continue
        out.append(msg)
    return out


def macro_pg_connect(kit):
    """PG-CORECONN-4 static precheck (PG-AUDIT 12-03; report only): placed hard macros (macro_place.tcl) of a gen.py
    phys partition PDN that no pdngen macro grid with an add_pdn_connect matches and pg_publish.tcl does not publish:
    their supply pins get no via (unpowered; sign-off pg_connectivity refuses the routed DB), plus the generator's
    PG-MACRO-UNREACHABLE findings (pg_macro_reach.json, PG-CORECONN-4R).  [] for other PDNs."""
    reach = Path(kit)/'pg_macro_reach.json'
    found = [f"PG-MACRO-UNREACHABLE type={f['type']} macro={f['macro']} master={f['master']} net={f['net']} "
             f"reason={f['reason']}" for f in json.loads(reach.read_text())['findings']] if reach.is_file() else []
    pdn_f, place_f = Path(kit)/'pdn.tcl', Path(kit)/'macro_place.tcl'
    if not (pdn_f.is_file() and place_f.is_file()):
        return found
    pdn = pdn_f.read_text(errors='replace')
    if 'GENERATED by tools/die_plan/gen.py phys' not in pdn[:400]:
        return found
    wired = set(re.findall(r'^add_pdn_connect -grid \{(\S+?)\} ', pdn, re.M))
    pats = [p for m in re.finditer(r'^define_pdn_grid .*?-macro -name \{(\S+?)\} -instances \{(.*)\} -voltage_domains', pdn, re.M)
            if m[1] in wired for p in re.findall(r'\{(\^.*?\$)\}', m[2])]
    pub = Path(kit)/'pg_publish.tcl'
    if pub.is_file():
        pats += re.findall(r'^pgp_publish \{(\^.*?\$)\}', pub.read_text(errors='replace'), re.M)
    pats = [re.compile(p) for p in pats]
    names = re.findall(r'^place_macro -macro_name \{(.*?)\} -location', place_f.read_text(errors='replace'), re.M)
    bad = [n for n in names if not any(p.match(re.sub(r'(?<!\\)([\[\]])', r'\\\1', n)) for p in pats)]
    if not bad:
        return found
    return found + [f'{len(bad)} of {len(names)} placed hard macro(s) without a PG macro grid (supply pins get no via '
                    f'from this pdn.tcl; report only): ' + ' '.join(bad[:6])]


def layer_reservation(kit):
    """the export refuses a kit whose top-layer reservation is wrong (signoff.m9_reservation_check): refuse it BEFORE the launch.
    ATTEND 12-08: kits with the old M8 die stripes and nothing on M9 were routed for hours and then could not export."""
    try:
        import signoff
    except ImportError as error:           # a kit staged without the sign-off bundle: nothing to ask
        print(f'KIT_PREFLIGHT SKIP layer_reservation: signoff not importable ({error})', flush=True)
        return []
    got = signoff.m9_reservation_check(kit)
    if got['verdict'] == 'FAIL' and got.get('evidence_missing'):
        # LOG-OR-GEOMETRY 12-15: only the floorplan log is missing (a resume on another kit's floorplan); the export judges the keepouts
        # from the routed database's die pad scan, so the launch is not refused here -- unless that judgement cannot be made: it needs the
        # unit's tap ports from plan_pins.json (TAP-PORTS 12-16)
        if (got.get('tap_ports') or {}).get('names') is None:
            return [got['reason'] + "; and the unit's tap ports cannot be read (no readable plan_pins.json), so the export cannot judge the "
                    'keepouts from the routed database either (the export would refuse this route)']
        print(f"KIT_PREFLIGHT NOTE layer_reservation: {got['reason']}; the export will judge the keepouts from the routed database", flush=True)
        return []
    return [got['reason'] + ' (the export would refuse this route)'] if got['verdict'] == 'FAIL' else []


PWR_FILE = 'pwr_precheck.json'          # the verdict of the check in the generating tree, kept in the kit for the kit's own preflight
PWR_INPUTS = ('config.mk', 'pdn.tcl', 'macro_place.tcl', 'pg_publish.tcl', 'pg_macro_jog.tcl', 'pg_macro_reach.json', 'pg_macro_reach_floorplan.json',
              'pg_macro_reach_place.json')           # and every macros/*.lef: whatever pg_precheck.judge_kit reads


def _pwr_inputs(kit):
    kit = Path(kit)
    files = [kit/n for n in PWR_INPUTS] + sorted((kit/'macros').glob('*.lef'))
    return {str(f.relative_to(kit)): hashlib.sha256(f.read_bytes()).hexdigest() for f in files if f.is_file()}


def _pwr_from_receipts(kit):
    """PWR-IN-KIT 12-25: run_kit.sh runs this file inside the kit, where pg_precheck (and gen_phys, which it needs) is not staged: the check read `not importable`,
    passed, and gunit__t1 went into synthesis with five of 22 cores without supply.  -> ([(inst, line) per unpowered macro], [notes]) from what the kit
    carries: pwr_precheck.json (only while every file it was made from is unchanged), else pg_macro_reach.json (generator)
    and pg_macro_reach_{floorplan,place}.json (measured).  A master without VDD/VSS pins in its LEF has nothing to power."""
    kit = Path(kit)
    f = kit/PWR_FILE
    if f.is_file():
        r = json.loads(f.read_text())
        if r.get('inputs') == _pwr_inputs(kit) and isinstance(r.get('unpowered'), list) and r.get('verdict') in ('PASS', 'FAIL', 'NA'):
            got = [(x['inst'], x['line']) for x in r['unpowered']]
            if r['verdict'] == 'FAIL' and not got:
                got = [('?', f'PWR-PRECHECK {PWR_FILE} says FAIL and names no macro')]
            return got, []
    out, seen = [], 0
    for name in ('pg_macro_reach.json', 'pg_macro_reach_floorplan.json', 'pg_macro_reach_place.json'):
        g = kit/name
        if not g.is_file():
            continue
        seen, r = seen + 1, json.loads(g.read_text())
        for x in r.get('findings') or []:
            lef = kit/'macros'/f"{x.get('master')}.lef"
            pins = set(re.findall(r'^\s*PIN\s+(VDD|VSS)\b', lef.read_text(errors='replace'), re.M)) if lef.is_file() else {'VDD', 'VSS'}
            if pins:
                out.append((x['macro'], f"PWR-PRECHECK UNPOWERED macro={x['macro']} master={x.get('master')} {name}: net={x.get('net')} {x.get('reason')}"))
        for x in r.get('unconnected') or []:
            out.append((x['inst'], f"PWR-PRECHECK UNPOWERED macro={x['inst']} {name}: {x.get('pin')} net={x.get('net')} {x.get('unconnected')}/{x.get('pin_shapes')} shapes (measured)"))
    return out, ([] if seen else ['no verdict of the generating tree and no receipt of the generator in the kit: macro power NOT checked'])


def _pwr_accept(kit, found):
    """OT_PWR_ACCEPT=inst1,inst2: a trial kit that never counts may go on with exactly these macros without supply; it is marked KIT/DO_NOT_COUNT.
    -> (lines still blocking, notes)"""
    import os
    want = {x.strip() for x in os.environ.get('OT_PWR_ACCEPT', '').split(',') if x.strip()}
    if not want:
        return [t for _i, t in found], []
    unknown = sorted(want - {i for i, _t in found})
    took = [t for i, t in found if i in want]
    left = [t for i, t in found if i not in want] + [f'OT_PWR_ACCEPT names {i}, which is not among the unpowered macros' for i in unknown]
    if took and not left:
        with open(Path(kit)/'DO_NOT_COUNT', 'a') as f:
            f.write('never export: macros without supply accepted for a trial (OT_PWR_ACCEPT): ' + ' '.join(sorted(want)) + '\n')
        return [], [f'{len(took)} finding(s) accepted by OT_PWR_ACCEPT, kit marked DO_NOT_COUNT'] + took
    return left + (took if left else []), []


def pwr_precheck(kit, plan_dir=None, plan=None, record=None):
    """PWR-PRECHECK 12-06 (OWNER: powered macros stay a requirement, enforced STATICALLY before any placement / route job is admitted):
    pg_precheck.judge_kit, per placed hard macro POWERED / PARTIAL / UNPOWERED.  Issues (launch blocked) only for a macro measured or
    judged UNPOWERED (no macro grid, no tile strap vias any pin of a supply, every strap lane cut by macro OBS without a jog); an
    unresolvable kit (NOT_RUN) or an import failure of a stale tool tree never blocks.  OT_PWR_PRECHECK=0 turns the gate into advisory."""
    import os
    try:
        import pg_precheck
    except ImportError as error:
        found, notes = _pwr_from_receipts(kit)
        if record is not None:
            record.update(verdict='FAIL' if found else 'NOT_RUN' if notes else 'PASS', reason=f'from the kit\'s receipts (pg_precheck not importable: {error})')
        if found and os.environ.get('OT_PWR_PRECHECK') == '0':
            return [], [t for _i, t in found] + ['OT_PWR_PRECHECK=0: gate off, findings advisory']
        blocking, more = _pwr_accept(kit, found)
        warned = []                                  # in the kit this check judges nothing before 12-25; its findings warn unless finding_stops
        blocking = warn_or_stop(kit, 'pwr_precheck', blocking, warned)
        if record is not None:
            record['warnings'] = warned
        return blocking, notes + more
    src = plan or (Path(plan_dir) if plan_dir else None) or (Path(kit)/'kit_plan.json' if (Path(kit)/'kit_plan.json').is_file() else None)
    rec = pg_precheck.judge_kit(kit, src)
    if record is not None:
        record.update(verdict=rec['verdict'], counts=rec.get('counts', {}), reason=rec.get('reason', ''))
    lines = pg_precheck.lines(rec)
    bad = [m['inst'] for m in rec.get('macros', []) if m['verdict'] == 'UNPOWERED'] if rec['verdict'] == 'FAIL' else []
    found = list(zip(bad, pg_precheck.block_lines(rec))) if bad else []
    if rec['verdict'] != 'NOT_RUN' and (Path(kit)/'pdn.tcl').is_file():
        try:                                       # for the kit's own preflight; its place is the kit, a read-only kit is only judged
            (Path(kit)/PWR_FILE).write_text(json.dumps(dict(schema='opentallas.pwr_precheck.v1', verdict=rec['verdict'], inputs=_pwr_inputs(kit),
                                                            unpowered=[dict(inst=i, line=t) for i, t in found]), indent=1) + '\n')
        except OSError:
            pass
    if rec['verdict'] != 'FAIL':
        return [], lines if rec['verdict'] == 'NOT_RUN' else []
    if os.environ.get('OT_PWR_PRECHECK') == '0':
        return [], lines + ['OT_PWR_PRECHECK=0: gate off, findings advisory']
    return _pwr_accept(kit, found)


# PINTRACK-1219 (S81-OVFSTOP-10, COORD): S81 kit c1x_t9 placed ot_s81sl_xrt1 at R0 y 97.356; all 2114 M6 edge pins sat 0.048 um off the
# M6 tracks (0.032 + 0.064 k um) and detailed route died DRT-0255 'Maze Route cannot find path' on 20 nets, after place + CTS + GRT.
# kit_contract.macro_pin_grid is advisory and SKIPs without a plan; this check BLOCKS and resolves masters without one (plan entry,
# else synthesized netlist, else kit RTL).  Fail closed: a placed macro with no master or no kit LEF is an error (pin_track.kit_errors).
def macro_pin_track(kit, plan_dir=None, plan=None):
    try:
        import pin_track
    except ImportError:          # a kit whose kit_preflight.py was refreshed without its new sibling: refuse, never a silent pass
        return ['pin_track.py is not staged beside kit_preflight.py: placed macro M6/M7 pin track grid NOT checked '
                '(re-stage the kit tools)']
    info = {}
    errors = pin_track.kit_errors(kit, plan_dir=plan_dir, plan=plan, info=info)
    if info.get('not_read'):
        print('KIT_PREFLIGHT ADVISORY macro_pin_track: ' + info['not_read'], flush=True)
    return errors


CLOCK_TRACK_ALLOW = 'clock_pin_track_allow.tsv'


def _routed_after(kit, files):
    """a detailed-routed database of this kit is newer than all these kit files, so it was routed with them"""
    try:
        made = max(f.stat().st_mtime for f in files)
    except (OSError, ValueError):
        return False
    return any(p.stat().st_mtime > made for p in Path(kit).glob('run/results/*/*/*/5_2_route.odb'))


CORE_STOP_DEFAULT = '0'      # OWNER 11-13: kit preflight findings are advisory.  '1' only after the owner's yes for the checks that use finding_stops


def finding_stops(kit):
    """OT_KIT_FINDING_STOP=1 (environment, else `export OT_KIT_FINDING_STOP = 1` in config.mk) makes the findings of clock_pin_track, and of pwr_precheck
    inside the kit (_pwr_from_receipts), stop the kit; the default prints them as WARN and goes on."""
    import os
    import re
    v = os.environ.get('OT_KIT_FINDING_STOP', '').strip()
    f = Path(kit)/'config.mk'
    if not v and f.is_file():
        got = re.findall(r'(?m)^\s*export\s+OT_KIT_FINDING_STOP\s*[:?]?=\s*(\S+)', f.read_text(errors='replace'))
        v = got[-1] if got else ''
    v = v or CORE_STOP_DEFAULT
    if v not in ('0', '1'):
        raise ValueError(f'OT_KIT_FINDING_STOP must be 0 or 1, not {v!r}')
    return v == '1'


def warn_or_stop(kit, name, errors, warned):
    """errors of check `name` -> the ones that stop.  Without the switch none does: each is printed as WARN and kept in `warned`."""
    if not errors or finding_stops(kit):
        return errors
    for e in errors:
        print(f'KIT_PREFLIGHT WARN {name}: {e}', flush=True)
    print(f'KIT_PREFLIGHT WARN {name}: {len(errors)} finding(s), the kit goes on; OT_KIT_FINDING_STOP=1 makes them stop it', flush=True)
    warned.extend(errors)
    return []


def clock_pin_track(kit, row):
    """COORD 12-25: a partition clock pin off its layer's track is a finding, a WARN unless finding_stops says stop.  Five M7 taps of QC sle_su_c, 16 nm off, passed bind and kit because
    kit_contract.clock_pin_geometry is only advisory; its other findings (layer, size, plan tap) stay advisory.
    Exception: KIT/clock_pin_track_allow.tsv, one row `pin x_um y_um reason`, valid for exactly that pin at exactly that place.
    row: kit_contract's result for clock_pin_geometry.  A partition kit where that check could not run has a finding too.
    Returns (errors, notes): a pin routed since it was placed gets a note, there the router and the DRC have judged it."""
    import kit_contract
    kit, info = Path(kit), row.get('info') or {}
    errors, rows = [], {}
    f = Path(kit)/CLOCK_TRACK_ALLOW
    if f.is_file():
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if not line.strip() or line.startswith('#'):
                continue
            c = line.split('\t')
            try:
                key = c[0].strip(), round(float(c[1]), 4), round(float(c[2]), 4)
                if not key[0] or not c[3].strip():
                    raise ValueError
            except (IndexError, ValueError):
                errors.append(f'{CLOCK_TRACK_ALLOW} line {i}: needs pin, x_um, y_um and a reason, tab separated')
                continue
            rows[key] = c[3].strip()
    notes, used, found = [], set(), []             # found: (text, the kit files it follows from)
    tracks = kit/'make_tracks.tcl'
    for e in info.get('off_track') or []:
        key = e['pin'], round(e['xy_um'][0], 4), round(e['xy_um'][1], 4)
        if key in rows:
            used.add(key)
            notes.append(f"{e['pin']} off the {e['layer']} track, allowed: {rows[key]}")
        else:
            found.append((f"{e['file']}: clock pin {e['pin']} at ({key[1]:g}, {key[2]:g}) is off the {e['layer']} track", [kit/e['file'], tracks]))
    found += [(f"track NOT checked: {t['why']}", [kit/t['file'], tracks]) for t in info.get('track_unread') or []]
    notes += [f'track NOT checked: {t}' for t in info.get('track_skipped') or []]
    if 'off_track' not in info:
        try:
            partition = kit_contract.partition_budget(kit) is not None
        except Exception:
            partition = True
        why = 'track NOT checked: ' + '; '.join(row.get('errors') or ['clock_pin_geometry gave no result'])
        if partition and (not row or 'could not run' in why):
            found.append((why, [*kit.glob('*.tcl'), *kit.glob('*.json')]))
        elif partition:
            notes.append(why)
    errors += [f'{CLOCK_TRACK_ALLOW}: {k[0]} at ({k[1]:g}, {k[2]:g}) matches no off-track pin, remove the row' for k in rows if k not in used]
    for text, files in found:
        if _routed_after(kit, files):
            notes.append(text + ' (already routed: not a stop)')
        else:
            errors.append(text)
    return errors, notes


def check(kit, plan_dir=None, contract=False, *, plan=None):
    kit = Path(kit).resolve()
    issues, checks = [], {}
    def run(name, fn):
        try:
            errors = fn()
        except (OSError, ValueError, KeyError, TypeError) as error:
            errors = [f'{type(error).__name__}: {error}']
        checks[name] = dict(verdict='FAIL' if errors else 'PASS', errors=errors)
        issues.extend(f'{name}: {error}' for error in errors)
    run('staged_tools', lambda: [f'missing {name}' for name in REQUIRED if not (kit/name).is_file()])
    cfg = rtl_lint.config(kit) if (kit/'config.mk').is_file() else {}
    def staged_inputs():
        errors = []
        if len(cfg.get('DESIGN_NAME', [])) != 1 or not cfg.get('VERILOG_FILES'):
            errors.append('one DESIGN_NAME and nonempty VERILOG_FILES required')
        for var in INPUT_VARS:
            for value in cfg.get(var, []):
                # ORFS platform references expand inside the admitted container;
                # all literal /work references, including hooks, must be staged.
                if value.startswith('/work/') and not (kit/value[6:]).exists():
                    errors.append(f'{var}: unstaged {value}')
                elif value.startswith('/') and not value.startswith(('/work/', '/OpenROAD-flow-scripts/')):
                    errors.append(f'{var}: host-only path {value}; stage under /work')
        for name in ('run_kit.sh', 'run_kit_kv.sh'):
            if (kit/name).is_file():
                # Parse syntax without executing the runner or any shell substitution.
                import subprocess
                result = subprocess.run(['bash', '-n', str(kit/name)], capture_output=True, text=True)
                if result.returncode:
                    errors.append(f'{name}: {result.stderr.strip()}')
        return errors
    run('staged_inputs', staged_inputs)
    run('sdc_and_ff_binding', lambda: sdc_lint.lint_kit_files(kit))
    run('retired_grt_stop', lambda: retired_grt_stop(kit))
    run('layer_reservation', lambda: layer_reservation(kit))
    run('col_view_eol', lambda: col_view_eol(kit))
    run('hook_files', lambda: hook_files(kit))
    run('rowless_hook', lambda: rowless_hook(kit))
    _hook_adv = []
    run('hook_sources', lambda: hook_sources(kit, _hook_adv))
    if _hook_adv:
        checks['hook_sources']['advisory'] = _hook_adv
    def cast_forms():
        hits = rtl_lint.yosys_cast_scan(rtl_lint._kit_sources(kit))
        return [f'{path}:{line}: {rule}: {snippet}' for path, entries in hits.items()
                for line, rule, snippet in entries]
    run('yosys_cast_forms', cast_forms)
    run('module_closure', lambda: unresolved_modules(kit))
    run('reset_tree_coherence', lambda: reset_tree_coherence(kit))
    run('plan_pins_source', lambda: plan_pins_source(kit, plan_dir))
    run('cland_band_legal_site', lambda: cland_band_sites(kit))
    run('cland_measured_need', lambda: cland_measured_need(kit))
    # R-CAP (RULES-CAP-1, RULEBOOK 11-13): projected movable cells after place resize against the 400k place budget,
    # before any allocation.  Synth count, best first: a MEASURED count of the kit's synthesized top
    # (cap_estimate.measured_synth: native_cell_count.json, cap_projection.json, run/logs/.../1_synth.json), a staged
    # cap_budget.json, or the plan's cells.py estimate (--plan-dir).  KV-RCAP-MEAS 11-13: the cap counts the soft std
    # cells of the run, never a hard core's contents, so a plan estimate of a type built from hard cores that is not
    # its own type.cells (a flat by_type / module row counts the cores: kv3_pc_v1 850,612 flat vs 227,619 measured)
    # is recorded as CORED and not judged here, as cap_estimate.plan_rows does at G0; native_cell_cap.tcl projects the
    # measured synthesized top before floorplan.  No estimate = not judged.  Only OVER fails; the record keeps the
    # projection and its basis either way.
    cap_record = {}
    def cell_budget():
        try:
            import cap_estimate
        except ImportError:        # a kit staged before R-CAP carries no cap_estimate.py
            return []
        measured = getattr(cap_estimate, 'measured_synth', None)
        if measured is not None:
            has_measured = measured(kit) is not None
        else:                      # a kit staged before KV-RCAP-MEAS
            has_measured = (kit/'native_cell_count.json').is_file()
        synth = plan = None
        if not has_measured and not (kit/'cap_budget.json').is_file() and plan_dir:
            plan = _plan_cells(kit, plan_dir)
            if plan is not None:
                synth, basis, tdoc = plan
                cored = getattr(cap_estimate, 'cored_estimate', None)
                if cored is not None and cored(tdoc, basis):
                    cap_record.update(rule='R-CAP', verdict='CORED', plan_estimate=int(synth),
                                      hard_cores=len(tdoc.get('hard_cores') or []),
                                      synth_basis=f'plan estimate (cells.py {basis})',
                                      note='flat plan estimate counts the hard cores\' contents; not judged before '
                                           'synthesis: native_cell_cap.tcl projects the measured synthesized top')
                    return []
        errors, estimate = cap_estimate.check_kit(kit, synth)
        if estimate:
            if plan is not None:
                estimate['synth_basis'] = f'plan estimate (cells.py {plan[1]})'
            cap_record.update(estimate)
        return list(errors)      # WAVE-FLOW-R2 11-17: only SPLIT-NEEDED (over the one limit, no ruling-id waiver) is an error; the projection stays info
    run('cell_budget', cell_budget)
    if cap_record:
        checks['cell_budget']['estimate'] = cap_record
    run('ring_ff', lambda: ring_ff(kit))
    run('macro_pin_track', lambda: macro_pin_track(kit, plan_dir, plan))
    # WF-1 11-14 (OWNER: delete the conservative limits; S81 leaf t17 clk_c4 at 382 um was stopped): the core tap reach is ADVISORY.  The
    # rows are reported in checks['core_tap_reach']['advisory'] (and logged); CTS and STA judge the real effect.  Never an issue.
    def core_tap_advisory():
        try:
            return core_tap_reach(kit)
        except (OSError, ValueError, KeyError, TypeError) as error:
            return [f'core_tap_reach unreadable ({type(error).__name__}: {error})']
    _ctr = core_tap_advisory()
    checks['core_tap_reach'] = dict(verdict='PASS', errors=[], advisory=_ctr)
    for _line in _ctr:
        print('KIT_PREFLIGHT ADVISORY core_tap_reach: ' + _line, flush=True)
    try:
        _mpg = macro_pg_connect(kit)
    except (OSError, ValueError, re.error) as error:
        _mpg = [f'macro_pg_connect unreadable ({type(error).__name__}: {error})']
    checks['macro_pg_connect'] = dict(verdict='PASS', errors=[], advisory=_mpg)
    for _line in _mpg:
        print('KIT_PREFLIGHT ADVISORY macro_pg_connect: ' + _line, flush=True)
    # PWR-PRECHECK 12-06: blocking static macro-power check (pg_precheck.py); the advisory macro_pg_connect above stays for its report
    _pwr_rec, _pwr_adv = {}, []
    def _pwr():
        try:
            errors, adv = pwr_precheck(kit, plan_dir, plan, _pwr_rec)
        except Exception as error:      # a checker that cannot run is NOT_RUN (reported), never a launch block
            return _pwr_adv.append(f'pg_precheck NOT_RUN ({type(error).__name__}: {str(error)[:160]})') or []
        _pwr_adv.extend(adv)
        return errors
    run('pwr_precheck', _pwr)
    checks['pwr_precheck'].update(record=_pwr_rec, advisory=_pwr_adv)
    for _line in _pwr_adv:
        print('KIT_PREFLIGHT ADVISORY pwr_precheck: ' + _line, flush=True)
    # CORE-CLK-COMP (OWNER 12-03): report-only, never an issue: cores whose balance value is zero / stale against the lib
    try:
        import core_clock_comp
        _ccc = core_clock_comp.check(kit)
        _ccl = core_clock_comp.lines(_ccc) if _ccc['flagged'] or _ccc['prects']['without_latency'] else []
    except ImportError:        # a kit staged before CORE-CLK-COMP carries no core_clock_comp.py
        _ccl = []
    except (OSError, ValueError, KeyError, TypeError, IndexError) as error:
        _ccl = [f'core_clock_comp unreadable ({type(error).__name__}: {error})']
    checks['core_clock_comp'] = dict(verdict='PASS', errors=[], advisory=_ccl)
    for _line in _ccl:
        print('KIT_PREFLIGHT ADVISORY core_clock_comp: ' + _line, flush=True)
    _nbc = no_bc_corner(kit)
    checks['no_bc_corner'] = dict(verdict='PASS', errors=[], advisory=_nbc)
    for _line in _nbc:
        print('KIT_PREFLIGHT ADVISORY no_bc_corner: ' + _line, flush=True)
    if (kit/'master_slice.json').is_file():
        def slice_check():
            import master_slice
            report = master_slice.check_kit(kit)
            return report.get('issues', [])
        run('master_slice', slice_check)
    # PREFLIGHT-2 (OWNER 10-27): the shared kit contract, one check per recent bug class (kit_contract.py)
    # Binding (fail-closed) on hard-core kits; recorded as advisory on other kits (partition tiles) unless forced.
    # OWNER 11-03 07:0x (rules are design targets, only sign-off blocks; KW-FIX-4): even when binding, only the checks
    # in kit_contract.TOOL_FAIL_CHECKS (a certain tool failure later in the flow) block; every other contract check
    # (macro_channels, clock_entry_clear, pins_canonical, ...) is reported in contract_advisory and never fails the kit.
    # PLAN-SRC-MACRO (GEN-CLASS-1 11-12, DIE-HBM-101 S00 on src_hbm_main_9446d18f5d): a TOOL_FAIL check is a certain
    # tool failure on ANY kit (place_macro on an instance the RTL does not have; Yosys re-definition), so it blocks
    # partition / tile kits too, not only core kits or --contract runs (HEAD runs preflight_args [] = no --contract).
    binding = contract or kit_contract.is_core_kit(kit)
    advisory = {}
    for name, row in kit_contract.run_all(kit, plan_dir, plan=plan).items():
        if name in kit_contract.TOOL_FAIL_CHECKS:
            checks[name] = row
            issues.extend(f'{name}: {error}' for error in row['errors'])
        else:
            advisory[name] = row
    def clock_track():
        errors, notes = clock_pin_track(kit, advisory.get('clock_pin_geometry') or {})
        for note in notes:
            print('KIT_PREFLIGHT ADVISORY clock_pin_track: ' + note, flush=True)
        return warn_or_stop(kit, 'clock_pin_track', errors, _track_warn)
    _track_warn = []
    run('clock_pin_track', clock_track)
    checks['clock_pin_track']['warnings'] = _track_warn
    geometry = {name: advisory[name]['verdict'] for name in kit_contract.MACRO_GEOMETRY_CHECKS}
    statuses = set(geometry.values())
    if 'SKIP' in statuses:
        geometry_verdict = 'SKIP'
    elif 'FAIL' in statuses:
        geometry_verdict = 'FINDINGS'
    else:
        geometry_verdict = 'PASS' if 'PASS' in statuses else 'NA'
    # MACRO-PLACE-PLAN-FIDELITY 12-15 (OWNER: report, never block): a SKIP means the geometry was NOT CHECKED, while the
    # kit verdict (blocking checks only) can still read PASS; say so in a field nobody has to infer from the verdict
    skipped = sorted(name for name, status in geometry.items() if status == 'SKIP')
    reasons = sorted({advisory[name]['info'].get('reason', '') for name in skipped})
    geometry_record = dict(verdict=geometry_verdict, checks=geometry, checked=not skipped)
    if skipped:
        geometry_record.update(not_checked=skipped, not_checked_reason='; '.join(r for r in reasons if r),
                               not_checked_short='no plan' if reasons == [kit_contract.MACRO_PLAN_UNAVAILABLE]
                               else 'see not_checked_reason')
    return dict(schema='opentallas.kit_preflight.v2', kit=str(kit), contract=list(kit_contract.CHECKS),
                contract_binding=binding, contract_advisory=advisory,
                macro_geometry=geometry_record,
                verdict='FAIL' if issues else 'PASS', verdict_scope='blocking_checks', checks=checks, issues=issues,
                deferred=['RTL elaboration/SELRANGE', 'synthesis face/fanout/port binding/LEC',
                          'placed and routed PG', 'TT setup / FF hold', 'routed LEC'])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('kit', type=Path)
    ap.add_argument('--out', type=Path)
    ap.add_argument('--plan-dir', type=Path, help='plan dir resolving freeze.json pins_file (optional)')
    ap.add_argument('--no-emit', action='store_true', help='do not write <kit>/preflight.json')
    ap.add_argument('--contract', action='store_true', help='kit contract binding on any kit (default: core kits)')
    ap.add_argument('--plan', type=Path, help='exact die plan JSON for macro geometry and launch checks')
    args = ap.parse_args(argv)
    # Keep an existing --plan-dir authoritative unless the caller names an exact --plan.
    plan = args.plan or (os.environ.get('OT_LAUNCH_PLAN') if not args.plan_dir else None)
    record = check(args.kit, args.plan_dir, args.contract, plan=plan)
    if not args.no_emit:
        # latest verdict beside freeze.json (timestamped --out receipts stay immutable)
        import tempfile
        kd = Path(record['kit'])
        with tempfile.NamedTemporaryFile('w', dir=kd, prefix='.preflight.', delete=False) as handle:
            handle.write(json.dumps(record, indent=1)+'\n')
        os.replace(handle.name, kd/'preflight.json')
    if args.out:
        # Never overwrite an existing failure/success receipt.
        with args.out.open('x') as handle:
            handle.write(json.dumps(record, indent=1)+'\n')
    geometry = record['macro_geometry']
    # A PASS line must not read as "geometry checked" when it was skipped.  The FAIL line keeps its exact form
    # ('KIT_PREFLIGHT FAIL issues N' + newline): kit_wave / ot_deathclass / autopilot classify on it.
    unchecked = (f" (macro geometry NOT CHECKED: {geometry['not_checked_short']})"
                 if record['verdict'] == 'PASS' and geometry.get('checked') is False else '')
    print('KIT_PREFLIGHT', record['verdict'], 'issues', f"{len(record['issues'])}{unchecked}")
    print('KIT_MACRO_GEOMETRY', geometry['verdict'], '(advisory)',
          ' '.join(f'{name}={status}' for name, status in geometry['checks'].items()))
    # KITDEF-PARITY (S81-OWN-SLICE 11-24, COORD, report-only r703): kit defines vs the bind's effective per-type set
    try:                                  # the kit's staged copy of this script has no kit_define_parity beside it
        import kit_define_parity
    except ImportError:
        kit_define_parity = None
    for line in (kit_define_parity.lines(args.kit) if kit_define_parity else ['SKIP KITDEF-PARITY no-module']):
        print(line)
    for issue in record['issues'][:30]:
        print('  -', issue)
    for name, row in sorted((record.get('contract_advisory') or {}).items()):
        if row.get('verdict') == 'FAIL':
            print('KIT_PREFLIGHT ADVISORY', name, (row.get('errors') or [''])[0][:200])
        elif row.get('verdict') == 'SKIP':
            print('KIT_PREFLIGHT SKIP', name, row['info']['reason'])
    # MACRO-PLACE-PLAN-FIDELITY 12-15: report-only plan rows (never an issue), one summary line each when they fire
    fid = (record.get('contract_advisory') or {}).get('plan_fidelity') or {}
    if fid.get('verdict') == 'FAIL':
        fi = fid.get('info') or {}
        print('KIT_PLAN_FIDELITY STALE (report-only)', f"off_plan={fi.get('off_plan', 0)}/{fi.get('compared', 0)}",
              f"max_off_um={fi.get('max_off_um', 0)}",
              f"macro_place_newer_s={fi.get('macro_place_newer_than_kit_plan_s')}", 'plan=' + str(fi.get('plan')))
    frame = (record.get('contract_advisory') or {}).get('plan_frame') or {}
    if frame.get('verdict') == 'FAIL':
        print('KIT_PLAN_FRAME MISMATCH (report-only)', (frame.get('errors') or [''])[0])
    # RELAY-ORIENT (S81-STAGE-SEAT 11-25, COORD; default on, OT_RELAY_ORIENT=0 off): relay / exit-relay seats oriented by their
    # outgoing hop in macro_place.tcl before macro placement (relay_orient.py); a kit without a seats json is SKIP
    try:
        import kit_relay_orient
        print(kit_relay_orient.apply(args.kit)[1])
    except ImportError:
        print('SKIP RELAY-ORIENT no-module')
    # FP-CONVERGE-S81 (FABLE-RC-S81): LAUNCH-SCOPE + FT-SITE-LEGAL, report-only; they fail the kit only with OT_LAUNCH_GATES_BLOCK=1
    try:
        import launch_gates
    except ImportError:
        launch_gates = None
    gate_lines = launch_gates.lines(args.kit, args.plan) if launch_gates else ['SKIP LAUNCH-GATES no-module']
    # FP-CONVERGE-S81 (COORD FLOW-0930 S-08): SEAT-ORIENT from the PLAN (no kit seats needed), guarded import, report-only like the rest
    try:
        import seat_resite
        gate_lines = list(gate_lines) + seat_resite.orient_lines(args.kit, args.plan)
    except ImportError:
        pass
    for line in gate_lines:
        print(line)
    if launch_gates and launch_gates.blocking() and any(x.startswith('WARN') for x in gate_lines):
        return 1
    if launch_gates and launch_gates.bits_blocking() and any('ADV-BITS-OVER-CYCLE' in x for x in gate_lines):
        return 1
    return int(record['verdict'] != 'PASS')


if __name__ == '__main__':
    raise SystemExit(main())
