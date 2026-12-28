"""Fail-closed lint of a generated partition-kit SDC (CP1-R10, COORD 10-24: past CP1 failures were tool bugs found late).

    python3 tools/die_plan/sdc_lint.py KITDIR [--liberty LIB ...]          # exit 1 on any error

Checks (every one is an ERROR; gen_phys.write_type_kit raises on them, run_kit.sh re-runs it against the image's
liberty files before synthesis):
  units      the liberty time_unit equals gen_phys.LIB_TIME_UNIT_PS (the 10-23 KV-P3b bug: ns values against a ps
             library = a 0.833-ps clock) and every create_clock period x unit = the plan period.
  clocks     every clock referenced (-clock X, get_clocks X) is created; every clock tap port is a create_clock source;
             only tap ports are clock sources; one virtual IO clock whose source latency = the TT-bound insertion (FF-bound value in sdc_lint.json).
  ports      every non-clock input has a max AND a min input delay, every output a max AND a min output delay
             (set_*_delay with neither -max nor -min sets both); no delay on a clock port.
  hold       hold uncertainty on every clock; min input delay <= -insertion_tol (seam-hold padding, CP1 r9);
             min output delay <= 0 (a positive min output delay waives the sender's hold check).
  uncertainty  the sign-off clock uncertainty policy on every clock (margin_policy(): OWNER 12.24b/c nominal = setup 0 /
             hold 25 ps; legacy A/B switch OT_MARGIN_POLICY=legacy = the old AGENTS.md 60 / 25 ps); inter-clock overrides
             only on the seam pair (vclk -> clk, clk -> vclk), and per kind the two halves add up to exactly the full
             value (once per seam).
  relaxation every period = the plan period, no -waveform; max delays >= the declared IO budgets; and no exception
             command at all (set_false_path, set_multicycle_path, set_max_delay, set_min_delay, set_disable_timing,
             set_clock_groups, set_case_analysis, ... : any command outside the generator's vocabulary is an error).
             Exception (OWNER 10-25 option B): set_false_path -from [get_ports {...}] on declared ID straps
             (lint(straps=...) / sdc_lint.json "straps" / kit straps.json, strap_* inputs) -- required on every declared strap, refused on any other port.
             The owner reset rule also permits exactly the two unique whole-die asynchronous root RESETN pins;
             root_async_reset context is generated from the wavefront plan, never from a signal-name match.
  ft         (COORD 10-26 12:55, 12.2a1) ports in the kit's ft declaration (ft_ports.json, sha256-checked) are
             DIE-TIMED feed-throughs: no input/output delay, load or driving cell on them (all_inputs / all_outputs
             select them in the built core, so the SDC must name core IO explicitly), never a clock source; every
             declared arc must exist in the kit interface model ft_interface.json.  No new exception: set_false_path
             stays banned; an undeclared port is core IO (delays required) or does not resolve.
  landing    (COORD 10-27 RULING S81-KITS-1, landing_contract.py c467e5cea) a type with a plan clock.landing_contract
             may carry exactly these three forms, nothing wider:
             - `set V [remove_from_collection A B]` (B a subset of A, same object kind; V defined before use);
             - `create_generated_clock -name N -master_clock M -source [get_ports S] -divide_by 1 [get_ports P]` on
               each declared forwarded-clock output P (lint(forwarded_clock_outputs=...)), M a real tap clock with
               source port S; no other generated-clock option; P carries no IO delay and N is referenced by no IO
               delay or exception (it times no path inside the partition, so it needs no uncertainty);
             - `set_max_delay -ignore_clock_latency W` / `set_min_delay -ignore_clock_latency 0`
               `-from [get_clocks A] -to [get_clocks B]` between each declared landed receive clock
               (lint(landed_clock_inputs=...)) and a real tap clock, both directions, W = period/2 - setup
               uncertainty (the meso-ring phase window, held HERE at the legacy 60 ps:
               LANDING_WINDOW_SETUP_PS); every landed clock needs all four.
  pad cdc    (COORD 10-31 ruling (3), pad_clock.py opt-in) an input pad clock the plan declares "cdc": "synchronized"
             (lint(pad_clock_cdc={port: period_ps}), a subset of pad_clock_inputs) carries exactly, against EVERY other
             defined clock B (create_clock / create_generated_clock, virtual included), both directions:
             `set_max_delay -ignore_clock_latency T -from [get_clocks A] -to [get_clocks B]` (T = the pad period;
             a pad-to-pad pair may carry either declared pad's period) and
             `set_false_path -hold -from [get_clocks A] -to [get_clocks B]`.  set_clock_groups stays forbidden (OpenSTA
             drops the max delay under it); any exception on an undeclared pad clock stays forbidden.
"""
import math
import os
import argparse
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

ALLOWED = {"create_clock", "set_clock_latency", "set_clock_uncertainty", "set_input_delay", "set_output_delay",
           "set_load", "set_driving_cell", "set"}
UNIT_PS = {"1ps": 1.0, "1ns": 1000.0, "10ps": 10.0, "100ps": 100.0, "1fs": 0.001}
EPS = 1e-3
# Sign-off clock uncertainty policy, held HERE and not read from the generator under test (kit generators, signoff.py
# and die_sta.py read it from here; kits ship this file standalone, so it imports nothing of the repo).
# OWNER 12.24b (2026-10-31 00:56) as finalised by OWNER 12.24c (binding, all dies, die AND core sign-off): REMOVE the
# 60 ps core clock SETUP uncertainty -> 0.  The HOLD side is NOT changed: the 25 ps hold uncertainty stays (a separate
# constant, NOMINAL_UNC_HOLD_PS, so setup and hold move independently), and so do the kit hold-repair margins.
# Kept: setup/hold >= 0 at TT setup / FF hold, slew / cap, DRC, LEC, routed arrivals, the 833 ps period.
# The old AGENTS.md 2026-09-30 setup 60 ps stays reachable for A/B / margin reports only: env OT_MARGIN_POLICY=legacy
# (signoff.py run --margin-policy legacy).
MARGIN_POLICY_ENV = "OT_MARGIN_POLICY"
MARGIN_POLICIES = ("nominal", "legacy")
MARGIN_POLICY_DEFAULT = "nominal"
MARGIN_POLICY_RULE = "OWNER 12.24b/c 2026-10-31: nominal setup (setup clock uncertainty 0, hold 25 kept; legacy setup 60 = A/B only)"
NOMINAL_UNC_SETUP_PS = 0.0     # OWNER 12.24b (a) / 12.24c
NOMINAL_UNC_HOLD_PS = 25.0     # OWNER 12.24c: hold side unchanged (separate constant)
LEGACY_UNC_SETUP_PS, LEGACY_UNC_HOLD_PS = 60.0, 25.0   # AGENTS.md 2026-09-30 / 10-24 policy (A/B switch only)


def margin_policy(policy=None):
    """'nominal' (default, OWNER 12.24b/c) or 'legacy' (setup 60, A/B / margin report only): explicit argument > env OT_MARGIN_POLICY > default."""
    v = policy or os.environ.get(MARGIN_POLICY_ENV) or MARGIN_POLICY_DEFAULT
    if v not in MARGIN_POLICIES:
        raise ValueError(f"{MARGIN_POLICY_ENV}: '{v}' not in {MARGIN_POLICIES}")
    return v


def policy_uncertainty(policy=None):
    """(setup_ps, hold_ps) clock uncertainty of the sign-off policy (read at call time, so the env switch applies)."""
    if margin_policy(policy) == "legacy":
        return LEGACY_UNC_SETUP_PS, LEGACY_UNC_HOLD_PS
    return NOMINAL_UNC_SETUP_PS, NOMINAL_UNC_HOLD_PS


# Landed-crossing phase window W = T/2 - LANDING_WINDOW_SETUP_PS (landing_contract.py meso ring law).  COORD 10-31
# (OWNER 12.24c follow-up): the 60 ps is dropped, the window is the full half-period (legacy policy keeps 60 for A/B).
LANDING_WINDOW_SETUP_PS = 0.0
LEGACY_LANDING_WINDOW_SETUP_PS = LEGACY_UNC_SETUP_PS


def landing_window_setup_ps(policy=None):
    return LEGACY_LANDING_WINDOW_SETUP_PS if margin_policy(policy) == "legacy" else LANDING_WINDOW_SETUP_PS


# import-time snapshot for older readers (die core generators); new code calls policy_uncertainty()
POLICY_SETUP_PS, POLICY_HOLD_PS = policy_uncertainty()
# seam hold contract floor (die tap skew bound 20 ps + routed-RCX error 5 ps, gen_phys.SEAM_HOLD_MIN_PS), held HERE:
# kits ship this linter without gen_phys.py (CLOCK-KV-R3 canary e444b9df7: ModuleNotFoundError gen_phys at sdc_lint).
# test_sdc_lint.py asserts it equals the generator constant.
SEAM_HOLD_MIN_PS = 25.0

# Standalone kits copy this linter without gen_phys.py; the allowed policy is independent of the generator.
ROOT_RESET_FALSE_PATH = (
    r"set_false_path -from [get_ports {arst_n}] -to "
    r"[get_pins -hierarchical -regexp {^u_rst_root[./]p\[[01]\]\$_DFF_PN0_/RESETN$}]"
)


class SdcLintError(Exception):
    pass


def liberty_time_unit_ps(path):
    """time_unit of a liberty file (.lib or .lib.gz) in ps."""
    op = gzip.open if str(path).endswith(".gz") else open
    with op(path, "rt", errors="replace") as f:
        for i, ln in enumerate(f):
            m = re.search(r'time_unit\s*:\s*"?\s*([0-9.]+\s*[munpf]?s)\s*"?', ln)
            if m:
                u = m.group(1).replace(" ", "")
                if u not in UNIT_PS:
                    raise SdcLintError(f"{path}: unknown time_unit {u}")
                return UNIT_PS[u]
            if i > 2000:
                break
    raise SdcLintError(f"{path}: no time_unit in the header")


# ---- 12.2a1 declared pushdown feed-through ports (COORD 10-26 12:55 ruling QC-SU-BTAB ASK) --------------------------
# Kept here (not in ft_ports.py) because kits / the sign-off bundle copy this linter standalone.
FT_SCHEMA = "opentallas.ft_ports.v1"
FT_MODEL_SCHEMA = "opentallas.ft_interface_model.v1"
FT_KINDS = ("clock", "reset")


def ft_digest(ports, arcs):
    body = dict(ports=sorted(ports, key=lambda p: p["name"]), arcs=sorted(arcs, key=lambda a: (a["source"], a["sink"])))
    return hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def ft_verify(decl):
    """-> [errors] for a loaded declaration (schema, hash, ports == arc ends)."""
    err = []
    if not isinstance(decl, dict) or decl.get("schema") != FT_SCHEMA:
        return [f"ft declaration schema != {FT_SCHEMA}"]
    P, A = decl.get("ports") or [], decl.get("arcs") or []
    if ft_digest(P, A) != decl.get("sha256"):
        err.append("ft declaration sha256 does not match its port/arc list (edited or stale)")
    names = {p.get("name") for p in P}
    ends = {a.get(k) for a in A for k in ("source", "sink")}
    if names != ends:
        err.append(f"ft ports without a declared arc / arc ends not declared: {sorted(names ^ ends)}")
    d = {p.get("name"): p.get("direction") for p in P}
    for a in A:
        if a.get("kind") not in FT_KINDS:
            err.append(f"ft arc {a.get('source')}->{a.get('sink')}: kind {a.get('kind')!r}")
        if d.get(a.get("source")) != "INPUT" or d.get(a.get("sink")) != "OUTPUT":
            err.append(f"ft arc {a.get('source')}->{a.get('sink')}: direction")
    return err


def ft_model_errors(decl, model, require_characterised=False):
    """the interface model must carry every declared arc (same kind), for this declaration hash."""
    if not isinstance(model, dict) or model.get("schema") != FT_MODEL_SCHEMA:
        return ["ft interface model missing or wrong schema (kit fails: arc must exist in the interface model)"]
    err = []
    if model.get("ft_sha256") != decl.get("sha256"):
        err.append("ft interface model is for a different ft declaration (sha256)")
    have = {(a.get("source"), a.get("sink")): a for a in model.get("arcs") or []}
    for a in decl.get("arcs") or []:
        m = have.get((a["source"], a["sink"]))
        if m is None:
            err.append(f"ft arc {a['source']}->{a['sink']} missing from the interface model")
            continue
        if m.get("kind") != a["kind"]:
            err.append(f"ft arc {a['source']}->{a['sink']}: model kind {m.get('kind')} != declared {a['kind']}")
        if require_characterised:
            for c in ("tt_ps", "ff_ps"):
                v = m.get(c)
                if not isinstance(v, dict) or not all(isinstance(v.get(k), (int, float)) and v[k] >= 0
                                                       for k in ("min", "max")):
                    err.append(f"ft arc {a['source']}->{a['sink']}: {c} not characterised")
    extra = set(have) - {(a["source"], a["sink"]) for a in decl.get("arcs") or []}
    if extra:
        err.append(f"ft interface model has undeclared arcs {sorted(extra)}")
    return err


# ---- a tiny evaluator for the generator's SDC subset --------------------------------------------------------------
def _split_cmds(text):
    """logical command lines (comments dropped, backslash continuations joined)."""
    out, cur = [], ""
    for ln in text.splitlines():
        s = ln.strip()
        if not cur and (not s or s.startswith("#")):
            continue
        if s.endswith("\\"):
            cur += s[:-1] + " "
            continue
        cur += s
        out.append(cur.strip())
        cur = ""
    if cur.strip():
        out.append(cur.strip())
    return out


def _words(s):
    """Tcl-ish words: [..] and {..} kept whole (nested)."""
    w, i, n = [], 0, len(s)
    while i < n:
        if s[i].isspace():
            i += 1
            continue
        if s[i] in "[{":
            op, cl = s[i], "]" if s[i] == "[" else "}"
            d, j = 0, i
            while j < n:
                if s[j] == op:
                    d += 1
                elif s[j] == cl:
                    d -= 1
                    if d == 0:
                        break
                j += 1
            if d:
                raise SdcLintError(f"unbalanced {op} in: {s}")
            w.append(s[i:j + 1])
            i = j + 1
        else:
            j = i
            while j < n and not s[j].isspace():
                j += 1
            w.append(s[i:j])
            i = j
    return w


class Ctx:
    def __init__(self, inputs, outputs, clock_ports, ft_in=(), ft_out=(), clock_out=()):
        self.inputs, self.outputs, self.clock_ports = list(inputs), list(outputs), list(clock_ports)
        # declared 12.2a1 ft ports exist in the built core: all_inputs / all_outputs select them too
        self.ft_in, self.ft_out = list(ft_in), list(ft_out)
        # declared forwarded-clock outputs (landing exports) are real output ports: all_outputs selects them too
        self.clock_out = list(clock_out)
        self.allp = self.inputs + self.outputs + self.clock_ports + self.ft_in + self.ft_out + self.clock_out
        self.port_exact = {}
        for port in self.allp:
            self.port_exact.setdefault(port, []).append(port)
        self.vars = {}
        self.clocks = {}
        self.gclocks = {}             # generated clock -> [target port]


BITSEL = re.compile(r"^(.+)\[(\d+)\]$")


def _glob_ports(ctx, pats):
    r = []
    for p in pats:
        m = BITSEL.match(p)
        if m and m.group(1) in ctx.port_exact:
            # CLOCK-KV-R21 (hold_demand die_sta): one bit of a declared bus port -> the bus port
            r.append(m.group(1))
            continue
        base = re.sub(r"\[\*\]$", "", p)
        # A scalarized native child has thousands of literal pin names. Preserve
        # wildcard ordering/duplicate semantics, without scanning every port for
        # each literal selector (quadratic in the pin count).
        hit = (ctx.port_exact.get(base, []) if "*" not in base else
               [q for q in ctx.allp if q == base or re.fullmatch(re.escape(base).replace(r"\*", ".*"), q)])
        if not hit:
            raise SdcLintError(f"get_ports {p}: matches no port")
        r += hit
    return r


def _eval_obj(ctx, w):
    """-> ('ports', [names]) | ('clocks', [names])."""
    if w.startswith("$"):
        v = w[1:]
        if v not in ctx.vars:
            raise SdcLintError(f"undefined variable {w}")
        return ctx.vars[v]
    if w.startswith("{"):
        return ("ports", _glob_ports(ctx, w[1:-1].split()))
    if not w.startswith("["):
        return ("ports", _glob_ports(ctx, [w]))
    a = _words(w[1:-1])
    c = a[0]
    if c == "all_inputs":
        if a[1:] == ["-no_clocks"]:
            return ("ports", ctx.inputs + ctx.ft_in)
        if len(a) != 1:
            raise SdcLintError(f"unsupported all_inputs options: {w}")
        return ("ports", ctx.inputs + ctx.clock_ports + ctx.ft_in)
    if c == "all_outputs":
        return ("ports", ctx.outputs + ctx.ft_out + ctx.clock_out)
    if c == "all_clocks":
        return ("clocks", list(ctx.clocks) + list(ctx.gclocks))
    if c == "list" and len(a) > 1:
        # write_sdc spells a multi-port clock source '[list [get_ports {a}] [get_ports {b}] ..]': the union, one kind only
        parts = [_eval_obj(ctx, x) for x in a[1:]]
        kinds = {k for k, _ in parts}
        if len(kinds) != 1:
            raise SdcLintError(f"list mixes object kinds: {w[:120]}")
        out_, seen_ = [], set()
        for _k, names in parts:
            for n_ in names:
                if n_ not in seen_:
                    seen_.add(n_)
                    out_.append(n_)
        return (kinds.pop(), out_)
    if c == "get_ports":
        pats = []
        for x in a[1:]:
            pats += x[1:-1].split() if x.startswith("{") else [x]
        return ("ports", _glob_ports(ctx, pats))
    if c == "get_clocks":
        names = []
        for x in a[1:]:
            names += x[1:-1].split() if x.startswith("{") else [x]
        for nm in names:
            if nm not in ctx.clocks and nm not in ctx.gclocks:
                raise SdcLintError(f"get_clocks {nm}: clock not defined")
        return ("clocks", names)
    if c == "remove_from_collection":
        # landing contract form: [remove_from_collection A B], B a subset of A of the same kind (no options)
        if len(a) != 3 or any(_isopt(x) for x in a[1:]):
            raise SdcLintError(f"unsupported remove_from_collection: {w}")
        ka, la = _eval_obj(ctx, a[1])
        kb, lb = _eval_obj(ctx, a[2])
        if ka != kb:
            raise SdcLintError(f"remove_from_collection of {kb} from {ka}: {w}")
        miss = [x for x in lb if x not in la]
        if miss:
            raise SdcLintError(f"remove_from_collection removes objects not in the collection {miss}: {w}")
        return (ka, [x for x in la if x not in lb])
    if c == "lsearch":
        fl = [x for x in a[1:] if x.startswith("-")]
        rest = [x for x in a[1:] if not x.startswith("-")]
        if set(fl) - {"-inline", "-all", "-not", "-regexp", "-exact"} or "-not" not in fl or len(rest) != 2:
            raise SdcLintError(f"unsupported lsearch: {w}")
        kind, lst = _eval_obj(ctx, rest[0])
        pat = rest[1]
        if "-regexp" in fl:
            raise SdcLintError("regexp on port objects cannot filter names in OpenSTA; use all_inputs -no_clocks")
        _, ex = _eval_obj(ctx, pat)
        return (kind, [p for p in lst if p not in ex])
    raise SdcLintError(f"unsupported expression {w}")


def _isopt(x):
    """an option word (-max), not a negative number (-40.0)."""
    return x.startswith("-") and not re.fullmatch(r"-[0-9.]+(e-?[0-9]+)?", x)


def _num(x, what):
    try:
        return float(x)
    except ValueError:
        raise SdcLintError(f"{what}: not a number: {x}")


def hard_clock_source_sdc(row, port=None):
    """The only permitted SDC form for a declared related macro source.  port: the database name of the source port when it is a one-bit
    vector (sdc_bit0 writes 'ck[0]'); default = the declared name."""
    src = row['source_port']
    return (f"create_generated_clock -name {row['name']} -master_clock {src} -source [get_ports {{{port or src}}}] "
            f"-multiply_by {row['multiply_by']} [get_pins {{{row['instance']}/{row['pin']}}}]")


def root_s2_async_block(port, root, stem=None):
    """An unbound whole-die S2 root can use either native final-register name.  The root sits at the top or, in a bound type with a wrapper, below
    u_bound (12-25, slw_sc_v1 4fe56771b3d7: u_bound.u_rst_root, and the block written before stopped every timing run); one root in all, or it stops."""
    stem = rf"^(u_bound[./])?{root}[./]" if stem is None else stem
    first = stem + r"p\[0\]\$_DFF_PN0_/RESETN$"
    final = stem + r"(p\[1\]|sync_rst_n)\$_DFF_PN0_/RESETN$"
    return "\n".join((
        f"set ot_root_cdc_in [get_ports {{{port}}}]",
        f"set ot_root_cdc_first [get_pins -hierarchical -regexp {{{first}}}]",
        f"set ot_root_cdc_final [get_pins -hierarchical -regexp {{{final}}}]",
        "if {[llength $ot_root_cdc_in] != 1 || [llength $ot_root_cdc_first] != 1 || "
        f"[llength $ot_root_cdc_final] != 1}} {{error \"{port} must match one input and both {root} RESETN pins\"}}",
        "set_false_path -from $ot_root_cdc_in -to [concat $ot_root_cdc_first $ot_root_cdc_final]",
        "unset ot_root_cdc_in ot_root_cdc_first ot_root_cdc_final",
    ))


def _port_tokens(ctx, obj, resolved):
    """the individual port names an IO-delay object names (bit names kept: 'f_c[1]' and 'f_c[2]' are two), whatever its spelling:
    [get_ports {a b}] / [get_ports a] / [list [get_ports ..] ..]; any other object (all_inputs ..) -> its resolved names"""
    o = obj.strip()
    if o.startswith("[list "):
        out = []
        for x in _words(o[1:-1])[1:]:
            out += _port_tokens(ctx, x, resolved)
        return out
    if o.startswith("[get_ports"):
        out = []
        for x in _words(o[1:-1])[1:]:
            out += x[1:-1].split() if x.startswith("{") else [x]
        return out
    if o.startswith("{"):
        return o[1:-1].split()
    return list(resolved) if o.startswith("[") else [o]


def lint(text, *, period_ps, insertion_ps, insertion_tol_ps, clock_ports, inputs, outputs,
         unc_setup_ps=None, unc_hold_ps=None, time_unit_ps=1.0, liberty_unit_ps=None,
         io_floor_ps=None, port_latency_ps=None, port_period_mult=None, insertion_ff_ps=None, straps=None, insertion_ps_source=None, seam_hold_source=None, fwd_ring_source=None,
         hold_in_min_ps=None, hold_out_min_ps=None, seam_hold_ps=None, hold_in_min_ports_ps=None, hold_out_min_applied_ps=None, hold_out_min_source=None, kit_context_source=None, kit_context_absent=None, kit_context_not_copied=None, forwarded_clock_split=None,
         reset_pad_pins=None, root_async_reset=False, ft_ports=None, ft_interface=None,
         ft_require_characterised=False, tap_window_ps=None, forwarded_clock_outputs=None, ring_clock_ports=None,
         landed_clock_inputs=None, edge_clock_latency_ps=None, pad_clock_inputs=None, pad_clock_outputs=None,
         pad_clock_cdc=None, edge_clock_cdc=None, pad_clock_data_inputs=None, pad_clock_data_outputs=None, root_reset_hier=None, tap_window_port_ps=None, tap_window_in_ps=None, tap_offset_ps=None, source_sync_inputs=None, hard_clock_sources=None,
         root_async_start=False, const_false_path_pins=None, mcp_lines=None, design_name=None, written_sdc=False):
    """lint an SDC.  inputs / outputs: non-clock port (bus) names; clock_ports: the tap ports.  io_floor_ps
    {port: (min_max_delay_ps)}: the declared IO budget per port (max delay must not be below it).  port_latency_ps
    {tap port: ps}: the plan's CP2 early core taps (source latency = -early on exactly those ports).
    hold_in_min_ps / hold_out_min_ps / seam_hold_ps: the plan's opt-in seam hold contract (gen_phys.seam_hold); seam_hold_source / fwd_ring_source: text, where a
    kitless context took seam_hold_ps / the forwarded-ring tags from (not read);
    absent = legacy (min input <= -insertion_tol, min output <= 0).  hold_in_min_ports_ps {input port: ps}: IO-HOLD
    option A per-port min input delay limits (gen_phys.input_hold_min: the sender's guaranteed output-min) replacing
    the contract limit on exactly those ports.  ft_ports: the kit's 12.2a1 ft declaration (ft_ports.json: ports + arcs +
    sha256): exactly those ports are die-timed -- no IO delay / load / driving cell on them, never a clock source; any
    other port is core IO as before.  ft_interface: the kit interface model (ft_interface.json), which must carry
    every declared arc (characterised when ft_require_characterised).
    tap_window_ps: the plan's per-tap latency window W (gen_phys
    .tap_window_ps, COORD 11:24): every non-core clock port then carries source -early -W / -late 0, input max delays
    may sit W below their IO budget and output min delays W above the contract limit (the exact IO shift of the
    early tap); without it no -early / -late source latency is allowed.
    tap_window_port_ps {clock port: D_p} / tap_window_in_ps (KW-FIX-4-SDC, gen_phys.tap_window_port_table): measured
    per-port windows; each window port then carries -early -D_p (core taps -(own + D_p)), input max delays may sit
    tap_window_in_ps (the largest D_p) below their budget and output min delays tap_window_ps (the smallest) above.
    forwarded_clock_outputs / landed_clock_inputs: the plan clock.landing_contract export (clock out) and receive
    (clock in) ports (see the 'landing' check above); without them the three landing forms stay forbidden.
    edge_clock_latency_ps {edge clock: (early, late) ps}: the plan clock.edge_clocks[].source_latency_ps TT arrival of a
    source-forwarded edge clock (gen_phys.edge_clock_latency): exactly those clocks carry set_clock_latency -source
    -early / -late on [get_clocks X] with those values; without it no real clock carries a source latency.
    unc_setup_ps / unc_hold_ps: the full clock uncertainty the SDC must carry; None = policy_uncertainty() (OWNER
    12.24b/c nominal 0 / 25, legacy 60 / 25 with OT_MARGIN_POLICY=legacy).
    -> [errors]"""
    # Lower only the exact OpenSTA-compatible collection filter we emit.
    # Its foreach/lsearch semantics are set subtraction; arbitrary Tcl remains
    # unsupported and fail-closed. No synthetic command is written to the SDC.
    native_filter = ('set pad_seam_inputs {}\n'
                     'foreach pad_input $non_clk_in {\n'
                     '  if {[lsearch -exact $pad_native_inputs $pad_input] < 0} {lappend pad_seam_inputs $pad_input}\n'
                     '}\n')
    text = text.replace(native_filter,
                        'set pad_seam_inputs [remove_from_collection $non_clk_in $pad_native_inputs]\n')
    err = []
    root_exception = ROOT_RESET_FALSE_PATH
    if root_reset_hier is not None:
        if not root_async_reset or not re.fullmatch(r"(?:[A-Za-z_]\w*\.)*u_rst_root", root_reset_hier):
            err.append("reset: explicit native root path requires a positive exact root hierarchy")
        else:
            prefix = "[./]".join(re.escape(x) for x in root_reset_hier.split("."))
            root_exception = (r"set_false_path -from [get_ports {arst_n}] -to "
                              r"[get_pins -hierarchical -regexp {^" + prefix + r"[./]p\[[01]\]\$_DFF_PN0_/RESETN$}]")
    if root_async_start:
        if not root_async_reset or root_reset_hier is not None:
            err.append("root START: requires an unbound whole-die asynchronous reset root")
        else:
            # Lower only the two exact emitted blocks for independent static lint.
            # The actual SDC checks the native first/final pins at read time.
            for port, name, replacement in (
                ("arst_n", "u_rst_root", root_exception),
                ("start_i", "u_run_root", ""),
            ):
                block = root_s2_async_block(port, name)
                count = text.count(block)
                if not count:                          # a kit written before 12-25: the same block without the wrapper level
                    block = root_s2_async_block(port, name, rf"^{name}[./]")
                    count = text.count(block)
                if count != 1:
                    err.append(f"root CDC: expected exactly one guarded {port} exception; found {count}")
                else:
                    text = text.replace(block, replacement, 1)
    pol_s, pol_h = policy_uncertainty()
    unc_setup_ps = pol_s if unc_setup_ps is None else unc_setup_ps
    unc_hold_ps = pol_h if unc_hold_ps is None else unc_hold_ps
    u = time_unit_ps
    in_lim = -float(insertion_tol_ps) if hold_in_min_ps is None else float(hold_in_min_ps)
    out_lim = 0.0 if hold_out_min_ps is None else float(hold_out_min_ps)
    if out_lim > EPS:
        err.append(f"hold: contract min output delay {out_lim:g} ps > 0 (sender hold check waived)")
    if hold_in_min_ps is not None or hold_out_min_ps is not None:
        if seam_hold_ps is None or abs((-out_lim - in_lim) - float(seam_hold_ps)) > EPS \
                or float(seam_hold_ps) < SEAM_HOLD_MIN_PS - EPS:
            err.append(f"hold: seam hold contract sender {-out_lim:g} + receiver {-in_lim:g} ps != seam "
                       f"{seam_hold_ps} ps or below {SEAM_HOLD_MIN_PS:g} ps")
    # FLOW 10-25 (ruling 9.7 / 5e): the SDC vclk carries the TT-bound insertion; the FF-bound one (FF-only flow steps,
    # vclk_corner.tcl) must be a positive insertion not above TT
    if insertion_ff_ps is not None and not (0 < float(insertion_ff_ps) <= float(insertion_ps) + EPS):
        err.append(f"clocks: bound FF insertion {insertion_ff_ps} ps not in (0, TT {insertion_ps:g}]")
    if liberty_unit_ps is not None and abs(liberty_unit_ps - u) > EPS:
        err.append(f"units: liberty time_unit {liberty_unit_ps:g} ps but the SDC is written in {u:g} ps units")
    ft_in, ft_out = [], []
    if ft_ports is not None:
        err += [f"ft: {e}" for e in ft_verify(ft_ports)]
        for p_ in ft_ports.get("ports") or []:
            (ft_in if p_.get("direction") == "INPUT" else ft_out).append(p_.get("name"))
        clash = set(ft_in + ft_out) & set(list(inputs) + list(outputs) + list(clock_ports))
        if clash:
            err.append(f"ft: declared ft ports also listed as core IO / clock ports {sorted(clash)}")
        err += [f"ft: {e}" for e in ft_model_errors(ft_ports, ft_interface, ft_require_characterised)]
    elif ft_interface is not None:
        err.append("ft: interface model ft arcs without an ft declaration")
    fwd_l, land_l = list(forwarded_clock_outputs or []), list(landed_clock_inputs or [])
    for x in land_l:
        if x not in clock_ports:
            err.append(f"landing: landed clock input {x} is not a clock tap port")
    clash = set(fwd_l) & set(list(inputs) + list(outputs) + list(clock_ports))
    if clash:
        err.append(f"landing: forwarded clock outputs also listed as data / clock ports {sorted(clash)}")
    pad_in, pad_out = dict(pad_clock_inputs or {}), dict(pad_clock_outputs or {})
    if set(pad_in) - set(clock_ports) or set(pad_out) & set(list(inputs) + list(outputs) + list(clock_ports) + fwd_l):
        err.append('pad_clock: clock pads conflict with declared data/clock roles')
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v <= 0 for v in pad_in.values()):
        err.append('pad_clock: explicit positive finite input period required')
    for name, spec in pad_out.items():
        if not isinstance(spec, dict) or spec.get('source_clock_port') not in clock_ports:
            err.append(f'pad_clock: {name} needs an actual source clock port')
        per_ = spec.get('period_ps') if isinstance(spec, dict) else None
        if isinstance(per_, bool) or not isinstance(per_, (int, float)) or not math.isfinite(per_) or per_ <= 0:
            err.append(f'pad_clock: {name} needs an explicit positive finite output period')
    pad_cdc = dict(pad_clock_cdc or {})
    for name, per_ in pad_cdc.items():
        if name not in pad_in or isinstance(per_, bool) or not isinstance(per_, (int, float)) \
                or abs(float(per_) - float(pad_in[name])) > EPS:
            err.append(f'pad_clock: cdc-declared {name} is not an input pad clock of the same period')
    if any(e.startswith('pad_clock:') for e in err):
        return err
    export_l = fwd_l + list(pad_out)
    ctx = Ctx(inputs, outputs, clock_ports, ft_in, ft_out, export_l)
    gen_src = {}                      # forwarded output port -> generated clock
    land_ex = {}                      # (max|min, from, to) -> ps : landed-crossing delay exceptions
    ring_fo_seen = []                 # DIE-QC-97: set_max_fanout commands seen (at most one)
    land_window = float(period_ps) / 2 - landing_window_setup_ps()
    pad_env = set()
    ft_env = set()                    # ft ports reached by set_load / set_driving_cell
    clk_src = {}                      # port -> clock
    clk_tok = {}            # clock -> the port names of its create_clock as written
    latency = {}                      # clock -> source latency (ps)
    port_lat = {}                     # clock port -> source latency (ps) (CP2 early core taps)
    port_win = {}                     # clock port -> {"early"|"late": ps} (plan clock.tap_window)
    clk_win = {}                      # edge clock -> {"early"|"late": ps} (plan edge_clocks[].source_latency_ps)
    tw = float(tap_window_ps or 0.0)
    tw_ports = {k: float(v) for k, v in (tap_window_port_ps or {}).items()}
    tw_in = tw if tap_window_in_ps is None else float(tap_window_in_ps)
    win_on = bool(tw) or bool(tw_ports)
    to_ = {k: (float(v[0]), float(v[1])) for k, v in (tap_offset_ps or {}).items()}   # R-CLOCK-7 plan clock.tap_offset: port -> TT (early, late) = (o - u, o + u)
    unc = {}                          # (kind, from, to) -> ps ; from/to None = global
    edge_unc = {}                     # written_sdc: (kind, from, to, from_edge, to_edge) -> ps
    add_seen = set()                  # written_sdc: (command, object text, clock, side) of every -add_delay line
    propagated = set()                # written_sdc: clocks the flow marked propagated (recorded, not judged)
    clk_names = set()
    bit_max = {}                      # "port[bit]" -> (clk, ps): the last max input delay given for one bit
    idly = {p: {} for p in ctx.allp}  # port -> {"max": (clk, ps), "min": ...}
    odly = {p: {} for p in ctx.allp}
    refs = []
    # OWNER 10-25 option B: declared ID straps (strap_* inputs) are quasi-static: exactly one exception is allowed,
    # set_false_path -from [get_ports {<declared straps>}] (no case analysis), and every declared strap must have it
    strap_l = list(straps or [])
    for x in strap_l:
        if not isinstance(x, str) or not re.match(r"^strap_[A-Za-z0-9_]+$", x):
            err.append(f"straps: '{x}' must be named strap_<id> (OWNER 10-25 option B rule 1)")
        elif x not in ctx.inputs:
            err.append(f"straps: '{x}' is not an input port")
    if len(set(strap_l)) != len(strap_l):
        err.append("straps: duplicate names")
    strap_fp = set()
    # DIE-HEAD-74 11-06: declared same-edge pad data (pad_clock data_inputs capture=same_edge) carries exactly
    # 'set_multicycle_path 0 -setup -from [get_ports {<port>[*]}]'; refused on any other port, required on each.
    same_edge = {pt for pt, r in (pad_clock_data_inputs or {}).items() if r.get('capture') == 'same_edge'}
    same_edge_fp = set()
    hard_sources = hard_clock_sources or {}
    hard_seen = set()
    mcp_l, mcp_seen = list(mcp_lines or []), []    # AUTOLOOP MCP: exactly the plan's emitted multicycle commands
    pad_l, pad_fp = list(reset_pad_pins or []), []
    const_l, const_fp = list(const_false_path_pins or []), 0
    root_fp = 0
    cdc_ex = {}                       # (max|hold, from clock, to clock) -> ps (hold: 0) : declared pad cdc exceptions
    edge_cdc = dict(edge_clock_cdc or {})   # DIE-KV-84 11-06 (COORD 16:2x(b)): edge clock port -> max delay ps (peer clk)
    edge_ex = {}
    cdc_form = (re.compile(r"set_max_delay -ignore_clock_latency (\S+) -from \[get_clocks (\S+)\] -to \[get_clocks (\S+)\]"),
                re.compile(r"set_false_path -hold -from \[get_clocks (\S+)\] -to \[get_clocks (\S+)\]"))
    edge_min = re.compile(r"set_min_delay -ignore_clock_latency (\S+) -from \[get_clocks (\S+)\] -to \[get_clocks (\S+)\]")
    for cmd in _split_cmds(text):
        try:
            w = _words(cmd)
            c = w[0]
            # Only the generator-owned physical source binding of this explicit
            # pad contract is executable SDC; never accept an arbitrary source.
            if cmd.strip() == 'if {[file exists /work/phy_clock_export_source.tcl]} {source /work/phy_clock_export_source.tcl}':
                if pad_out.get('pma_tck', {}).get('source_clock_port') != 'clk':
                    err.append('pad_clock: physical export hook without typed pma_tck-from-clk contract')
                continue
            if edge_cdc and c in ("set_max_delay", "set_min_delay", "set_false_path"):
                # EDGE-MIN-1224 (COORD): a declared edge clock's hold side is `set_false_path -hold` OR `set_min_delay -ignore_clock_latency V` with
                # V >= 0 (the min bound 0 says the hold slack is checked against zero: equal to or stricter than no hold check).  A clock that
                # is also a LANDED clock keeps the landing form (both forms stay with the landing check below).
                m = (cdc_form[0] if c == "set_max_delay" else edge_min if c == "set_min_delay" else cdc_form[1]).fullmatch(" ".join(w))
                landed_names = {clk_src.get(q) for q in land_l}
                ecl = {clk_src[p_]: p_ for p_ in edge_cdc if p_ in clk_src and clk_src[p_] not in landed_names}
                if m and (m.group(m.lastindex - 1) in ecl or m.group(m.lastindex) in ecl):
                    a_, b_ = m.group(m.lastindex - 1), m.group(m.lastindex)
                    kind = "max" if c == "set_max_delay" else "min" if c == "set_min_delay" else "hold"
                    e_ = a_ if a_ in ecl else b_
                    if {a_, b_} != {e_, "clk"}:
                        err.append(f"edge cdc: exception {a_}->{b_} is not between a declared edge clock and clk: {cmd}")
                        continue
                    v = _num(m.group(1), "delay") * u if kind in ("max", "min") else 0.0
                    if kind == "max" and abs(v - float(edge_cdc[ecl[e_]])) > EPS:
                        err.append(f"edge cdc: max delay {a_}->{b_} = {v:g} ps, not the declared {edge_cdc[ecl[e_]]:g} ps")
                    if kind == "min" and v < -EPS:
                        err.append(f"edge cdc: min delay {a_}->{b_} = {v:g} ps is below 0 (weaker than the hold exception it stands for)")
                    if (kind, a_, b_) in edge_ex:
                        err.append(f"edge cdc: {kind} exception {a_}->{b_} given twice")
                    edge_ex[(kind, a_, b_)] = v
                    continue
            if pad_cdc and c in ("set_max_delay", "set_false_path"):
                m = (cdc_form[0] if c == "set_max_delay" else cdc_form[1]).fullmatch(" ".join(w))
                cdc_clk = {clk_src[p_]: p_ for p_ in pad_cdc if p_ in clk_src}
                if m and (m.group(m.lastindex - 1) in cdc_clk or m.group(m.lastindex) in cdc_clk):
                    a_, b_ = m.group(m.lastindex - 1), m.group(m.lastindex)
                    kind = "max" if c == "set_max_delay" else "hold"
                    defined = set(ctx.clocks) | set(ctx.gclocks)
                    if a_ == b_ or a_ not in defined or b_ not in defined:
                        err.append(f"pad_clock: cdc exception {a_}->{b_} is not between two distinct defined clocks: {cmd}")
                        continue
                    if kind == "max":
                        v = _num(m.group(1), "delay") * u
                        if not any(abs(v - float(pad_cdc[cdc_clk[x]])) <= EPS for x in (a_, b_) if x in cdc_clk):
                            err.append(f"pad_clock: cdc max delay {a_}->{b_} = {v:g} ps, not the declared pad period")
                    else:
                        v = 0.0
                    if (kind, a_, b_) in cdc_ex:
                        err.append(f"pad_clock: cdc {kind} exception {a_}->{b_} given twice")
                    cdc_ex[(kind, a_, b_)] = v
                    continue
            if c == "set_false_path" and root_async_reset:
                if w == _words(root_exception):
                    root_fp += 1
                    continue
            if c == "set_false_path" and const_l and "-through" in w:
                # KV-IDSTRAP 11-30: exactly 'set_false_path -through [get_pins {<declared constant-driven pins>}]'
                a = _words(w[2][1:-1]) if len(w) == 3 and w[1] == "-through" and w[2].startswith("[") else []
                pins = [x for y in a[1:] for x in (y[1:-1].split() if y.startswith("{") else [y])]
                if a[:1] != ["get_pins"] or sorted(pins) != sorted(const_l):
                    err.append("const false path: only 'set_false_path -through [get_pins {<the plan's const_false_path "
                               f"pins>}}]' is allowed (fail-closed): {cmd[:200]}")
                const_fp += 1
                continue
            if c == "set_false_path" and pad_l and "-to" in w:
                # PATH-KV-POR 10-25: the reset ROOT type of a die reset pad plan -- exactly
                # set_false_path -from [get_ports arst_n] -to [get_pins {<reset_pad_pins>}], nothing wider
                ok = len(w) == 5 and w[1] == "-from" and w[3] == "-to"
                if ok:
                    k, ps = _eval_obj(ctx, w[2])
                    a = _words(w[4][1:-1]) if w[4].startswith("[") else []
                    pins = [x for y in a[1:] for x in (y[1:-1].split() if y.startswith("{") else [y])]
                    ok = k == "ports" and ps == ["arst_n"] and a[:1] == ["get_pins"] and sorted(pins) == sorted(pad_l)
                if not ok:
                    err.append(f"reset pad: only 'set_false_path -from [get_ports arst_n] -to [get_pins {{{' '.join(pad_l)}}}]'"
                               f" is allowed (fail-closed): {cmd}")
                pad_fp.append(cmd)
                continue

            if c == "set_multicycle_path" and mcp_l and cmd.strip() in mcp_l:
                mcp_seen.append(cmd.strip())
                continue
            if c == "set_multicycle_path" and same_edge:
                ok = len(w) == 5 and w[1:4] == ["0", "-setup", "-from"]
                if ok:
                    k, ps = _eval_obj(ctx, w[4])
                    names = {x.split("[", 1)[0] for x in ps}
                    ok = k == "ports" and len(names) == 1 and next(iter(names)) in same_edge
                if not ok:
                    err.append(f"pad_clock: only 'set_multicycle_path 0 -setup -from [get_ports {{<same-edge pad>[*]}}]'"
                               f" is allowed (fail-closed): {cmd}")
                    continue
                same_edge_fp |= names
                continue
            if c == "set_false_path" and strap_l:
                if len(w) != 3 or w[1] != "-from":
                    err.append(f"straps: only 'set_false_path -from [get_ports {{strap_*}}]' is allowed (fail-closed): {cmd}")
                    continue
                k, ps = _eval_obj(ctx, w[2])
                bad = [x for x in ps if x not in strap_l]
                if k != "ports" or bad:
                    err.append(f"straps: set_false_path -from on non-strap object(s) {bad or k} (fail-closed): {cmd}")
                    continue
                strap_fp.update(ps)
                continue
            if c == "create_generated_clock" and len(w) >= 3 and w[1] == "-name" and w[2] in hard_sources:
                name = w[2]
                row = hard_sources[name]
                source = row['source_port']
                # the source port spelled exactly as in the master's own create_clock: 'ck', or 'ck[0]' for a one-bit vector (sdc_bit0)
                tok = clk_tok.get(source, [source])
                if tok not in ([source], [source + "[0]"]) or cmd.strip() != hard_clock_source_sdc(row, tok[0]):
                    err.append(f"hard_clock: {name} differs from its declared macro pin and synchronous source")
                elif name in ctx.clocks or name in ctx.gclocks or clk_src.get(source) != source:
                    err.append(f"hard_clock: {name} duplicates a clock or has no declared source port {source}")
                else:
                    ctx.gclocks[name] = [f"{row['instance']}/{row['pin']}"]
                    hard_seen.add(name)
                continue
            if c == "create_generated_clock" and export_l:
                opts, objs, i = {}, [], 1
                while i < len(w):
                    if w[i] in ("-name", "-master_clock", "-source", "-divide_by"):
                        if w[i] in opts:
                            raise SdcLintError(f"create_generated_clock: {w[i]} twice: {cmd}")
                        opts[w[i]] = w[i + 1]
                        i += 2
                    elif _isopt(w[i]):
                        raise SdcLintError(f"create_generated_clock option {w[i]} outside the landing form: {cmd}")
                    else:
                        objs.append(w[i])
                        i += 1
                if set(opts) != {"-name", "-master_clock", "-source", "-divide_by"} or len(objs) != 1:
                    raise SdcLintError(f"create_generated_clock needs exactly -name -master_clock -source "
                                       f"-divide_by and one target port: {cmd}")
                nm, mc = opts["-name"], opts["-master_clock"]
                kt, tp = _eval_obj(ctx, objs[0])
                role = 'pad_clock' if any(p in pad_out for p in tp) else 'landing'
                if abs(_num(opts["-divide_by"], "divide_by") - 1) > EPS:
                    err.append(f"{role}: generated clock {nm} -divide_by {opts['-divide_by']} (forwarded clock "
                               "must run at the core period)")
                if nm in ctx.clocks or nm in ctx.gclocks:
                    err.append(f"clocks: {nm} created twice")
                if mc not in ctx.clocks or not ctx.clocks[mc] or mc in {clk_src.get(p) for p in land_l}:
                    err.append(f"{role}: generated clock {nm} master {mc} is not a real tap clock defined before it")
                ks, sp = _eval_obj(ctx, opts["-source"])
                if ks != "ports" or len(sp) != 1 or clk_src.get(sp[0]) != mc:
                    err.append(f"{role}: generated clock {nm} -source {opts['-source']} is not one source port "
                               f"of master clock {mc}")
                if kt != "ports" or len(tp) != 1 or tp[0] not in export_l:
                    err.append(f"{role}: generated clock {nm} target {objs[0]} is not one declared forwarded "
                               "clock output")
                for p in tp:
                    if p in pad_out:
                        want = pad_out[p]
                        if sp != [want.get('source_clock_port')]:
                            err.append(f'pad_clock: {p} source {sp} differs from its explicit source port')
                        src_period = pad_in.get(sp[0], period_ps * int((port_period_mult or {}).get(sp[0], 1))) if sp else None
                        if src_period is None or abs(float(want.get('period_ps', -1)) - src_period) > EPS:
                            err.append(f'pad_clock: {p} declared period differs from its generated source')
                    if p in gen_src:
                        err.append(f"{role}: forwarded clock output {p} carries two generated clocks")
                    gen_src[p] = nm
                ctx.gclocks[nm] = tp
                continue
            if written_sdc and c in ("set_max_fanout", "set_max_transition"):
                # the flow's own design rules in the written file: exactly 'set_max_fanout N [current_design]' (integer 1..64) and
                # 'set_max_transition 1000000 [current_design]' (= no limit); any other value is a real constraint and an error
                if len(w) != 3 or w[2] != "[current_design]":
                    err.append(f"written sdc: {c} only as '{c} VALUE [current_design]': {cmd}")
                else:
                    v_ = _num(w[1], c)
                    if c == "set_max_fanout" and not (1 <= v_ <= 64 and abs(v_ - round(v_)) < EPS):
                        err.append(f"written sdc: set_max_fanout {v_:g} outside the integer range 1..64: {cmd}")
                    if c == "set_max_transition" and abs(v_ - 1e6) > EPS:
                        err.append(f"written sdc: set_max_transition {v_:g} is a real limit (only 1000000 = none is accepted): {cmd}")
                continue
            if c == "set_max_fanout":
                # DIE-QC-97 CLAND-RING-FO (b): a design rule (no timing relaxation), only in a landed-ring kit, only the
                # generator form 'set_max_fanout F [current_design]', F a power of two 1..64, at most once
                if not land_l:
                    err.append(f"ring_fanout: set_max_fanout only in a kit with landed rings (fail-closed): {cmd}")
                elif (len(w) != 3 or w[2] != "[current_design]" or not re.fullmatch(r"[0-9]+", w[1])
                        or int(w[1]) not in (1, 2, 4, 8, 16, 32, 64)):
                    err.append(f"ring_fanout: only 'set_max_fanout F [current_design]' (F a power of two <= 64) is "
                               f"allowed (fail-closed): {cmd}")
                elif ring_fo_seen:
                    err.append(f"ring_fanout: set_max_fanout given twice: {cmd}")
                ring_fo_seen.append(cmd)
                continue
            if c in ("set_max_delay", "set_min_delay") and land_l:
                kind = "max" if c == "set_max_delay" else "min"
                ok = (len(w) == 7 and w[1] == "-ignore_clock_latency" and w[3] == "-from" and w[5] == "-to")
                if ok:
                    v = _num(w[2], "delay") * u
                    kf, fr = _eval_obj(ctx, w[4])
                    kt, to = _eval_obj(ctx, w[6])
                    ok = kf == kt == "clocks" and len(fr) == len(to) == 1
                if not ok:
                    err.append(f"landing: only '{c} -ignore_clock_latency V -from [get_clocks A] -to [get_clocks B]' "
                               f"is allowed (fail-closed): {cmd}")
                    continue
                a_, b_ = fr[0], to[0]
                landed = {clk_src.get(p) for p in land_l}
                core = {n for n, s in ctx.clocks.items() if s and n not in landed}
                if not ((a_ in landed and b_ in core) or (a_ in core and b_ in landed)):
                    err.append(f"landing: {c} {a_}->{b_} is not between a landed receive clock and a real tap clock")
                    continue
                want = land_window if kind == "max" else 0.0
                if abs(v - want) > EPS:
                    err.append(f"landing: {c} {a_}->{b_} = {v:g} ps, landed-crossing window {want:g} ps")
                if (kind, a_, b_) in land_ex:
                    err.append(f"landing: {c} {a_}->{b_} given twice")
                land_ex[(kind, a_, b_)] = v
                continue
            if written_sdc and c == "current_design":
                # OpenSTA write_sdc header: exactly 'current_design NAME'; with design_name it must be that design
                if len(w) != 2 or (design_name is not None and w[1] != design_name):
                    err.append(f"written sdc: current_design {w[1:]} is not the signed design {design_name}")
                continue
            if written_sdc and c == "set_propagated_clock":
                if len(w) != 2 or not w[1].startswith("[get_clocks"):
                    err.append(f"written sdc: only 'set_propagated_clock [get_clocks X]' is allowed: {cmd}")
                else:
                    k_, cl_ = _eval_obj(ctx, w[1])
                    propagated.update(cl_)
                continue
            if c not in ALLOWED:
                err.append(f"forbidden / unknown SDC command (fail-closed): {cmd}")
                continue
            if c == "set":
                if len(w) != 3:
                    raise SdcLintError(f"set: {cmd}")
                ctx.vars[w[1]] = _eval_obj(ctx, w[2])
                continue
            if c == "create_clock":
                opts, obj = {}, None
                i = 1
                while i < len(w):
                    if w[i] in ("-name", "-period", "-waveform"):
                        opts[w[i]] = w[i + 1]
                        i += 2
                    elif w[i] == "-add":
                        opts["-add"] = 1
                        i += 1
                    else:
                        obj = w[i]
                        i += 1
                nm = opts.get("-name")
                if not nm or "-period" not in opts:
                    raise SdcLintError(f"create_clock without -name/-period: {cmd}")
                if "-waveform" in opts:
                    err.append(f"relaxation: create_clock {nm} -waveform (only the default 50% waveform is allowed)")
                per = _num(opts["-period"], "period") * u
                srcp = _eval_obj(ctx, obj)[1] if obj is not None else []
                mult = {int((port_period_mult or {}).get(p, 1)) for p in srcp} or {1}
                if len(mult) > 1:
                    err.append(f"clocks: clock {nm} mixes ports of different plan periods")
                expected = {float(pad_in.get(p, period_ps * int((port_period_mult or {}).get(p, 1)))) for p in srcp} or {float(period_ps)}
                if len(expected) != 1 or not math.isfinite(per) or abs(per - next(iter(expected))) > EPS:
                    err.append(f"units/relaxation: clock {nm} period {opts['-period']} x {u:g} ps = {per:g} ps, "
                               f"plan period {sorted(expected)} ps")
                if nm in ctx.clocks:
                    err.append(f"clocks: {nm} created twice")
                src = []
                if obj is not None:
                    k, src = _eval_obj(ctx, obj)
                    if k != "ports":
                        raise SdcLintError(f"create_clock source is not ports: {cmd}")
                ctx.clocks[nm] = src
                for p in src:
                    if p not in ctx.clock_ports:
                        err.append(f"clocks: port {p} is a source of clock {nm} but not a clock tap port")
                    if p in clk_src:
                        err.append(f"clocks: port {p} is the source of two clocks")
                    clk_src[p] = nm
                clk_tok[nm] = _port_tokens(ctx, obj, src) if obj is not None else []
                continue
            if c == "set_clock_latency":
                if "-source" not in w:
                    err.append(f"clocks: network latency override (only -source on the virtual clock): {cmd}")
                    continue
                v = [x for i, x in enumerate(w[1:], 1) if not _isopt(x) and not x.startswith("[")
                     and w[i - 1] != "-clock"]
                k, cl = _eval_obj(ctx, w[-1])
                if len(v) != 1:
                    raise SdcLintError(f"set_clock_latency: {cmd}")
                if k == "ports" and ("-early" in w or "-late" in w):     # plan clock.tap_window
                    el = "early" if "-early" in w else "late"
                    if "-early" in w and "-late" in w:
                        raise SdcLintError(f"set_clock_latency: both -early and -late: {cmd}")
                    for x in cl:
                        port_win.setdefault(x, {})[el] = _num(v[0], "latency") * u
                    continue
                if k == "clocks" and ("-early" in w or "-late" in w):    # forwarded edge clock arrival
                    if "-early" in w and "-late" in w:
                        raise SdcLintError(f"set_clock_latency: both -early and -late: {cmd}")
                    el = "early" if "-early" in w else "late"
                    for x in cl:
                        clk_win.setdefault(x, {})[el] = _num(v[0], "latency") * u
                    continue
                if k == "ports":         # CP2 early core tap: -source -clock clk <-early> [get_ports tap]
                    for x in cl:
                        port_lat[x] = _num(v[0], "latency") * u
                    continue
                for x in cl:
                    latency[x] = _num(v[0], "latency") * u
                continue
            if c == "set_clock_uncertainty":
                kind = "setup" if "-setup" in w else "hold" if "-hold" in w else "both"
                fr = to = None
                fe = te = None
                vals, objs = [], []
                i = 1
                while i < len(w):
                    if w[i] in ("-from", "-to", "-rise_from", "-fall_from", "-rise_to", "-fall_to"):
                        if w[i] not in ("-from", "-to") and not written_sdc:
                            raise SdcLintError(f"edge-specific uncertainty unsupported: {cmd}")
                        k, cl = _eval_obj(ctx, w[i + 1])
                        if w[i] in ("-from", "-rise_from", "-fall_from"):
                            fr = cl
                            if w[i] != "-from":
                                fe = w[i][1:5]
                        else:
                            to = cl
                            if w[i] != "-to":
                                te = w[i][1:5]
                        i += 2
                    elif w[i] in ("-setup", "-hold"):
                        i += 1
                    elif w[i].startswith("["):
                        objs.append(w[i])
                        i += 1
                    else:
                        vals.append(w[i])
                        i += 1
                if written_sdc and len(vals) == 2 and not objs and fr is None and to is None and re.fullmatch(r"[A-Za-z_][\w.]*", vals[1]):
                    # OpenSTA write_sdc form 'set_clock_uncertainty -setup N clk' (bare clock name)
                    objs, vals = [f"[get_clocks {{{vals[1]}}}]"], vals[:1]
                if len(vals) != 1:
                    raise SdcLintError(f"set_clock_uncertainty: {cmd}")
                val = _num(vals[0], "uncertainty") * u
                kinds = ["setup", "hold"] if kind == "both" else [kind]
                if (fe is not None or te is not None):
                    if fe is None or te is None or fr is None or to is None or objs:
                        raise SdcLintError(f"edge-specific uncertainty needs -rise/fall_from and -rise/fall_to: {cmd}")
                    for a in fr:
                        for b in to:
                            for kk in kinds:
                                edge_unc[(kk, a, b, fe, te)] = val
                    continue
                if fr is None and to is None:
                    k, cl = _eval_obj(ctx, objs[0]) if objs else ("clocks", list(ctx.clocks))
                    for x in cl:
                        for kk in kinds:
                            unc[(kk, x, None)] = val
                elif fr is not None and to is not None and not objs:
                    for a in fr:
                        for b in to:
                            for kk in kinds:
                                unc[(kk, a, b)] = val
                else:
                    raise SdcLintError(f"set_clock_uncertainty needs both -from and -to: {cmd}")
                continue
            if c in ("set_input_delay", "set_output_delay"):
                mm = [m for m in ("max", "min") if f"-{m}" in w] or ["max", "min"]
                add_mode = False
                if written_sdc and "-add_delay" in w:
                    # OpenSTA write_sdc writes every value as '[-min|-max] -add_delay': with the table holding one clock per
                    # port side it equals the plain delay of that side(s) -- as long as the port side is not already timed
                    # against ANOTHER clock (a second reference clock would be hidden by the table: that is an error below)
                    w = [x for x in w if x != "-add_delay"]
                    add_mode = True
                if "-add_delay" in w or "-clock_fall" in w or "-network_latency_included" in w \
                        or "-source_latency_included" in w or "-reference_pin" in w:
                    raise SdcLintError(f"unsupported delay option: {cmd}")
                if "-clock" not in w:
                    err.append(f"ports: {c} without -clock: {cmd}")
                    continue
                ck = w[w.index("-clock") + 1]
                if written_sdc:
                    mck = re.fullmatch(r"\[get_clocks \{?([A-Za-z_][\w.]*)\}?\]", ck)
                    if mck:
                        ck = mck.group(1)          # write_sdc spells the clock as [get_clocks {X}]
                refs.append(ck)
                rest = [x for i, x in enumerate(w[1:], 1) if (not _isopt(x)) and w[i - 1] != "-clock"]
                if len(rest) != 2:
                    raise SdcLintError(f"{c}: {cmd}")
                val = _num(rest[0], "delay") * u
                k, ps = _eval_obj(ctx, rest[1])
                if ck in ctx.gclocks or ck in pad_out:
                    allowed = (c == 'set_output_delay' and ps and ck in pad_out and
                               ctx.gclocks.get(ck) == [ck] and all(
                                   (pad_clock_data_outputs or {}).get(p, {}).get('clock') == ck for p in ps))
                    if not allowed:
                        err.append(f'pad_clock: generated clock {ck} may time only its declared output data pads')
                tab = idly if c == "set_input_delay" else odly
                if c == "set_input_delay" and "max" in mm:      # a whole-port line takes back earlier lines on its bits
                    toks_ = _port_tokens(ctx, rest[1], ps)
                    one_ = [m_ for m_ in map(BITSEL.match, toks_) if m_ and m_.group(1) in ctx.port_exact]
                    if len(one_) == len(toks_):
                        bit_max.update({m_.group(0): (ck, val) for m_ in one_})
                    else:                                    # by the ports it resolves to: a variable or all_inputs names no bit
                        for old_ in [x for x in bit_max if x.partition("[")[0] in ps]:
                            del bit_max[old_]
                bitsel = rest[1].startswith("[get_ports") and all(
                    BITSEL.match(x) for x in _words(rest[1][1:-1])[1:][-1].strip("{}").split())
                if bitsel and not written_sdc:
                    # CLOCK-KV-R21: per-bit lines may only TIGHTEN a bus-level -min (hold demand die_sta); the bus
                    # record keeps the bus-level value (the max over its bits) for the checks below
                    # OT_SEAM_IN_BITS 12-26: an input bit may get a LATER -max than its bus (stricter); a declared one must (io_floor_ps "port[bit]")
                    if mm == ["max"] and c == "set_input_delay":
                        for p in ps:
                            if "max" not in tab[p] or val < tab[p]["max"][1] - EPS or tab[p]["max"][0] != ck:
                                err.append(f"relaxation: per-bit {c} -max {val:g} ps on {p} relaxes or precedes its bus-level -max ({tab[p].get('max')})")
                        continue
                    if mm != ["min"]:
                        err.append(f"ports: per-bit {c} must be -min only: {cmd}")
                    for p in ps:
                        if "min" not in tab[p] or val > tab[p]["min"][1] + EPS or tab[p]["min"][0] != ck:
                            err.append(f"hold: per-bit {c} -min {val:g} ps on {p} relaxes or precedes its bus-level "
                                       f"-min ({tab[p].get('min')})")
                    continue
                if add_mode:
                    for tok_ in _port_tokens(ctx, rest[1], ps):
                        for m in mm:
                            key_ = (c, tok_, ck, m)
                            if key_ in add_seen:
                                err.append(f"ports: {c} -add_delay on {tok_} {m} against {ck} given twice (the last value would win): {cmd}")
                            add_seen.add(key_)
                for p in ps:
                    for m in mm:
                        if add_mode and m in tab[p] and tab[p][m][0] != ck:
                            err.append(f"ports: {c} -add_delay on {p} {m} adds clock {ck} to {tab[p][m][0]}: second reference clock")
                        tab[p][m] = (ck, val)
                continue
            # set_load / set_driving_cell: evaluate the object (it must resolve); never on a declared ft port
            _k, _ps = _eval_obj(ctx, w[-1])
            ft_env.update(x for x in _ps if x in ctx.ft_in or x in ctx.ft_out)
            pad_env.update(x for x in _ps if x in pad_in or x in pad_out)
        except (SdcLintError, IndexError) as e:
            err.append(f"parse (fail-closed): {e} [{cmd}]")
    # written sdc: the 4 edge combinations of one (kind, from, to) pair must all be present and equal; they fold to the
    # plain pair uncertainty the checks below judge, anything else is an error (never skipped)
    for (kk, a, b) in sorted({(k_[0], k_[1], k_[2]) for k_ in edge_unc}):
        v4 = {(fe_, te_): edge_unc.get((kk, a, b, fe_, te_)) for fe_ in ("rise", "fall") for te_ in ("rise", "fall")}
        if None in v4.values() or len({round(v, 6) for v in v4.values()}) != 1:
            err.append(f"uncertainty: edge-specific {kk} {a}->{b} not all four rise/fall combinations equal: {v4}")
        else:
            unc[(kk, a, b)] = next(iter(v4.values()))
    # ---- checks
    for name in sorted(set(hard_sources) - hard_seen):
        err.append(f"hard_clock: {name} has no valid related macro output declaration")
    for p in ctx.ft_in + ctx.ft_out:
        if idly[p] or odly[p]:
            err.append(f"ft: declared die-timed ft port {p} has a core IO delay (12.2a1 ruling: no core IO budget)")
        if p in clk_src:
            err.append(f"ft: declared ft port {p} is a clock source in the core SDC")
    for p in sorted(ft_env):
        err.append(f"ft: set_load / set_driving_cell reaches declared ft port {p} (IO environment is die-owned)")
    for p in sorted(pad_env):
        err.append(f'pad_clock: data load/driving-cell environment on clock pad {p}')
    for p in export_l:
        if p not in gen_src:
            err.append(f"pad_clock: clock output {p} has no create_generated_clock" if p in pad_out else
                       f"landing: forwarded clock output {p} has no create_generated_clock")
        if idly[p] or odly[p]:
            err.append(f"pad_clock: IO delay on clock output {p}" if p in pad_out else
                       f"landing: IO delay on forwarded clock output {p}")
    native_output_clocks = {row['clock'] for row in (pad_clock_data_outputs or {}).values()
                            if row.get('clock') in pad_out and gen_src.get(row['clock']) == row['clock']}
    for n in ctx.gclocks:
        if (n in refs and n not in native_output_clocks) or any(n in (a_, b_) for _k, a_, b_ in land_ex):
            err.append(f"landing: generated clock {n} times a path (IO delay / exception); not the landing form")
    for p in land_l:
        n = clk_src.get(p)
        core = sorted(x for x, s in ctx.clocks.items() if s and x not in {clk_src.get(q) for q in land_l})
        if n is None:
            continue                  # reported as 'clock tap port has no create_clock'
        for k in ("max", "min"):
            for a_, b_ in ((n, None), (None, n)):
                if not any(kk == k and (a_ is None or a2 == a_) and (b_ is None or b2 == b_)
                           for kk, a2, b2 in land_ex):
                    err.append(f"landing: landed clock {n} has no set_{k}_delay -ignore_clock_latency "
                               f"{'from' if a_ else 'to'} a core clock {core}")
    for p_ in edge_cdc:
        n = clk_src.get(p_)
        if n is None:
            continue                  # reported as 'clock tap port has no create_clock'
        if p_ in land_l:              # a landed clock: the landing check above owns the lines; the declared value must be that window
            if abs(float(edge_cdc[p_]) - land_window) > EPS:
                err.append(f"edge cdc: declared {n} max delay {float(edge_cdc[p_]):g} ps != the landed-crossing window {land_window:g} ps")
            continue
        for k in ("max", "hold"):
            for a_, b_ in ((n, "clk"), ("clk", n)):
                if (k, a_, b_) in edge_ex or (k == "hold" and edge_ex.get(("min", a_, b_), -1.0) >= -EPS):
                    continue
                err.append(f"edge cdc: declared {n} has no {'set_max_delay' if k == 'max' else 'set_false_path -hold (or set_min_delay -ignore_clock_latency 0)'} {a_}->{b_}")
    for p_ in pad_cdc:
        n = clk_src.get(p_)
        if n is None:
            continue                  # reported as 'clock tap port has no create_clock'
        for o in [x for x in list(ctx.clocks) + list(ctx.gclocks) if x != n]:
            for k in ("max", "hold"):
                for a_, b_ in ((n, o), (o, n)):
                    if (k, a_, b_) not in cdc_ex:
                        err.append(f"pad_clock: cdc-declared {n} has no {'set_max_delay' if k == 'max' else 'set_false_path -hold'} "
                                   f"{a_}->{b_}")
    for x in strap_l:
        if x not in strap_fp:
            err.append(f"straps: declared strap {x} has no set_false_path -from (quasi-static ID input)")
    if const_l and const_fp != 1:
        err.append(f"const false path: {const_fp} commands for {len(const_l)} declared constant-driven pins (want exactly one)")
    for x in mcp_l:                                 # every declared MCP command exactly once (setup with its hold)
        if mcp_seen.count(x) != 1:
            err.append(f"mcp: declared command found {mcp_seen.count(x)} times (want once): {x}")
    if pad_l and len(pad_fp) != 1:
        err.append(f"reset pad: {len(pad_fp)} raw-pad false paths (want exactly one, to {pad_l})")
    for ck in refs:
        if ck not in ctx.clocks and ck not in native_output_clocks:
            err.append(f"clocks: -clock {ck} is not defined")
    for p in ctx.clock_ports:
        if p not in clk_src:
            err.append(f"clocks: clock tap port {p} has no create_clock")
        if idly[p]:
            err.append(f"ports: input delay on clock port {p}")
    virt = [n for n, s in ctx.clocks.items() if not s]
    real = [n for n, s in ctx.clocks.items() if s]
    if len(virt) != 1 or not real:
        err.append(f"clocks: need real tap clock(s) and exactly one virtual IO clock, got real {real} virtual {virt}")
    for n in virt:
        if n not in latency or abs(latency[n] - insertion_ps) > EPS:
            err.append(f"clocks: virtual clock {n} source latency {latency.get(n)} ps, plan insertion {insertion_ps:g} ps")
    want = port_latency_ps or {}
    for p_, v in port_lat.items():
        if p_ not in want or abs(want[p_] - v) > EPS:
            err.append(f"clocks: source latency {v:g} ps on port {p_}, plan early core tap {want.get(p_)}")
    for p_ in want:
        if p_ not in port_lat:
            err.append(f"clocks: plan early core tap {p_} has no source latency")
    wports = [p_ for p_ in ctx.clock_ports if p_ not in want and p_ not in pad_in and p_ not in (ring_clock_ports or ())]
    for p_, d in port_win.items():
        wp = tw_ports.get(p_, tw)
        if p_ in to_:             # R-CLOCK-7: an offset row port carries exactly (o - u) / (o + u), on a core tap after its own latency line
            if not win_on:
                err.append(f"clocks: source -early/-late offset on port {p_} without a plan clock.tap_window / clock.tap_offset")
            elif abs(d.get("early", 1e9) - to_[p_][0]) > EPS or abs(d.get("late", 1e9) - to_[p_][1]) > EPS:
                err.append(f"clocks: clock port {p_} offset early {d.get('early')} / late {d.get('late')} ps, plan "
                           f"clock.tap_offset {to_[p_][0]:g} / {to_[p_][1]:g}")
            continue
        if not win_on:
            err.append(f"clocks: source -early/-late window on port {p_} without a plan clock.tap_window")
        elif p_ in want:      # DIE-S81-10: early core tap keeps its own latency as late, early end -(early + W)
            if set(d) != {"early"} or abs(d["early"] - (want[p_] - wp)) > EPS:
                err.append(f"clocks: core tap {p_} window {d} ps, plan early {want[p_] - wp:g} (own {want[p_]:g} - W "
                           f"{wp:g}), no -late line")
        elif p_ not in wports:
            err.append(f"clocks: tap window on {p_}, which is not a window clock port")
    if win_on:
        for p_ in want:
            if p_ not in port_win:
                err.append(f"clocks: plan early core tap {p_} has no clock.tap_window early line")
    if win_on:
        for p_ in wports:
            if p_ in to_:
                if p_ not in port_win:
                    err.append(f"clocks: plan clock.tap_offset port {p_} has no -early/-late offset lines")
                continue
            d = port_win.get(p_, {})
            wp = tw_ports.get(p_, tw)
            if abs(d.get("early", 1e9) + wp) > EPS or abs(d.get("late", 1e9)) > EPS:
                err.append(f"clocks: clock port {p_} window early {d.get('early')} / late {d.get('late')} ps, plan "
                           f"clock.tap_window -{wp:g} / 0")
    ewant = {n: (float(a), float(b)) for n, (a, b) in (edge_clock_latency_ps or {}).items()}
    for n, d in clk_win.items():
        if n not in ewant:
            err.append(f"clocks: source -early/-late latency on clock {n}, which has no plan edge clock source_latency_ps")
        elif set(d) != {"early", "late"} or abs(d["early"] - ewant[n][0]) > EPS or abs(d["late"] - ewant[n][1]) > EPS:
            err.append(f"clocks: edge clock {n} source latency {d} ps, plan early/late {ewant[n][0]:g}/{ewant[n][1]:g}")
    for n in ewant:
        if n not in clk_win:
            err.append(f"clocks: plan edge clock {n} source_latency_ps has no set_clock_latency -source -early/-late")
        elif clk_src and n not in {clk_src[p_] for p_ in clk_src}:
            err.append(f"clocks: plan edge clock {n} with source latency is not a port clock")
    for n in latency:
        if n not in virt:
            err.append(f"clocks: source latency on real clock {n} (only the virtual IO clock carries the budget)")
    for p in ctx.inputs:
        for m in ("max", "min"):
            if m not in idly[p]:
                err.append(f"ports: input {p} has no {m} input delay")
        p_lim = float((hold_in_min_ports_ps or {}).get(p, in_lim))
        if "min" in idly[p] and idly[p]["min"][1] > p_lim + EPS:
            err.append(f"hold: input {p} min input delay {idly[p]['min'][1]:g} ps > {p_lim:g} ps "
                       "(seam-hold padding relaxed)")
    for p in (hold_in_min_ports_ps or {}):
        if p not in ctx.inputs:
            err.append(f"hold: IO-HOLD per-port limit on '{p}', which is not an input port")
    for p in ctx.outputs:
        for m in ("max", "min"):
            if m not in odly[p]:
                err.append(f"ports: output {p} has no {m} output delay")
        if hold_out_min_applied_ps is not None:
            # kitless, record overlay (TOOLFIX 12-23, COORD): the archived record applied this min output delay (contract + tap window, split unknown);
            # the constraint under test must carry exactly the applied value on every output
            if "min" in odly[p] and abs(odly[p]["min"][1] - float(hold_out_min_applied_ps)) > EPS:
                err.append(f"hold: output {p} min output delay {odly[p]['min'][1]:g} ps != the record's applied {float(hold_out_min_applied_ps):g} ps")
        elif "min" in odly[p] and odly[p]["min"][1] > out_lim + tw + EPS:
            err.append(f"hold: output {p} min output delay {odly[p]['min'][1]:g} ps > {out_lim + tw:g} ps "
                       "(sender hold check waived)")
    for p, fl in (io_floor_ps or {}).items():
        mb_ = BITSEL.match(p)
        if mb_ and mb_.group(1) in ctx.inputs + ctx.ft_in:      # seam_sum per-bit limit of an input
            got_ = bit_max.get(p)
            if got_ is None or got_[1] < fl - tw_in - EPS:
                err.append(f"relaxation: {p} max delay {'missing' if got_ is None else '%g ps' % got_[1]}, below its own limit {fl:g} ps")
            continue
        tab = idly if p in ctx.inputs else odly
        if "max" in tab.get(p, {}) and tab[p]["max"][1] < fl - (tw_in if p in ctx.inputs else 0.0) - EPS:
            err.append(f"relaxation: {p} max delay {tab[p]['max'][1]:g} ps below its IO budget {fl:g} ps")
    for port, row in (source_sync_inputs or {}).items():
        if port not in ctx.inputs or not isinstance(row, dict):
            err.append(f'source_sync: {port} needs an existing input and explicit profile')
            continue
        root = row.get('clock_port')
        clock = clk_src.get(root)
        if root not in land_l or clock is None:
            err.append(f'source_sync: {port} needs a declared landed receive root, found {root}')
            continue
        for kind in ('max', 'min'):
            value = row.get(kind + '_ps')
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                err.append(f'source_sync: {port} needs finite explicit {kind}_ps')
                continue
            got = idly[port].get(kind)
            if got is None or got[0] != clock or abs(got[1] - value) > EPS:
                err.append(f'source_sync: {port} {kind} must use actual {root}/{clock} and captured {value:g} ps, found {got}')
    for port, row in (pad_clock_data_inputs or {}).items():
        clock = row['clock']
        if port not in ctx.inputs or clock not in pad_in:
            err.append(f'pad_clock: data input {port} needs an existing input and declared input pad clock')
        same = row.get('capture') == 'same_edge'
        for kind in ('max', 'min'):
            want = row[kind + '_ps'] - (row.get('eye_hold_extra_ps', 0) if same and kind == 'min' else 0)
            got = idly[port].get(kind)
            if got is None or got[0] != clock or abs(got[1] - want) > EPS:
                err.append(f'pad_clock: data input {port} {kind} delay must use actual {clock} '
                           f'and declared {want:g} ps, found {got}')
        if same and port.split('[', 1)[0] not in same_edge_fp:
            err.append(f'pad_clock: same-edge data input {port} has no set_multicycle_path 0 -setup')
    for port, row in (pad_clock_data_outputs or {}).items():
        clock = row['clock']
        if port not in ctx.outputs or clock not in pad_out:
            err.append(f'pad_clock: data output {port} needs an existing output and declared output pad clock')
        for kind in ('max', 'min'):
            got = odly[port].get(kind)
            if got is None or got[0] != clock or abs(got[1] - row[kind + '_ps']) > EPS:
                err.append(f'pad_clock: data output {port} {kind} delay must use actual {clock} '
                           f'and declared {row[kind + "_ps"]:g} ps, found {got}')
    full = {"setup": unc_setup_ps, "hold": unc_hold_ps}
    for kk, fv in full.items():
        for n in list(ctx.clocks) + sorted(native_output_clocks):
            v = unc.get((kk, n, None))
            if v is None:
                err.append(f"uncertainty: no {kk} uncertainty on clock {n}" + (" (hold off)" if kk == "hold" else ""))
            elif abs(v - fv) > EPS:
                err.append(f"uncertainty: {kk} uncertainty on {n} = {v:g} ps, sign-off policy {fv:g} ps")
        pairs = {(a, b): v for (k2, a, b), v in unc.items() if k2 == kk and b is not None}
        for (a, b), v in pairs.items():
            seam = (a in virt) != (b in virt)
            if not seam:
                if abs(v - fv) > EPS:
                    err.append(f"uncertainty: {kk} {a}->{b} = {v:g} ps on a non-seam clock pair (policy {fv:g})")
                continue
            if v < -EPS:
                err.append(f"uncertainty: negative {kk} {a}->{b}")
            back = pairs.get((b, a))
            if back is None:
                err.append(f"uncertainty: {kk} seam split {a}->{b} = {v:g} ps without its other half {b}->{a}")
            elif abs(v + back - fv) > EPS:
                err.append(f"uncertainty: {kk} seam {a}<->{b} halves {v:g} + {back:g} ps != {fv:g} ps "
                           "(counted once per seam)")
    if root_async_reset and root_fp != 1:
        err.append(f"root reset: expected exactly one exception to the two async root RESETN pins; found {root_fp}")
    return err


def kit_context(P, tn):
    """the lint inputs for partition type tn of plan P (port names exactly as gen_rtl declares them)."""
    import reset_tree as RT
    import gen_phys
    import gen_rtl
    t = P.types[tn]
    cks = [n for n, _, _ in gen_phys.clock_pins(P, tn) + gen_phys.core_tap_pins(P, tn)]
    edge = {n: m for n, _x, _y, m in gen_phys.edge_clock_pins(P, tn)}
    cks += list(edge)
    import pad_clock as PC
    pad_pins = PC.pins(P, tn)
    pad_in = {p['name']: p['period_ps'] for p in pad_pins if p['dir'] == 'in'}
    pad_out = {p['name']: dict(source_clock_port=p['source_clock_port'], period_ps=p['period_ps']) for p in pad_pins if p['dir'] == 'out'}
    cks += list(pad_in)
    pad_cdc = {p['name']: p['period_ps'] for p in pad_pins if p.get('cdc') == 'synchronized'}
    plat = {n: -float(early) for n, _i, _p, early, _s in gen_phys.core_tap_rows(P, tn)}
    ins, outs, floor = ["arst_n"], [], {}
    per = float(P.die["period_ps"])
    for b in t.get("buses", []):
        n = gen_rtl.sv_id(b["name"])
        (ins if b["dir"] == "in" else outs).append(n)
        floor[n] = gen_phys.IO_BUDGET * per
    try:                                    # plain-lane input budget event (opt-in clock.plain_seam_split); this type's rows only
        spl = gen_phys.plain_seam_split(P, tn)
    except TypeError:                       # a kit lint beside an older gen_phys without the one-type form
        spl = gen_phys.plain_seam_split(P)
    for s in t.get("ft_slots", []):
        ni, no = gen_rtl.sv_id(s["name"] + "_i"), gen_rtl.sv_id(s["name"] + "_o")
        ins.append(ni)
        outs.append(no)
        floor[ni] = spl["in"].get(tn, {}).get(ni, gen_phys._ft_in_max_ps(P, (1 - gen_phys.ft_hop_in_share(P)) * per, port=ni, tn=tn))   # CBC hop budget
        floor[no] = spl["out"].get(tn, {}).get(no, gen_phys.ft_hop_in_share(P) * per)
    floor["arst_n"] = gen_phys.IO_BUDGET * per
    ids = gen_phys.logical_strap_names(t)
    for n in ids:
        ins.append(n)
        floor[n] = gen_phys.IO_BUDGET * per
    import reset_tree as RT
    if RT.start_broadcast(P) and not t.get("hard"):     # decision 13c START in: timed like arst_n
        ins.append("start_i")
        floor["start_i"] = gen_phys.IO_BUDGET * per
    for n, _x, _y in gen_phys.reset_out_pins(P, tn):      # reset wavefront registered outs (OWNER DECISION 13)
        outs.append(n)
        floor[n] = gen_phys.IO_BUDGET * per
    for p in t.get("pads",[]):
        if p.get("clock",False):continue
        dest=ins if p["dir"]=="in" else outs
        if p["name"] not in dest:dest.append(p["name"])
        floor[p["name"]]=gen_phys.IO_BUDGET*per
    # Landing status/start pins are real timed control ports. Forwarded clock
    # exports remain in _landing_ctx and must never get ordinary IO delays.
    for p in t.get("clock",{}).get("landing_contract",{}).get("pins",[]):
        if p["kind"]=="clock":continue
        dest=ins if p["dir"]=="in" else outs
        if p["name"] not in dest:dest.append(p["name"])
        floor[p["name"]]=gen_phys.IO_BUDGET*per
    # S81-RINGHOLD-4 (a) falling-edge ring writers keep the plain IO budget floor (DH56-IOHP 11-03: the T/2 is the
    # capture edge itself, landing_contract.ring_input_sdc)
    rh_ = P.clock.get("ring_hold") or {}
    if rh_.get("ft_ring_max_ps") is not None:      # DIE-QC-67/STM: ft rings of fall types take the plan sender max
        import landing_contract as LC_
        fall_ = LC_.ring_fall_clocks(P, tn)
        ft_ = {gen_rtl.sv_id(s["name"] + "_i") for s in t.get("ft_slots", [])}
        for ck_, sel_ in LC_.ring_input_ports(P, tn):
            for s_ in sel_:
                if ck_ in fall_ and s_.split("[")[0] in ft_:
                    floor[s_.split("[")[0]] = gen_phys._ft_in_max_ps(P, float(rh_["ft_ring_max_ps"]), port=s_.split("[")[0], tn=tn)
    import seam_sum                          # clock.seam_sum: the ports' limits come from the table of both sides
    lim = seam_sum.limits(P, tn)
    shift_ = gen_phys.tap_window_io_shift(P, tn)[0]
    floor.update({p: r.get("base", r["max"]) - shift_ for p, r in lim.get("in", {}).items()})
    floor.update({f"{p}[{b}]": v - shift_ for p, r in lim.get("in", {}).items() for b, v in r.get("bits", {}).items()})
    floor.update({p: per - r["max"] for p, r in lim.get("out", {}).items()})
    ib = gen_phys.insertion_binding(P, tn)
    import hard_clock_source as HCS
    hard_sources = HCS.sources(P, tn)
    pad = {"reset_pad_pins": RT.pad_false_path_pins(P, tn)} if RT.pad_false_path_pins(P, tn) else {}
    ml = gen_phys.mcp_sdc_lines(P, tn) if t.get("mcp") else []
    if ml:                                          # key present only with plan rows: sdc_lint.json otherwise unchanged
        pad["mcp_lines"] = ml
    return dict(**pad, period_ps=per, insertion_ps=ib["tt"], insertion_ff_ps=ib["ff"],
                insertion_tol_ps=float(P.clock["insertion_tol_ps"]), clock_ports=cks, inputs=ins, outputs=outs,
                **dict(zip(("unc_setup_ps", "unc_hold_ps"), policy_uncertainty())),
                time_unit_ps=gen_phys.LIB_TIME_UNIT_PS, io_floor_ps=floor, port_latency_ps=plat,
                port_period_mult=edge,
                **({'hard_clock_sources': hard_sources} if hard_sources else {}),
                **(dict(pad_clock_inputs=pad_in, pad_clock_outputs=pad_out) if pad_pins else {}),
                **({"pad_clock_cdc": pad_cdc} if pad_cdc else {}),
                **({"edge_clock_cdc": gen_phys.edge_cdc(P, tn)} if gen_phys.edge_cdc(P, tn) else {}),
                **({"pad_clock_data_inputs": {
                    row['port']: dict(clock=pin['name'], max_ps=row['max_ps'], min_ps=row['min_ps'],
                                      **{k: row[k] for k in ('capture', 'eye_hold_extra_ps') if k in row})
                    for pin in pad_pins for row in pin.get('data_inputs', [])}}
                   if any(pin.get('data_inputs') for pin in pad_pins) else {}),
                **({"pad_clock_data_outputs": {
                    row['port']: dict(clock=pin['name'], max_ps=row['max_ps'], min_ps=row['min_ps'])
                    for pin in pad_pins for row in pin.get('data_outputs', [])}}
                   if any(pin.get('data_outputs') for pin in pad_pins) else {}), **_seam_ctx(P, tn), **_io_hold_ctx(P, tn),
                **({"tap_window_ps": gen_phys.tap_window_ps(P, tn)} if gen_phys.tap_window_ps(P, tn)
                   and not gen_phys.tap_window_port_table(P, tn) else {}),
                **_tap_window_port_ctx(P, tn),
                **_tap_offset_ctx(P, tn),
                **({"ring_clock_ports": sorted(gen_phys.ring_writer_clocks(P, tn))} if gen_phys.ring_writer_clocks(P, tn) else {}),
                **({"root_async_reset": True} if gen_phys.root_async_reset(P, tn) else {}),
                **({"const_false_path_pins": gen_phys.const_false_path_pins(t)} if t.get("const_false_path") else {}),
                **({"root_async_start": True} if gen_phys.root_async_start(P, tn) else {}),
                **({"root_reset_hier": RT.bound_native_contract(P, tn)["entry_path"]}
                   if RT.bound_native_contract(P, tn) and gen_phys.root_async_reset(P, tn) else {}),
                **({"straps": ids} if ids else {}), **_landing_ctx(P, tn), **_edge_latency_ctx(P, tn))


def _tap_offset_ctx(P, tn):
    """R-CLOCK-7: lint context of a type with clock.tap_offset rows: {port: (TT early, TT late)} = (o - u, o + u), the lines
    gen_phys.tap_offset_lines writes into constraint.sdc.  {} for a type without rows."""
    import gen_phys
    tab = gen_phys.tap_offset_table(P, tn)
    return {"tap_offset_ps": {n: (r["TT"] - r["tol"], r["TT"] + r["tol"]) for n, r in tab.items()}} if tab else {}


def _tap_window_port_ctx(P, tn):
    """KW-FIX-4-SDC measured per-port window (none without a per_port_ps table: byte-identical json): every window
    port's D_p (fallback W_t filled in), the input shift (largest) and the output shift (smallest) as tap_window_ps."""
    import gen_phys
    if not gen_phys.tap_window_ps(P, tn) or not gen_phys.tap_window_port_table(P, tn):
        return {}
    return dict(tap_window_ps=gen_phys.tap_window_min_ps(P, tn), tap_window_in_ps=gen_phys.tap_window_max_ps(P, tn),
                tap_window_port_ps={n: gen_phys.port_window_ps(P, tn, n) for n in gen_phys.window_port_names(P, tn)})


def _edge_latency_ctx(P, tn):
    """plan clock.edge_clocks[].source_latency_ps TT early/late (none without the field: byte-identical json)."""
    import gen_phys
    m = {n: list(v["tt"]) for n, v, _b in gen_phys.edge_clock_latency(P, tn)}
    return {"edge_clock_latency_ps": m} if m else {}


def _landing_ctx(P, tn):
    """plan clock.landing_contract export / receive clock ports (none without a contract: byte-identical json)."""
    pins = P.types[tn].get("clock", {}).get("landing_contract", {}).get("pins", [])
    fwd = [p["name"] for p in pins if p.get("kind") == "clock" and p.get("dir") == "out"]
    land = [p["name"] for p in pins if p.get("kind") == "clock" and p.get("dir") == "in"]
    return dict(**({"forwarded_clock_outputs": fwd} if fwd else {}), **({"landed_clock_inputs": land} if land else {}))


def _io_hold_ctx(P, tn):
    """IO-HOLD option A per-port min input delay limits (none in legacy mode: byte-identical json)."""
    import gen_phys
    m = {p: d["in_min_ps"] for p, d in gen_phys.input_hold_min(P, tn).items()}
    rh = P.clock.get("ring_hold")      # S81-RINGHOLD-3: ring inputs take the measured sender min (ring_input_sdc)
    if rh is not None:
        import landing_contract as LC
        snd = LC.ring_sender_ps(P, tn)
        m.update({s.split("[")[0]: snd for _ck, sel in LC.ring_input_ports(P, tn) for s in sel})
    import seam_sum
    m.update({p: r["min"] for p, r in seam_sum.limits(P, tn).get("in", {}).items() if r["min"] is not None})
    return dict(hold_in_min_ports_ps=dict(sorted(m.items()))) if m else {}


def _seam_ctx(P, tn=None):
    """Keep the sender's checked output-min consistent in lint and sign-off."""
    import gen_phys
    checked = gen_phys.out_hold_check_ps(P, tn) if tn is not None else None
    if not P.clock.get("seam_hold") and checked is None:
        return {}
    sh = gen_phys.seam_hold(P)
    out_min = gen_phys.hold_out_min_ps(P, tn)
    return dict(hold_in_min_ps=sh["in_min_ps"], hold_out_min_ps=out_min,
                seam_hold_ps=sh["seam_ps"] if checked is None else round(-out_min-sh["in_min_ps"], 6))


def lint_kit_files(kitdir, liberties=()):
    """lint KITDIR/constraint.sdc against KITDIR/sdc_lint.json (written by gen_phys with the kit) and, if given,
    the liberty files' time_unit.  -> [errors]"""
    kd = Path(kitdir)
    ctx = json.loads((kd / "sdc_lint.json").read_text())
    err = []
    lu = None
    for lib in liberties:
        v = liberty_time_unit_ps(lib)
        if lu is not None and abs(v - lu) > EPS:
            err.append(f"units: liberty files disagree on time_unit ({lu:g} vs {v:g} ps: {lib})")
        lu = v if lu is None else lu
    if liberties and lu is None:
        err.append("units: no liberty time_unit found")
    if ctx.get("ft_ports") is not None or (kd / "ft_ports.json").is_file():
        # 12.2a1 ft declaration: the kit file and the lint context must be the same declaration
        fp = json.loads((kd / "ft_ports.json").read_text()) if (kd / "ft_ports.json").is_file() else None
        if fp is None or ctx.get("ft_ports") is None or fp.get("sha256") != ctx["ft_ports"].get("sha256"):
            err.append("ft: kit ft_ports.json and sdc_lint.json ft_ports differ or one is missing")
        ctx["ft_ports"] = ctx.get("ft_ports") or fp
        mp = kd / "ft_interface.json"
        ctx["ft_interface"] = json.loads(mp.read_text()) if mp.is_file() else None
    if not ctx.get("straps") and (kd / "straps.json").is_file():
        d = json.loads((kd / "straps.json").read_text())   # OWNER 10-25 option B: the kit's declared ID straps
        ctx["straps"] = list(d.get("straps", []) if isinstance(d, dict) else d)
    err += ff_binding_errors(kd, ctx)
    return err + lint((kd / "constraint.sdc").read_text(), liberty_unit_ps=lu, **ctx)


_VCLK_FF_RE = re.compile(r"^\s*(?:override\s+)?export\s+OT_VCLK_FF\s*[:?]?=\s*(\S+)\s*$", re.M)
FF_BINDING_TOL_PS = 0.5


def kit_vclk_ff(kitdir):
    """the kit's config.mk OT_VCLK_FF (SDC time units; the FF basis of the in-flow FF-only GRT hold repair and the
    post-CTS / pre-route FF gates), last assignment wins; None when the kit has no per-corner binding."""
    cm = Path(kitdir) / "config.mk"
    if not cm.is_file():
        return None
    m = _VCLK_FF_RE.findall(cm.read_text(errors="replace"))
    return float(m[-1]) if m else None


def ff_binding_errors(kitdir, ctx):
    """HBM-CORES-R6 10-27 (collar_idx256r R5 attempt 3): the flow repaired FF hold against OT_VCLK_FF while the kit's
    sdc_lint.json carried no insertion_ff_ps, so signoff.py silently timed FF hold against the single TT vclk and
    failed ff_ref_missing after a 40-min route.  Fail closed BEFORE synth when the flow's FF binding and the sign-off
    reference disagree or one is missing.  -> [errors]"""
    ff = kit_vclk_ff(kitdir)
    if ff is None:
        return []
    unit = float(ctx.get("time_unit_ps") or 1.0)
    if ctx.get("insertion_ff_ps") is None:
        return [f"clocks: config.mk OT_VCLK_FF {ff:g} (flow FF hold-repair basis) but sdc_lint.json has no "
                "insertion_ff_ps: sign-off would time FF hold against the single TT vclk (ff_ref_missing); "
                "regenerate the kit with the per-corner FF binding in sdc_lint.json"]
    if abs(float(ctx["insertion_ff_ps"]) - ff * unit) > FF_BINDING_TOL_PS:
        return [f"clocks: sdc_lint.json insertion_ff_ps {float(ctx['insertion_ff_ps']):g} ps != config.mk OT_VCLK_FF "
                f"{ff:g} x {unit:g} ps (flow repair and sign-off would use different FF references)"]
    return measured_frame_errors(kitdir)


def measured_frame_errors(kitdir):
    """FLOW-SHARED-4 10-27 (rebase of codex/flow-mcmm-1351 2f4c07767 + 9891c5f4e7 WITHOUT b52ec3248..fba10301d, COORD RM77):
    the measured-FF two-mode hold reference is OPT-IN per kit (config.mk 'override export OT_MM_MEASURED_HOLD = 1',
    staged by kit_modes.py stage --measured-hold).  Kits without the flag are untouched (no new preflight error).  An
    opted-in kit must be a 'rebind' kit with an active two-mode session and the staged BC binding hook; else fail closed
    before synth.  -> [errors]"""
    kd = Path(kitdir)
    try:
        import kit_modes
        cfg = kit_modes.mk_vars((kd / "config.mk").read_text())
    except Exception as e:                       # noqa: BLE001
        return [f"clocks: measured MM configuration undecidable ({e})"]
    if cfg.get("OT_MM_MEASURED_HOLD") != "1":
        return []
    try:
        import vclk_ref
        ref = vclk_ref.ff_reference(kd)["ref"]
        if ref != "rebind":
            raise ValueError(f"measured hold requires the 'rebind' FF reference, kit has {ref}")
        miss = [f for f in ("vclk_measured_hold.tcl", "vclk_ref.py", "orfs_hold_mm.tcl") if not (kd / f).is_file()]
        if miss:
            raise ValueError(", ".join(miss))
        if not kit_modes.mm_state(kd, kit_modes.binding(kd)):
            raise ValueError("measured hold requires an active two-mode session")
        mm = (kd / "orfs_hold_mm.tcl").read_text()
        vm = (kd / "vclk_measured_hold.tcl").read_text()
        if "ot_vclk_measured_bind" not in mm or "OT_MM_MEASURED_HOLD" not in mm or "proc ot_vclk_measured_bind" not in vm:
            raise ValueError("measured BC binding hook missing")
    except Exception as e:                       # noqa: BLE001
        return [f"clocks: measured MM hold repair is incomplete ({e}); regenerate the staged kit"]
    return []


# PR4 (SIGN-S81 1224): the plan rows a written SDC may lean on.  A written lint judges the SDC against the DATABASE ports and the
# record's insertion; it knows nothing of the plan, so every plan-declared construct (forwarded clock outputs, landed clock inputs,
# static straps, per-port sender hold limits, the tap window) used to be forbidden.  `plan_decl` is the kit's own sdc_lint.json (or
# its subset): only the DECLARATION keys below are taken from it, each one feeds the very same check the kit-mode lint runs, and
# a construct whose row is not declared stays an error.  Identity keys (ports, period, insertion, uncertainty) are never read from it.
WRITTEN_DECL_KEYS = ("straps", "forwarded_clock_outputs", "landed_clock_inputs", "ring_clock_ports", "port_period_mult",
                     "edge_clock_cdc", "edge_clock_latency_ps", "tap_window_ps", "tap_window_in_ps", "tap_window_port_ps",
                     "tap_offset_ps", "port_latency_ps", "hold_in_min_ps", "hold_out_min_ps", "seam_hold_ps",
                     "hold_in_min_ports_ps")
WRITTEN_DECL_IGNORED = ("period_ps", "insertion_ps", "insertion_ff_ps", "insertion_tol_ps", "clock_ports", "inputs", "outputs",
                        "unc_setup_ps", "unc_hold_ps", "time_unit_ps", "io_floor_ps")


def written_decl_ctx(plan_decl, ports, hold_basis=None):
    """-> (lint keyword dict, normalised ports, errors).  plan_decl: the plan's declaration rows (kit sdc_lint.json subset).
    The database spells a one-bit bus port 'X[0]'; the plan names it 'X'.  A declared clock port is matched to the database
    port of either spelling (bus-whole afterwards, `get_ports {X[0]}` resolves to it); a declared forwarded clock OUTPUT leaves
    the data / clock port lists, it is the generated clock's target.  A declared name the database does not have is an error.
    hold_basis 'legacy' (COORD 1224: -40 is the harder assumption): the plan's per-port sender hold limits are NOT taken, every input
    keeps the -insertion_tol contract; None / 'plan' takes them (they are the plan row's own sender_min / ring_hold basis)."""
    err, kw = [], {}
    if hold_basis not in (None, "plan", "legacy"):
        err.append(f"plan_decl: hold_basis {hold_basis!r} is not plan / legacy")
    dbc, dbi, dbo = list(ports["clock_ports"]), list(ports["inputs"]), list(ports["outputs"])
    for k, v in (plan_decl or {}).items():
        if k in WRITTEN_DECL_IGNORED:
            continue
        if k not in WRITTEN_DECL_KEYS:
            err.append(f"plan_decl: key {k} is not a declaration the written lint can judge (fail-closed)")
        elif v not in (None, [], {}) and not (hold_basis == "legacy" and k == "hold_in_min_ports_ps"):
            kw[k] = v
    def spell(n):
        return {n, n + "[0]"}
    fwd = list(kw.get("forwarded_clock_outputs") or [])
    for n in fwd:
        if not (spell(n) & (set(dbc) | set(dbo))):
            err.append(f"plan_decl: forwarded clock output {n} is not a database port")
    dbc = [p for p in dbc if p not in {s for n in fwd for s in spell(n)}]
    dbo = [p for p in dbo if p not in {s for n in fwd for s in spell(n)}]
    clk_names = set(kw.get("landed_clock_inputs") or []) | set(kw.get("ring_clock_ports") or []) | set(kw.get("port_period_mult") or {}) \
        | set(kw.get("edge_clock_cdc") or {}) | set(kw.get("edge_clock_latency_ps") or {}) | set(kw.get("tap_window_port_ps") or {}) \
        | set(kw.get("tap_offset_ps") or {}) | set(kw.get("port_latency_ps") or {})
    for n in sorted(clk_names):
        if n + "[0]" in dbc and n not in dbc:
            dbc = [n if p == n + "[0]" else p for p in dbc]
    for n in list(kw.get("landed_clock_inputs") or []):
        if n not in dbc:
            err.append(f"plan_decl: landed clock input {n} is not a database clock port")
    for n in list(kw.get("straps") or []):
        if n not in dbi:
            err.append(f"plan_decl: strap {n} is not a database input port")
    return kw, dict(clock_ports=dbc, inputs=dbi, outputs=dbo), err


def lint_written_sdc(sdc_path, ports, *, db_sha256, design_name, insertion_ps, db_path=None, period_ps=833.0,
                     insertion_tol_ps=40.0, unc_setup_ps=None, unc_hold_ps=None, plan_decl=None, hold_basis=None):
    """lint an OpenROAD / OpenSTA write_sdc file (the router's 6_final.sdc) with the SAME checks as a generated kit SDC.
    ports: {clock_ports, inputs, outputs} of the database.  The result carries the SDC sha256 and the database sha256, so a
    PASS names exactly which bytes were judged for which database.  Unknown commands stay errors (lint(written_sdc=True) only
    adds the exact write_sdc spellings: current_design NAME, set_propagated_clock [get_clocks X], '-min|-max -add_delay',
    [list [get_ports ..] ..], 'set_clock_uncertainty -setup N clk', the four rise/fall combinations of one seam uncertainty)."""
    raw = Path(sdc_path).read_bytes()
    text = raw.decode()
    if design_name is None or insertion_ps is None:
        raise ValueError("lint_written_sdc needs design_name and insertion_ps: both come from the plan / record, never from the SDC under test")
    ins = float(insertion_ps)
    db_check = "claimed (not hashed)"
    pre = []
    if db_path is not None:
        h = hashlib.sha256()
        with open(db_path, "rb") as fh:
            for blk in iter(lambda: fh.read(1 << 22), b""):
                h.update(blk)
        if h.hexdigest() != db_sha256:
            pre.append(f"db: {db_path} sha256 {h.hexdigest()} != claimed {db_sha256}")
        db_check = "hashed from " + str(db_path)
    decl_kw, lport, decl_err = ({}, dict(clock_ports=list(ports["clock_ports"]), inputs=list(ports["inputs"]),
                                         outputs=list(ports["outputs"])), [])
    if plan_decl:
        decl_kw, lport, decl_err = written_decl_ctx(plan_decl, ports, hold_basis)
    kw = dict(period_ps=period_ps, insertion_ps=ins, insertion_tol_ps=insertion_tol_ps,
              clock_ports=lport["clock_ports"], inputs=lport["inputs"], outputs=lport["outputs"],
              unc_setup_ps=unc_setup_ps, unc_hold_ps=unc_hold_ps, time_unit_ps=1.0, design_name=design_name, written_sdc=True, **decl_kw)
    try:
        err = lint(text, **kw)
    except Exception as e:                      # a parser limit is a FAIL with the reason, never a pass
        err = [f"sdc_lint could not evaluate the SDC: {e}"]
    err = pre + decl_err + err
    return dict(verdict="PASS" if not err else "FAIL", mode="written sdc (derived context)", db_check=db_check, n_errors=len(err), errors=err[:200],
                sdc=str(sdc_path), sdc_sha256=hashlib.sha256(raw).hexdigest(), db_sha256=db_sha256,
                ports_sha256=hashlib.sha256(json.dumps({k: sorted(set(ports.get(k) or ())) for k in ("clock_ports", "inputs", "outputs")},
                                                       sort_keys=True).encode()).hexdigest(),
                unc_setup_ps=unc_setup_ps, unc_hold_ps=unc_hold_ps, insertion_ps=ins, period_ps=period_ps,
                **({"plan_decl_sha256": hashlib.sha256(json.dumps({k: v for k, v in plan_decl.items() if k in WRITTEN_DECL_KEYS},
                                                                  sort_keys=True).encode()).hexdigest(),
                    "plan_decl_keys": sorted(k for k in plan_decl if k in WRITTEN_DECL_KEYS),
                    "hold_basis": hold_basis or "plan"} if plan_decl else {}))


def _ports_of(path):
    d = json.loads(Path(path).read_text())
    keys = ("clock_ports", "inputs", "outputs")
    if all(k in d for k in keys):
        return {k: d[k] for k in keys}
    for x in (d.get("corners") or {}).values():
        if x.get("done") and all(k in x for k in keys):
            return {k: x[k] for k in keys}
    raise SystemExit(f"{path}: no clock_ports/inputs/outputs")


def main_written(argv):
    ap = argparse.ArgumentParser(prog="sdc_lint.py written", description="lint an OpenROAD write_sdc file (6_final.sdc)")
    ap.add_argument("--sdc", required=True)
    ap.add_argument("--ports", required=True, help="ports json or a sign-off record")
    ap.add_argument("--db-sha256", required=True, help="sha256 of the database whose SDC this is")
    ap.add_argument("--design", required=True, help="the signed design name current_design must carry (from the record, not the SDC)")
    ap.add_argument("--db", help="the database file: hashed and compared with --db-sha256")
    ap.add_argument("--unc-setup", type=float, help="setup uncertainty the SDC must carry (default policy)")
    ap.add_argument("--unc-hold", type=float)
    ap.add_argument("--insertion-ps", type=float, required=True, help="the contract virtual-clock insertion from the plan / record (never read from the SDC under test)")
    ap.add_argument("--period-ps", type=float, default=833.0)
    ap.add_argument("--plan-decl", help="the kit's sdc_lint.json (plan declaration rows: forwarded clock outputs, landed clock inputs, "
                                        "straps, per-port hold limits, tap window); without it every such construct stays an error")
    ap.add_argument("--hold-basis", choices=("plan", "legacy"), default="plan",
                    help="legacy: ignore the plan's per-port sender hold limits, every input keeps the -insertion_tol contract (COORD 1224)")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    res = lint_written_sdc(a.sdc, _ports_of(a.ports), db_sha256=a.db_sha256, design_name=a.design, insertion_ps=a.insertion_ps, db_path=a.db,
                           period_ps=a.period_ps, unc_setup_ps=a.unc_setup, unc_hold_ps=a.unc_hold,
                           plan_decl=json.loads(Path(a.plan_decl).read_text()) if a.plan_decl else None, hold_basis=a.hold_basis)
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    for e in res["errors"][:20]:
        print(f"SDC_LINT ERROR {e}")
    print(f"SDC_LINT {res['verdict']} {a.sdc} errors {res['n_errors']} sdc_sha256 {res['sdc_sha256']} db_sha256 {a.db_sha256}")
    return 0 if res["verdict"] == "PASS" else 1


def main(argv=None):
    if (argv if argv is not None else sys.argv[1:])[:1] == ["written"]:
        return main_written((argv if argv is not None else sys.argv[1:])[1:])
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("kitdir")
    ap.add_argument("--liberty", nargs="*", default=[])
    a = ap.parse_args(argv)
    libs = [x for x in a.liberty if x]
    err = lint_kit_files(a.kitdir, libs)
    for e in err:
        print(f"SDC_LINT ERROR {e}")
    print(f"SDC_LINT {'FAIL' if err else 'PASS'} {a.kitdir} errors {len(err)} liberty {len(libs)}")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main())
