#!/usr/bin/env python3
"""LATCH-FLOP (COORD, FABLE-STRATEGY class decision 4, OWNER 12-05 "area, cycles, speed are free"): turn a latch or a
half-cycle capture that fails setup into a FULL-CYCLE rising-edge flop at +1 cycle, die-agnostic, default OFF.

Why.  A transparent-low latch (ot_dp_lk, ft hop lockup, core input lockup) launches at T/2 and a falling-edge landing-ring
writer (clock.ring_hold.write_edge "fall", WFALL=1) captures at T/2: both give the path ONE HALF CYCLE.  The only arm that
closed setup at CTS replaced latches by full-cycle flops (REP-KV2 prC_ea, worst -36.1 ps); S81 leaf t46 post-place fails 309
of 309 endpoints on a falling-edge ring flop (u_cland_ft2_i ... sd_c, DFFLQN, in_delay 166.6 ps), -162.58 ps.  Register
insertion (tools/netpipe) refuses these paths (residue LATCH-START / LATCH-END), so a separate transform is needed.

Plan knob (absent / enable false = byte-identical, nothing changes):

  clock.latch_flop = {
    "enable": true,
    "ring_write_rise": ["<receiver type>", ...],   # K2: those types' landing rings write on the RISING fclk edge
                                                    #     (clock_landings.ring_write_fall -> False for them); cycle
                                                    #     bookkeeping = count_align re-plan (book_ca): K + 1, lat + 1
    "lk": {"<type>": ["<glob of ot_dp_lk instance>", ...]},   # K1: ot_dp_lk -> ot_dp_lkf (rewrite_rtl): +1 cycle
    "lk_ports": {"<type>": {"<module>": ["<port>", ...]}},    # K1': core_input_lockup ports: latch -> flop (+1)
    "hop_flop": {"<type>": {"<slot>": [k, ...]}},             # K1'': ft hop latch -> full-cycle hop flop; compiled into
                                                               #     clock.ft_hop_lockup.xtap_flop (existing mechanism)
    "origin_sync": {"<region>": 1}                  # K3: count-aligned origin synchroniser +1 stage (edge PAD + 1)
  }

Kinds and their exact cycle effect (every one is "+1 on the converted path, 0 elsewhere"):
  K1  latch (transparent-low) -> rising flop: data launched on a rising edge was visible to the next rising capture through
      the latch at T/2 (0 cycles); the flop shows it one edge later: +1.  Shape is checked fail-closed (clock enable, one
      D, Q to rising-edge capture); anything else is REFUSED, never guessed.
  K2  falling ring writer -> rising writer: the fall write times lag L + T/2, so count_align_plan's fall K is the rise K or
      one below it (test_count_align_writefall); re-planning with the writer on the rising edge gives K + 1 and lat_cycles
      + 1 on the crossings whose rise window needs it and +0 on the others; strap_ca_k_<bus> changes with it.  book_ca
      reports the exact number per crossing (no +1 by rule).
  K3  origin synchroniser: edge PAD + 1 (strap_ca_pad); the tree crossing's latency + 1, K unchanged (count_align_bind
      test_edge_pad_delays_child_origin_and_adds_tree_cycles_only); the sf negedge stage itself stays (by design).
Equivalence: register-first, EQUIVALENCE_PENDING (owner 12-03); the ledger writes EQUIVALENCE_PENDING.json in the existing
format.  Mutants that must still FAIL the +1 relation: wire, two stages, falling-edge flop, latch kept (bench_delay1).

CLI:  latch_flop.py census NETCENSUS.tsv [--json]      latch / half-cycle residue types per die
      latch_flop.py rtl IN.sv OUT.sv --match 'u_lk_*' [--ledger L.json]
      latch_flop.py netlist IN.json OUT.json --top T --clock clk [--match GLOB ...] [--ledger L.json]
      latch_flop.py book ROWS.json --fall-before a,b --fall-after a [--edge-pad r=1] [--out BOOK.json]
"""
import argparse
import copy
import csv
import fnmatch
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

LKF = "ot_dp_lkf"
LKF_CELL = """// ot_dp_lkf (LATCH-FLOP): full-cycle rising-edge flop in place of the transparent-low lockup latch ot_dp_lk.  +1 cycle
// (the latch showed d to the next rising capture at T/2; the flop shows it one edge later).  EQUIVALENCE_PENDING.
(* keep_hierarchy, keep *)
module ot_dp_lkf #(parameter integer W = 1) (
    input  wire         clk,
    input  wire [W-1:0] d,
    output reg  [W-1:0] q
);
    always @(posedge clk) q <= d;
endmodule
"""
SPEC_KEYS = ("enable", "ring_write_rise", "lk", "lk_ports", "hop_flop", "origin_sync", "note")


class LatchFlopError(ValueError):
    pass


# ---------------------------------------------------------------------------------------------------------------- knob
def spec(plan):
    """clock.latch_flop of a plan -> normalised dict, or None when absent / not enabled (default OFF).  Fail closed on any
    unknown key or wrong shape (a typo must not silently leave a latch in place)."""
    cfg = ((plan or {}).get("clock") or {}).get("latch_flop")
    if cfg is None or cfg.get("enable") is not True:
        return None
    bad = sorted(set(cfg) - set(SPEC_KEYS))
    if bad:
        raise LatchFlopError(f"clock.latch_flop: unknown key(s) {bad}")
    s = dict(ring_write_rise=[], lk={}, lk_ports={}, hop_flop={}, origin_sync={})
    for k in s:
        if k in cfg:
            s[k] = cfg[k]
    if not (isinstance(s["ring_write_rise"], list) and all(isinstance(t, str) for t in s["ring_write_rise"])):
        raise LatchFlopError("clock.latch_flop.ring_write_rise must be a list of type names")
    for k in ("lk", "lk_ports", "hop_flop", "origin_sync"):
        if not isinstance(s[k], dict):
            raise LatchFlopError(f"clock.latch_flop.{k} must be an object")
    for tn, globs in s["lk"].items():
        if not (isinstance(globs, list) and globs and all(isinstance(g, str) and g for g in globs)):
            raise LatchFlopError(f"clock.latch_flop.lk[{tn}] must be a non-empty list of instance globs")
    for tn, m in s["origin_sync"].items():
        if not (isinstance(m, int) and not isinstance(m, bool) and m >= 1):
            raise LatchFlopError(f"clock.latch_flop.origin_sync[{tn}] must be an integer >= 1")
    return s


def rises(plan, tn):
    """True when type tn's landing ring writer is converted from the falling to the rising fclk edge (K2)."""
    s = spec(plan)
    return bool(s) and any(tn == t or tn.startswith(t + "__") for t in s["ring_write_rise"])   # split copy <type>__<suffix>


def lk_globs(plan, tn):
    """instance globs of ot_dp_lk of type tn to convert (K1); () when off"""
    s = spec(plan)
    return tuple(s["lk"].get(tn, ())) if s else ()


def hop_flop_entries(plan):
    """K1'': {type: {slot: [k]}} the ft hop latches to become full-cycle hop flops, in the format of the existing
    clock.ft_hop_lockup.xtap_flop (schema.ft_hop_xtap reads it; lane_natural / latency table count the +1)."""
    s = spec(plan)
    return {tn: {sl: sorted(set(int(k) for k in ks)) for sl, ks in m.items()} for tn, m in (s["hop_flop"] if s else {}).items()}


def compile_plan(plan):
    """-> a COPY of the plan with the K1'' entries merged into clock.ft_hop_lockup.xtap_flop (the mechanism that already
    prices the +1 register in latency.lanes via ft_xtap.py event / gen.latency_table).  Absent knob = the same object
    content (returned as a deep copy, nothing changed)."""
    out = copy.deepcopy(plan)
    ent = hop_flop_entries(plan)
    if not ent:
        return out
    lk = out.setdefault("clock", {}).setdefault("ft_hop_lockup", {})
    xt = lk.setdefault("xtap_flop", {})
    for tn, m in ent.items():
        for sl, ks in m.items():
            xt.setdefault(tn, {})[sl] = sorted(set(xt.get(tn, {}).get(sl, [])) | set(ks))
    return out


# --------------------------------------------------------------------------------------------------------- RTL rewrite
_INST = re.compile(r"(?m)^(?P<ind>[ \t]*)ot_dp_lk\b(?P<par>\s*#\s*\((?:[^()]|\([^()]*\))*\))?\s+(?P<name>\\?[A-Za-z_][\w$.\[\]\\]*)\s*\(")


def rewrite_rtl(text, match):
    """ot_dp_lk instances whose name matches any glob of `match` -> ot_dp_lkf (same ports, same parameters).  Adds the
    ot_dp_lkf module once when anything was converted.  Fail closed: a glob that matches nothing raises.
    -> (new text, [converted instance names])"""
    if isinstance(match, str):
        match = [match]
    done, hit = [], defaultdict(int)

    def sub(m):
        nm = m.group("name").lstrip("\\")
        for g in match:
            if fnmatch.fnmatchcase(nm, g):
                hit[g] += 1
                done.append(nm)
                return f"{m.group('ind')}{LKF}{m.group('par') or ''} {m.group('name')} ("
        return m.group(0)
    new = _INST.sub(sub, text)
    miss = [g for g in match if not hit[g]]
    if miss:
        raise LatchFlopError(f"latch_flop: no ot_dp_lk instance matches {miss}")
    if done and not re.search(r"\bmodule\s+ot_dp_lkf\b", new):
        new = new.rstrip("\n") + "\n" + LKF_CELL
    return new, done


# ----------------------------------------------------------------------------------------------- yosys JSON netlist
_LATCH = {"$_DLATCH_N_": "N", "$_DLATCH_P_": "P"}


def convert_netlist(design, top, clock="clk", match=None, mutant=None):
    """yosys write_json design: every $_DLATCH_N_/_P_ whose enable is the net of port `clock` (and, when `match`, whose cell
    name matches a glob) becomes a $_DFF_P_ on the same clock, same D and Q (+1 cycle).  Fail closed on a latch whose enable
    is not that clock or whose D / Q is not a single bit.  mutant in (None, "wire", "negedge", "two"): the bench controls.
    -> (design copy, [converted cell names])"""
    d = copy.deepcopy(design)
    m = d["modules"][top]
    cb = m["ports"][clock]["bits"]
    if len(cb) != 1 or not isinstance(cb[0], int):
        raise LatchFlopError(f"clock port {clock} must be one net bit")
    nxt = 1 + max([b for n in m["netnames"].values() for b in n["bits"] if isinstance(b, int)] + [b for p in m["ports"].values() for b in p["bits"] if isinstance(b, int)] + [b for c in m["cells"].values() for v in c["connections"].values() for b in v if isinstance(b, int)])
    pats = [match] if isinstance(match, str) else list(match or [])
    done = []
    for name in sorted(m["cells"]):
        c = m["cells"][name]
        if c["type"] not in _LATCH:
            continue
        if pats and not any(fnmatch.fnmatchcase(name, g) for g in pats):
            continue
        cn = c["connections"]
        if cn["E"] != cb:
            raise LatchFlopError(f"latch {name}: enable is not the clock net of port {clock} (refused, not guessed)")
        if len(cn["D"]) != 1 or len(cn["Q"]) != 1:
            raise LatchFlopError(f"latch {name}: D/Q must be one bit")
        dpin, q = cn["D"], cn["Q"]
        if mutant == "wire":
            # Q net driven by D: alias via a buffer cell
            m["cells"][name] = {"type": "$_BUF_", "parameters": {}, "attributes": {}, "port_directions": {"A": "input", "Y": "output"}, "connections": {"A": dpin, "Y": q}}
        elif mutant == "two":
            mid = nxt; nxt += 1
            m["cells"][name] = {"type": "$_DFF_P_", "parameters": {}, "attributes": {}, "port_directions": {"C": "input", "D": "input", "Q": "output"}, "connections": {"C": cb, "D": dpin, "Q": [mid]}}
            m["cells"][name + "$2"] = {"type": "$_DFF_P_", "parameters": {}, "attributes": {}, "port_directions": {"C": "input", "D": "input", "Q": "output"}, "connections": {"C": cb, "D": [mid], "Q": q}}
        else:
            m["cells"][name] = {"type": "$_DFF_N_" if mutant == "negedge" else "$_DFF_P_", "parameters": {}, "attributes": {},
                                "port_directions": {"C": "input", "D": "input", "Q": "output"}, "connections": {"C": cb, "D": dpin, "Q": q}}
        done.append(name)
    return d, done


# -------------------------------------------------------------------------------------------------------------- ledger
class Ledger:
    """cycle bookkeeping of one conversion: (kind, scope, delta cycles).  write() emits the EQUIVALENCE_PENDING.json
    of the existing REP-KV2 / NETPIPE format."""

    def __init__(self, lane="LATCH-FLOP", plan_sha=""):
        self.rows, self.lane, self.plan_sha = [], lane, plan_sha

    def add(self, kind, scope, cycles=1, n=1):
        self.rows.append(dict(kind=kind, where=scope, cycles=int(cycles), count=int(n)))

    def total(self):
        return sum(r["cycles"] * r["count"] for r in self.rows)

    def doc(self, lag_missing=()):
        return dict(equivalence="PENDING", changes=self.rows, lag_consumers_missing=list(lag_missing),
                    plan_sha=self.plan_sha, lane=self.lane, rule="register-first, equivalence PENDING (owner 12-03)")

    def write(self, path, **kw):
        Path(path).write_text(json.dumps(self.doc(**kw), indent=1) + "\n")


# ------------------------------------------------------------------------- count-align / latency / strap bookkeeping
def _plan_rows(rows, T, fall, edge_pad, pad=0, wander=0.05, ap=None, sync_ap=26.5):
    import count_align_plan as CAP
    import count_align_bind as CB
    CAP.WRITE_FALL = frozenset(fall)
    try:
        s, out, regs = CAP.plan([dict(r) for r in rows], T, T / 8 if ap is None else ap, wander, sync_ap, pad, edge_pad or None)
    finally:
        CAP.WRITE_FALL = frozenset()
    s.update(period_ps=T, aperture_ps=T / 8 if ap is None else ap, sync_aperture_ps=sync_ap, pad=pad)
    return CB.plan_doc(s, out, regs)


def book_ca(rows, T=833.0, fall_before=(), fall_after=(), edge_pad_before=None, edge_pad_after=None, pad=0, samples=600):
    """Cycle bookkeeping of the count-aligned crossings when ring writers go fall -> rise (K2) and/or an origin
    synchroniser gets +1 stage (K3): re-plan both ways with the SAME crossing rows (the plan is the single source of K,
    lat_cycles, PAD), bind and verify the new one (identity, loops, ring-window simulation with the fall ports that remain).
    -> dict(before, after, delta: per crossing K / lat_cycles / strap_ca_k change, per region PAD change, cycles, verify)"""
    import count_align_bind as CB
    p0 = _plan_rows(rows, T, fall_before, edge_pad_before, pad)
    p1 = _plan_rows(rows, T, fall_after, edge_pad_after, pad)
    b0, b1 = CB.bind(p0), CB.bind(p1)
    v0 = CB.verify(b0, samples, fall_ports=set(fall_before))
    v1 = CB.verify(b1, samples, fall_ports=set(fall_after))
    dk, dl = {}, {}
    for pid, c0 in b0["ports"].items():
        c1 = b1["ports"][pid]
        if (c0["K"], c0["sched_lat"]) != (c1["K"], c1["sched_lat"]):
            dk[pid] = dict(K=[c0["K"], c1["K"]], sched_lat=[c0["sched_lat"], c1["sched_lat"]])
        dl[pid] = c1["sched_lat"] - c0["sched_lat"]
    dpad = {x: [r0["pad"], b1["regions"][x]["pad"]] for x, r0 in b0["regions"].items() if r0["pad"] != b1["regions"][x]["pad"]}
    return dict(schema="latch_flop.book_ca.v1", period_ps=T, converted_fall_to_rise=sorted(set(fall_before) - set(fall_after)),
                changed_ports=dk, changed_pad=dpad, cycles_total=sum(dl.values()), cycles_per_port=dl,
                verify_before=v0, verify_after=v1,
                # the new bind is the source of the die latency table: count_align_bind.annotate_table(table, bind_after)
                # re-prices every crossing (lat_cycles = sched_lat) and strap_ties(ca, plan) re-derives strap_ca_k_* / strap_ca_pad
                bind_after={k: v for k, v in b1.items() if not k.startswith("_")},
                ok=not v1["identity_and_loop_errors"] and v1["sim_window_violations"] == 0)


# ----------------------------------------------------------------------------------------------------------- census
def census(tsv, residues=("LATCH-START", "LATCH-END", "CLK-LATENCY")):
    """NETCENSUS.tsv -> {die: {residue: [(type, measured_setup_wns_ps, meas_frame_wns)]}} + per-die distinct latch types"""
    rows = [r for r in csv.reader(open(tsv), delimiter="\t") if r and not r[0].startswith("#")]
    h = rows[0]
    ix = {k: i for i, k in enumerate(h)}
    out = defaultdict(lambda: defaultdict(list))
    latch_types = defaultdict(set)
    for r in rows[1:]:
        res = r[ix["residue"]]
        for k in residues:
            if k in res:
                out[r[0]][k].append((r[ix["type"]], r[ix["measured_setup_wns_ps"]], r[ix["meas_frame_wns"]]))
                if k.startswith("LATCH"):
                    latch_types[r[0]].add(r[ix["type"]])
    return {d: dict(v) for d, v in out.items()}, {d: sorted(v) for d, v in latch_types.items()}


# ------------------------------------------------------------------------------------------------------------- CLI
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("census"); c.add_argument("tsv"); c.add_argument("--json", action="store_true")
    r = sub.add_parser("rtl"); r.add_argument("src"); r.add_argument("dst"); r.add_argument("--match", action="append", required=True); r.add_argument("--ledger")
    n = sub.add_parser("netlist"); n.add_argument("src"); n.add_argument("dst"); n.add_argument("--top", required=True); n.add_argument("--clock", default="clk")
    n.add_argument("--match", action="append"); n.add_argument("--ledger")
    b = sub.add_parser("book"); b.add_argument("rows"); b.add_argument("--fall-before", default=""); b.add_argument("--fall-after", default="")
    b.add_argument("--edge-pad", action="append", default=[]); b.add_argument("--period", type=float, default=833.0); b.add_argument("--out")
    a = ap.parse_args(argv)
    if a.cmd == "census":
        res, lt = census(a.tsv)
        if a.json:
            print(json.dumps(dict(residues=res, latch_types=lt), indent=1)); return 0
        for d in sorted(res):
            print(d, {k: len(v) for k, v in res[d].items()}, "distinct latch types:", len(lt.get(d, [])))
        return 0
    if a.cmd == "rtl":
        txt, done = rewrite_rtl(Path(a.src).read_text(), a.match)
        Path(a.dst).write_text(txt)
        if a.ledger:
            L = Ledger(); L.add("lk->flop", f"{a.src}: {len(done)} ot_dp_lk instance(s)", 1, len(done)); L.write(a.ledger)
        print(f"converted {len(done)} ot_dp_lk -> {LKF}"); return 0
    if a.cmd == "netlist":
        d, done = convert_netlist(json.load(open(a.src)), a.top, a.clock, a.match)
        json.dump(d, open(a.dst, "w"))
        if a.ledger:
            L = Ledger(); L.add("latch->flop", f"{a.top}: {len(done)} latch cell(s)", 1, len(done)); L.write(a.ledger)
        print(f"converted {len(done)} latch cell(s) -> $_DFF_P_"); return 0
    if a.cmd == "book":
        import count_align_plan as CAP
        rows = json.load(open(a.rows))
        sp = lambda s: [x for x in s.split(",") if x]
        ep = CAP.parse_edge_pad(a.edge_pad)
        r_ = book_ca(rows, a.period, sp(a.fall_before), sp(a.fall_after), None, ep or None)
        txt = json.dumps(r_, indent=1, default=list)
        (Path(a.out).write_text(txt + "\n") if a.out else print(txt))
        return 0 if r_["ok"] else 2


if __name__ == "__main__":
    sys.exit(main())
