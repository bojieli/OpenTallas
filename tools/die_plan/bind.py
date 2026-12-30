#!/usr/bin/env python3
"""bind: the as-built die RTL, re-partitioned by a die plan (generic for all four dies; BINDER 10-23).

    python3 tools/die_plan/bind.py elab   PLAN.json --out DIR [--mem 32]      Yosys: as-built top + RTL -> DIR/asbuilt.json
    python3 tools/die_plan/bind.py bind   PLAN.json --out DIR [--strict]      partitions RTL + die top + DIR/bind_report.json
    python3 tools/die_plan/bind.py verify PLAN.json --out DIR [--mem 32]      re-elaborate the generated RTL, prove connectivity
    python3 tools/die_plan/bind.py all    PLAN.json --out DIR                 elab + bind + verify (+ Verilator lint)

Inputs (die_plan.json, key `asbuilt`; README "As-built binding"):
  netlist / top / rtl_roots / files / prefer / defines / substitute   the as-built die top and its RTL
  dissolve      structural parents descended through (their leaves go to different partitions)
  alias         {die master: RTL module}: GEN aliases of an RTL module (same ports, no parameters), renamed in the die top
  transport     die transport the plan replaces (relays, landings, reset repeaters, stations, wire forwarders): module
                regex -> the out <- in port map (output regex: input, backrefs allowed) and the register stages (0 = a
                wire); removed, every path through them collapsed to its source
  reducers      fault-OR trees: module regex -> OR of the inputs; removed and re-emitted per sink partition
  clocks        clock source pins (regex on "path.port") -> domain; a partition loads one die clock per domain
  resets        reset source pins replaced by the partition's own synchroniser (polarity low/high)
  substitute_inst  per-INSTANCE plan variant of a leaf master ({"inst": path regex, "module": variant}; ports a subset)
  internal_primitive_constants  opt-in: preserve existing literals inside Yosys glue primitives; named leaf pins stay strict
  pack_by_sink  opt-in: a partition pair's crossing source pins are packed in the order of their sink pins (destination-
                relative leaf, port), so every replica of a destination type receives one in-bus bit order
  type_canon    opt-in: instances of one plan type whose signatures differ only by NAMES (Yosys/Slang auto glue names
                such as $auto$opt_expr.cc:768:replace_const_cells$N / $N, or a whole-partition leaf-index prefix u_lf3 vs
                u_lf4) are compared under structural names (canon_names) and, when the complete signature is equal
                under that renaming, bind as one module; fails closed (ambiguous cells keep their names)
  straps        constant leaf inputs that are declared position straps (-> partition parameters); others are TIED
  map           {"parts": {path prefix: partition | [partition, local name]}, "rules": [[regex, partition], ...]}: every leaf / glue cell of the
                as-built die maps to exactly one partition (longest prefix, then the first rule)

Outputs (DIR): one module per partition TYPE (`<type.module>.sv`; replicated instances share it, per-instance values are
parameters), `<die>_bound_top.sv`, `bind_cells.sv` (ot_dp_st boundary flop / station, ot_dp_dly intra-partition delay),
`bind.f` (file list), `bind_report.json` (connectivity proof, crossings, latency deltas), `bind_latency.json`.

Construction rules:
  * leaves are the original modules, unchanged, with the parameters Yosys derived for the as-built instance;
  * an intra-partition net is wired as the as-built die wired it; transport stages inside one partition are kept as an
    ot_dp_dly of the same depth (the as-built latency of an intra-partition path is unchanged);
  * every net crossing a partition boundary becomes a bus pair: out boundary flop in the source partition, in boundary
    flop in the destination (data + one epoch bit, reset-less data).  The as-built stages of that path (relays,
    landings) are removed; old and new stage counts are recorded per bus in bind_latency.json, never hidden;
  * clock loads take their partition's clock port, replaced resets the partition's synchronised reset;
  * no constant is generated: an as-built constant on a leaf input is either a declared strap (a parameter) or TIED.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind_elab as E  # noqa: E402
import elab_fresh as EF  # noqa: E402  (ELAB-FRESH 12-25)
import latency_policy as LP  # noqa: E402
import pad_table_check as PTC  # noqa: E402  (PAD-TABLE-STOP 12-25)
import latency_tol as LT  # noqa: E402  (BIND-TOL: per-lane receiver tolerance)
import bind_position_bank as PB  # noqa: E402
import bind_pad_tail_split as TS  # noqa: E402
import bind_intra_stations as IS  # noqa: E402
import die_pad as DP  # noqa: E402  (DIEPAD 12-24: pads of counted sink units as die-top stations)

SCHEMA = "opentallas.die_plan.bind.v1"

CELLS = """`timescale 1ns/1ps
`default_nettype none
// GENERATED by tools/die_plan/bind.py.  Do not edit.
// ot_dp_st: partition boundary flop / ft station: W reset-less data bits + one epoch bit (cleared by the partition's
// synchronised reset, then loading ea).  Identical to tools/die_plan/gen_rtl.py ot_dp_st, incl. its (* keep_hierarchy,
// keep *) (CP1-R10 face_guard; QC-KITS 10-25: without it Yosys flattened the bound kits and opt_merge folded replicated
// per-destination boundary registers -- QC sle_ctl b_hw_hc1/2/3_o all fed from the hc0 flops: face_guard 7,853 fails
// (feedthrough 4,859 / shared 2,937) -> 179 with it, the rest = plan-vs-bound width spares).
(* keep_hierarchy, keep *)
module ot_dp_st #(parameter integer W = 1) (
    input  wire         clk,
    input  wire         rst_n,
    input  wire [W-1:0] d,
    input  wire         ea,
    output reg  [W-1:0] q,
    output reg          eq
);
    always @(posedge clk) q <= d;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) eq <= 1'b0; else eq <= ea;
endmodule
// ot_dp_rsync: a reset spine landing (asbuilt.reset_spines): W active-low resets, each asserted asynchronously and
// released after S (>= 2) clocks of the receiving partition.
module ot_dp_rsync #(parameter integer W = 1, parameter integer S = 2) (
    input  wire         clk,
    input  wire [W-1:0] a,
    output wire [W-1:0] q
);
    genvar g;
    generate for (g = 0; g < W; g = g + 1) begin : b
        reg [S-1:0] r;
        always @(posedge clk or negedge a[g])
            if (!a[g]) r <= {S{1'b0}}; else r <= {r[S-2:0], 1'b1};
        assign q[g] = r[S-1];
    end endgenerate
endmodule
// ot_dp_or: N-input OR of a re-emitted fault tree (an as-built reducer chain, removed and rebuilt per sink partition).
module ot_dp_or #(parameter integer N = 1) (
    input  wire [N-1:0] a,
    output wire         y
);
    assign y = |a;
endmodule
// ot_dp_and: N-input AND of a re-emitted AND join (an as-built AND reducer, e.g. link-up, rebuilt per sink partition).
module ot_dp_and #(parameter integer N = 1) (
    input  wire [N-1:0] a,
    output wire         y
);
    assign y = &a;
endmodule
// ot_dp_dly: D reset-less register stages (D >= 1): the as-built transport stages of an INTRA-partition path, kept.
module ot_dp_dly #(parameter integer W = 1, parameter integer D = 1) (
    input  wire         clk,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    reg [W-1:0] r [0:D-1];
    integer i;
`ifdef OT_DLY_CPL
    // QC-FW-CAP 11-23 store-complement relays (per-type plan verilog_defines OT_DLY_CPL; inert without it): stage k holds
    // the transported bit inverted when k is odd, so on a QN-only flop library (ASAP7 DFFHQN/DFFLQN) each stage-to-stage
    // hop is QN -> D with no inverter (the plain chain needs one INV per stage: 54-80k INV per QC fw type).  q is d delayed
    // D cycles exactly as before (same ports, stages and register names r[k]).  Stage 0 stays plain because its d is usually
    // a kept-hierarchy ot_dp_st output: a complemented r[0] would add an INV after the station's own (measured 6.5k on
    // slw_fw_v1).  One parity inverter is left at q when D is odd.
    always @(posedge clk) begin
        r[0] <= d;
        for (i = 1; i < D; i = i + 1) r[i] <= ~r[i-1];
    end
    assign q = (D % 2 == 0) ? ~r[D-1] : r[D-1];
`else
    always @(posedge clk) begin
        r[0] <= d;
        for (i = 1; i < D; i = i + 1) r[i] <= r[i-1];
    end
    assign q = r[D-1];
`endif
endmodule
`default_nettype wire
"""



# Yosys numbered cells without a source location in the name ($procdff$N ...) renumber on any edit of the elaborated RTL
# (QC-KITS-X 10-30: main 8bb9043d0 moved u_suvm $procdff$60311-13 -> 60305-07, same flops).  For align_r8: a table cell
# of that form (member source or sink) that is ABSENT from this bind is renamed to the bind's cell of the SAME parent and
# type (and pin) that the member's own crossing identifies, and the old -> new map must stay one-to-one over the whole
# table (a consistent renumbering); anything else stays R8_STALE / no such sink.
_AUTO_CELL = re.compile(r"^(.*)\.\$(\w+)\$(\d+)$")



class EmitBeat:
    """EMIT-HEARTBEAT-1123 (COORD: the no-progress watchdog killed the QC V4 seal bind, exit 143, after ~2.3 h of silent emit):
    one "EMIT n/N types (phase, t s)" line every $OT_BIND_EMIT_BEAT_S (60) s while emit() runs, so watchdogs and humans see it
    alive.  A daemon thread beats only while no worker is being forked (serial loop, bound top); the parallel emit beats from
    its own poll loop (bind_emit_par.run(beat=...)).  Never stored on the Binder (the forked workers snapshot its __dict__)."""

    def __init__(self, total, every=None, out=None):
        try:
            self.every = float(every if every is not None else os.environ.get("OT_BIND_EMIT_BEAT_S") or 60)
        except ValueError:
            self.every = 60.0
        import time as _t
        self._t = _t
        self.total, self.done, self.phase, self.out = total, 0, "types", out
        self.t0 = self.last = _t.time()
        self._stop, self._th = None, None

    def line(self):
        return f"EMIT {self.done}/{self.total} types ({self.phase}, {int(self._t.time() - self.t0)} s)"

    def beat(self, force=False):
        now = self._t.time()
        if force or (self.every > 0 and now - self.last >= self.every):
            self.last = now
            print(self.line(), file=self.out or sys.stdout, flush=True)

    def start(self):
        import threading
        if self._th is not None or self.every <= 0:
            return
        self._stop = threading.Event()

        def loop():
            while not self._stop.wait(min(self.every, 5.0)):
                self.beat()
        self._th = threading.Thread(target=loop, name="emit-beat", daemon=True)
        self._th.start()

    def stop(self):
        if self._th is not None:
            self._stop.set()
            self._th.join()
            self._th = None

class R8Renumber:
    def __init__(self, cells, canon):
        self.cells, self.canon = cells, canon
        self.map, self.back = {}, {}
        self.by_kind = defaultdict(list)
        for path, ci in cells.items():
            mm = _AUTO_CELL.match(path)
            if mm:
                self.by_kind[(mm[1], mm[2])].append(path)

    def _bind(self, old, new):
        ok = self.map.setdefault(old, new) == new
        return self.back.setdefault(new, old) == old and ok

    def _kind(self, cell):
        mm = _AUTO_CELL.match(cell)
        return (mm[1], mm[2]) if mm else None

    def same_source(self, src, tsrc):
        """bind driver pin `src` vs table source pin `tsrc`"""
        if self.canon(src) == self.canon(tsrc):
            return True
        (old, op), (new, np_) = tsrc.rsplit(".", 1), src.rsplit(".", 1)
        k = self._kind(old)
        if k is None or op != np_ or k != self._kind(new) or old in self.cells:
            return False    # not numbered, other parent/type/pin, or the table's cell still exists (a different one)
        return self._bind(old, new)

    def sink(self, old, drives):
        """table sink cell `old` absent from the bind: the unique same-parent/type cell for which drives(path) holds"""
        k = self._kind(old)
        if k is None or old in self.cells:
            return None
        cs = [c for c in self.by_kind.get(k, ()) if drives(c)]
        if len(cs) != 1 or not self._bind(old, cs[0]):
            return None
        return self.cells[cs[0]]

class BindError(Exception):
    pass


def core_input_pipe_text(declared, emit_stop=None):
    """bind_core_input_pipe.json.  An emit that stopped (BindError) has declared only the types before the stop (parallel emit:
    only the chunks before the failing one), so a record written from them under-counts the added cycles, and an absent file
    reads as "no added cycles".  -> text no reader can parse; else the record; None = nothing declared, no file."""
    if emit_stop is not None:
        return f"INCOMPLETE bind_core_input_pipe: emit stopped, the declared cycles are partial: {emit_stop}\n"
    return json.dumps(declared, indent=1, sort_keys=True) + "\n" if declared else None


class AdvisoryErrors(list):
    """B.errors: a latency-derived message (latency_policy.is_advisory) goes to .advisories instead of the error list (OWNER 12-06:
    latency is advisory; OT_LATENCY_STRICT=1 restores the hard errors).  Every append / extend / += site is covered."""

    def __init__(self, it=()):
        super().__init__()
        self.advisories = []
        self.extend(it)

    def append(self, e):
        if LP.is_advisory(e):
            self.advisories.append(str(e))
        else:
            super().append(e)

    def extend(self, it):
        for e in it:
            self.append(e)

    def __iadd__(self, it):
        self.extend(it)
        return self


class BindErrors(BindError):
    """BIND-ALL-ERRORS: several collected refusals of one pass (emit_type); .errors lists each."""

    def __init__(self, errors):
        self.errors = [str(e) for e in errors]
        super().__init__("; ".join(self.errors))



def _fresh_write_text(path, text):
    """FLOW-OPS-1300 (FABLE-FLOW-1240 c, OPUS-FIX-KV-HGI-R5 bindgate26c): a bind output is written to a new file and renamed over the old one, never written in place.
    bind_share (KIT-SLIM-1118) hardlinks bind_sinks.json into <scratch>/claude/.bind-share; the same inode is linked from published (chmod a-w) trees, so an in-place
    write of a private copy either fails (PermissionError, r--r--r-- with 8 links) or would rewrite every tree sharing it.  The rename gives the path its own nlink-1 inode."""
    path = Path(path)
    tmp = path.with_name(path.name + ".%d.tmp" % os.getpid())
    tmp.write_text(text)
    os.replace(tmp, path)

def sv_id(s):
    s = re.sub(r"[^A-Za-z0-9_]", "_", s)
    s = re.sub(r"_+", "_", s).strip("_")
    return s if s and not s[0].isdigit() else "n" + s

_GATE_PLAN = {}


def parent_stamp_check(parent, expect):
    """T11 (R42, KV-AREA-HUB varF: a chain started from plan 9c35050331811b16, not 3916d45f3c23a7e1, and bound with 0 errors): the bind may
    be told the sha256 of the PARENT plan its view was bound from (--parent-plan-sha256, the first row's plan_before) and the parent it must
    have (--expect-parent-sha256).  -> error text, or None.  Prefix compare (>= 12 hex).  Expecting a parent without naming one is an error."""
    if not expect:
        return None
    e = expect.strip().lower()
    p = (parent or "").strip().lower()
    if not p:
        return f"PARENT_PLAN --expect-parent-sha256 {e[:12]} given but no --parent-plan-sha256: the parent of this view is unknown"
    n = min(len(p), len(e))
    if n < 12 or p[:n] != e[:n]:
        return f"PARENT_PLAN this view was bound from parent plan {p[:16]}, expected {e[:16]}: wrong lineage (a chain that started from another plan)"
    return None


def _stamp_plan(obj):
    """P-FALSE-GREEN-1126 (FABLE-INDEP 08:45 W10 packet: only tie_audit.json carried the plan sha): every bind JSON names the plan file it judged."""
    sha = _GATE_PLAN.get("sha256")
    if sha and isinstance(obj, dict) and "plan_sha256" not in obj:
        obj = dict(obj, plan_sha256=sha)
    if _GATE_PLAN.get("parent") and isinstance(obj, dict) and "parent_plan_sha256" not in obj:
        obj = dict(obj, parent_plan_sha256=_GATE_PLAN["parent"])
    return obj


def _write_gate_json(path, obj, indent=1):
    _fresh_write_text(path, json.dumps(_stamp_plan(obj), indent=indent) + "\n")


def short_id(s, n=60):
    s = sv_id(s)
    if len(s) <= n:
        return s
    return s[: n - 9] + "_" + hashlib.sha1(s.encode()).hexdigest()[:8]


def bound_instance_params(out, die_name, bmod):
    """{instance: '#(...)' or ''}: the per-instance parameter (strap) string the bound top passes each instance of the
    bound module bmod.  One hardened kit = one value set: kit-rtl takes its parameters from here, and
    param_class_split.py (DIE-QC-97 11-09) splits a plan type whose instances carry different LOGIC value sets."""
    top = (Path(out) / "rtl" / f"{sv_id(die_name)}_bound_top.sv").read_text()
    return {m.group(2): (m.group(1) or "").strip() for m in
            re.finditer(rf"^\s*{re.escape(bmod)}\s*(#\(.*?\))?\s*(\w+)\s*\(", top, re.M)}


# ------------------------------------------------------------------------------------------------ rules
def variant_bump_inputs(plan, R, cell, variant):
    """New variant inputs may be exclusively the exact line-side pins the plan explicitly exports as bumps.
    This extends a receiver ABI without inventing an on-die driver or changing unrelated leaf interfaces.
    """
    part = R.part_of(cell.path)
    parts = {p['name']: p['type'] for p in plan['partitions']}
    if part not in parts:
        return set()
    names = {cell.path, cell.path.split('.')[-1], 'u_' + cell.path.split('.')[-1]}
    local = R.local_of(cell.path)
    if local:
        names.update((local, 'u_' + local))
    env = variant.env({k:v for k,v in cell.params.items() if k in variant.params})
    allowed = set()
    t = plan['partition_types'][parts[part]]
    for e in t.get('contents', []) + t.get('hard_cores', []):
        if e['inst'] not in names or e.get('module') != variant.name:
            continue
        for b in e.get('bump_ports', []):
            pin = b['pin']
            if (b['dir'] == 'input' and pin in variant.ports and variant.ports[pin][0] == 'input'
                    and variant.width(pin, env) == b['width']):
                allowed.add(pin)
    return allowed


def detach_bump_model_defaults(F, R, plan):
    """A package receiver's documented omitted-port model default is replaced by its declared driven line side.
    Only explicitly declared defaults may disappear; a live wire or a different constant is never replaced.
    This makes fresh and historical elaborations bind the same pad interface.
    """
    parts = {p['name']: p['type'] for p in plan['partitions']}
    receipts = []
    for c in F.cells:
        part = R.part_of(c.path)
        if part not in parts:
            continue
        local = R.local_of(c.path)
        names = {c.path, c.path.split('.')[-1]}
        if local:
            names.update((local, 'u_' + local))
        else:
            names.add('u_' + c.path.split('.')[-1])
        t = plan['partition_types'][parts[part]]
        for e in t.get('contents', []) + t.get('hard_cores', []):
            if e['inst'] not in names or e.get('module', c.module) != c.module:
                continue
            for b in e.get('bump_ports', []):
                pin = b['pin']
                if 'model_default' not in b or pin not in c.ports:
                    continue
                width, value = int(b['width']), int(b['model_default'])
                expected = [str((value >> i) & 1) for i in range(width)]
                if b['dir'] != 'input' or value >= (1 << width) or list(c.ports[pin]) != expected:
                    raise BindError(f"bump_ports {c.path}.{pin}: model default mismatch; never replace a live signal")
                c.ports.pop(pin)
                receipts.append(dict(leaf=c.path, pin=pin, width=width, model_default=value))
    return receipts


class Rules:
    def __init__(self, ab):
        self.internal_primitive_constants = ab.get("internal_primitive_constants", False)
        if type(self.internal_primitive_constants) is not bool:
            raise BindError("asbuilt.internal_primitive_constants must be boolean")
        self.glue_source_names = ab.get("glue_source_names", False)
        if type(self.glue_source_names) is not bool:
            raise BindError("asbuilt.glue_source_names must be boolean")
        self.transport = [(re.compile(r["module"]), r) for r in ab.get("transport", [])]
        self.reducers = [(re.compile(r["module"]), r) for r in ab.get("reducers", [])]
        self.sources = [(re.compile(r["module"]), r) for r in ab.get("sources", [])]
        self.clocks = [(re.compile(r["pin"]), r.get("domain", "core")) for r in ab.get("clocks", [])]
        self.resets = [(re.compile(r["pin"]), r.get("polarity", "low")) for r in ab.get("resets", [])]
        self.straps = [re.compile(r) for r in ab.get("straps", [])]
        mp = dict(ab.get("map", {}))
        if ab.get("map_file"):
            mf = json.loads(Path(ab["map_file"]).read_text())
            mp = dict(parts={**mf.get("parts", {}), **mp.get("parts", {})}, rules=mp.get("rules", []) + mf.get("rules", []))
        self.parts = dict(mp.get("parts", {}))
        self.rules = [(re.compile(a), b) for a, b in mp.get("rules", [])]
        self.ignore_out = [re.compile(r) for r in ab.get("open_outputs", [])]
        self.keep_reducer = set()            # reducer instances the plan keeps as contents (stay leaves)
        # DIE-S81-30 10-29 (COORD ruling S81 bind6 VERIFY FAIL (1)): source-rule instances that are as-built LEAVES the
        # bind emitted (verify: the bind_names.json paths, e.g. the S81 frame synchronisers u_f_*.u_r0.u_xrl0..3).
        # They stay leaves: inputs traced, outputs = their own pins, never replaced by the partition reset.
        self.keep_source = set()

    @staticmethod
    def _first(lst, s):
        for rx, r in lst:
            if rx.fullmatch(s):
                return r
        return None

    def transport_of(self, m):
        return self._first(self.transport, m)

    def reducer_of(self, m, path=None):
        """reducer rule of module m (optionally scoped to instances by the rule's `inst` regex on the cell path)"""
        for rx, r in self.reducers:
            if rx.fullmatch(m) and (not r.get("inst") or path is not None and re.fullmatch(r["inst"], path)):
                return r
        return None

    def source_of(self, m):
        return self._first(self.sources, m)

    def clock_of(self, pin):
        return self._first(self.clocks, pin)

    def reset_of(self, pin):
        return self._first(self.resets, pin)

    def is_strap(self, pin):
        return any(rx.fullmatch(pin) for rx in self.straps)

    def _lookup(self, path):
        """(partition, local name or None).  map.parts values are a partition or [partition, local instance name]
        (the plan's canonical content name, identical across the replicas of a type); a parent's local name extends
        to its descendants.  Paths through a substitution shim (`.u_sub.`) also match the map key without it."""
        for cand in (path, path.replace(".u_sub.", ".")) if ".u_sub." in path else (path,):
            p, tail = cand, ""
            while True:
                if p in self.parts:
                    v = self.parts[p]
                    if isinstance(v, list):
                        return v[0], (v[1] + tail if len(v) > 1 and v[1] else None)
                    return v, None
                if "." not in p:
                    break
                p, last = p.rsplit(".", 1)
                tail = "." + last + tail
        for rx, part in self.rules:
            m = rx.fullmatch(path)
            if m:
                return (m.expand(part) if "\\" in part else part), None
        return None, None

    def part_of(self, path):
        return self._lookup(path)[0]

    def local_of(self, path):
        return self._lookup(path)[1]


def _bitlist(spec):
    """'a' / 'a[3:0]' style port selector -> (port, lo, hi or None)"""
    m = re.fullmatch(r"(\w+)(?:\[(\d+)(?::(\d+))?\])?", spec)
    if not m:
        raise BindError(f"bad port selector {spec}")
    if m.group(2) is None:
        return m.group(1), None, None
    hi = int(m.group(2))
    lo = int(m.group(3)) if m.group(3) is not None else hi
    return m.group(1), lo, hi


# ------------------------------------------------------------------------------------------------ the as-built graph
class Graph:
    """the flattened as-built die with transport removed: per leaf/glue input bit its logical source."""

    def __init__(self, F, rules, errors):
        self.F, self.R, self.err = F, rules, errors
        self.drv = defaultdict(list)       # net -> [(cell idx, port, bit)]
        self.loads = defaultdict(list)     # net -> [(cell idx, port, bit)]
        self.kind = []                     # per cell: leaf | glue | transport | reducer | source
        self.spec = []
        self.dirs = []
        self.leaf_src = {}                 # source cells kept as leaves (rule keep_leaf): ci -> rule
        for ci, c in enumerate(F.cells):
            t = rules.transport_of(c.module)
            r = rules.reducer_of(c.module, c.path) if t is None else None
            if r is not None and c.path in rules.keep_reducer and c.kind == "leaf":
                r = None            # a plan content (status reuse): instantiated as a leaf in its partition
            s = rules.source_of(c.module) if t is None and r is None else None
            if s is not None and c.path in rules.keep_source and c.kind == "leaf":
                s = None
            if t is not None:
                k, sp = "transport", t
            elif r is not None:
                k, sp = "reducer", r
            elif s is not None and s.get("keep_leaf") and c.kind == "leaf":
                # a plan content (e.g. the PLL in its partition): instantiated as a leaf; the outputs its rule names
                # are still clock / reset sources (the bound die takes those from its top ports), the rest are pins
                k, sp = "leaf", None
                self.leaf_src[ci] = s
            elif s is not None:
                k, sp = "source", s
            elif c.kind == "unknown":
                errors.append(f"UNKNOWN_MODULE {c.path} ({c.module}): no RTL and no transport/source rule")
                k, sp = "unknown", None
            else:
                k, sp = c.kind, None
            self.kind.append(k)
            self.spec.append(sp)
            d = dict(c.dirs)
            if k in ("transport", "reducer", "source") and sp is not None:
                d = self._rule_dirs(c, k, sp, d)
            self.dirs.append(d)
            for pn, bits in c.ports.items():
                dd = d.get(pn)
                if dd is None:
                    errors.append(f"PORT_DIR {c.path}.{pn} ({c.module}): direction unknown")
                    continue
                for i, b in enumerate(bits):
                    if isinstance(b, str):
                        continue
                    if dd == "output":
                        self.drv[b].append((ci, pn, i))
                    elif dd == "input":
                        self.loads[b].append((ci, pn, i))
                    else:
                        self.drv[b].append((ci, pn, i))
                        self.loads[b].append((ci, pn, i))
        self.top_in = {}
        for pn, (d, bits) in F.top_ports.items():
            for i, b in enumerate(bits):
                if not isinstance(b, str) and d == "input":
                    self.top_in[b] = (pn, i)
        self._src = {}
        self.open_rule_inputs = set()     # (path, module, port): absent rule input read by a load

    def _rule_dirs(self, c, k, sp, d):
        if k == "transport":
            outs = {p for p in c.ports if _tmap(sp, p)} | set(sp.get("drop_out", []))
            ins = {_tmap(sp, p) for p in c.ports if _tmap(sp, p)} | set(sp.get("drop_in", []))
        elif k == "reducer":
            outs = {sp["out"]}
            ins = {p for p in c.ports if p != sp["out"]}
        else:
            outs = {p for p in c.ports if _src_out(sp, p) is not None} | set(sp.get("drop_out", []))
            ins = set(sp.get("drop_in", []))
        for pn in c.ports:
            if pn in outs:
                d[pn] = "output"
            elif pn in ins:
                d[pn] = "input"
            elif pn not in d:
                self.err.append(f"RULE_PORT {c.path}.{pn} ({c.module}): port not covered by its {k} rule")
        return d

    def pin(self, ci, pn):
        return f"{self.F.cells[ci].path}.{pn}"

    def _constant_glue(self, cell, bit, depth):
        """Exact combinational constants only; runtime/X inputs keep their source."""
        def constant(net):
            up = self.source(net, depth + 1)
            return int(up[1]) if up[0] == "const" and up[1] in ("0", "1") else None
        if cell.ytype == "$mux":
            select = cell.ports.get("S", [])
            if len(select) != 1:
                return None
            value = constant(select[0])
            if value is None:
                return None
            branch = cell.ports.get("B" if value else "A", [])
            return constant(branch[bit]) if bit < len(branch) else None
        if cell.ytype == "$add":
            values = []
            signed = all(str(cell.yparams.get(k, "0")).strip("0") == "1"
                         for k in ("A_SIGNED", "B_SIGNED"))
            for port in ("A", "B"):
                bits = cell.ports.get(port, [])
                digits = []
                for net in bits:
                    digit = constant(net)
                    if digit is None:
                        return None
                    digits.append(digit)
                if not digits:
                    return None
                value = sum(d << i for i, d in enumerate(digits))
                if signed and digits[-1]:
                    value -= 1 << len(digits)
                values.append(value)
            return ((values[0] + values[1]) >> bit) & 1
        return None

    def source(self, net, depth=0):
        """logical source of a net: ('pin', ci, port, bit, stages) | ('const', v, where) | ('top', port, bit, 0) |
        ('clock', domain) | ('reset', polarity, stages) | ('or', [sources], stages) | ('undriven',) | ('multi', n)"""
        if isinstance(net, str):
            return ("const", net, "literal")
        if net in self._src:
            return self._src[net]
        if depth > 10000:
            raise BindError("transport loop")
        self._src[net] = ("undriven",)          # loop guard
        ds = self.drv.get(net, [])
        cd = self.F.const_drivers.get(net)
        res = None
        if len(ds) + (cd is not None) + (net in self.top_in) > 1:
            res = ("multi", len(ds) + (cd is not None) + (net in self.top_in), [self.pin(ci, pn) for ci, pn, _ in ds])
        elif cd is not None:
            res = ("const", cd[0], cd[1])
        elif net in self.top_in:
            pn, bit = self.top_in[net]
            # A declared die control is delivered by the existing clock/reset
            # infrastructure, just like a declared source-cell output.  Keep
            # undeclared programme/data inputs as real external obligations.
            pin = "@die." + pn
            ck, rs = self.R.clock_of(pin), self.R.reset_of(pin)
            if ck is not None and rs is not None:
                raise BindError(f"TOP_ROLE_CONFLICT {pin}: both clock and reset")
            if (ck is not None or rs is not None) and len(self.F.top_ports[pn][1]) != 1:
                raise BindError(f"TOP_ROLE_WIDTH {pin}: a clock/reset source must be one bit")
            if rs is not None and rs not in ("low", "high"):
                raise BindError(f"TOP_RESET_POLARITY {pin}: expected low or high, got {rs}")
            res = (("clock", ck) if ck is not None else ("reset", rs, 0) if rs is not None
                   else ("top", pn, bit, 0))
        elif not ds:
            res = ("undriven",)
        else:
            ci, pn, bit = ds[0]
            k = self.kind[ci]
            c = self.F.cells[ci]
            if k == "transport":
                sp = self.spec[ci]
                ip = _tmap(sp, pn)
                if ip is None:
                    res = ("dropped", self.pin(ci, pn))
                else:
                    ib = c.ports.get(ip)
                    if ib is None:
                        # BIND-UNDRIVEN-IN 11-24: the rule's input port is absent on the as-built instance (was a
                        # KeyError crash); its bits read as open, like bits beyond a narrow connection
                        self.open_rule_inputs.add((c.path, c.module, ip))
                        ib = []
                    if sp.get("replicate") and ib:
                        bit = bit % len(ib)     # q = {N{d}} (station fan-out copies / landing ring slots)
                    up = self.source(ib[bit] if bit < len(ib) else "z", depth + 1)
                    st = int(sp.get("stages", 1))
                    if sp.get("stages_param"):
                        st = int(str(c.params.get(sp["stages_param"], st)).strip('"'))
                    if sp.get("stages_port"):
                        # BINDER4: latency from a constant strap input (e.g. ot_s81_land k: K + 1 edges after the last
                        # station), stages = value + stages_add; a non-constant strap is a RULE error
                        kb = c.ports.get(sp["stages_port"], [])
                        if kb and all(x in ("0", "1") for x in kb):
                            st = int("".join(reversed(kb)), 2) + int(sp.get("stages_add", 0))
                        else:
                            self.err.append(f"RULE_STAGES_PORT {c.path}.{sp['stages_port']}: not a constant strap")
                    res = _add_stages(up, st)
            elif k == "reducer":
                # op or (default): fault OR tree; op and: an AND join (e.g. a link-up AND) re-emitted per sink partition
                op = self.spec[ci].get("op", "or")
                if op == "and" and len(c.ports[self.spec[ci]["out"]]) != 1:
                    self.err.append(f"REDUCER_WIDTH {c.path}: an AND reducer must have a 1-bit output")
                ups = []
                for ip, bits in sorted(c.ports.items()):
                    if ip == self.spec[ci]["out"] or ip in self.spec[ci].get("drop_in", []):
                        continue
                    for b in bits:
                        u = self.source(b, depth + 1)
                        if u[0] in ("const",) and u[1] == ("0" if op == "or" else "1"):
                            continue
                        if u[0] in ("dropped", "undriven"):
                            continue
                        if u[0] == op:
                            ups.extend(u[1])
                        else:
                            ups.append(u)
                res = (op, ups, int(self.spec[ci].get("stages", 0)))
            elif k == "source":
                sp = self.spec[ci]
                o = _src_out(sp, pn)
                if o is None:
                    res = ("dropped", self.pin(ci, pn))
                elif o[0] == "clock":
                    res = ("clock", o[1])
                else:
                    res = ("reset", o[1], 0)
            elif ci in self.leaf_src and _src_out(self.leaf_src[ci], pn) is not None:
                o = _src_out(self.leaf_src[ci], pn)
                res = ("clock", o[1]) if o[0] == "clock" else ("reset", o[1], 0)
            elif k == "glue" and c.ytype in ("$not", "$pos", "$buf") and pn == "Y" and bit < len(c.ports.get("A", [])):
                # a constant expression of the as-built die (e.g. far_n = ~far): folded, so a declared strap stays a
                # strap (partition parameter) on the far side of the inverter
                up = self.source(c.ports["A"][bit], depth + 1)
                if up[0] == "const" and up[1] in ("0", "1"):
                    v = up[1] if c.ytype != "$not" else ("1" if up[1] == "0" else "0")
                    res = ("const", v, f"{c.ytype}({up[2]})")
                else:
                    res = ("pin", ci, pn, bit, 0)
            elif k == "glue" and c.ytype in ("$mux", "$add") and pn == "Y":
                value = self._constant_glue(c, bit, depth)
                res = (("const", str(value), f"{c.ytype}({c.path})") if value is not None
                       else ("pin", ci, pn, bit, 0))
            else:
                pin = self.pin(ci, pn)
                ck = self.R.clock_of(pin)
                rs = self.R.reset_of(pin)
                if ck is not None:
                    res = ("clock", ck)
                elif rs is not None:
                    res = ("reset", rs, 0)
                else:
                    res = ("pin", ci, pn, bit, 0)
        self._src[net] = res
        return res


def _tmap(sp, pn):
    """a transport rule's input for output port pn: map {output port (regex, full match): input port}"""
    m = sp.get("map", {})
    if pn in m:
        return m[pn]
    for rx, ip in m.items():
        mm = re.fullmatch(rx, pn)
        if mm:
            return mm.expand(ip) if "\\" in ip else ip
    return None


def _src_out(sp, pn):
    """a source rule's output: outputs {port regex: domain | polarity | {"kind": clock|reset, "value": ...}}"""
    for rx, v in sp.get("outputs", {}).items():
        if re.fullmatch(rx, pn):
            if isinstance(v, dict):
                return (v.get("kind", sp.get("kind", "clock")), v.get("value", v.get("domain", v.get("polarity"))))
            return (sp.get("kind", "clock"), v)
    return None


def _add_stages(s, n):
    if s[0] == "pin":
        return s[:4] + (s[4] + n,)
    if s[0] == "reset":
        return (s[0], s[1], s[2] + n)
    if s[0] == "top":
        return s[:3] + (s[3] + n,)
    if s[0] in ("or", "and"):
        return (s[0], s[1], s[2] + n)
    return s


# ------------------------------------------------------------------------------------------------ binding
def common_root(paths):
    parents = [p.rsplit(".", 1)[0] if "." in p else "" for p in paths]
    if not parents:
        return ""
    sp = [p.split(".") if p else [] for p in parents]
    out = []
    for parts in zip(*sp):
        if all(x == parts[0] for x in parts):
            out.append(parts[0])
        else:
            break
    return ".".join(out)


def rel(path, root):
    return path[len(root) + 1:] if root and path.startswith(root + ".") else path


def variant_constant_errors(graph, requirements):
    """A narrowed encoding may remove only the promised actual constant source bits."""
    errors = []
    for path, port, bit, net, value in requirements:
        source = graph.source(net)
        if source[:2] != ("const", value):
            errors.append(f"VARIANT_CONST_REQUIREMENT {path}.{port}[{bit}]: "
                          f"expected {value}, found {source}")
    return errors


def variant_port_bits(ports, variant, params, mapping):
    """Validate an explicit LSB-first bit selection before changing any leaf.

    Opt-in substitute_inst.port_bits preserves each selected as-built net and
    rejects implicit width changes on every shared port in that rule.
    """
    if not isinstance(mapping, dict):
        raise BindError("port_bits must be a port-to-index-list object")
    selected = {}
    env = variant.env({k: v for k, v in params.items() if k in variant.params})
    for pn, indices in mapping.items():
        if pn not in ports or pn not in variant.ports:
            raise BindError(f"{pn}: not a shared original/variant port")
        if not isinstance(indices, list) or any(type(i) is not int for i in indices):
            raise BindError(f"{pn}: expected integer source indices in LSB-first order")
        if len(set(indices)) != len(indices) or any(i < 0 or i >= len(ports[pn]) for i in indices):
            raise BindError(f"{pn}: duplicate or out-of-range source index")
        selected[pn] = [ports[pn][i] for i in indices]
    for pn in set(ports) & set(variant.ports):
        width = variant.width(pn, env)
        actual = len(selected.get(pn, ports[pn]))
        if width is None or width != actual:
            raise BindError(f"{pn}: variant width {width}, selected width {actual}; explicit mapping required")
    return selected


def _compose_rename(m, ca, cc):
    """r8 table member m with composed member names replaced by the composite (port-level alias ca; cell-level cc for
    INNER leaf-only sources); unchanged when nothing matches."""
    m2, s = dict(m), m.get("source", "")
    if (m.get("sink"), m.get("sink_port")) in ca:
        m2["sink"], m2["sink_port"] = ca[(m["sink"], m["sink_port"])]
    leaf, _, port = s.rpartition(".")
    if leaf and (leaf, port) in ca:
        m2["source"] = "%s.%s" % ca[(leaf, port)]
    elif m.get("id", "").startswith("INNER:") and s in cc:
        m2["source"] = cc[s]
    return m2


def core_reset_hierarchy_candidates(cells, members, target, modules):
    """Exact source hierarchy suffix inside one already-mapped partition.

    A plan core includes the consumed structural parent name (u_r0.u_e0)
    while rel_of strips that parent root (u_e0). Preserve every replica token;
    match original full source path, expected master and reset pin together.
    No module-wide fallback or normalization that erases hierarchy.
    """
    suffix = "." + target["inst"]
    return [ci for ci in members if target["pin"] in cells[ci].ports and
            cells[ci].module in modules and
            (cells[ci].path == target["inst"] or cells[ci].path.endswith(suffix))]


def core_reset_mapped_candidates(cells, dissolved, members, parts, p, dis, inst, pin, modules):
    """Plan core named by the partition's canonical source instance.

    TOK-SCHED 10-25: the plan core names the partition's mapped source instance by its canonical name (u_lf, as in
    u_slice.lf[k].u_lf) while this replica's mapped instance is u_s_0S.u_sl.u_lf2 (and the partition root may be its
    parent u_s_0N.u_sl).  Replace ONLY that leading token by the partition's own map key(s) and require the exact full
    source path (replica tokens kept).  A map.parts value is a partition or [partition, local instance name]
    (Rules._lookup): a split partition has the list form, so compare its partition, not the list.
    """
    rest = inst.split(".", 1)[1]
    keys = [k for k, v in parts.items() if (v[0] if isinstance(v, list) else v) == p]
    want = {k + "." + rest for k in keys}
    found = [ci for ci in members if pin in cells[ci].ports and
             cells[ci].module in modules and cells[ci].path in want]
    if found:
        return found

    # TOK-SCHED 10-25 (svc_5 ATT hcore): the canonical name also omits the manifest-DISSOLVED pass-through wrappers
    # between the map key and the core (u_rsv_05.u.u.u_att... = dsdv_svc_rs_pvso_entry -> dsdv_svc_rs_c ->
    # dsdv_svc_att).  Accept a path key.<w..>.rest only when every inserted level is an elaborated instance of a module
    # the manifest dissolves; replica tokens and the full rest stay exact, and the caller requires one candidate.
    def _via_dissolved(path):
        for k in keys:
            if not (path.startswith(k + ".") and path.endswith("." + rest)):
                continue
            mid = path[len(k) + 1:len(path) - len(rest) - 1]
            if not mid:
                continue
            pre, ok = k, True
            for tok in mid.split("."):
                pre = pre + "." + tok
                if dissolved.get(pre) not in dis:
                    ok = False
                    break
            if ok:
                return True
        return False

    return [ci for ci in members if pin in cells[ci].ports and
            cells[ci].module in modules and _via_dissolved(cells[ci].path)]


def ft_hop_lockup(plan, tn):
    """gen_rtl.ft_hop_lockup on the bind plan (one rule for bind- and gen-emitted stations, see its docstring)."""
    import gen_rtl
    return gen_rtl.ft_hop_lockup(plan, tn)


def core_input_lockup(plan, tn, module):
    """QC-NK-HOLD 11-11 (COORD 05:02 ruling, NK post-CTS hold class, form A): the hard-core data-input ports of
    `module` that get an ot_dp_lk negative-level lockup latch per bit in type tn, else ().

    Why: the NK ETM books its internal clock insertion as hold arcs (hold_rising 457-774 ps; min/max_clock_tree_path
    237/658-700 ps FF), and the plan pre-skews the core tap clk_c<N> early (-415.8/-565.8 ps) to buy setup.  No core
    pre-skew closes both sides (to-NK hold vs from-NK hold trade 1:1, 120 ps short).  A latch transparent while the
    FABRIC clock is low, on the nearest fabric tap (instances u_lk_nk_*, deliberately NOT u_fl_: the follow-D hop-latch pass
    re-hung 2,097 latches onto far launch taps in pilot 1 and blew clk_t27 insertion to ~980 ps; never the pre-skewed
    clk_c<N>), releases new data only at the falling edge: the latch -> NK hold check gains T/2
    (416 ps at 833 ps) while the fabric -> latch check is an ordinary same-tap flop check.  Cycle-neutral (lec.py
    latch_to_wire; bind_verify ot_dp_lk stages 0).  Plan clock.core_input_lockup (absent = off, byte-identical):
    {"modules": {"<module>": ["<port>", ...]}, "all": true, "except": [types]} or {..., "types": [types]}."""
    cfg = ((plan or {}).get("clock") or {}).get("core_input_lockup")
    if not cfg:
        return ()
    if cfg.get("all"):
        if tn in set(cfg.get("except") or []):
            return ()
    elif tn not in set(cfg.get("types") or []):
        return ()
    return tuple((cfg.get("modules") or {}).get(module) or ())


def ft_hop_xtap(plan, tn, slot):
    """schema.ft_hop_xtap on the bind plan: the cross-tap hops of slot that carry a hop flop (HBM-VSN-XTAP 11-11)"""
    import schema
    return schema.ft_hop_xtap(plan, tn, slot)


def ft_hop_latched(plan, tn, slot, k):
    """schema.ft_hop_latched on the bind plan: hop k of slot carries the lockup latch (HBM-VSN-XTAP-2 11-12 hops list)"""
    import schema
    return schema.ft_hop_latched(plan, tn, slot, k)


def core_input_latch_dropped(plan, tn):
    """C-NK-LOCKUP-HALF-CYCLE (PATHCENSUS-QC-HEAD 11-29): plan clock.core_input_lockup.no_latch (true | [types]; absent = off,
    byte-identical) drops the lockup latch of EVERY core_input_lockup bit of type tn.  The pipe registers and latch_except_hb4
    pads stay; 0 cycles (the latch is cycle-neutral).  Why: the latch launches on the falling edge into a core pin whose check
    ends about 500-700 ps into the period, so it fails setup by -40 .. -298 ps on 13 QC cb types, while the same check without
    the latch (lk_whatif.py: arrival at latch D against the core pin's required time, TT setup and FF hold) meets both on every
    pin.  A type is listed only after that read."""
    cfg = ((plan or {}).get("clock") or {}).get("core_input_lockup") or {}
    v = cfg.get("no_latch")
    if v is None or v is False:
        return False
    if v is True:
        return True
    if not isinstance(v, list) or not all(isinstance(t, str) for t in v):
        raise ValueError("clock.core_input_lockup.no_latch must be true or a list of type names")
    return tn in v


def core_input_latch_except_entries(plan, tn, module):
    """Add the exact type's latch exceptions to the existing module-wide entries."""
    cfg = ((plan or {}).get("clock") or {}).get("core_input_lockup") or {}
    common = (cfg.get("latch_except") or {}).get(module) or ()
    type_map = (cfg.get("latch_except_by_type") or {}).get(tn) or {}
    return set(common) | set(type_map.get(module) or ())


def core_input_latch(plan, tn, module, port):
    """QC cb setup class 11-17 (FABLE-CLOSURE-STRATEGY 03:20, cbn_q01 u_lk_nk_u_t_0_3_tap -> u_t03/tap -108 .. -87 after r534):
    True when the clock.core_input_lockup port keeps its negative-level lockup latch.  latch_except lists ports that keep
    the lockup pipe register (core_input_pipe) but get NO latch: a latch 3 um from a core pin whose tap is delivered
    413 ps early launches on the falling edge (T/2) into it, while the register alone has +313 ps setup and about +50 ps hold
    at TT.  0 cycles (the latch is cycle-neutral).  Opt-in (absent = every port keeps its latch, byte-identical RTL);
    the FF hold of the register-only path is read on the first build before the key is adopted for a family:
      {"modules": {...}, "types": [...], "pipe": 1, "latch_except": {"<module>": ["<port>", ...]}}"""
    if port not in core_input_lockup(plan, tn, module):
        return False
    if core_input_latch_dropped(plan, tn):
        return False
    return port not in core_input_latch_except_entries(plan, tn, module)


def core_input_latch_except_bits(plan, tn, module, port):
    """Bit-level latch_except (FABLE-PD-QC-0600 11-17): entries of the form "<port>[<bit>]" in the same latch_except list drop the
    lockup latch of THAT bit only (the pipe register stays, 0 cycles); the other bits of the port keep their latch.  The
    port-wide entry "<port>" stays as it was.  cbn_q01 qfd_tile_nk_a0c: only tap[0] (the go bit, its own core arc) may drop its
    latch, port-wide the row failed hold on 1,744 of 1,776 tap pins.  Returns a set of bit indices (empty = none)."""
    if port not in core_input_lockup(plan, tn, module):
        return set()
    out = set()
    for ent in core_input_latch_except_entries(plan, tn, module):
        m = re.fullmatch(re.escape(port) + r"\[(\d+)\]", str(ent))
        if m:
            out.add(int(m.group(1)))
    return out


def core_input_hold_pads(plan, tn, module):
    """Clock boundary hold-pad counts, with exact-type overrides for individual bits."""
    cfg = ((plan or {}).get("clock") or {}).get("core_input_lockup") or {}
    common = (cfg.get("latch_except_hb4") or {}).get(module) or {}
    exact = ((cfg.get("latch_except_hb4_by_type") or {}).get(tn) or {}).get(module) or {}
    return common | exact


def core_input_latch_except_hb4(plan, tn, module, port, bit):
    """Explicit hold pad of a latch-less bit (FABLE-CLOSURE-STRATEGY 11-17): clock.core_input_lockup.latch_except_hb4
    {"<module>": {"<port>[<bit>]": N}} puts N kept HB4xp67 (gen_rtl.ot_dp_hd, instance u_hdly_*, ~37 ps FF each) between the
    pipe register and the core pin of that bit.  Only meaningful for a bit in latch_except; bit-level, never port-wide.
    cbn_q01 tap[0]: N = 3 (120-170 ps TT; t12 FF hold -14.0 without it).  0 = none (absent key, byte-identical RTL)."""
    if port not in core_input_lockup(plan, tn, module):
        return 0
    return int(core_input_hold_pads(plan, tn, module).get(f"{port}[{bit}]") or 0)


def core_input_uses_pad(plan):
    """any module of clock.core_input_lockup declares a latch_except_hb4 pad (the cell file then carries ot_dp_hd)."""
    cfg = ((plan or {}).get("clock") or {}).get("core_input_lockup") or {}
    common = cfg.get("latch_except_hb4") or {}
    exact = (cfg.get("latch_except_hb4_by_type") or {}).values()
    return any(int(n or 0) > 0 for row in (common, *exact)
               for bits in row.values() for n in bits.values())


def undriven_census(open_inputs, tied_bits_by_part, parts, declared=None, declared_tied=None):
    """UNDRIVEN-CENSUS-1124 (COORD r703: a new check starts REPORT-ONLY): per bound type, every input bit of a leaf the bound
    RTL leaves undriven, in two classes that bind already reports as errors elsewhere:
      open_bits  - UNDRIVEN_OPEN: bits the as-built instance leaves unconnected (absent port or above the connected width);
      tied_ub_bits - TIED: undeclared constant ties, emitted as never-assigned `wire ub_N` (S81 c8: 30,387 per svc type);
    bits = open_bits + tied_ub_bits, summed over the type's partitions (instances); *_max_instance = the largest single one.
    declared = bits the plan excuses (dead proofs, bumps, declared ties) and so never counted.  Changes no verdict."""
    declared, declared_tied = declared or {}, declared_tied or {}
    rows = {}

    def row(tn):
        return rows.setdefault(tn, dict(groups=0, open_bits=0, absent_bits=0, partial_bits=0, source_leaf_bits=0,
                                        tied_ub_bits=0, partitions=set(), _open_part=defaultdict(int),
                                        _tied_part=defaultdict(int), declared=dict(dead=0, bump=0, tied=0)))
    for r in open_inputs:
        x = row(r["type"])
        x["groups"] += 1
        x["open_bits"] += r["n"]
        x["source_leaf_bits" if r.get("source_leaf") else ("absent_bits" if r.get("absent") else "partial_bits")] += r["n"]
        x["partitions"].add(r.get("partition"))
        x["_open_part"][r.get("partition")] += r["n"]
    for p, n in tied_bits_by_part.items():
        tn = (parts.get(p) or {}).get("type")
        if tn is None or not n:
            continue
        x = row(tn)
        x["tied_ub_bits"] += n
        x["partitions"].add(p)
        x["_tied_part"][p] += n
    for tn, kinds in declared.items():
        for k, n in kinds.items():
            if n:
                row(tn)["declared"][k] = row(tn)["declared"].get(k, 0) + n
    for (tn, _m, _pn), bits in declared_tied.items():
        if bits and tn is not None:
            row(tn)["declared"]["tied"] += len(bits)
    types = {}
    for tn, x in sorted(rows.items()):
        op, tp = x.pop("_open_part"), x.pop("_tied_part")
        x["partitions"] = len(x["partitions"])
        x["bits"] = x["open_bits"] + x["tied_ub_bits"]
        x["bits_max_instance"] = max((op.get(p, 0) + tp.get(p, 0) for p in set(op) | set(tp)), default=0)
        x["declared"]["total"] = sum(v for k, v in x["declared"].items() if k != "total")
        types[tn] = x
    hit = {tn: x for tn, x in types.items() if x["bits"]}
    return dict(report_only=True, counted="bits = open_bits (UNDRIVEN_OPEN) + tied_ub_bits (TIED, wire ub_N), all instances",
                types_with_any=len(hit), bits=sum(x["bits"] for x in hit.values()),
                open_bits=sum(x["open_bits"] for x in hit.values()), tied_ub_bits=sum(x["tied_ub_bits"] for x in hit.values()),
                types=types)


def undriven_census_line(die, census, top=8):
    """the one report-only bind line (UNDRIVEN-CENSUS-1124)"""
    hit = sorted(((x["bits"], tn) for tn, x in census["types"].items() if x["bits"]), key=lambda t: (-t[0], t[1]))
    return (f"UNDRIVEN_OPEN_CENSUS die={die} types={census['types_with_any']} bits={census['bits']} "
            f"top={','.join(f'{tn}:{b}' for b, tn in hit[:top]) or '-'} open={census['open_bits']} "
            f"tied_ub={census['tied_ub_bits']} (report-only)")


def lockup_key_errors(plan, seen, typed_seen=()):
    """LATCH_EXCEPT_MODULE (FABLE-PLAN-QC-N 11-17): every module named in clock.core_input_lockup.latch_except / latch_except_hb4 must be a
    BOUND lockup module (the leaf module the emitter really saw, e.g. qfd_tile_nk_rp2_romleaf_rr, not the plan hard-core name
    qfd_tile_nk_a0c).  A key that matches nothing silently did nothing in the cbn_q01 pilot: 68/68 tiles kept the 508 latch, 0 pads."""
    cfg = ((plan or {}).get("clock") or {}).get("core_input_lockup") or {}
    keys = sorted(set(cfg.get("latch_except") or {}) | set(cfg.get("latch_except_hb4") or {}))
    errors = [f"LATCH_EXCEPT_MODULE {m}: matches no bound lockup module (bound lockup modules: {sorted(seen)}); "
              "key the row on the bound leaf module" for m in keys if m not in seen]
    typed_latches = cfg.get("latch_except_by_type") or {}
    typed_pads = cfg.get("latch_except_hb4_by_type") or {}
    for tn in sorted(typed_latches.keys() | typed_pads.keys()):
        pads = typed_pads.get(tn) or {}
        for module in sorted((typed_latches.get(tn) or {}).keys() | pads.keys()):
            if (tn, module) not in typed_seen:
                errors.append(f"LATCH_EXCEPT_MODULE {tn}/{module}: matches no bound lockup module in this type")
            entries = core_input_latch_except_entries(plan, tn, module)
            for bit in sorted(pads.get(module) or {}):
                if bit not in entries or bit.split("[", 1)[0] in entries:
                    errors.append(f"LATCH_EXCEPT_HB4 {tn}/{module}/{bit}: requires an individual latch exception")
    return errors


def rebase_lib_paths(paths, base):
    """asbuilt_sources.json `lib` holds the absolute paths of the tree that was elaborated; a bind run on a copy of that tree (another host or
    directory) finds none of them and bind.f then lacks every library module (strict bind: BIND_GROUP_MASTER).  A path that does not exist
    is rebased onto `base` at its first /rtl/ or /physical/ component when that file exists there; anything else is kept as it was."""
    import os
    out = []
    for p in paths:
        p = str(p)
        if not os.path.exists(p) and base:
            for marker in ("/rtl/", "/physical/"):
                i = p.find(marker)
                if i >= 0 and os.path.exists(os.path.join(str(base), p[i + 1:])):
                    p = os.path.join(str(base), p[i + 1:])
                    break
        out.append(p)
    return out


def core_input_pipe(plan, tn, module, port=None):
    """QC-NK-HOLD 11-11 A+P (OWNER 07:39 "use a pipeline cycle", COORD APPROVED 07:5x): extra register stages D (int,
    default 0) on every clock.core_input_lockup port, BEFORE its lockup latch: ot_dp_dly #(W, D) u_pc_nk_<leaf>_<port>
    on the fabric clk.  The register gives the long fabric wire a full cycle (setup); the latch after it gives the
    short reg -> core hop T/2 of hold.  The added cycles are DECLARED: bind writes bind_core_input_pipe.json
    ({"<as-built leaf>.<port>": D}) and bind_verify adds D to the as-built stage count of those sinks (EQ with the cycle
    declared); the compiler / TOK reschedule reads the same file.  Config key "pipe" (absent = 0, byte-identical)."""
    if not core_input_lockup(plan, tn, module):
        return 0
    cfg = ((plan or {}).get("clock") or {}).get("core_input_lockup") or {}
    # pipe_except (COORD 11-11, pilot10 vs pilot10r): ports that keep the lockup latch but get NO pipe register, e.g. the
    # NK rst_n.  A rising-edge stage cannot meet the core hold arc (pilot10r rst_n -262.4 ps); the latch alone can (pilot10
    # +8.2) and reset needs no setup cycle.  Absent = every listed port gets the pipe.
    if port is not None and port in set(cfg.get("pipe_except") or ()):
        return 0
    return int(cfg.get("pipe") or 0)


def core_link_pipe_spec(plan, tn, module, port, key="modules"):
    """KV-PVGEN 11-15 (OWNER pre-approved added cycles): the plan's register stages on the named INPUT port of a bound
    leaf/core of type tn, as a list of (D, lo, hi) bit runs (hi None = to the top bit); [] = none.  This is the
    generator stage for core<->core hops the plan cannot station (KV kv3_pv_v1n pair -> join, join -> T relay): each run is
    ONE ot_dp_dly #(W, D) u_pc_lp_<leaf>_<port>_<k> on the fabric clock, without the NK lockup latch; every stage is a
    named flop of the type, so the plan can FIRM it (R-RTL-6).  The added cycles are DECLARED per bit in the same
    bind_core_input_pipe.json as the NK pipe, so bind_verify, LATCHECK and the compiler/TOK see them.
    Plan clock.core_link_pipe (absent = off, byte-identical RTL):
      {"types": [type, ...] | "all": true, "except": [type, ...],
       "modules": {"<leaf module>": {"<input port>": D | {"D": D, "bits": [lo, hi]} | [{"D": D, "bits": [lo, hi]}, ...]}}}
    D in 1..4.  A port that mixes lane-timed bits with other nets (a relay y word carrying the epoch bit) names the bit
    ranges it delays; bits outside every run are untouched."""
    cfg = ((plan or {}).get("clock") or {}).get("core_link_pipe")
    if not cfg:
        return []
    if cfg.get("all"):
        if tn in set(cfg.get("except") or []):
            return []
    elif tn not in set(cfg.get("types") or []):
        return []
    v = ((cfg.get(key) or {}).get(module) or {}).get(port)
    if not v:
        return []
    rows = v if isinstance(v, list) else [v]
    out = []
    for r in rows:
        if isinstance(r, int):
            out.append((int(r), 0, None))
        else:
            lo, hi = (r.get("bits") or [0, None])
            out.append((int(r["D"]), int(lo), None if hi is None else int(hi)))
    return out


def core_link_pipe_module(plan, tn):
    """Keep replicated link-pipe registers on explicitly selected partition types."""
    config = (plan.get("clock") or {}).get("core_link_pipe") or {}
    if config.get("keep") or tn in (config.get("keep_types") or []):
        return TS.KEEP_MODULE
    return "ot_dp_dly"


def core_link_pipe(plan, tn, module, port):
    """Deepest declared link pipe D on that port (0 = none); see core_link_pipe_spec."""
    return max((d for d, _, _ in core_link_pipe_spec(plan, tn, module, port)), default=0)


def core_link_pipe_bits(plan, tn, module, port, width):
    """Per-bit link pipe depth list (len width); overlapping runs are an error."""
    d = [0] * width
    for depth, lo, hi in core_link_pipe_spec(plan, tn, module, port):
        hi = width - 1 if hi is None else hi
        if lo < 0 or hi >= width or lo > hi:
            raise BindError(f"core_link_pipe {tn}/{module}.{port}: bits [{lo},{hi}] outside width {width}")
        for b in range(lo, hi + 1):
            if d[b]:
                raise BindError(f"core_link_pipe {tn}/{module}.{port}: bit {b} listed twice")
            d[b] = depth
    return d


def core_link_src_depth(plan, tn, module, port, bit):
    """KV-PVGEN family 4: depth of the SOURCE-side link pipe on output bit `bit` of a bound leaf port (plan
    clock.core_link_pipe.sources {leaf module: {output port: D | {D, bits} | [runs]}}), 0 = none.  Applied at every
    internal sink the bit feeds (the sink gets its own ot_dp_dly, declared per sink bit), so a source net that
    several cores read needs no port-level pipe on the readers (whose port also carries other lane-timed nets)."""
    for depth, lo, hi in core_link_pipe_spec(plan, tn, module, port, "sources"):
        if bit >= lo and (hi is None or bit <= hi):
            return depth
    return 0


def relay_depth_map(plan, tn):
    """S81-COLGEN-3 11-17 (S81-TYPES-R3: polyline relay chains over hard macros with hops above the 405-um reach): plan
    partition_types[tn].relay_depth = [{"inst": <source leaf name inside the partition, e.g. u_y_rt_20a_3>, "port": "o",
    "D": 1..4, "path_um": .., "note": ..}] -> {(inst, port): D}.  Every internal sink the port feeds gets D extra register
    stages (one ot_dp_dly D=1 per stage, instance u_y_xd_*: a relay-named flop group, so relay_mid.tcl spreads each stage along
    the chain's polyline), DECLARED per sink bit in bind_core_input_pipe.json like core_link_pipe (bind_verify, compiler / TOK).
    Absent = no stage, byte-identical RTL."""
    t = ((plan or {}).get("partition_types") or {}).get(tn) or {}
    out = {}
    for row in t.get("relay_depth") or []:
        if row.get("side") == "sink":
            continue
        k = (sv_id(row["inst"]), row.get("port", "o"))      # leaf names compare in instance-name form (u_r0.u_cf == u_r0_u_cf)
        if k in out:
            raise BindError(f"relay_depth {tn}: {k[0]}.{k[1]} listed twice")
        out[k] = int(row["D"])
    return out


def relay_depth_lockup(plan, tn, inst, port):
    """a relay_depth sink row on (inst, port) carries lockup: true (RESET-RELAY-GEN-R2 11-21, FABLE-CLOSURE-1930)"""
    t = ((plan or {}).get("partition_types") or {}).get(tn) or {}
    return any(row.get("side") == "sink" and row.get("lockup") and sv_id(row["inst"]) == inst and row.get("port", "i") == port
               for row in t.get("relay_depth") or [])


def relay_depth_lockup_cycles(plan, tn, inst, port):
    """LOCKUP-NEGEDGE (FABLE-FIX-S81-COL-RANKSEAT 11-22, COORD 20:2x): cycles a relay_depth lockup latch ADDS at its sink port.
    A negative-level latch (ot_dp_lk) after a rising-edge stage is 0 cycles in front of a rising-edge capture, but its output
    only changes at the falling clock edge: a core input that is captured on the FALLING edge (S81 ot_v41_rom_elem_q_*_gb_hw/he
    boundary copy, view lib setup_falling) samples the old value and sees the data ONE cycle later (bench
    test_lockup_negedge_cycle.py: latency 2 -> 3 with the latch, 2 -> 2 at a rising-edge capture).  The plan row states it:
    {.., side: sink, lockup: true, lockup_cycles: 1}; the cycle is DECLARED with the row's D in bind_core_input_pipe.json, so
    bind_verify / LATCHECK internal_pipe_check / the compiler price the real number.  Absent = 0 (byte-identical records)."""
    t = ((plan or {}).get("partition_types") or {}).get(tn) or {}
    n = [int(row.get("lockup_cycles") or 0) for row in t.get("relay_depth") or []
         if row.get("side") == "sink" and sv_id(row["inst"]) == inst and row.get("port", "i") == port]
    bad = [row for row in t.get("relay_depth") or [] if row.get("lockup_cycles") and not (row.get("side") == "sink" and row.get("lockup"))]
    if bad:
        raise BindError(f"relay_depth {tn}: {bad[0].get('inst')}.{bad[0].get('port', 'i')} lockup_cycles needs side sink and lockup true")
    return max(n) if n else 0


def relay_depth_sink_map(plan, tn):
    """relay_depth rows with "side": "sink" (a DIRECT core-to-core wire, no relay on it): {(sink leaf name, input port):
    [(D, lo, hi)]} -- D new relay-named stages (u_y_xd_*) in front of those bits of the sink's input port, whatever drives them.
    relay_mid.tcl places them between the fixed source pin and the fixed sink pin like a relay chain.  bits [lo, hi] (inclusive,
    absent = the whole port); overlapping runs are an error."""
    t = ((plan or {}).get("partition_types") or {}).get(tn) or {}
    out = {}
    for row in t.get("relay_depth") or []:
        if row.get("side") != "sink":
            continue
        lo, hi = (row.get("bits") or [0, None])
        runs = out.setdefault((sv_id(row["inst"]), row.get("port", "i")), [])
        for d0, l0, h0 in runs:
            if lo <= (10 ** 9 if h0 is None else h0) and l0 <= (10 ** 9 if hi is None else hi):
                raise BindError(f"relay_depth {tn}: sink {row['inst']}.{row.get('port', 'i')} bit runs overlap")
        runs.append((int(row["D"]), int(lo), None if hi is None else int(hi)))
    return out


def ft_hop_lockup_cell():
    """gen_rtl's ot_dp_lk module text, verbatim (keep attributes included)."""
    import gen_rtl
    m = re.search(r"((?:\(\*[^\n]*\*\)\n)*module ot_dp_lk\b.*?\nendmodule\n)", gen_rtl.CELLS, re.S)
    if not m:
        raise BindError("ot_dp_lk missing from gen_rtl.CELLS")
    return m.group(1)


def optional_gen_cells(raw, cells):
    """ENTRY-FALL-BIND 11-24 (FABLE flow review c7edf6f5, SERDES-RING: all 11 S81 serdes types set reset.pin_entry_fall, the bound RTL
    instantiates ot_dp_rrelay_fn, kit_rtl reads only bind_cells.sv: 'leaf modules without a source [ot_dp_rrelay_fn]').  gen_rtl writes these
    opt-in cells into ot_dp_cells.sv only when the plan uses them; bind_cells.sv gets the same ones (each once; a plan that uses none keeps a
    byte-identical cell file)."""
    import gen_rtl
    import pin_entry_delay as PED
    import pin_entry_phase as PEP
    for used, mod, text in ((gen_rtl.uses_entry_fall(raw), "ot_dp_rrelay_fn", gen_rtl.ENTRY_FALL_CELLS),
                            (PED.uses(raw), "ot_dp_rrelay_delay", PED.CELL_RTL),
                            (__import__("spine_relays").uses(raw), "ot_dp_rrelay_aa", __import__("spine_relays").CELL_RTL),
                            (PEP.uses(raw), "ot_dp_rrelay_ph", PEP.CELL_RTL),
                            (PEP.uses_hb(raw), "ot_dp_rrelay_ph_hb", PEP.CELL_RTL_HB),
                            (gen_rtl.uses_relay_lockup(raw, "negedge") or gen_rtl.uses_die_relay_fall(raw), "ot_dp_rrelay_nl",
                             gen_rtl.LOCKUP_CELLS)):
        if used and not re.search(r"^\s*module\s+" + re.escape(mod) + r"\b", cells, re.M):
            cells += "\n" + text
    return cells


# generated cells the kit's own flow supplies (kit_rtl excludes the same names from its leaf list)
KIT_PROVIDED_CELLS = {"ot_dp_st", "ot_dp_dly", "ot_dp_dly_keep", "ot_dp_or", "ot_dp_and", "ot_dp_rsync", "ot_reset_sync", "ot_dp_rrelay",
                      "ot_dp_rrelay_nl", "ot_dp_rgate", "ot_dp_rsync_s2", "ot_dp_rsync_s3", "ot_dp_lockq", "ot_dp_rtail", "ot_dp_rrelay_aa"}
_SV_KEYWORDS = {"module", "endmodule", "input", "output", "inout", "wire", "reg", "logic", "assign", "always", "begin", "end", "if", "else",
                "generate", "endgenerate", "genvar", "for", "localparam", "parameter", "initial", "case", "endcase", "function", "task"}


def leaf_source_report(top_txt, cells_txt, known):
    """ENTRY-FALL-BIND 11-24, REPORT ONLY: the modules the bound RTL (TOP_TXT: the top and the partition wrappers) instantiates that have no
    source the kit will carry (not defined in the bound files, not in bind_cells.sv, not kit-provided, not in KNOWN = leaf source index + macro
    views).  -> dict(gate, checked, missing)."""
    inst = set(re.findall(r"^\s+(\w+)\s+(?:#\s*\(.*?\)\s+)?u_\w+\s*\(", top_txt, re.M | re.S)) - _SV_KEYWORDS
    defined = set(re.findall(r"^\s*module\s+(\w+)", top_txt, re.M)) | set(re.findall(r"^\s*module\s+(\w+)", cells_txt, re.M))
    missing = sorted(m for m in inst - defined - KIT_PROVIDED_CELLS if m not in known)
    return dict(gate="REPORT", checked=len(inst), missing=missing[:200], n_missing=len(missing))


def wavefront_cells_text_only(names):
    """canonical cell modules `names` copied verbatim (attributes included) from gen_rtl.CELLS."""
    import gen_rtl
    out = []
    for name in names:
        m = re.search(r"((?:\(\*[^\n]*\*\)\n)*module " + re.escape(name) + r"\b.*?\nendmodule\n)", gen_rtl.CELLS, re.S)
        if not m:
            raise BindError(f"canonical cell {name} missing from gen_rtl.CELLS")
        out.append(m.group(1))
    return "\n".join(out)


def wavefront_cells_text(driver=False, lockup=False, root_nl=False):
    """Copy physical reset cells verbatim, including their synthesis attributes.

    Dropping module ``keep`` deleted unused, geometrically required tap chains
    during synthesis (sle_fe_v1 lost29 of56 control flops).
    """
    import gen_rtl
    names = ["ot_dp_rrelay", "ot_dp_rgate", "ot_dp_rsync_s2", "ot_dp_rsync_s3", "ot_dp_lockq"]
    if driver:
        names += ["ot_dp_rrelay_drive", "ot_dp_rgate_drive"]
    if lockup == "latch":       # RLK-1108 hop lockup latches (reset_tree.lockup_hops)
        names += ["ot_dp_lk"]
    elif lockup:
        names += ["ot_dp_rrelay_nl"]
    if root_nl and "ot_dp_rrelay_nl" not in names:
        names += ["ot_dp_rrelay_nl"]
    out = []
    for name in names:
        m = re.search(r"((?:\(\*[^\n]*\*\)\n)*module " + re.escape(name) +
                      r"\b.*?\nendmodule\n)", gen_rtl.CELLS + gen_rtl.LOCKUP_CELLS, re.S)
        if not m:
            raise BindError(f"canonical reset cell {name} missing from gen_rtl.CELLS")
        out.append(m.group(1))
    return "\n".join(out)


def instance_path_params(cells, defaults, rules):
    """Opt-in simulation image selectors, using the original elaborated leaf path.

    An empty ROM INSTANCE selects no image.  Unlike connectivity or timing
    parameters, this string must remain unique when identical partition types
    share one emitted wrapper.  Normal type parameterization carries it through.
    An explicit nonempty selector must already equal the original path.
    """
    seen, audit = set(), []
    for rule in rules:
        if set(rule) != {"module", "param"}:
            raise BindError("instance_path_params: each rule needs only module and param")
        key = (rule["module"], rule["param"])
        if key in seen:
            raise BindError(f"instance_path_params: duplicate rule {key}")
        seen.add(key)
        matched = 0
        for c in cells:
            if c.module != key[0]:
                continue
            matched += 1
            ps = defaults.get((c.ytype, c.module), {})
            old = c.params.get(key[1], ps.get(key[1]))
            if old is None or not isinstance(old, str) or not old.startswith('"') or not old.endswith('"'):
                raise BindError(f"instance_path_params: {c.path}.{key[1]} is not a declared string selector")
            if not c.path or any(x in c.path for x in ('/', '\\', '"', '\n', '\r')):
                raise BindError(f"instance_path_params: unsafe image identity {c.path!r}")
            if old != '\"\"':
                if old != json.dumps(c.path):
                    raise BindError(f"instance_path_params: {c.path}.{key[1]} explicit selector {old} differs from original path")
                continue
            c.params[key[1]] = json.dumps(c.path)
            audit.append(dict(inst=c.path, module=c.module, param=key[1], old=old,
                              value=c.params[key[1]]))
        if not matched:
            raise BindError(f"instance_path_params: module {key[0]} has no elaborated leaves")
    return audit



HARD_HOOK_CAUSE = "need a delay and have none"          # a param hook failure with this text always blocks (see regen_params)

class Binder:
    def declare_core_input_pipe(self, tn, p, ci, pn, npipe, bit=None):
        """Record the declared +npipe core-input cycles of leaf ci / port pn for EVERY die instance of type tn.

        emit_type writes a type's module once, from its first partition p, and every partition of the type instantiates
        that module, so every instance carries the ot_dp_dly pipe.  The record (bind_core_input_pipe.json, read by
        bind_verify / compiler / TOK) is keyed by as-built leaf path; keying it by p's leaf only declared the cycle on the
        representative partition and bind_verify counted the other instances' +1 as mismatches (QC-EQ-TRIAGE 11-12:
        plan_qc99_s25/s26 1,010,688 mismatches = 658 NK tiles x (n_a+n_b+tap) of the non-representative partitions)."""
        r = self.rel_of(ci)
        rec = self.__dict__.setdefault("core_input_pipe", {})
        for q in (getattr(self, "by_type", {}) or {}).get(tn) or [p]:
            hit = [cq for cq in self.members[q] if self.rel_of(cq) == r]
            if len(hit) != 1:
                raise BindError(f"core_input_lockup pipe {tn}: leaf {r} found {len(hit)}x in partition {q} "
                                f"(type members must match its first partition {p})")
            rec[f"{self.F.cells[hit[0]].path}.{pn}" + ("" if bit is None else f"[{bit}]")] = npipe

    def station_relay_cycles(self):
        """STATION-RELAY 12-25: {(leaf cell, port, bit): D} of the relay_depth rows on native stations (some bits of a bus
        one or more registers longer; native_istations.relay_cycles).  Part of the BOUND depth: bus_groups.json bound_stages
        (what r8.py pads against), the R8 table check, depth() / timing_depths() and align_groups add it to bitcyc.
        bind_sinks.json keeps the lane depth and bind_core_input_pipe.json declares the D, like every relay_depth row."""
        if not hasattr(self, "_station_cycles"):
            import native_istations
            try:
                self._station_cycles = native_istations.relay_cycles(self)
            except ValueError as exc:
                raise BindError(str(exc)) from exc
        return self._station_cycles

    def declare_station_relays(self):
        """Into bind_core_input_pipe.json: the same pins and cycles bus_groups.json was written with, or no bind."""
        import native_istations
        used = self.station_relay_cycles()
        try:
            final = native_istations.relay_cycles(self)
        except ValueError as exc:
            raise BindError(str(exc)) from exc
        if final != used:                        # a sink re-pointed after the depth tables were built
            raise BindError(f"relay_depth station rows: {len(set(final.items()) ^ set(used.items()))} leaf input(s) changed after bus_groups")
        for (ci, pn, i), D in used.items():
            rec = self.__dict__.setdefault("core_input_pipe", {})
            port = f"{self.F.cells[ci].path}.{pn}"
            rec[f"{port}[{i}]"] = rec.get(f"{port}[{i}]", rec.get(port, 0)) + D

    def sub_core_leaf_of(self, hc, type_name=None):
        """The bound leaf holding plan sub-core hc, or None (not a sub-core, or not in asbuilt.sub_core_leaf)."""
        # DIE-QC-75 11-05: a hard core nested in a leaf at a path without u_fcore names its parent exactly.
        # DIE-HBM-90-TSTRAP 11-07: one shared rule (parent_id_straps.sub_core_bound_leaf) so gen_phys resolves the same leaf.
        from parent_id_straps import sub_core_bound_leaf
        return sub_core_bound_leaf(hc, self.sub_core_leaf, type_name)

    def __init__(self, plan, yjs, plan_dir, base=None):
        self.plan = plan
        self.plan_dir = Path(plan_dir)
        self.ab = plan["asbuilt"]
        self.base = base or str(E.REPO)
        # HBM-BIND-3 11-05 (opt-in asbuilt.sub_core_leaf {plan parent: bound leaf}, absent = nothing runs): a plan sub-core
        # declares physical_inst <parent>.u_fcore.u_core.<sub> nested in one as-built leaf (the parent design is the
        # wires-only glue around its subs).  Exact table, no name guessing.
        self.sub_core_leaf = dict(self.ab.get("sub_core_leaf") or {})
        if self.sub_core_leaf:
            for tn, t in plan.get("partition_types", {}).items():
                for h in t.get("hard_cores", []) or []:
                    leaf = self.sub_core_leaf_of(h, tn)
                    if leaf and h.get("parent_id_straps") and "parent_id_leaf" not in h:
                        h["parent_id_leaf"] = leaf
        self.errors, self.warns = AdvisoryErrors(), []
        self.advisories = self.errors.advisories      # LATENCY-ADVISORY: latency-derived findings (latency_policy), never errors unless OT_LATENCY_STRICT=1
        import reset_boot_contract
        try:
            self.reset_boot_contract = reset_boot_contract.check_binding(plan, self.base)
        except (ValueError, OSError) as exc:
            raise BindError(f"RESET_BOOT_CONTRACT {exc}") from exc
        self.R = Rules(self.ab)
        self.F = E.flatten(yjs, self.ab["top"], self.ab.get("substitute_parent", []))
        self._leaf_master0 = {c.path: c.module for c in self.F.cells if c.kind == "leaf"}
        # HBM-HUB-RTL-1 11-11 (rd1): the elaborated parameters of the as-built TOP instances (type defaults + instance
        # overrides), so a param_regen hook can check a parameter that lives above a netlist cut (e.g. hb_coll_q VM_RT
        # inside the hb_coll_q.__cut_* cores).  Read only; nothing in the bind uses it.
        _tm = yjs["modules"].get(self.ab["top"], {})
        self.top_inst_params = {}
        for _n, _c in (_tm.get("cells") or {}).items():
            _ps = dict(yjs["modules"].get(_c.get("type"), {}).get("parameter_default_values", {}))
            _ps.update(_c.get("parameters") or {})
            self.top_inst_params[_n] = {k: E._pval(v)[0] for k, v in _ps.items()}
        # Yosys omits instance parameters when a leaf uses its declared defaults. Keep their
        # declarations for param_regen, without changing otherwise untouched leaf interfaces.
        # Key by both original Yosys type and RTL master so a substituted variant cannot
        # accidentally acquire parameters declared only on the predecessor master.
        self.param_defaults = {}
        for c in self.F.cells:
            key = (c.ytype, c.module)
            if key not in self.param_defaults:
                self.param_defaults[key] = {k: E._pval(v)[0] for k, v in
                    yjs["modules"].get(c.ytype, {}).get("parameter_default_values", {}).items()}
        self.instance_path_params = instance_path_params(
            self.F.cells, self.param_defaults, self.ab.get("instance_path_params", []))
        for r in self.F.parent_variants:
            if r["dropped_net_ports"]:
                self.errors.append(f"PARENT_VARIANT_NET {r['inst']} -> {r['variant']}: as-built nets on ports the variant "
                                   f"lacks: {r['dropped_net_ports'][:8]}")
            if r["new_unconnected_ports"]:
                self.errors.append(f"PARENT_VARIANT_NEW {r['inst']} -> {r['variant']}: ports not in the as-built "
                                   f"instance: {r['new_unconnected_ports'][:8]}")
        if self.ab.get("reducers_keep_plan_contents"):
            # asbuilt.reducers_keep_plan_contents: a reducer instance (fault OR ...) that the plan lists in its
            # partition type's `contents` stays a leaf there instead of being dissolved and re-emitted per sink
            cont = {}
            for pp in plan["partitions"]:
                t = plan["partition_types"].get(pp["type"], {})
                cont[pp["name"]] = {x["inst"] for x in t.get("contents", []) if isinstance(x, dict) and "inst" in x}
            for c in self.F.cells:
                if self.R.reducer_of(c.module, c.path) is None:
                    continue
                p = self.R.part_of(c.path)
                lo = self.R.local_of(c.path)
                names = {c.path, c.path.split(".")[-1]} | ({lo} if lo else set())
                if p in cont and names & cont[p]:
                    self.R.keep_reducer.add(c.path)
        self.extra_lib, self.variants = [], []
        if self.ab.get("substitute_inst"):
            self.substitute_inst(base or str(E.REPO))
        if self.ab.get("leaf_ties"):
            import bind_leaf_ties                 # TXDP-SEL 12-25 (opt-in): literal bits on a new declared strap input of an as-built leaf
            try:
                bind_leaf_ties.apply(self)
            except ValueError as exc:
                raise BindError(str(exc)) from exc
        # BIND-UNDRIVEN-IN 11-23: every leaf with its connected widths BEFORE split / compose / bridge replace it: the
        # generated leaf has no interface of record, so its source leaves are judged in its place
        self._leaf_before = {c.path: E.Cell(c.path, c.module, dict(c.params), {pn: list(b) for pn, b in c.ports.items()
                                            if c.dirs.get(pn) == "input"}, {}, "leaf", c.ytype)
                             for c in self.F.cells if c.kind == "leaf"} \
            if any(self.ab.get(k) for k in ("core_splits", "compose", "structural_bridges")) else {}
        if self.ab.get("core_splits"):
            # DIE-KV-66 RF-KV3 (opt-in): one as-built hard leaf -> two hard leaves, before composition and drivers/loads
            import bind_core_split
            try:
                self.core_split_receipts = bind_core_split.apply(self, self.ab["core_splits"])
            except ValueError as exc:
                raise BindError(f"CORE_SPLIT {exc}") from exc
        if self.ab.get("compose"):
            import bind_compose
            bind_compose.apply(self, self.ab["compose"])
        self.subtype_receipts = []
        if self.ab.get("subtype_bind"):
            # BIND-SUBTYPE 11-11 (opt-in asbuilt.subtype_bind, absent = nothing runs): a native leaf (or composed cut)
            # -> the leaves of an exact RTL composition of plan sub-types (bind_subtype.py), before drivers/loads.
            import bind_subtype
            try:
                self.subtype_receipts = bind_subtype.apply(self, self.ab["subtype_bind"])
            except bind_subtype.SubtypeError as exc:
                raise BindError(f"SUBTYPE_BIND {exc}") from exc
        if self.ab.get("structural_bridges"):
            # Composition may create native cut leaves absent from the original
            # elaboration. Expand their exact full-ABI source bridges before
            # constructing drivers/loads; never repair emitted nets afterward.
            import structural_bridge
            try:
                self.structural_bridge_receipts = structural_bridge.apply(
                    self, self.ab["structural_bridges"], self.base)
            except (ValueError, OSError) as exc:
                raise BindError(f"STRUCTURAL_BRIDGE {exc}") from exc
        self.bump_model_defaults = detach_bump_model_defaults(self.F, self.R, plan)
        self.G = Graph(self.F, self.R, self.errors)
        self.errors.extend(variant_constant_errors(self.G, getattr(self, "variant_required_constants", [])))
        self.parts = {p["name"]: dict(p) for p in plan["partitions"]}
        self.types = {k: dict(v) for k, v in plan["partition_types"].items()}
        import dead_inputs
        try:
            self.proven_dead = dead_inputs.ProvenDead(self.ab, E.REPO, self.types)
            self.declared_ties = dead_inputs.DeclaredTies(self.ab)
        except ValueError as exc:
            raise BindError(str(exc)) from exc
        self.findings, self.type_splits = [], []
        self.strict_types = False
        self.tied_by_port = defaultdict(int)
        self.tied_pins = defaultdict(list)   # (path, port) -> [(bit, value, source)]; every tied bit, uncapped
        self.tied_bits_by_part = defaultdict(int)   # UNDRIVEN-CENSUS-1124: partition -> undeclared tied bits (emitted ub_ wires)
        self.declared_tied = defaultdict(list)   # (type, module, port) -> bits, manifest declared_ties (reported, not errors)
        self.rewire, self.rewire_stats = {}, {}
        # as-built die-port names of RTL ports (GEN bundle-wrapper masters renamed 1:1), for plan-name affinity
        self.die_port_name = {}
        if self.ab.get("port_names"):
            f = self.ab["port_names"]
            f = f if Path(f).is_absolute() else str(Path(base or str(E.REPO)) / f)
            for v in json.loads(Path(f).read_text()).get("masters", {}).values():
                for bd in v.get("bundles", {}).values():
                    if len(bd.get("die_ports", [])) == 1 and len(bd.get("rtl_ports", [])) == 1 and \
                            bd["die_ports"][0] != bd["rtl_ports"][0]:
                        self.die_port_name[(v.get("module"), bd["rtl_ports"][0])] = bd["die_ports"][0]
        if self.ab.get("rewires"):
            self.apply_rewires(base or str(E.REPO))
        self.pc = None
        if self.ab.get("plan_cells"):
            import bind_plancells
            f = self.ab["plan_cells"]
            f = f if Path(f).is_absolute() else str(Path(base or str(E.REPO)) / f)
            self.pc = bind_plancells.PlanCells(self, f, base or str(E.REPO))
        if self.ab.get("efault_stage") is not None and self.pc is None:
            raise BindError("efault_stage: needs asbuilt.plan_cells (it stages the eq inputs of ot_dp_efault plan cells)")

    def apply_rewires(self, base):
        """asbuilt.rewires {"file": plan rewires (schema *.plan_rewires.v1), "classes": [names]}: connectivity the plan
        declares different from the as-built die (e.g. a static-schedule relabel, a reversed chain).  Each class lists
        as-built block edges removed and plan edges added ({s, sp, d, dp, bits}: block = flattened instance path).  An
        added edge s.sp -> d.dp takes its per-bit map from a TEMPLATE: the removed edge with the same s.sp and d port
        (its as-built bit map and register stages, e.g. host.chf0 -> hsl_0.fi for host.chf0 -> hsl_31.fi), else the
        removed edge into the same d.dp from the same source port (bit for bit).  The sink bits of every removed edge
        must be re-driven by an added edge; a bit that is not stays as built and is an error (never tied)."""
        rw = self.ab["rewires"]
        f = rw["file"] if Path(rw["file"]).is_absolute() else str(Path(base) / rw["file"])
        doc = json.loads(Path(f).read_text())
        G = self.G
        byp = {c.path: ci for ci, c in enumerate(self.F.cells)}
        st = defaultdict(int)
        # die-port -> RTL port translation (GEN bundle-wrapper masters bound to RTL modules: a die port is a slice of an
        # RTL port; equal-width die ports of one bundle, in order)
        pmap = defaultdict(dict)                     # RTL module -> die port -> (rtl port, offset, width)
        if rw.get("port_map"):
            pm = rw["port_map"] if Path(rw["port_map"]).is_absolute() else str(Path(base) / rw["port_map"])
            pmd = json.loads(Path(pm).read_text())
            for gm, v in pmd.get("masters", {}).items():
                for bn, bd in v.get("bundles", {}).items():
                    dps, rps = bd.get("die_ports", []), bd.get("rtl_ports", [])
                    if len(rps) != 1 or not dps or bd.get("die_bits", 0) % len(dps):
                        continue
                    w = bd["die_bits"] // len(dps)
                    for k, dp in enumerate(dps):
                        pmap[v.get("module")][dp] = (rps[0], k * w, w if len(dps) > 1 else None)

        def tr(block, port):
            ci = byp.get(block)
            if ci is None:
                return None, (port, 0, None)
            c = self.F.cells[ci]
            if port in c.ports:
                return ci, (port, 0, None)
            return ci, pmap.get(c.module, {}).get(port, (port, 0, None))

        def edge(e):
            sc, (sp, so, sw) = tr(e["s"], e["sp"])
            dc, (dp, do, dw) = tr(e["d"], e["dp"])
            return dict(e, sc=sc, dc=dc, rsp=sp, so=so, sw=sw, rdp=dp, do=do, dw=dw)

        def asb_map(x):
            """as-built bits of edge x: {sink bit (relative): (source bit (relative), stages)}"""
            sc, dc = x["sc"], x["dc"]
            if sc is None or dc is None or x["rdp"] not in self.F.cells[dc].ports:
                return None
            m = {}
            for i, b in enumerate(self.F.cells[dc].ports[x["rdp"]]):
                if i < x["do"] or (x["dw"] and i >= x["do"] + x["dw"]):
                    continue
                src = G.source(b)
                if src[0] == "pin" and src[1] == sc and src[2] == x["rsp"] and src[3] >= x["so"] and \
                        (not x["sw"] or src[3] < x["so"] + x["sw"]):
                    m[i - x["do"]] = (src[3] - x["so"], src[4])
            return m
        for cl in rw.get("classes", []):
            c = doc["classes"].get(cl)
            if c is None:
                self.errors.append(f"REWIRE_CLASS {cl}: not in {rw['file']}")
                continue
            rem = [edge(e) for e in c["removed"]]
            by_sport = defaultdict(list)
            by_dport = defaultdict(list)
            for e in rem:
                by_sport[(e["s"], e["sp"], e["dp"])].append(e)
                by_dport[(e["d"], e["dp"])].append(e)
            covered = set()
            for e in map(edge, c["added"]):
                sc, dc = e["sc"], e["dc"]
                if sc is None or dc is None:
                    self.errors.append(f"REWIRE_BLOCK {cl}: {e['s']}.{e['sp']} -> {e['d']}.{e['dp']}: no such instance")
                    continue
                cands = [(t, False) for t in by_sport.get((e["s"], e["sp"], e["dp"]), []) if t["d"] != e["d"]] + \
                    [(t, True) for t in by_dport.get((e["d"], e["dp"]), []) if t["sp"] == e["sp"]]
                m, tmpl, same = None, [], False
                for t, sm in cands:             # first template whose as-built bits survive (a variant may drop a port)
                    m = asb_map(t)
                    if m:
                        tmpl, same = [t], sm
                        break
                if not m and e.get("bit_map") == "identity" and e.get("beside"):
                    # template-less added edge (no as-built edge: e.g. QC-P5-TIE treq lanes twinned with cmd): bit i ->
                    # bit i, register stages = the as-built stages of its 'beside' edge (one value over its bits)
                    bm = asb_map(edge(e["beside"])) or {}
                    stg = {v[1] for v in bm.values()}
                    if len(stg) != 1:
                        self.errors.append(f"REWIRE_BESIDE {cl}: {e['s']}.{e['sp']} -> {e['d']}.{e['dp']}: beside edge "
                                           f"{e['beside']['s']}.{e['beside']['sp']} has as-built stages {sorted(stg)}")
                        continue
                    m = {i: (i, next(iter(stg))) for i in range(int(e["bits"]))}
                    tmpl = []
                if not m:
                    self.errors.append(f"REWIRE_NO_TEMPLATE {cl}: {e['s']}.{e['sp']} -> {e['d']}.{e['dp']}")
                    continue
                if len(m) != e["bits"]:
                    self.errors.append(f"REWIRE_WIDTH {cl}: {e['s']}.{e['sp']} -> {e['d']}.{e['dp']}: template "
                                       f"{tmpl[0]['s'] if tmpl else 'beside'}->{tmpl[0]['d'] if tmpl else ''} maps "
                                       f"{len(m)} b, edge says {e['bits']}")
                cs = self.F.cells[sc]
                if e["rsp"] not in cs.ports:
                    # an output the as-built leaves open (e.g. the tail of a chain the plan reverses): give it nets
                    tc = self.F.cells[tmpl[0]["sc"]] if tmpl else None
                    w = (len(tc.ports.get(tmpl[0]["rsp"], [])) if tc else 0) or (max(sb for sb, _ in m.values()) + 1)
                    if not hasattr(self, "_rw_net"):
                        self._rw_net = 1 + max((b for c2 in self.F.cells for bs in c2.ports.values() for b in bs
                                                if not isinstance(b, str)), default=0)
                    cs.ports[e["rsp"]] = list(range(self._rw_net, self._rw_net + w))
                    self._rw_net += w
                    G.dirs[sc][e["rsp"]] = "output"
                    st["opened outputs"] += 1
                for i, (sb, stg) in m.items():
                    k = (dc, e["rdp"], e["do"] + i)
                    self.rewire[k] = ("pin", sc, e["rsp"], e["so"] + sb, stg)
                    covered.add(k)
                st[cl + (" (template-less, beside)" if not tmpl else " (same-sink template)" if same else "")] += len(m)
            dropped = 0
            for e in rem:
                for i in (asb_map(e) or {}):
                    if (e["dc"], e["rdp"], e["do"] + i) not in covered:
                        dropped += 1
                        if dropped <= 20:
                            self.errors.append(f"REWIRE_DROPPED {cl}: {e['d']}.{e['dp']}[{i}] loses {e['s']}.{e['sp']} "
                                               f"and no added edge drives it (kept as built)")
            st[cl + " dropped"] = dropped
        self.rewire_stats = dict(st)

    def substitute_inst(self, base):
        """asbuilt.substitute_inst [{"inst": regex on the flattened instance path, "module": variant, "reason": ...}]:
        a leaf instance takes a plan variant of its master (e.g. a chain-head form without the chain inputs).  The
        variant's ports must be a subset of the master's: dropped input bits are recorded (variant_removed_bits), never
        counted as tied; a dropped output that had loads leaves them undriven (reported); parameters the variant does
        not declare are dropped (recorded)."""
        sys.path.insert(0, str(HERE.parent))
        import die_port_bind as D
        ab = self.ab
        idx = E.module_index(ab.get("rtl_roots", ["rtl"]), ab.get("files", []), base)
        prefer = [str(Path(base) / f) if not Path(f).is_absolute() else f for f in ab.get("prefer", [])]
        iface = {}
        self.variant_removed = defaultdict(int)
        self.variant_required_constants = []
        for r in ab["substitute_inst"]:
            rx = re.compile(r["inst"])
            m = r["module"]
            if m not in iface:
                f, _ = E.pick(idx, m, prefer)
                if f is None:
                    self.errors.append(f"VARIANT_MISSING {m}: no RTL defines it (substitute_inst {r['inst']})")
                    iface[m] = None
                    continue
                mods = {x.name: x for x in D.parse_modules(Path(f).read_text(errors="replace"), f)}
                iface[m] = (mods[m], f)
                if f not in self.extra_lib:
                    self.extra_lib.append(f)
            if iface[m] is None:
                continue
            vm, vf = iface[m]
            n = 0
            for c in self.F.cells:
                if c.kind != "leaf" or not rx.fullmatch(c.path):
                    continue
                n += 1
                new_ports = [p for p in vm.ports if p not in c.ports]
                outs_new = [p for p in new_ports if vm.ports[p][0] == "output"]
                declared_bump_inputs = variant_bump_inputs(self.plan, self.R, c, vm)
                ins_new = [p for p in new_ports if vm.ports[p][0] != "output" and p not in declared_bump_inputs]
                if ins_new:
                    self.errors.append(f"VARIANT_NEW_INPUT {c.path} -> {m}: {ins_new} (not in the as-built master)")
                # An interior pin removal (e.g. ASTK am.g at bit1) must name
                # retained source indices explicitly. Never truncate the old
                # vector to the variant width: that would drop real MSB data.
                selected = {}
                for port, expected in r.get("port_bit_constants", {}).items():
                    if port not in c.ports or c.dirs.get(port) != "input":
                        raise BindError(f"{c.path}.{port}: required constants need an existing input")
                    for bit_text, value in expected.items():
                        bit = int(bit_text)
                        if str(bit) != bit_text or bit < 0 or bit >= len(c.ports[port]) or value not in ("0", "1"):
                            raise BindError(f"{c.path}.{port}: invalid required constant bit/value")
                        if bit in r.get("port_bits", {}).get(port, []):
                            raise BindError(f"{c.path}.{port}[{bit}]: a retained input cannot be declared removed")
                        self.variant_required_constants.append((c.path, port, bit, c.ports[port][bit], value))
                if "port_bits" in r:
                    try:
                        selected = variant_port_bits(c.ports, vm, c.params, r["port_bits"])
                    except BindError as e:
                        self.errors.append(f"VARIANT_PORT_BITS {c.path} -> {m}: {e}")
                        continue
                    for p, bs in selected.items():
                        if c.dirs.get(p) == "input":
                            self.variant_removed[f"{m}.{p}"] += len(c.ports[p]) - len(bs)
                    c.ports.update(selected)
                for p in [p for p in c.ports if p not in vm.ports]:
                    d = c.dirs.get(p)
                    if d == "input":
                        self.variant_removed[f"{m}.{p}"] += len(c.ports[p])
                    c.ports.pop(p)
                    c.dirs.pop(p, None)
                for p in c.ports:
                    c.dirs[p] = vm.ports[p][0]
                dropped = [k for k in c.params if k not in vm.params]
                c.params = {k: v for k, v in c.params.items() if k in vm.params}
                self.variants.append(dict(inst=c.path, master=c.module, variant=m, dropped_params=dropped,
                                          open_new_outputs=outs_new, reason=r.get("reason")))
                c.module = m
                # The selected variant may declare a new opt-in control parameter. Use
                # only its own declarations; predecessor-only parameters remain invalid.
                self.param_defaults[(c.ytype, c.module)] = dict(vm.params)
            if n == 0:
                self.errors.append(f"VARIANT_NO_MATCH substitute_inst {r['inst']} -> {m}: no leaf instance matches")

    # -- mapping
    def map_cells(self):
        G, F = self.G, self.F
        self.cpart = {}
        self.local = {}
        self.members = defaultdict(list)
        unmapped = []
        for ci, c in enumerate(F.cells):
            if G.kind[ci] in ("transport", "reducer", "source", "unknown"):
                continue
            p, lo = self.R._lookup(c.path)
            if p is None:
                unmapped.append(c)
                continue
            if p not in self.parts:
                self.errors.append(f"MAP_PARTITION {c.path} -> {p}: not a plan partition")
                continue
            self.cpart[ci] = p
            if lo:
                self.local[ci] = lo
        self.glue_moved = self._glue_follow_sinks() if self.ab.get("glue_follows_sinks") else {}
        for ci, p in self.cpart.items():
            self.members[p].append(ci)
        for c in unmapped[:200]:
            self.errors.append(f"UNMAPPED {c.path} ({c.module})")
        if len(unmapped) > 200:
            self.errors.append(f"UNMAPPED ... {len(unmapped) - 200} more")
        self.n_unmapped = len(unmapped)
        self.root = {p: (F.cells[m[0]].path if len(m) == 1 else common_root([F.cells[ci].path for ci in m]))
                     for p, m in self.members.items()}
        if self.R.glue_source_names:
            self._glue_source_names()
        for p, m in self.members.items():
            seen = defaultdict(list)
            for ci in m:
                seen[self.rel_of(ci)].append(F.cells[ci].path)
            for k, v in seen.items():
                if len(v) > 1:
                    self.errors.append(f"LOCAL_NAME_CLASH {p}: {k} <- {v[:4]}")

    def _glue_source_names(self):
        """Opt-in stable names for unique auto glue cells; all connectivity stays in the signature.

        A cell is eligible only with an original source span, primitive type,
        complete typed port shape and primitive parameters. Ambiguous siblings
        retain their original names and therefore cannot silently coalesce.
        """
        count = 0
        src_key = getattr(self, "src_key", None) or (lambda src: src)
        for p, members in self.members.items():
            groups = defaultdict(list)
            for ci in members:
                c = self.F.cells[ci]
                if self.G.kind[ci] != "glue" or not c.module.startswith("$") or not c.src:
                    continue
                name = self.rel_of(ci)
                if name.startswith("$"):
                    parent = ""
                elif ".$" in name:
                    parent = name.split(".$", 1)[0] + "."
                else:
                    continue
                shape = (src_key(c.src), c.ytype, c.yparams,
                         sorted((pn, self.G.dirs[ci].get(pn), len(bits)) for pn, bits in c.ports.items()))
                digest = hashlib.sha256(json.dumps(shape, sort_keys=True).encode()).hexdigest()[:20]
                groups[parent + "$src_" + digest].append(ci)
            for name, cells in groups.items():
                if len(cells) != 1:
                    self.warns.append(f"GLUE_SOURCE_AMBIGUOUS {p}: {name} ({len(cells)}); original names retained")
                    continue
                self.local[cells[0]] = name
                count += 1
        self.warns.append(f"GLUE_SOURCE_NAMES {count} unique auto primitive cells named by source and typed shape")

    def _glue_follow_sinks(self):
        """asbuilt.glue_follows_sinks (opt-in; PATH-S81/COLL 10-25, COORD re-decision): a bit-preserving glue cell
        ($buf / $pos / $not = a continuous assign of the as-built RTL, no state) whose partition comes only from a
        parent-prefix fallback of the map follows its loads when every load bit sits in ONE other partition.  E.g. the
        S81 lep slice top 'assign lrx0 = {rx0[512], rx0[513], rx0[511:0], n0rxv}' feeds u_ln0 (LP) but was mapped with
        the slice top to C, so the bind read lk -> C -> LP for a pure wire.  A load on a die output, an unmapped cell
        (transport / reducer / source) or a split load set keeps the cell where the map put it.  Fixpoint over chains of
        such cells.  Only a pure pass-through moves: when an input bit is driven from the cell's own partition the cell
        stays (a move would only shift the crossing and split replicated types by an anonymous glue name).  Returns
        {(from part, to part): cells moved}."""
        G, F = self.G, self.F
        top_out = set()
        for pn, (d, bits) in F.top_ports.items():
            if d != "input":
                top_out.update(b for b in bits if not isinstance(b, str))
        cand = [ci for ci in self.cpart if G.kind[ci] == "glue"
                and getattr(F.cells[ci], "ytype", None) in ("$buf", "$pos", "$not") and F.cells[ci].path not in self.R.parts]
        cset = set(cand)                 # a chain of such cells is judged by its ends: inputs from a candidate are skipped
        moved = defaultdict(int)
        for _ in range(16):
            changed = False
            for ci in cand:
                ps, ok = set(), True
                for pn, bits in F.cells[ci].ports.items():
                    if G.dirs[ci].get(pn) != "output":
                        continue
                    for b in bits:
                        if isinstance(b, str):
                            continue
                        if b in top_out:
                            ok = False
                        for lci, _pn, _i in G.loads.get(b, ()):
                            lp = self.cpart.get(lci)
                            if lp is None:
                                ok = False
                            ps.add(lp)
                if ok and len(ps) == 1:
                    (np,) = ps
                    # only a pure pass-through moves: no input bit is driven from the cell's own partition (moving
                    # such a cell would only shift a crossing and split replicated types by an anonymous glue name)
                    own = self.cpart[ci]
                    for pn, bits in F.cells[ci].ports.items():
                        if G.dirs[ci].get(pn) != "input":
                            continue
                        for b in bits:
                            sv = G.source(b) if not isinstance(b, str) else ("const",)
                            if sv[0] == "pin" and sv[1] not in cset and self.cpart.get(sv[1]) == own:
                                ok = False
                    if ok and np != own:
                        moved[(self.cpart[ci], np)] += 1
                        self.cpart[ci] = np
                        self.local.pop(ci, None)
                        changed = True
            if not changed:
                break
        self.warns.append(f"GLUE_FOLLOWS_SINKS {sum(moved.values())} bit-preserving glue cells moved to their loads' "
                          f"partition: " + ", ".join(f"{a}->{b} {n}" for (a, b), n in sorted(moved.items())[:40]))
        return dict(moved)

    def _sink_name(self, ci, pn):
        """(partition-relative leaf, port) naming a crossing sink.  DIE-KV-64 11-03: a composite port (asbuilt.compose)
        keeps the name of the member leaf port it aliases whole (bind_compose.port_alias; smallest member for a shared
        bit such as one clock), so composing hard cores never renames the partition's pins (KV pv_pair: the reset spine
        pin stayed ri_pv_u_g0_b0_rst_n instead of turning into ri_pv_u_g0_j_rst_n -> PORT_BIND extra 1)."""
        rv = getattr(self, "_comp_rev", None)
        if rv is None:
            rv = self._comp_rev = {}
            for (m, mp), (inst, cp) in sorted((getattr(self, "composition_alias", None) or {}).items()):
                rv.setdefault((inst, cp), (m, mp))
        hit = rv.get((self.F.cells[ci].path, pn))
        if hit is None:
            return (self.rel_of(ci), pn)
        m, mp = hit
        return (self.R.local_of(m) or rel(m, self.root[self.cpart[ci]]), mp)

    def rel_of(self, ci):
        if ci in self.local:
            return self.local[ci]
        p = self.cpart[ci]
        if self.F.cells[ci].path == self.root[p]:
            return "core"           # a one-leaf partition: type-invariant instance name
        return rel(self.F.cells[ci].path, self.root[p])

    # -- per load bit: what drives it in the bound design
    def analyse(self, *, report_open_inputs=True):
        G, F = self.G, self.F
        self.cross = defaultdict(lambda: defaultdict(set))   # (src part, dst part) -> {(src ci, port): {bits}}
        self.cross_sinks = defaultdict(set)                  # (sp, dp, src ci, port) -> {(dst rel, dst port)}
        self.cross_sink_alias = {}                           # composite (dst rel, port) -> member (rel, port)
        self.cross_stages = defaultdict(list)                # (sp, dp, src ci, port) -> [as-built stages]
        self.intra_dly = defaultdict(set)                    # part -> {(src ci, port, stages)}
        self.intra_extra_hit = set()                         # (type, rule index) of the intra_extra_stages rules in use
        self.intra_bit_hit = {}                              # (type, rule index) -> {part: {bits seen}} of the intra_bit_stages rules
        self.clk_dom = defaultdict(set)                      # part -> {domain}
        self.sinks = {}                                      # (ci, port, bit) -> descriptor
        self.reset_age = defaultdict(list)                   # part -> as-built release stages of replaced resets
        cnt = defaultdict(int)
        plan_rw = self.pc.rewired_keys() if self.pc else set()
        riders = getattr(getattr(self, "pc", None), "riders", None)
        rider_pins = riders.declared_leaf_bits() if riders else set()
        self.open_input_audit(cnt, plan_rw | rider_pins)
        for ci, c in enumerate(F.cells):
            if ci not in self.cpart:
                continue
            p = self.cpart[ci]
            d = G.dirs[ci]
            for pn, bits in c.ports.items():
                if d.get(pn) != "input":
                    continue
                for i, b in enumerate(bits):
                    if (ci, pn, i) in plan_rw:
                        self.sinks[(ci, pn, i)] = ("plan_rewired",)     # set by the plan cells below; no crossing
                        continue
                    s = self.rewire.get((ci, pn, i)) or G.source(b)
                    self.sinks[(ci, pn, i)] = self._classify(p, ci, pn, i, s, cnt)
        if report_open_inputs:
            self.open_input_report()
        self.intra_extra_unmatched()
        self.intra_bit_audit()
        self.counts = dict(cnt)
        if self.pc:
            self.pc.apply_sinks()

    def _ifdef_absent_ports(self, D, text, f):
        """IFDEF-PORT 12-26 (S81: l_th / l_vh of dsdv_svc_sx under `ifdef OT_SVC_LSX, set by nobody): {module: header ports that this
        build does not have}.  parse_modules lists the ports of every `ifdef branch.  A port is absent only when it is missing from the
        header under the as-built defines, under these plus each single type's verilog_defines, AND under these plus all of them; a
        header that cannot be parsed after the preprocessing removes nothing (the port is then judged as before)."""
        if "`if" not in text:
            return {}
        import hard_core_param_all as HP
        name = lambda x: str(x).split("=", 1)[0].strip()
        used = set(re.findall(r"`(?:ifn?def|elsif)\s+(\w+)", text))
        base = {name(x) for x in self.ab.get("defines", [])}
        per = {frozenset(name(x) for x in (t.get("verilog_defines") or [])) & used for t in self.types.values()}
        sets = [base, base.union(*per)] + [base | p for p in sorted(per, key=sorted) if p - base]
        absent = None
        try:
            full = {x.name: set(x.ports) for x in D.parse_modules(text, f)}
            for defs in sets:
                have = {x.name: set(x.ports) for x in D.parse_modules(HP.preprocess(text, defs), f)}
                gone = {n: ps - have[n] for n, ps in full.items() if n in have}
                absent = gone if absent is None else {n: gone.get(n, set()) & v for n, v in absent.items()}
        except (ValueError, KeyError, IndexError):
            return {}
        return {n: v for n, v in absent.items() if v}

    def _leaf_input_widths(self, c):
        """{input port: width or None} of leaf cell c's master at THIS instance's parameters, or None (no interface).
        An unspecialized blackbox stub carries default-parameter widths only: an instance with overrides (and a variant /
        split / compose leaf the elaborated netlist does not hold) is evaluated from the selected RTL header."""
        memo = self.__dict__.setdefault("_liw", {})
        key = (c.ytype, c.module, json.dumps(c.params, sort_keys=True, default=str))
        if key in memo:
            return memo[key]
        rec = self.F.leaf_inputs.get(c.ytype)
        same = rec is not None and c.module == self._leaf_master0.get(c.path, c.module)
        dfl = self.param_defaults.get((c.ytype, c.module), {})
        over = {k: v for k, v in c.params.items() if k not in dfl or str(dfl[k]) != str(v)}
        if same and (rec[1] or not over):
            res = dict(rec[0])
        else:
            res = None
            sys.path.insert(0, str(HERE.parent))
            import die_port_bind as D
            if not hasattr(self, "_liw_idx"):
                self._liw_mods, self._liw_pick, self._liw_absent = {}, {}, {}
                self._liw_idx = E.module_index(self.ab.get("rtl_roots", ["rtl"]), self.ab.get("files", []), self.base)
                self._liw_pref = [f if Path(f).is_absolute() else str(Path(self.base) / f) for f in self.ab.get("prefer", [])]
            if c.module not in self._liw_pick:
                self._liw_pick[c.module] = E.pick(self._liw_idx, c.module, self._liw_pref)[0]
            f = self._liw_pick[c.module]
            m = None
            if f is not None:
                try:
                    if f not in self._liw_mods:
                        text = Path(f).read_text(errors="replace")
                        self._liw_mods[f] = {x.name: x for x in D.parse_modules(text, f)}
                        self._liw_absent[f] = self._ifdef_absent_ports(D, text, f)
                    m = self._liw_mods[f].get(c.module)
                except (ValueError, KeyError, IndexError, OSError):
                    m = None
            if m is not None:
                env = m.env({k: (int(v) if re.fullmatch(r"-?\d+", str(v)) else v) for k, v in c.params.items() if k in m.params})
                gone = self._liw_absent.get(f, {}).get(c.module, ())
                res = {pn: m.width(pn, env) for pn in m.ports if m.ports[pn][0] == "input" and pn not in gone}
            elif same:
                # header not parseable: presence is still judged, widths are not
                res = {pn: None for pn in rec[0]}
        memo[key] = res
        return res

    def open_input_report(self):
        """BIND-UNDRIVEN-IN 11-24 (report-only per r703): absent input ports of transport / reducer / source rule cells
        (a relay ck as well as a data input: a data port the rule reads was a KeyError crash, its bits now read open)
        and inputs left open inside leaf bodies.  Warnings and bind_open_inputs.json only; no error, no count."""
        G, F = self.G, self.F
        self.open_inputs_rule = []
        for ci, c in enumerate(F.cells):
            if G.kind[ci] not in ("transport", "reducer", "source"):
                continue
            want = set(self._leaf_input_widths(c) or {})
            sp = G.spec[ci] or {}
            # no RTL interface (an undefined master): the rule's own declared inputs are the expectation
            want |= set(sp.get("drop_in", []))
            if G.kind[ci] == "transport":
                want |= {_tmap(sp, pn) for pn in c.ports if _tmap(sp, pn)}
            absent = sorted(pn for pn in want if pn not in c.ports)
            if absent:
                self.open_inputs_rule.append(dict(path=c.path, module=c.module, kind=G.kind[ci], ports=absent))
        for path, mod, pn in sorted(getattr(G, "open_rule_inputs", ())):
            if not any(r["path"] == path and pn in r["ports"] for r in self.open_inputs_rule):
                self.open_inputs_rule.append(dict(path=path, module=mod, kind="transport", ports=[pn]))
        if self.open_inputs_rule:
            ex = "; ".join(f"{r['path']}.{','.join(r['ports'][:3])} ({r['module']})" for r in self.open_inputs_rule[:3])
            self.warns.append(f"OPEN_RULE_INPUT {len(self.open_inputs_rule)} transport/reducer/source cell(s) with an "
                              f"absent input port (report-only, bind_open_inputs.json rule_cells): {ex}")
        self.open_inputs_nested = []
        if os.environ.get("OT_BIND_NESTED_OPEN", "1") != "0":
            try:
                self._nested_open_inputs()
            except Exception as exc:        # report-only: never stops a bind
                self.warns.append(f"OPEN_INPUT_NESTED not checked: {type(exc).__name__}: {str(exc)[:200]}")

    def _nested_open_inputs(self):
        """BIND-UNDRIVEN-IN 11-24 (report-only per r703): instance inputs left open INSIDE leaf bodies, by a text scan
        of the selected sources (leaf_body_open_inputs.py).  Per bound type, deduplicated by leaf master."""
        import leaf_body_open_inputs as LB
        if not hasattr(self, "_liw_idx"):
            self._leaf_input_widths(E.Cell("", "", {}, {}, {}, "leaf", ""))
        pick = lambda m: (self._liw_pick.setdefault(m, E.pick(self._liw_idx, m, self._liw_pref)[0])
                          if m not in self._liw_pick else self._liw_pick[m])
        sc = LB.Scanner(pick, self.ab.get("defines", []))
        seen = set()
        for ci in sorted(self.cpart):
            c = self.F.cells[ci]
            if self.G.kind[ci] != "leaf":
                continue
            tn = self.parts[self.cpart[ci]]["type"]
            if (tn, c.module) in seen:
                continue
            seen.add((tn, c.module))
            for rel, child, pn in sc.hits(c.module):
                self.open_inputs_nested.append(dict(type=tn, leaf=c.module, example=c.path, inst=rel, module=child,
                                                    port=pn))
        self.open_inputs_nested_unjudged = sorted(set(sc.unjudged))[:2000]
        if self.open_inputs_nested:
            ex = "; ".join(f"{r['type']} {r['leaf']}.{r['inst']}.{r['port']}" for r in self.open_inputs_nested[:3])
            self.warns.append(f"OPEN_INPUT_NESTED {len(self.open_inputs_nested)} input port(s) left open inside leaf "
                              f"bodies (report-only, presence only, bind_open_inputs.json nested): {ex}")

    def open_input_audit(self, cnt, plan_rw=frozenset()):
        """BIND-UNDRIVEN-IN 11-23 (FABLE-RC-QC ruling (2)): every input bit of every bound leaf instance has a driver.
        The per-load-bit audit walks only the CONNECTED ports of a leaf; a port the as-built instance leaves out (QC
        C1-noSU tt_ctlm f16_obs[37:0] + init_u0: strict 0 undriven with 39 floating core inputs) has no net there.  Each
        such bit is UNDRIVEN unless the plan declares it: proven dead (dead_input_proofs), a package bump (contents /
        hard_cores bump_ports: the binder connects it to a die port), a plan cell / rewire, or declared_ties covering the
        whole port, which is then CONNECTED here as that constant (a tie that is only declared would still float).
        Scope: leaf pins of the bound die.  Instances inside a leaf body are blackboxed here (kit synth gate)."""
        self.open_inputs, self.open_inputs_unjudged = [], []
        decl = self.open_inputs_declared = defaultdict(lambda: defaultdict(int))   # UNDRIVEN-CENSUS-1124: type -> kind -> bits
        G, F = self.G, self.F
        if not getattr(F, "leaf_inputs", None):
            return
        try:
            bumps = {(b["ci"], b["pin"]) for bs in self.bump_pins().values() for b in bs if b["dir"] == "input"}
        except BindError:
            bumps = set()       # a bad declaration excuses nothing here; emit raises and reports it as before
        rules = getattr(self.declared_ties, "rows", [])
        for ci in sorted(self.cpart):
            c = F.cells[ci]
            if G.kind[ci] != "leaf":
                continue
            want = self._leaf_input_widths(c)
            tn = self.parts[self.cpart[ci]]["type"]
            if want is None:
                if c.ytype not in F.leaf_inputs and self._leaf_before:
                    cnt["open_input_derived"] += 1      # split / composed leaf: its source leaves are judged below
                else:
                    self.open_inputs_unjudged.append(dict(type=tn, path=c.path, module=c.module, port=None,
                                                          why="no elaborated or parseable interface"))
                continue
            for pn, w in sorted(want.items()):
                have = len(c.ports.get(pn) or [])
                if (ci, pn) in bumps:
                    cnt["open_input_bump"] += (w or 1) if not have else 0
                    decl[tn]["bump"] += (w or 1) if not have else 0
                    continue
                if w is None:
                    if have:
                        self.open_inputs_unjudged.append(dict(type=tn, path=c.path, module=c.module, port=pn,
                                                              why="width not evaluable (port is connected)"))
                        continue
                    w = 1       # absent port of unknown width: at least one floating bit
                bits = [i for i in range(have, w) if (ci, pn, i) not in plan_rw and (ci, pn, i) not in self.rewire]
                if not bits:
                    continue
                dfl = self.param_defaults.get((c.ytype, c.module), {})
                live = [i for i in bits if not self.proven_dead.allows(tn, c, pn, i, dfl)]
                cnt["open_input_dead"] += len(bits) - len(live)
                decl[tn]["dead"] += len(bits) - len(live)
                if not live:
                    continue
                lov_t = (getattr(self, "types", None) or {}).get(tn) or {}      # the audit also runs without a plan
                if lov_t.get("leaf_output_via"):
                    import leaf_output_via
                    if leaf_output_via.drives(lov_t, c.path, pn):
                        continue                        # the row connects it, bind_verify checks what arrives
                if lov_t.get("leaf_input_copies"):
                    import leaf_input_copies
                    if leaf_input_copies.drives(lov_t, c.path, pn):
                        continue                        # likewise
                if not have and len(live) == w:
                    vals = [next((v for v in "01" if self.declared_ties.allows(tn, c.module, pn, i, v, c.path)), None)
                            for i in range(w)] if rules else [None]
                    if None not in vals:
                        # connect the declared constant: analyse classifies it as declared_tie and emit writes it
                        c.ports[pn] = vals
                        c.dirs[pn] = "input"
                        G.dirs[ci][pn] = "input"
                        cnt["open_input_tied"] += w
                        decl[tn]["tied"] += w
                        continue
                cnt["undriven"] += len(live)
                cnt["open_input"] += len(live)
                self.open_inputs.append(dict(type=tn, partition=self.cpart[ci], path=c.path, module=c.module, port=pn,
                                             bits=live, n=len(live), absent=not have))
                rng = f"[{live[-1]}:{live[0]}]" if len(live) > 1 and live[-1] - live[0] + 1 == len(live) else \
                    f"[{','.join(map(str, live[:16]))}{',...' if len(live) > 16 else ''}]"
                self.errors.append(
                    f"UNDRIVEN_OPEN {c.path}.{pn}{rng} ({c.module}, type {tn}): {len(live)} input bit(s) the as-built "
                    f"instance leaves unconnected: drive them, or declare them in the plan (proven dead, declared tie, bump)")
        now = {c.path: c.module for c in F.cells}
        for path, c in sorted(self._leaf_before.items()):
            if now.get(path) == c.module:
                continue
            part = self.R.part_of(path)
            tn = self.parts[part]["type"] if part in self.parts else None
            if tn is None:
                continue        # transport / rule cell or an unmapped leaf (reported as UNMAPPED)
            want = self._leaf_input_widths(c)
            cnt["open_input_source_leaf"] += 1
            for pn, w in sorted((want or {None: None}).items(), key=str):
                have = len(c.ports.get(pn) or [])
                if pn is None or (w is None and have):
                    self.open_inputs_unjudged.append(dict(type=tn, path=path, module=c.module, port=pn, why="source leaf"))
                    continue
                live = [i for i in range(have, w or 1) if not self.proven_dead.allows(
                    tn, c, pn, i, self.param_defaults.get((c.ytype, c.module), {}))]
                if not live:
                    continue
                cnt["undriven"] += len(live)
                cnt["open_input"] += len(live)
                self.open_inputs.append(dict(type=tn, partition=part, path=path, module=c.module, port=pn, bits=live,
                                             n=len(live), absent=not have, source_leaf=True))
                self.errors.append(f"UNDRIVEN_OPEN {path}.{pn} ({c.module}, type {tn}; source leaf of a split / composed "
                                   f"core): {len(live)} input bit(s) the as-built instance leaves unconnected")
        n = len(self.open_inputs_unjudged)
        if n:
            self.warns.append(f"OPEN_INPUT_UNJUDGED {n} leaf pin(s)/instance(s) with no evaluable interface "
                              f"(bind_open_inputs.json unjudged)")

    @staticmethod
    def intra_extra_class_depths(budgets, ptype):
        """QC-PIPE-RTL 12-24 (COORD: pipeline registers on red_busy / red_fault / rd_v of the su_c types): the depth the RTL carries per
        station class.  A budgets.intra_extra_stages rule may name its "class" ("rf" red_fault, "rb" red_busy, "rv" rd_v); bind ignores the
        key when matching, kit_istations / plan_gate_pre read this to compare it with the plan's internal_stations row depth of the same class
        (one text on a mismatch, see ISTATION-DEPTH-MISMATCH).  {} for a type without rules (D = 0, byte-identical RTL).  Two rules of one
        class with different depths are an error: the RTL would carry the larger one."""
        out = {}
        for r in ((budgets or {}).get("intra_extra_stages") or {}).get(ptype, []):
            c = r.get("class")
            if not c:
                continue
            d = int(r["extra"])
            if c in out and out[c] != d:
                raise ValueError(f"ISTATION-CLASS-AMBIGUOUS class={c} type={ptype}: intra_extra_stages rules carry {out[c]} and {d}")
            out[c] = d
        return out

    def _intra_extra_stages(self, p, sci, spn, ci, pn):
        """KV-PC-HUB 12-05 (COORD: relay per <= 405 um on the pc macro legs, +cycles allowed): plan budget
        budgets.intra_extra_stages = {partition type: [{"src": re on the source cell path, "port": re on the source port,
        "sink": re on the sink cell path, "extra": n}]} adds n register stages (ot_dp_dly D += n) to every matching INTRA-partition
        link, uniformly per (source cell, port) bus so the bits stay aligned.  Absent / no match = 0 (byte-identical netlist).
        The added latency belongs in the plan's latency / calendar (KV-PERIOD), not in a post-place edit."""
        rules = ((self.plan.get("budgets") or {}).get("intra_extra_stages") or {})
        if not rules:
            return 0
        ptype = {x["name"]: x["type"] for x in self.plan.get("partitions", [])}.get(p)
        n = 0
        hit = self.__dict__.setdefault("intra_extra_hit", set())
        for k, r in enumerate(rules.get(ptype, [])):
            if (re.search(r.get("src", ""), self.F.cells[sci].path) and re.search(r.get("port", ""), spn)
                    and re.search(r.get("sink", ""), self.F.cells[ci].path)):
                n = max(n, int(r["extra"]))
                hit.add((ptype, k))
        return n

    def intra_extra_unmatched(self):
        """QC-PIPE-RTL 12-25: a budgets.intra_extra_stages rule that matched no link adds no register and said nothing (the first su_c
        rows named the sink `u_suvm`, the bound leaf is `u_suvm.u_su8`: the bind passed without the stages).  After analyse:
        a rule with a "class" (a plan row depends on it) is an error, a rule without one a warning."""
        hit = self.__dict__.get("intra_extra_hit", set())
        for t, rows in sorted(((self.plan.get("budgets") or {}).get("intra_extra_stages") or {}).items()):
            for k, r in enumerate(rows):
                if (t, k) not in hit:
                    (self.errors if r.get("class") else self.warns).append(
                        f"INTRA-EXTRA-NO-MATCH {t} rule={k} class={r.get('class')} src={r.get('src')} port={r.get('port')} "
                        f"sink={r.get('sink')}: no intra-partition link matches, no register added")

    def _intra_bit_stages(self, p, sci, spn, sb, ci, st):
        """KV-HUB-HGI 12-25: budgets.intra_bit_stages sets the TOTAL depth of a kept intra-partition transport pipe per source bit.  Needed where
        one bus carries fields that arrive at different times once their lanes are bound (KV attention fan: two of four Q slices come from the
        other hub).  This departs from the netlist's own depth on purpose, so `native` must name that depth: another netlist is an error, not a
        silent change.  No rule = the netlist's depth."""
        rules = ((self.plan.get("budgets") or {}).get("intra_bit_stages") or {})
        if not rules:
            return st
        ptype = {x["name"]: x["type"] for x in self.plan.get("partitions", [])}.get(p)
        got = None
        for k, r in enumerate(rules.get(ptype, [])):
            if not (re.search(r["src"], self.F.cells[sci].path) and re.search(r["port"], spn) and re.search(r["sink"], self.F.cells[ci].path)):
                continue
            tag = f"INTRA-BIT-STAGES {ptype} rule={k} {self.F.cells[sci].path}.{spn}[{sb}]"
            if got is not None:
                self.errors.append(f"{tag}: more than one rule matches")
                continue
            if st != r["native"]:
                self.errors.append(f"{tag}: the netlist has {st} stages, the rule expects {r['native']}")
            hit = [n for a, b, n in r["bits"] if a <= sb <= b]
            got = hit[0] if hit else st                      # a gap is reported by intra_bit_audit
            self.intra_bit_hit.setdefault((ptype, k), {}).setdefault((p, sci, spn), set()).add(sb)
        return st if got is None else got

    def intra_bit_audit(self):
        """every intra_bit_stages rule names a type of the plan, covers 0..width-1 exactly once, matched one bus per partition with all its
        bits, and brings every field to the same total with the plan's lanes"""
        lanes = (self.plan.get("latency") or {}).get("lanes") or {}
        parts = defaultdict(set)
        for x in self.plan.get("partitions", []):
            parts[x["type"]].add(x["name"])
        for t, rows in sorted(((self.plan.get("budgets") or {}).get("intra_bit_stages") or {}).items()):
            if t not in parts:
                self.errors.append(f"INTRA-BIT-STAGES {t}: no partition of the plan has this type, its rules would be ignored")
            for k, r in enumerate(rows):
                tag, W, at = f"INTRA-BIT-STAGES {t} rule={k}", r["width"], 0
                if len(r["arrive"]) != len(r["bits"]):
                    self.errors.append(f"{tag}: {len(r['bits'])} bit ranges but {len(r['arrive'])} arrivals")
                for (a, b, n), (ids, more) in zip(r["bits"], r["arrive"]):
                    gone = [x for x in ids if x not in lanes]
                    got = None if gone else sum(int(lanes[x]["cycles"]) for x in ids) + more + n
                    if got != r["total"]:
                        self.errors.append(f"{tag} bits [{a}, {b}]: " + (f"lanes {gone} are not in the plan" if gone else
                                           f"{'+'.join(ids)} + {more} + {n} stages = {got}, the rule needs {r['total']}"))
                for a, b, _n in sorted(r["bits"]):
                    if a != at or b < a:
                        self.errors.append(f"{tag}: bits [{a}, {b}] do not continue at bit {at} (gap or overlap)")
                    at = b + 1
                if at != W:
                    self.errors.append(f"{tag}: the ranges end at bit {at - 1}, the width is {W}")
                seen = self.intra_bit_hit.get((t, k), {})
                for p in sorted(parts[t] & {q for q in self.cpart.values()}):
                    buses = [(key, bits) for key, bits in seen.items() if key[0] == p]
                    if len(buses) != 1:
                        self.errors.append(f"{tag}: {len(buses)} buses match in {p}, 1 expected")
                    for key, bits in buses:
                        if bits != set(range(W)):
                            self.errors.append(f"{tag}: {len(bits)} of {W} bits of {self.F.cells[key[1]].path}.{key[2]} have a sink in {p}")

    def _src_desc(self, p, s, cnt, ci, pn, i):
        """a non-OR logical source as seen from partition p"""
        k = s[0]
        if k == "pin":
            sci, spn, sb, st = s[1], s[2], s[3], s[4]
            sp = self.cpart.get(sci)
            if sp is None:
                cnt["source_unmapped"] += 1
                return ("err", "source cell unmapped")
            if sp == p:
                st = self._intra_bit_stages(p, sci, spn, sb, ci, st)
                st += self._intra_extra_stages(p, sci, spn, ci, pn)
                if st:
                    self.intra_dly[p].add((sci, spn, st))
                    cnt["intra_kept_stages"] += 1
                cnt["intra"] += 1
                return ("int", sci, spn, sb, st)
            self.cross[(sp, p)][(sci, spn)].add(sb)
            # DIE-KV-64 11-03 (sinkname): the sink set keeps the partition-relative names (ordering, lane scoring and the
            # smallest-sink choice are unchanged); only a NAME chosen from a composite sink takes its member alias
            sk = (self.rel_of(ci), pn)
            self.cross_sinks[(sp, p, sci, spn)].add(sk)
            al = self._sink_name(ci, pn)
            if al != sk:
                self.cross_sink_alias[sk] = al
            self.cross_stages[(sp, p, sci, spn)].append(st)
            cnt["crossing"] += 1
            return ("x", sp, sci, spn, sb, st, p)
        if k == "clock":
            # asbuilt.clock_merge {part: {domain: domain}} (DIE-QC-97 11-09, EDGE-CLOCK-LATE): die clock roots of one
            # source and frequency (contract: related, phase 0) that this partition takes from one clock family.
            d = (self.ab.get("clock_merge") or {}).get(p, {}).get(s[1], s[1])
            self.clk_dom[p].add(d)
            cnt["clock"] += 1
            return ("clk", d)
        if k == "reset":
            cnt["reset"] += 1
            self.reset_age[p].append(s[2])
            return ("rst", s[1])
        if k == "const":
            # A literal already present on a Yosys primitive is part of the
            # arithmetic inside this partition, not an external leaf pin.
            # Keep named module inputs and the emitted top R7 audit strict.
            cell = self.F.cells[ci]
            if (self.R.internal_primitive_constants and self.G.kind[ci] == "glue"
                    and cell.module.startswith("$")):
                if s[1] not in ("0", "1", "x", "z"):
                    raise BindError(f"invalid primitive literal {s[1]!r}")
                cnt["internal_primitive_literals"] += 1
                return ("literal", s[1])
            pin = f"{self.F.cells[ci].path}.{pn}"
            if self.proven_dead.allows(self.parts[p]["type"], cell, pn, i,
                    self.param_defaults.get((cell.ytype, cell.module), {})):
                cnt["proven_dead"] += 1
                return ("literal", s[1])
            if self.declared_ties.allows(self.parts[p]["type"], cell.module, pn, i, s[1], self.F.cells[ci].path):
                cnt["declared_tie"] += 1
                self.declared_tied[(self.parts[p]["type"], cell.module, pn)].append(i)
                return ("literal", s[1])
            if self.R.is_strap(pin):
                cnt["strap"] += 1
                return ("strap", s[1])
            cnt["tied"] += 1
            self.tied_by_port[f"{self.F.cells[ci].module}.{pn} <- {s[2]}"] += 1
            self.tied_pins[(self.F.cells[ci].path, pn, self.F.cells[ci].module)].append((i, s[1], s[2]))
            if hasattr(self, "tied_bits_by_part"):
                self.tied_bits_by_part[p] += 1
            self.errors.append(f"TIED {pin}[{i}] = {s[1]} ({s[2]})") if cnt["tied"] <= 200 else None
            return ("tied", s[1])
        if k == "top":
            sp = self.plan.get("reset", {}).get("start_port")
            if sp and s[1] == sp:
                # declared functional START level (reset.start_port): bound to the partition's local registered
                # START tap start_t<k> (bootstrap types; emit fails closed elsewhere)
                cnt["start"] += 1
                return ("start",)
            cnt["die_io"] += 1
            return ("top", s[1], s[2])
        if k == "multi":
            cnt["multi_driven"] += 1
            self.errors.append(f"MULTI_DRIVEN {self.F.cells[ci].path}.{pn}[{i}] <- {s[2][:4]}")
            return ("err", "multi")
        if k in ("undriven", "dropped"):
            pin = f"{self.F.cells[ci].path}.{pn}"
            cnt["undriven"] += 1
            if cnt["undriven"] <= 200:
                self.errors.append(f"UNDRIVEN {pin}[{i}]" + (f" (only driver {s[1]} removed)" if k == "dropped" else ""))
            return ("err", k)
        return ("err", k)

    # ---------------------------------------------------------------- die reset pad (PATH-KV-POR 10-25)
    def _por_spec(self):
        """reset_tree.pad_spec of a wavefront plan with a declared die reset pad, else None (cached)."""
        if not hasattr(self, "_por"):
            P = self.wavefront_plan()
            import reset_tree as RT
            self._por = RT.pad_spec(P) if P is not None else None
            self.por_rebinds, self.por_analog = [], []
        return self._por

    def _por_inst_match(self, ci, inst):
        rel = self.rel_of(ci)
        return inst in {rel, "u_" + rel, short_id("u_" + rel, 90), self.F.cells[ci].path}

    def _por_rule(self, p, ci, pn, i, s, cnt):
        """PATH-KV DECISION 10-25 14:19 (3): the raw die reset pad reaches ONLY the root synchroniser (the partition's
        arst_n) and the declared analog loads; every other sink of the pad, and every leaf input matching
        reset.source.por_pins, is REBOUND to the partition's delivered wavefront reset rst_n (no raw pad net crosses
        the die, no new face pins).  Returns the classified sink, or None when the rule does not apply."""
        ps = self._por_spec()
        if not ps:
            return None
        c = self.F.cells[ci]
        on_pad = s[0] == "top" and s[1] == ps["port"]
        analog = [a for a in ps["analog_loads"] if a["pin"] == pn and self._por_inst_match(ci, a["inst"])]
        if analog:
            if not on_pad:
                raise BindError(f"die reset pad: declared analog load {c.path}.{pn}[{i}] is not driven by the pad "
                                f"{ps['port']} (source {s[:2]})")
            cnt["por_pad_analog"] += 1
            self.por_analog.append(dict(part=p, pin=f"{c.path}.{pn}", bit=i, inst=analog[0]["inst"]))
            return ("rootpad",)
        is_por = bool(ps.get("por_pins")) and re.fullmatch(ps["por_pins"], pn) is not None and \
            not c.module.startswith("$")
        if on_pad or is_por:
            cnt["por_rebind"] += 1
            self.por_rebinds.append(dict(part=p, type=self.parts[p]["type"], pin=f"{c.path}.{pn}", bit=i,
                                         module=c.module, source="pad" if on_pad else str(s[0])))
            return ("rst", "low")
        return None

    def _local_reset_pin(self, p, ci, pn):
        """QC-PHY-1 11-14 (COORD): a hard-IP content entry may declare local_reset_pins [pin, ...] = pins of that core that
        the wrapper drives from its own delivered reset (arst_n) instead of an as-built source in another partition
        (UCIe PHY rst_n, as-built glue d2d_rom.phy_rst_n -> core.rst_n).  The as-built crossing into the pin is then
        not a lane: the pin binds like a reset (rst low).  Absent key = unchanged."""
        t = self.types[self.parts[p]["type"]]
        # BIND-SPEED-1124 (S81 C10 analyse: 325 s here, once per input bit): the type's {pin: [module or None]} index, built once per
        # type dict object; kept outside the Binder state (the emit snapshot never sees it)
        per = _LRP_INDEX.setdefault(id(self), {})
        hit = per.get(self.parts[p]["type"])
        if hit is None or hit[0] is not t:
            idx = {}
            for e in t.get("contents", []) + t.get("hard_cores", []):
                for q in (e.get("local_reset_pins") or []):
                    idx.setdefault(q, []).append(e.get("module") or None)
            hit = per[self.parts[p]["type"]] = (t, idx)
        mods = hit[1].get(pn)
        if not mods:
            return False
        return any(m is None or self.F.cells[ci].module == m for m in mods)

    def _classify(self, p, ci, pn, i, s, cnt):
        if self._local_reset_pin(p, ci, pn):
            cnt["local_reset_pin"] += 1
            return ("rst", "low")
        por = self._por_rule(p, ci, pn, i, s, cnt)
        if por is not None:
            return por
        if s[0] in ("or", "and"):
            subs = [self._src_desc(p, u, cnt, ci, pn, i) for u in s[1]]
            subs = [x for x in subs if x[0] in ("int", "x", "strap", "tied", "literal", "top")]
            cnt["or_input"] += 1
            if not subs:
                cnt["or_empty"] += 1
                self.errors.append(f"OR_EMPTY {self.F.cells[ci].path}.{pn}[{i}]: fault tree with no live source")
                return ("err", "or_empty")
            return (s[0], tuple(sorted(subs, key=repr)))
        return self._src_desc(p, s, cnt, ci, pn, i)

    # -- buses
    def lane_tolerates(self, lane, delta):
        """BIND-TOL: the lane's latency.lanes[].tol / elastic_receivers tolerance covers `delta` (tol 'any' covers everything; none = equality)"""
        t = getattr(self, "_lane_tols", None)
        if t is None:
            t = self._lane_tols = LT.lane_tols(self.plan)
        return LT.verdict(delta, t.get(lane)) != "FAIL"

    def plan_lanes(self):
        """the plan's lanes: (src part, dst part) -> [lane]; a lane = its hop ports, the end buses (name, leaf), the ft
        hops (intermediate partition, in bus, out bus, stations) and the planned latency."""
        P = self.plan
        ports = {x["id"]: x for x in P.get("ports", [])}
        lat = P.get("latency", {}).get("lanes", {})
        slots = {tn: {f["name"]: f for f in t.get("ft_slots", [])} for tn, t in P["partition_types"].items()}
        buses = {tn: {b["name"]: b for b in t.get("buses", [])} for tn, t in P["partition_types"].items()}
        ptype = {x["name"]: x["type"] for x in P["partitions"]}
        by_pair = defaultdict(list)
        for ln in P.get("lanes", []):
            hp = [ports[q] for q in ln["ports"]]
            a, b = hp[0], hp[-1]
            ft = []
            for x, y in zip(hp, hp[1:]):
                part = x["dst"]["part"]
                ib, ob = x["dst"]["bus"], y["src"]["bus"]
                sl = slots[ptype[part]].get(ob.rsplit("_", 1)[0]) or slots[ptype[part]].get(ib.rsplit("_", 1)[0])
                if sl is None:
                    self.errors.append(f"LANE_FT {ln['id']}: {part}.{ib} -> {ob} is not an ft slot of type {ptype[part]}")
                    st = 0
                else:
                    st = int(sl.get("stations", 0)) + int((P.get("built_station_extra") or {}).get(ptype[part], {}).get(sl["name"], 0))
                xt = ft_hop_xtap(P, ptype[part], sl["name"]) if sl and ft_hop_lockup(P, ptype[part]) else []
                # HBM-VSN-XTAP 11-11: `stations` counts the register stages incl. the cross-tap hop flops (lane latency)
                ft.append(dict(part=part, ibus=ib, obus=ob, stations=st + len(xt), xtap=xt, slot=sl["name"] if sl else ob))
            sb = buses[ptype[a["src"]["part"]]].get(a["src"]["bus"], {})
            db = buses[ptype[b["dst"]["part"]]].get(b["dst"]["bus"], {})
            L = lat.get(ln["id"], {})
            # hardware landing cycles of this lane: one ring per physical crossing row, repeated crossings SUM.
            # They must already be in the latency table (schema.lane_natural clock_landing) so bitcyc / bus_groups /
            # R8 see the real delay; lane_pad() subtracts them so the receiver delay is never added twice.
            cl = getattr(self, "clock_landings", None)
            landing = sum(int(r["added_cycles"]) for r in cl.rows if r["lane"] == ln["id"]) if cl else 0
            if int(L.get("clock_landing", 0)) != landing and not self.lane_tolerates(ln["id"], landing - int(L.get("clock_landing", 0))):
                self.errors.append(f"LANE_LANDING_LATENCY {ln['id']}: latency table clock_landing "
                                   f"{L.get('clock_landing', 0)} != bound landing hardware cycles {landing}"
                                   + ("" if cl else " (no clock_landing_table bound)"))
            st = sum(f["stations"] for f in ft)
            if L and int(L.get("stations", st)) != st and not self.lane_tolerates(ln["id"], st - int(L.get("stations", st))):
                self.errors.append(f"LANE_LATENCY {ln['id']}: ft slot stations {st} != latency table {L.get('stations')}")
            by_pair[(a["src"]["part"], b["dst"]["part"])].append(dict(
                id=ln["id"], src=a["src"]["part"], dst=b["dst"]["part"], oname=a["src"]["bus"], iname=b["dst"]["bus"],
                cap=min(int(x["width"]) for x in hp), sleaf=sb.get("leaf", ""), dleaf=db.get("leaf", ""), ft=ft,
                hops=[(x["src"]["part"], x["src"]["bus"], x["dst"]["part"], x["dst"]["bus"]) for x in hp],
                cycles=int(L.get("cycles", 2 + st)), clock_landing_cycles=landing,
                param=L.get("param"), kind=a.get("kind", "data")))
        return by_pair

    @staticmethod
    def _norm(s):
        return re.sub(r"[^0-9a-z]", "", s.lower())

    @staticmethod
    def _aff(s):
        """name-affinity key of a plan bus name or an as-built source pin: direction prefix, replica tokens (Q, N, p,
        quadrant, digits) and separators removed, e.g. o_astk_Q__u_strip_u_ctl_qo == astk_WN__u_strip_u_ctl.qo"""
        s = re.sub(r"^[oi]_", "", s)
        toks = [t for t in re.split(r"[_.\[\]]+", s) if t and not re.fullmatch(r"Q|N|p|[EW][NS]|[NS]|\d+", t)]
        return "".join(toks).lower()

    def _pair_types(self, sp, dp):
        """UNPLANNED-OWNER 12-26: ' [type A, type B]' of the two partitions of a crossing.  Unplanned bits change only the wrappers
        of these two partitions, so the error belongs to their types (_error_owner_types reads the `type T` phrases): it still refuses
        both of them, and no longer every other type.  A partition the plan does not know -> '' (the error then blocks every type)."""
        ts = [(self.parts.get(p) or {}).get("type") for p in (sp, dp)]
        return f" [type {ts[0]}, type {ts[1]}]" if all(ts) else ""

    def build_buses(self):
        """every crossing bit rides plan lanes from its source partition to each sink partition.

        Pass 1a: the pair's own lanes matching the source pin by name (plan bus name / leaf, replica tokens ignored);
        pass 2a: forwarding over name-matching lanes only (a plan chain carrying that signal keeps its width for it);
        pass 1b: the pair's other own lanes, packed by width.  Pass 2b: bits left over are routed over
        the lane graph (multi-source shortest path from every partition that already holds the bits, residual lane
        widths; a lane carries a bit once however many sinks it serves): the plan's forwarding stations (u_pstn trees).
        Bits with no lane path are UNPLANNED (an error) and get a direct boundary-flop pair.  A plan without lanes binds
        every crossing directly.  bus = {src, dst, items [("leaf", cell, port, bit) | ("fwd", in bus, index)], ...}"""
        import heapq
        self.out_bus = defaultdict(list)     # part -> [bus]
        self.in_bus = defaultdict(list)
        self.ft_bus = defaultdict(list)      # part -> [(bus, hop)]
        self.links = []
        self.bitpos = {}                     # (src part, dst part, src cell, port, bit) -> (bus, lane bit)
        self.bitcyc = {}                     # same key -> bound register stages
        self.unplanned = defaultdict(int)
        self.unplanned_bits = []            # per bit (first 5000): driver pin, sink ports (relative), partitions
        self.forwarded = defaultdict(int)    # (src part, dst part) -> bits carried over >1 lane
        self.fwd_parts = defaultdict(int)    # forwarding partition -> bits forwarded
        lanes = self.plan_lanes()
        use_lanes = bool(self.plan.get("lanes"))
        F = self.F
        allL = [L for ls in lanes.values() for L in ls]
        for L in allL:
            L.update(items=[], carried={}, left=L["cap"])
        resv = self.pc.reserved_buses() if self.pc else set()
        for L in allL:
            if (L["src"], L["oname"]) in resv:
                L.update(left=0, plan=True)     # a plan-cell bus: its payload comes from plan cells, no as-built bit
        out_of = defaultdict(list)
        for L in sorted(allL, key=lambda L: L["id"]):
            out_of[L["src"]].append(L)
        recv = {}                            # (part, cell, port, bit) -> (bus, index, stages)
        holders = defaultdict(set)           # (cell, port, bit) -> partitions that receive it

        def put(L, key, b):
            """bit (cell, port, bit) onto lane L (once); returns its lane index"""
            if key in L["carried"]:
                return L["carried"][key]
            if L["src"] == self.cpart[key[0]]:
                L["items"].append(("leaf",) + key)
                st = 0
            else:
                iL, ik, st = recv[(L["src"],) + key]
                L["items"].append(("fwd", iL, ik))
                self.fwd_parts[L["src"]] += 1
            k = len(L["items"]) - 1
            L["carried"][key] = k
            L["left"] -= 1
            recv.setdefault((L["dst"],) + key, (L, k, st + L["cycles"]))
            holders[key].add(L["dst"])
            return k
        direct = []
        todo = []
        laff = {L["id"]: {self._aff(L["oname"]), self._aff(L["iname"])} for L in allL}

        def affine(L, key):
            return key in laff[L["id"]]

        # Opt-in split reference: preserve the original clean symbolic payload on each old lane before
        # greedy forwarding sees the new cut graph. The default path imports nothing and keeps its old packing.
        split_reference = self.ab.get("split_lane_reference")
        reference_enabled = split_reference is not None and split_reference is not False
        if reference_enabled:
            import split_bind_routes as SBR
            import split_source_guard as SSG
            try:
                if isinstance(split_reference, str):
                    if Path(split_reference).is_absolute():
                        raise ValueError("split_lane_reference file must be repository-relative")
                    refpath = Path(self.base) / split_reference
                    refpath.resolve().relative_to(Path(self.base).resolve())
                    reference = json.loads(refpath.read_text())
                elif isinstance(split_reference, dict):
                    reference = split_reference
                else:
                    raise ValueError("split_lane_reference must be a repository-relative file or reference object")
                self.split_route_source_guard = SSG.validate_guard(reference, self)
                self.split_route_prefill = SBR.prefill(self, reference, allL, put, recv, holders, out_of, heapq)
                print("SPLIT_REFERENCE_PREFILL " + json.dumps(self.split_route_prefill, sort_keys=True), flush=True)
            except (ValueError, OSError) as exc:
                # BIND-ALL-ERRORS head: collect mode records it and packs without the reference (later lane findings
                # of this run may follow from that; the bind FAILs on this error either way)
                self._head_err(f"SPLIT_LANE_REFERENCE {exc}", exc)

        # plan field whole_word_lanes (SVC-RTL 12-25): named words go whole onto their lane before anything is packed by
        # order.  Absent = nothing changes (whole_word_lanes.py).
        whole_words = self.plan.get("whole_word_lanes")
        self.whole_word_lanes = None
        if whole_words is not None:
            import whole_word_lanes as WWL
            try:
                if not use_lanes:
                    raise ValueError("whole_word_lanes needs plan lanes")
                self.whole_word_lanes = WWL.prefill(self, whole_words, allL, put)
                print("WHOLE_WORD_LANES " + json.dumps(self.whole_word_lanes, sort_keys=True), flush=True)
            except ValueError as exc:
                self._head_err(f"WHOLE_WORD_LANES {exc}", exc)

        # pass 1a: the pair's own lanes whose plan name / leaf matches the source pin (bits reserved for their bus)
        pend = []
        for (sp, dp), groups in sorted(self.cross.items()):
            # asbuilt.pack_by_rel (KV-P5 15:59 type-split ask): order a pair's source pins by their PARTITION-RELATIVE
            # leaf name, so replicas of one type pack the same pins onto the same lanes (full paths sort differently
            # per quadrant / instance and split the type by width packing)
            # asbuilt.pack_by_sink (PATH-S81/SPLITS 10-25): order them by their SINK pins first (the destination's
            # partition-relative (leaf, port), smallest first), so replicas of one destination type receive one bit
            # order although their source partitions are different types (S81 col_h9 r1: the r0 vs r0_nx band below
            # names the same 66-bit frame group differently, which rotated frame_int_i1 by 66 bits on p3/p6)
            if self.ab.get("pack_by_sink"):
                items = sorted(groups.items(), key=lambda kv: (min(self.cross_sinks[(sp, dp) + kv[0]], default=("", "")),
                                                               self.rel_of(kv[0][0]), kv[0][1], F.cells[kv[0][0]].path))
            else:
                items = sorted(groups.items(), key=(lambda kv: (self.rel_of(kv[0][0]), kv[0][1], F.cells[kv[0][0]].path))
                               if self.ab.get("pack_by_rel") else (lambda kv: (F.cells[kv[0][0]].path, kv[0][1])))
            if not use_lanes:
                direct += [(sp, dp, sci, spn, sorted(bits)) for (sci, spn), bits in items]
                continue
            cand = lanes.get((sp, dp), [])
            for (sci, spn), bits in items:
                srel = self.rel_of(sci)
                sinks = self.cross_sinks[(sp, dp, sci, spn)]
                ak = self._aff(f"{F.cells[sci].path}.{spn}")
                dpn = self.die_port_name.get((F.cells[sci].module, spn))
                ak2 = self._aff(f"{F.cells[sci].path}.{dpn}") if dpn else None

                def score(L):
                    s = 4 * (affine(L, ak) or (ak2 is not None and affine(L, ak2)))
                    if L["sleaf"]:
                        s += 4 * (self._norm(L["sleaf"]) == self._norm(f"{srel}.{spn}")) + \
                            2 * (L["sleaf"].rpartition(".")[2] == spn)
                    if L["dleaf"]:
                        s += 4 * any(self._norm(L["dleaf"]) == self._norm(f"{r}.{q}") for r, q in sinks) + \
                            any(L["dleaf"].rpartition(".")[2] == q for r, q in sinks)
                    return s
                rest = sorted(bits)
                if reference_enabled or whole_words is not None:
                    rest = [bit for bit in rest if (dp, sci, spn, bit) not in recv]
                    if not rest and whole_words is not None:
                        continue
                ranked = sorted(cand, key=lambda L: (-score(L), L["id"]))
                for L in ranked:
                    if score(L) <= 0:
                        break
                    while rest and L["left"] > 0:
                        put(L, (sci, spn, rest.pop(0)), None)
                if rest:
                    pend.append((sp, dp, sci, spn, rest, ak, [L for L in ranked if score(L) <= 0]))

        def forward(sp, dp, sci, spn, rest, only=None):
            rest = [b for b in rest if (dp, sci, spn, b) not in recv]
            guard = 0
            while rest and guard < 64:
                guard += 1
                keys = [(sci, spn, b) for b in rest]
                srcs = {sp} | {x for x in holders.get(keys[0], ()) if all(x in holders.get(k, ()) for k in keys)}
                path = self._route(srcs, dp, keys, out_of, heapq, only)
                if path is None:
                    break
                nb = min(len(rest), min(L["left"] + sum(1 for k in keys if k in L["carried"]) for L in path))
                if nb <= 0:
                    break
                for b in rest[:nb]:
                    for L in path:
                        put(L, (sci, spn, b), None)
                if len(path) > 1 or path[0]["src"] != sp:
                    self.forwarded[(sp, dp)] += nb
                rest = rest[nb:]
            return rest
        # pass 2a: forwarded routes over name-affine lanes only (a plan chain / tree carrying this signal)
        pend2 = []
        for sp, dp, sci, spn, rest, ak, other in pend:
            rest = forward(sp, dp, sci, spn, rest, only=lambda L, ak=ak: affine(L, ak))
            if rest:
                pend2.append((sp, dp, sci, spn, rest, other))
        # pass 1b: the pair's remaining own lanes, packed by width.  A reset-spine pin (asbuilt.reset_spines) never takes
        # data-lane width here or in pass 2b: unless a name-affine lane carries it (1a/2a) it rides the spine.
        spines = [(re.compile(x["pin"]), int(x.get("sync_stages", 2))) for x in self.ab.get("reset_spines", [])]
        spine_of = lambda sci, spn: next((ns for rx, ns in spines if rx.fullmatch(f"{F.cells[sci].path}.{spn}")), None)
        # KV-D23-REACH 11-18: reset_spines[i].sink_stages = [{"types": [regex..], "sync_stages": n}] sets the landing depth
        # of that spine in the listed SINK partition types only (n >= 2; first matching row; absent = sync_stages).  The
        # stages past the two synchroniser flops are what reset_replicate (form rsync) hands out per consumer core.
        sink_st = []
        for x in self.ab.get("reset_spines", []):
            rows = x.get("sink_stages") or []
            if not isinstance(rows, list) or any(not isinstance(y, dict) or set(y) - {"types", "sync_stages", "note"}
                                                 or not isinstance(y.get("types"), list) or not y["types"]
                                                 or not isinstance(y.get("sync_stages"), int) or y["sync_stages"] < 2
                                                 for y in rows):
                self._head_err(f"RESET_SPINE_SINK_STAGES asbuilt.reset_spines[].sink_stages of pin {x.get('pin')!r}: "
                               "expected [{types: [regex..], sync_stages: int >= 2}]")
                rows = []           # collect mode: that spine keeps its sync_stages everywhere
            sink_st.append((re.compile(x["pin"]), [([re.compile(z) for z in y["types"]], y["sync_stages"]) for y in rows]))

        def spine_sink_stages(sci, spn, dp, ns):
            pin, tn_ = f"{F.cells[sci].path}.{spn}", self.parts[dp]["type"]
            for rx, rows in sink_st:
                if rx.fullmatch(pin):
                    return next((n for ts_, n in rows if any(z.fullmatch(tn_) for z in ts_)), ns)
            return ns
        for sp, dp, sci, spn, rest, other in pend2:
            rest = [b for b in rest if (dp, sci, spn, b) not in recv]
            for L in (other if spine_of(sci, spn) is None else []):
                while rest and L["left"] > 0:
                    put(L, (sci, spn, rest.pop(0)), None)
            if rest:
                todo.append((sp, dp, sci, spn, rest))
        # pass 2b: forwarded routes over any residual lane widths
        spine = []
        self.spine_bits = defaultdict(int)
        for sp, dp, sci, spn, rest in todo:
            sx = spine_of(sci, spn)
            if sx is None:
                rest = forward(sp, dp, sci, spn, rest)
            if rest and sx is not None:
                # a plan reset spine (asbuilt.reset_spines): async to the sink partition, released by its own clock
                spine.append((sp, dp, sci, spn, rest, spine_sink_stages(sci, spn, dp, sx)))
                self.spine_bits[f"{F.cells[sci].path}.{spn}"] += len(rest)
                continue
            if rest:
                self.unplanned[(sp, dp)] += len(rest)
                direct.append((sp, dp, sci, spn, rest))
                if len(self.unplanned_bits) < 5000:
                    sk = sorted(self.cross_sinks[(sp, dp, sci, spn)])
                    for b in rest:
                        self.unplanned_bits.append(dict(src_part=sp, dst_part=dp, driver=f"{F.cells[sci].path}.{spn}[{b}]",
                                                        sink_ports=[f"{r}.{q}" for r, q in sk]))
        self.lanes_unused = sorted(L["id"] for L in allL if not L["items"] and not L.get("plan"))
        if self.pc:      # KV-R8-LANELOSS guard: a plan-cell-driven lane with 0 bits is a strict bind ERROR
            self.errors += self.pc.empty_lane_errors([L for L in allL if not L["items"] and not L.get("plan")])
        for L in sorted(allL, key=lambda L: L["id"]):
            if L.get("plan"):
                L.update(width=L["cap"], lane=L["id"], stages=[0])
                self.links.append(L)
            elif L["items"]:
                L.update(width=len(L["items"]), lane=L["id"],
                         stages=sorted({st for it in L["items"] if it[0] == "leaf"
                                        for st in self.cross_stages.get((L["src"], L["dst"], it[1], it[2]), [])} or {0}))
                self.links.append(L)
        for sp, dp in sorted(self.unplanned):
            self.errors.append(f"UNPLANNED {sp} -> {dp}: {self.unplanned[(sp, dp)]} as-built crossing bits with no plan lane "
                               f"path ({sum(L['cap'] for L in lanes.get((sp, dp), []))} b planned on direct lanes)"
                               + self._pair_types(sp, dp))
        # direct pairs (no lane): one per (src part, dst part, src cell port), named by the source pin / first sink pin
        dl = []
        for sp, dp, sci, spn, bl in direct:
            dr, dpn = min(self.cross_sinks[(sp, dp, sci, spn)])
            dr, dpn = self.cross_sink_alias.get((dr, dpn), (dr, dpn))
            D = dict(src=sp, dst=dp, items=[("leaf", sci, spn, b) for b in bl], width=len(bl), lane=None, ft=[],
                     cycles=2, unplanned=use_lanes, srel=self.rel_of(sci), port=spn, dsink=f"{dr}__{dpn}",
                     stages=self.cross_stages[(sp, dp, sci, spn)])
            for k, b in enumerate(bl):
                recv[(dp, sci, spn, b)] = (D, k, 2)
            dl.append(D)
        for sp, dp, sci, spn, bl, ns in spine:
            dr, dpn = min(self.cross_sinks[(sp, dp, sci, spn)])
            dr, dpn = self.cross_sink_alias.get((dr, dpn), (dr, dpn))
            D = dict(src=sp, dst=dp, items=[("leaf", sci, spn, b) for b in bl], width=len(bl), lane=None, ft=[],
                     cycles=ns, spine=True, srel=self.rel_of(sci), port=spn, dsink=f"{dr}__{dpn}",
                     stages=self.cross_stages[(sp, dp, sci, spn)])
            for k, b in enumerate(bl):
                recv[(dp, sci, spn, b)] = (D, k, ns)
            dl.append(D)
        for side, pk in (("o", "src"), ("i", "dst")):
            per = defaultdict(lambda: defaultdict(list))
            for L in dl:
                per[L[pk]][((L["srel"], L["port"]) if side == "o" else (L["dsink"],)) + (bool(L.get("spine")),)].append(L)
            for part, d in per.items():
                for key, ls in d.items():
                    if side == "o":
                        ls.sort(key=lambda L: (L["dsink"], self.parts[L["dst"]]["type"], L["dst"]))
                        base = f"{'rs' if key[-1] else 'xo'}__{key[0]}__{key[1]}"
                    else:
                        ls.sort(key=lambda L: (L["srel"], L["port"], self.parts[L["src"]]["type"], L["src"]))
                        base = f"{'ri' if key[-1] else 'xi'}__{key[0]}"
                    for n, L in enumerate(ls):
                        L[f"{side}name"] = short_id(base, 72) + (f"__{n}" if len(ls) > 1 else "")
        self.links += dl
        for (sp, dp), groups in self.cross.items():
            for (sci, spn), bits in groups.items():
                for b in bits:
                    L, k, st = recv[(dp, sci, spn, b)]
                    self.bitpos[(sp, dp, sci, spn, b)] = (L, k)
                    self.bitcyc[(sp, dp, sci, spn, b)] = st
        for L in self.links:
            self.out_bus[L["src"]].append(L)
            self.in_bus[L["dst"]].append(L)
            for h in L["ft"]:
                self.ft_bus[h["part"]].append((L, h))
                self.members.setdefault(h["part"], [])
            if L["src"] not in self.members:
                self.members[L["src"]] = []
            if L["dst"] not in self.members:
                self.members[L["dst"]] = []
        import spare_ft
        try:
            self.spare_ft = spare_ft.declared(self.plan)
            spare_ft.add_native_chains(self, self.spare_ft)
        except ValueError as exc:
            self._head_err(f"SPARE_FT {exc}", exc)      # collect mode: no spare ft chains in this (failing) run
            self.spare_ft = {}
        import reset_carriers
        try:
            reset_carriers.register(self)
        except (ValueError, KeyError) as exc:
            self.errors.append(f"RESET_CARRIER {exc}")
        for p in self.parts:
            if p not in self.members:
                self.errors.append(f"EMPTY_PARTITION {p}: no as-built cell maps to it and no lane passes through it")
        for p, m in self.members.items():
            if not m:
                self.root[p] = ""

        import native_istations
        native_istations.annotate(self)
        native_istations.annotate_kit(self)     # QC-BIND-IST-PAD 11-12: kit-built source stations are not padded twice
        native_istations.annotate_kit_dest(self)  # QC-SU-LPAD-1 11-13: kit core pin-face chains are not padded twice
        self._lob_annotate()                      # N4.1: land_intra_stations out-bus stations are lane source cycles
        native_istations.annotate_soft_dest(self)  # CORE-LAT-2: priced receiver soft cycles are not padded twice
        import strap_pads as SP
        try:
            self.strap_out_pads = SP.annotate_out(self, lane_pad)      # PAD-RING 12-25: a lane pad built at the sender; {} without rows
        except ValueError as exc:
            raise BindError(str(exc)) from exc

    def _route(self, srcs, dst, keys, out_of, heapq, only=None):
        """fewest-hop lane path from any partition holding `keys` to dst over lanes with room for the bits they do not
        already carry (ties: lane id).  Falls back to the widest path when no lane path has room for the whole block."""
        best = None
        for need_all in (True, False):
            dist = {s: (0, "") for s in srcs}
            prev = {}
            pq = [(0, "", s) for s in sorted(srcs)]
            while pq:
                d, tie, x = heapq.heappop(pq)
                if x == dst:
                    break
                if dist.get(x, (1 << 30, ""))[:2] < (d, tie):
                    continue
                for L in out_of.get(x, []):
                    if only is not None and not only(L):
                        continue
                    room = L["left"] + sum(1 for k in keys if k in L["carried"])
                    if room <= 0 or (need_all and room < len(keys)):
                        continue
                    nd = (d + 1, tie + "|" + L["id"])
                    if L["dst"] not in dist or nd < dist[L["dst"]]:
                        dist[L["dst"]] = nd
                        prev[L["dst"]] = L
                        heapq.heappush(pq, (nd[0], nd[1], L["dst"]))
            if dst in prev:
                path, x = [], dst
                while x not in srcs:
                    L = prev[x]
                    path.append(L)
                    x = L["src"]
                best = path[::-1]
                break
        return best

    # -- types
    def type_signature(self, p, names=None):
        """canonical description of partition p (relative names); per-instance values separated out.
        names: {ci: name} overrides rel_of (asbuilt.type_canon structural names; see canon_names)."""
        F = self.F
        nm = (lambda ci: names.get(ci) or self.rel_of(ci)) if names else self.rel_of
        leaves = {}
        inst_vals = {}
        for ci in self.members[p]:
            c = F.cells[ci]
            r = nm(ci)
            leaves[r] = (c.module, tuple(sorted(c.params)), self.G.kind[ci], c.ytype if self.G.kind[ci] == "glue" else None)
            for k, v in sorted(c.params.items()):
                inst_vals[("param", r, k)] = v
        conns = {}
        for ci in self.members[p]:
            r = nm(ci)
            for pn, bits in self.F.cells[ci].ports.items():
                if self.G.dirs[ci].get(pn) != "input":
                    continue
                row = []
                for i in range(len(bits)):
                    d = self.sinks[(ci, pn, i)]
                    sp = getattr(self, "r8sp", {}).get((ci, pn, i))
                    if sp is not None:      # R8 strap-pad site: the per-instance count is a strap value, not contents
                        L, j = self.bitpos[(d[1], p, d[2], d[3], d[4])]
                        row.append(("bus", L["iname"], j, ("r8strap", sp[0], sp[1], sp[2])))
                        inst_vals[("r8pad", sp[0])] = sp[3]
                        continue
                    sp = getattr(self, "isp", {}).get((ci, pn, i))
                    if sp is not None:      # INNER strap-pad site: same source, per-instance depth = strap value
                        row.append(("int", nm(d[1]), d[2], d[3], ("r8strap", sp[0], sp[1], sp[2])))
                        inst_vals[("r8pad", sp[0])] = sp[3]
                        continue
                    row.append(self._rel_desc(p, d, inst_vals, (r, pn, i), nm))
                conns[(r, pn)] = tuple(row)
        riders = getattr(getattr(self, "pc", None), "riders", None)
        if riders:
            for ci in self.members[p]:
                for pn in F.cells[ci].ports:
                    attached = riders.groups.get((ci, pn))
                    if attached:
                        conns[(nm(ci), pn + "$riders")] = tuple(
                            (self._rel_desc(p, bit.desc, inst_vals, (nm(ci), pn, bit.anchor), nm),
                             bit.anchor, bit.target[1][0],
                             nm(bit.target[1][1]) if bit.target[1][0] == 'inst' else bit.target[1][1],
                             bit.target[2:]) for bit in attached)
        obus = sorted((L["oname"], ("plan", L["width"]) if L.get("plan") else tuple((nm(it[1]), it[2], it[3]) if it[0] == "leaf" else
                                         ("fwd", it[1]["iname"], it[2]) for it in L["items"]))
                      for L in self.out_bus[p])
        for L in self.out_bus[p]:
            ring = getattr(self, "strap_out", {}).get((p, L["oname"]))
            if ring:                          # PAD-RING 12-25: the sender's lane pad is a strap value, not contents
                inst_vals[("r8pad", ring[0])] = ring[1]
            for site, _js, count in getattr(self, "strap_out_bits", {}).get((p, L["oname"]), ()):
                inst_vals[("r8pad", site)] = count
        ibus = []
        for L in self.in_bus[p]:
            name = L["iname"]
            pad = lane_pad(L)
            count = getattr(self, "lane_count_pads", {}).get((p, name))
            if count:
                site, span = count
                inst_vals[("r8pad", site)] = pad
                pad = span
            ibus.append((name, L["width"], pad))
        ibus.sort()
        ft = sorted((h["ibus"], h["obus"], L["width"], h["stations"]) for L, h in self.ft_bus[p])
        sig = dict(leaves=leaves, conns=conns, obus=obus, ibus=ibus, ft=ft,
                   clocks=tuple(sorted(self.cport(p, d) for d in self.clk_dom[p])))
        if self.ab.get("io_roles"):
            sig["die_io"] = tuple((role, v["direction"], v["width"],
                                   tuple((nm(d[1]), d[2], d[3]) for d in v["drivers"]))
                                  for role, v in sorted(self.io_bindings(p).items()))
        return sig, inst_vals

    def align_landings(self):
        """asbuilt.land_align = "cell": the crossing inputs of one sink leaf from one source partition keep their as-built
        RELATIVE timing: each bit's bound latency minus its as-built latency is raised to the group's largest by
        reset-less pad stages (ot_dp_dly) after the in-boundary flop, so a bus split over lanes of different depth (or a
        valid that was one cycle ahead of its data) lands as built, shifted by one constant per group.
        asbuilt.land_align_exclude: regexes on "<sink leaf path>.<port>" whose bits are not padded (e.g. ports whose
        leaf parameters are re-derived from the bound lanes by param_regen instead)."""
        self.pad_stats = dict(groups=0, padded_groups=0, padded_bits=0, pad_flops=0, max_pad=0)
        self.land_pads = {}
        if self.ab.get("land_align") == "r8":
            return self.align_r8()
        if self.ab.get("land_align") != "cell":
            return
        grp = defaultdict(list)
        excl = [re.compile(x) for x in self.ab.get("land_align_exclude", [])]
        for (ci, pn, i), d in self.sinks.items():
            if d[0] == "x" and not any(x.fullmatch(f"{self.F.cells[ci].path}.{pn}") for x in excl):
                grp[(ci, d[1])].append((pn, i, d))
        st = self.pad_stats
        for (ci, sp), items in grp.items():
            st["groups"] += 1
            sr = self.station_relay_cycles()
            delta = [self.bitcyc[(d[1], d[6], d[2], d[3], d[4])] + sr.get((ci, _pn, _i), 0) - d[5] for _pn, _i, d in items]
            top = max(delta)
            if all(x == top for x in delta):
                continue
            st["padded_groups"] += 1
            for (pn, i, d), x in zip(items, delta):
                pad = top - x
                if pad:
                    self.sinks[(ci, pn, i)] = d + (pad,)
                    st["padded_bits"] += 1
                    st["max_pad"] = max(st["max_pad"], pad)
                    lp = self.land_pads.setdefault(f"{self.F.cells[ci].path}.{pn}", dict(src_part=sp, pads=[pad, pad], bits=0))
                    lp["pads"] = [min(lp["pads"][0], pad), max(lp["pads"][1], pad)]
                    lp["bits"] += 1
        # flops: one ot_dp_dly per (partition, in-bus bit, pad)
        seen = set()
        for (ci, pn, i), d in self.sinks.items():
            if d[0] == "x" and len(d) > 7:
                L, j = self.bitpos[(d[1], d[6], d[2], d[3], d[4])]
                k = (d[6], L["iname"], j, d[7])
                if k not in seen:
                    seen.add(k)
                    st["pad_flops"] += d[7]

    def _tail_repl_plan(self, p, tn, t):
        """asbuilt.tail_repl (tail_repl.py): {(in-bus name, bit, pad): {sink cell: cluster}} for the landing pads of
        partition p (type tn) whose hard-core consumers are spread over more than the plan's min_spread_um."""
        import tail_repl
        cfg = tail_repl.config(self.ab).get(tn)
        if cfg is None or getattr(self, "ptree", None) is not None:
            return {}
        ctr = tail_repl.centers(t.get("hard_cores"))
        core_of = {}
        for ci in self.members[p]:
            r = self.rel_of(ci)
            for nm in (r, r.removeprefix("u_")):
                if nm in ctr:
                    core_of[ci] = nm
                    break
        users = defaultdict(dict)

        def walk(ci, d):
            if not d:
                return
            if d[0] == "x" and len(d) > 7 and d[7] and ci in core_of:
                L, j = self.bitpos[(d[1], p, d[2], d[3], d[4])]
                users[(L["iname"], j, d[7])][ci] = ctr[core_of[ci]]
            elif d[0] in ("or", "and"):
                for u in d[1]:
                    walk(ci, u)
        for (ci, _pn, _i), d in self.sinks.items():
            if self.cpart.get(ci) == p:
                walk(ci, d)
        out = {}
        st = self.__dict__.setdefault("tail_repl_stats", dict(chains=0, replicated=0, copies=0, max_spread_um=0.0))
        for key, cons in users.items():
            st["chains"] += 1
            dec = tail_repl.decide(cons, *cfg)
            if dec is not None:
                out[key] = dec
                st["replicated"] += 1
                st["copies"] += len(set(dec.values()))
                st["max_spread_um"] = max(st["max_spread_um"], tail_repl.spread(list(cons.values())))
        return out

    def _apply_inner(self, inner, cidx, st):
        """INNER:<part>:<sink>.<port><-<source leaf>@<as-built> members of an extra pad table: every intra-partition sink
        bit of that edge (top-level or inside an OR) gets `landed` kept stages instead of the as-built count (0 = direct);
        ot_dp_dly instances no sink uses any more are dropped (intra_dly rebuilt from the sinks)."""
        want, noop = {}, 0
        for m in inner:
            if m["sink"] == m["source"] and m["landed"] == m["asbuilt"]:
                noop += 1          # a leaf's own loop (no binder edge), unchanged: nothing to realise
                continue
            ci, sci = cidx.get(m["sink"]), cidx.get(m["source"])
            if ci is None or sci is None:
                st["stale"] += 1
                self._r8_bad("inner_no_leaf", m, None)
                self.errors.append(f"R8_STALE {m['id']}: no such sink / source leaf in this bind")
                continue
            want[(ci, m["sink_port"], sci, int(m["asbuilt"]))] = (int(m["landed"]), m)
        hit, changed = set(), [0]

        def fix(ci, pn, d):
            if not isinstance(d, tuple) or not d:
                return d
            if d[0] == "int":
                w = want.get((ci, pn, d[1], d[4]))
                if w is None:
                    return d
                hit.add((ci, pn, d[1], d[4]))
                if w[0] != d[4]:
                    changed[0] += 1
                    return ("int", d[1], d[2], d[3], w[0])
                return d
            if d[0] in ("or", "and"):
                return (d[0], tuple(fix(ci, pn, u) for u in d[1]))
            return d
        for k, d in list(self.sinks.items()):
            nd = fix(k[0], k[1], d)
            if nd != d:
                self.__dict__.setdefault('_inner_original', {}).setdefault(k, d)
                self.sinks[k] = nd
        miss = [w[1]["id"] for k, w in want.items() if k not in hit]
        for k, w in want.items():
            if k not in hit:
                self._r8_bad("inner_no_edge", w[1], None, part=self.cpart.get(k[0]))
        for i in miss[:30]:
            self.errors.append(f"R8_STALE {i}: no intra-partition sink bit of this edge at that as-built depth")
        st["stale"] += len(miss)
        # rebuild the kept-stage set from what the sinks use
        used = defaultdict(set)

        def walk(p, d):
            if d and d[0] == "int" and d[4]:
                used[p].add((d[1], d[2], d[4]))
            elif d and d[0] in ("or", "and"):
                for u in d[1]:
                    walk(p, u)
        for (ci, pn, i), d in self.sinks.items():
            walk(self.cpart.get(ci), d)
        before = sum(len(v) for v in self.intra_dly.values())
        for p in list(self.intra_dly):
            self.intra_dly[p] = used.get(p, set())
        for p, v in used.items():
            self.intra_dly[p] = v
        st["inner"] = dict(members=len(inner), self_noop=noop, matched=len(hit), changed_bits=changed[0], stale=len(miss),
                           dly_sets_before=before, dly_sets_after=sum(len(v) for v in self.intra_dly.values()))

    def uniform_inner(self):
        """asbuilt.inner_uniform = [plan type, ...] (PATH-KV-BIND 10-25): every instance of one plan type is one hardened
        kit, so an intra-partition edge (sink leaf.port[bit] <- source leaf.port[bit], both inside the partition) must
        have ONE kept depth per type.  The as-built die netlist was generated on an older floorplan, so the same edge can
        carry different relay depths per instance (KV kv3_pc*: slg <-> kvpc_k o_grp/i_grp 1..8 stages).  Each such edge
        is landed at the type's largest as-built depth (an instance never gets fewer stages than it was built with, so
        no path gets shorter than its as-built timing); every changed bit is recorded in _inner_original, so
        bus_groups.internal / bind_timing.changed_inner_groups hand the exact added cycles to the compiler (priced, not
        hidden).  Only the listed types are touched; an edge whose sink or source is not present in every instance
        is an error (no partial equalisation)."""
        types = list(self.ab.get("inner_uniform") or [])
        if not types:
            return
        unknown = [t for t in types if t not in self.types]
        if unknown:
            raise BindError(f"inner_uniform: unknown plan types {unknown}")
        st = dict(types=len(types), edges=0, changed_bits=0, added_stage_bits=0, max_added=0)
        for tn in types:
            parts = sorted(p for p, ps in self.parts.items() if ps["type"] == tn)
            groups = defaultdict(dict)        # (sink rel, port, bit, path in OR tree) -> {part: (src rel, port, bit, depth)}

            def walk(p, ci, pn, i, d, path):
                if not isinstance(d, tuple) or not d:
                    return
                if d[0] == "int":
                    groups[(self.rel_of(ci), pn, i, path, self.rel_of(d[1]), d[2], d[3])][p] = d[4]
                elif d[0] in ("or", "and"):
                    for j, u in enumerate(d[1]):
                        walk(p, ci, pn, i, u, path + (j,))
            for p in parts:
                for ci in self.members[p]:
                    for pn, bits in self.F.cells[ci].ports.items():
                        if self.G.dirs[ci].get(pn) != "input":
                            continue
                        for i in range(len(bits)):
                            d = self.sinks.get((ci, pn, i))
                            if d is not None:
                                walk(p, ci, pn, i, d, ())
            want = {}
            for k, per in groups.items():
                if len(per) != len(parts):
                    continue          # an edge some instances do not have is a contents difference (check_types reports it)
                top = max(per.values())
                if all(v == top for v in per.values()):
                    continue
                st["edges"] += 1
                for p, v in per.items():
                    if v != top:
                        want[(p,) + k] = top
            if not want:
                continue

            def fix(p, ci, pn, i, d, path):
                if not isinstance(d, tuple) or not d:
                    return d
                if d[0] == "int":
                    top = want.get((p, self.rel_of(ci), pn, i, path, self.rel_of(d[1]), d[2], d[3]))
                    if top is None or top == d[4]:
                        return d
                    st["changed_bits"] += 1
                    st["added_stage_bits"] += top - d[4]
                    st["max_added"] = max(st["max_added"], top - d[4])
                    return ("int", d[1], d[2], d[3], top)
                if d[0] in ("or", "and"):
                    return (d[0], tuple(fix(p, ci, pn, i, u, path + (j,)) for j, u in enumerate(d[1])))
                return d
            for p in parts:
                for ci in self.members[p]:
                    for pn, bits in self.F.cells[ci].ports.items():
                        if self.G.dirs[ci].get(pn) != "input":
                            continue
                        for i in range(len(bits)):
                            d = self.sinks.get((ci, pn, i))
                            if d is None:
                                continue
                            nd = fix(p, ci, pn, i, d, ())
                            if nd != d:
                                self.__dict__.setdefault("_inner_original", {}).setdefault((ci, pn, i), d)
                                self.sinks[(ci, pn, i)] = nd
            used = {p: set() for p in parts}     # kept-stage sets rebuilt from what the sinks now use

            def use(p, d):
                if d and d[0] == "int" and d[4]:
                    used[p].add((d[1], d[2], d[4]))
                elif d and d[0] in ("or", "and"):
                    for u in d[1]:
                        use(p, u)
            for (cj, pn, i), d in self.sinks.items():
                p = self.cpart.get(cj)
                if p in used:
                    use(p, d)
            for p in parts:
                self.intra_dly[p] = used[p]
        self.inner_uniform_stats = st

    def align_r8(self):
        """asbuilt.land_align = "r8" (COORD 10-23 16:58 R8 SOURCE OF TRUTH): the landing pads are NOT computed here but
        read from PLAN-TOOL3's r8 landing table (tools/die_plan/r8.py; asbuilt.land_r8, default
        PLANDIR/r8/<die>_r8_landing.json): every member (sink leaf.port[bits] <- source pin @ as-built stages) gets its
        `pad` as reset-less ot_dp_dly stages after the sink partition's in boundary flop, so plan, bound top and compiler
        share one table (landed = bound + pad).  Every member must match this bind (same sink bits, source pin, as-built
        stages, bound depth): a mismatch = R8_STALE (the table was made on another bind / plan), a crossing bit the table
        does not list (other than reset spines / reset bits, r8.is_async) = R8_UNCOVERED; both are errors.
        asbuilt.land_align_exclude still names ports whose timing a param_regen hook carries: those get NO pad; each
        such member whose table pad is non-zero is listed in pad_stats.r8_excluded (the table should exempt them)."""
        import r8 as R8
        self.die_bits, self.die_lane, self.die_mismatch, self.die_expected = {}, {}, [], {}       # DIEPAD: (cell, port, bit) -> die stages; (dst part, iname, bit) -> (stages, src part)
        die = self.plan["die"]["name"]
        f = self.ab.get("land_r8")
        if f:
            f = Path(f) if Path(f).is_absolute() else Path(self.base) / f
        else:
            f = self.plan_dir / "r8" / f"{die}_r8_landing.json"
        js = json.loads(Path(f).read_text())
        if js.get("die") != die:
            self.errors.append(f"R8_TABLE {f}: die {js.get('die')} != plan die {die}")
            return
        # pins the table left outside R8: r8.py --exempt (recorded in the table) + asbuilt.land_r8_exempt (a die's own
        # bus-group prep, e.g. KV r8_fault_exempt.py); used only to excuse crossing bits the table does not list
        R8.EXEMPT[:] = [re.compile(x) for x in js.get("exempt", []) + self.ab.get("land_r8_exempt", [])]
        # asbuilt.land_r8_extra: owner pad tables in the r8 member schema (e.g. KV-P6-PV kv_pv_pads_v36.json), each
        # AUTHORITATIVE for the ids it lists (replaces the r8 member of the same id; new ids are added); INNER:<part>:
        # members re-size the intra-partition ot_dp_dly of one (sink leaf.port <- source leaf @ as-built stages) edge
        inner, extra_info = [], []
        # R8-ALL-MEMBERS 11-24: which table each member came from (an extra table owns the ids it lists)
        # keyed by full path: two tables of one file name are two tables (review of #1295)
        paths = [Path(f)] + [Path(x) if Path(x).is_absolute() else Path(self.base) / x for x in self.ab.get("land_r8_extra", [])]
        label = {str(x): x.name if sum(y.name == x.name for y in paths) == 1 else str(x) for x in paths}
        origin = {m["id"]: label[str(Path(f))] for m in js["members"]}
        self.r8_bad = []
        table_plans = {label[str(Path(f))]: (PTC.table_plan(js), Path(f))}
        table_faults = {}
        for xf in self.ab.get("land_r8_extra", []):
            xf = Path(xf) if Path(xf).is_absolute() else Path(self.base) / xf
            xj = json.loads(xf.read_text())
            table_plans[label[str(xf)]] = (PTC.table_plan(xj), xf)
            table_faults[label[str(xf)]] = PTC.pv_rule_faults(xj)
            xm = {m["id"]: m for m in xj["members"] if not m["id"].startswith("INNER:")}
            inner += [m for m in xj["members"] if m["id"].startswith("INNER:")]
            origin.update({m["id"]: label[str(xf)] for m in xj["members"]})
            ids = {m["id"] for m in js["members"]}
            js["members"] = [xm.get(m["id"], m) for m in js["members"]] + [m for i, m in xm.items() if i not in ids]
            extra_info.append(dict(table=str(xf), sha=hashlib.sha256(xf.read_bytes()).hexdigest()[:16],
                                   replaced=sum(i in ids for i in xm), added=sum(i not in ids for i in xm),
                                   inner=sum(1 for m in xj["members"] if m["id"].startswith("INNER:"))))
        # DIE-KV-64 11-03: a table member written on the uncomposed bind that names a composed member leaf/port
        # (asbuilt.compose, e.g. KV pv_pair slices) follows the composite through its whole bit-identical port map
        ca, cc = getattr(self, "composition_alias", None) or {}, getattr(self, "composition_cells", None) or {}
        if ca or cc:
            js["members"] = [_compose_rename(m, ca, cc) for m in js["members"]]
            inner = [_compose_rename(m, ca, cc) for m in inner]
        excl = [re.compile(x) for x in self.ab.get("land_align_exclude", [])]
        cidx = self.cell_index()
        st = self.pad_stats
        self._r8_origin = origin
        padded = defaultdict(lambda: defaultdict(int))       # PAD-TABLE-STOP 12-25: which partitions each table pads
        parts = defaultdict(set)
        for m in [*js["members"], *inner]:
            part = self.cpart.get(cidx.get(m["sink"])) or m.get("sink_part")
            parts[origin.get(m["id"])].add(part)
            if PTC.pad_of(dict(m, rec_asbuilt=m.get("asbuilt"))) > 0:
                padded[origin.get(m["id"])][part] += 1
        self.r8_tables = [dict(table=n, plan_sha256=p, file=str(x), sha256=hashlib.sha256(x.read_bytes()).hexdigest(), padded=dict(padded[n]),
                               parts=sorted(map(str, parts[n])), faults=table_faults.get(n) or [])
                          for n, (p, x) in table_plans.items()]
        st.update(mode="r8", table=str(f), table_sha=hashlib.sha256(Path(f).read_bytes()).hexdigest()[:16],
                  table_summary=js.get("summary", {}), members=0, stale=0, uncovered=0, excluded_bits=0,
                  r8_excluded=[], async_bits=0, table_exempt=js.get("exempt", []), table_bus=js.get("bus"),
                  table_replica=js.get("replica"))
        # Yosys-internal cells ($or / $and fault reducers) are renumbered by every elaboration: a table name that is not
        # in this bind matches the unique cell with the same canonical name ($op$<file:line$N> -> $op$#)
        def canon(x):
            return re.sub(r"\$(\w+)\$[\w.]+:\d+\$\d+", r"$\1$#", x)
        cmap = defaultdict(list)
        for k, v in cidx.items():
            if "$" in k:
                cmap[canon(k)].append(v)
        xsrc = defaultdict(set)
        for (c, pn, i), d in self.sinks.items():
            if d[0] == "x" and "$" in self.F.cells[c].path:
                xsrc[(c, pn)].add(canon(f"{self.F.cells[d[2]].path}.{d[3]}"))
        st["renamed_cells"] = 0
        st["gone_pad0"] = []
        rn = R8Renumber(cidx, canon)
        same_source = rn.same_source
        want = {}
        die_exp, die_why = {}, {}       # DIEPAD: (cell, port, bit) -> (die stages owed, member id); ... -> why it was skipped
        for m in js["members"]:
            st["members"] += 1
            ci = cidx.get(m["sink"])
            if ci is None and cmap.get(canon(m["sink"])):
                cs = cmap[canon(m["sink"])]
                if len(cs) > 1:     # several reducers of one op in that parent: the one this member's source drives
                    cs = [c for c in cs if canon(m["source"]) in xsrc.get((c, m["sink_port"]), ())]
                if len(cs) == 1:
                    ci = cs[0]
                    st["renamed_cells"] += 1
            if ci is None:      # numbered sink flop ($procdff$N.D): the one fed by this member's (possibly renumbered) source
                ci = rn.sink(m["sink"], lambda c: any(
                    x == canon(m["source"]) or (rn._kind(x.rsplit(".", 1)[0]) is not None
                                               and rn._kind(x.rsplit(".", 1)[0]) == rn._kind(m["source"].rsplit(".", 1)[0])
                                               and x.rsplit(".", 1)[1] == m["source"].rsplit(".", 1)[1])
                    for x in xsrc.get((cidx[c], m["sink_port"]), ())))
            bits = [i for a, b in m["sink_bits"] for i in range(a, b + 1)]
            if ci is None or m["sink_port"] not in self.F.cells[ci].ports:
                if not m["pad"]:
                    # a sink the RTL removed (e.g. QC-P5-TIE chain ends drop sc_dn_i / sc_up_i): no pad was due
                    st["gone_pad0"].append(m["id"])
                    continue
                st["stale"] += 1
                self._r8_bad("no_sink", m, None)
                if st["stale"] <= 30:
                    self.errors.append(f"R8_STALE {m['id']}: no such sink leaf/port in this bind")
                continue
            for i in bits:
                want[(ci, m["sink_port"], i)] = m
                if (m.get("die_pad") or 0) > 0:
                    die_exp[(ci, m["sink_port"], i)] = (m["die_pad"], m["id"])
        seen = set()
        for (ci, pn, i), d in list(self.sinks.items()):
            if d[0] != "x":
                continue
            m = want.get((ci, pn, i))
            path = self.F.cells[ci].path
            if m is None:
                src = f"{self.F.cells[d[2]].path}.{d[3]}"
                L = self.bitpos[(d[1], d[6], d[2], d[3], d[4])][0]
                lane = L.get("lane") or ("spine" if L.get("spine") else "UNPLANNED")
                if R8.is_async(dict(lane=lane, sink_port=pn, source=src)):
                    st["async_bits"] += 1
                    continue
                st["uncovered"] += 1
                self.r8_bad.append(dict(table=None, kind="uncovered", id=f"{path}.{pn}", lane=lane, bit=i, rec_source=None,
                                        rec_asbuilt=None, rec_bound=None, bind_source=src, bind_asbuilt=d[5],
                                        sink=path, sink_port=pn, sink_part=d[6],
                                        bind_bound=self.bitcyc.get((d[1], d[6], d[2], d[3], d[4])), pad=None))
                if st["uncovered"] <= 30:
                    self.errors.append(f"R8_UNCOVERED {path}.{pn}[{i}] <- {src}[{d[4]}]: crossing bit not in the r8 table")
                continue
            seen.add((ci, pn, i))
            b0 = self.bitcyc[(d[1], d[6], d[2], d[3], d[4])] + self.station_relay_cycles().get((ci, pn, i), 0)
            src = f"{self.F.cells[d[2]].path}.{d[3]}"
            if not same_source(src, m["source"]) or d[5] != m["asbuilt"] or b0 != m["bound"]:
                st["stale"] += 1
                die_why[(ci, pn, i)] = "stale: bind source/as-built/bound differ from the table member"
                self._r8_bad("mismatch", m, i, src, d[5], b0, part=d[6])
                if st["stale"] <= 30:
                    self.errors.append(f"R8_STALE {m['id']} bit {i}: bind has {src} as-built {d[5]} bound {b0}, table "
                                       f"{m['source']} as-built {m['asbuilt']} bound {m['bound']}")
                continue
            pad = m["pad"]
            position_bank = PB.spec(self, ci, pn)
            if position_bank:
                declared_pad = position_bank["pad"]
                if pad != declared_pad:
                    self.errors.append(f"POSITION_BANK {path}.{pn}: table pad {pad} != declared position pad {declared_pad}")
                st["position_bank_members"] = st.get("position_bank_members", 0) + 1
                die_why[(ci, pn, i)] = "position bank (pad lives in the slg wrapper)"
                continue  # real kept stages live inside the uniform same-ABI slg wrapper
            if any(x.fullmatch(f"{path}.{pn}") for x in excl):
                st["excluded_bits"] += 1
                die_why[(ci, pn, i)] = "land_align_exclude"
                if pad and (not st["r8_excluded"] or st["r8_excluded"][-1]["id"] != m["id"]):
                    st["r8_excluded"].append(dict(id=m["id"], table_pad=pad, applied=0))
                continue
            if pad:
                self.sinks[(ci, pn, i)] = d + (pad,)
                # DIEPAD 12-24 (asbuilt.land_pad_at_die): `die_pad` of the r8 member's pad stages are built as die-top
                # stations in front of the sink partition's input, so a counted unit keeps the stages it was built with
                try:
                    _, die_add = DP.die_adds(pad, m.get("die_pad"), DP.selected(self.ab.get("land_pad_at_die"), f"{path}.{pn}"))
                except DP.DiePadError as exc:
                    self.errors.append(f"DIEPAD {m['id']}: {exc}")
                    die_add = 0
                if die_add:
                    Ld, jd = self.bitpos[(d[1], d[6], d[2], d[3], d[4])]
                    self.die_bits[(ci, pn, i)] = die_add
                    prev = self.die_lane.setdefault((d[6], Ld["iname"], jd), (die_add, d[1]))
                    if prev[0] != die_add:
                        self.errors.append(f"DIEPAD {m['id']} bit {i}: lane {Ld['iname']}[{jd}] of {d[6]} owes {prev[0]} and "
                                           f"{die_add} die stages (one lane bit, one die delay)")
                st["padded_bits"] += 1
                st["max_pad"] = max(st["max_pad"], pad)
                lp = self.land_pads.setdefault(f"{path}.{pn}", dict(src_part=d[1], pads=[pad, pad], bits=0, r8=True))
                lp["pads"] = [min(lp["pads"][0], pad), max(lp["pads"][1], pad)]
                lp["bits"] += 1
        st["renumbered_cells"] = len(rn.map)
        miss = [k for k in want if k not in seen]
        for k in miss:
            m = want[k]
            st["stale"] += 1
            self._r8_bad("not_crossing", m, k[2])
            if st["stale"] <= 30:
                self.errors.append(f"R8_STALE {m['id']} bit {k[2]}: bit is not a crossing in this bind")
        if extra_info:
            st["extra_tables"] = extra_info
            self._apply_inner(inner, cidx, st)
        st["groups"] = len({m["id"] for m in js["members"]})
        st["padded_groups"] = len({m["id"] for m in js["members"] if m["pad"]})
        # DIEPAD: (1) every consumer of a lane bit fed by a die station owes the same die stages, 0 included (a sink with no
        # pad, or one skipped above, would otherwise be delayed silently); (2) expected == applied die stages
        for (ci, pn, i), d in self.sinks.items():
            if d[0] != "x":
                continue
            Lx, jx = self.bitpos[(d[1], d[6], d[2], d[3], d[4])]
            owed = self.die_lane.get((d[6], Lx["iname"], jx))
            got = self.die_bits.get((ci, pn, i), 0)
            if owed is not None and owed[0] != got and len(self.die_mismatch) < 30:
                self.die_mismatch.append(f"DIEPAD {self.F.cells[ci].path}.{pn}[{i}]: lane {Lx['iname']}[{jx}] of {d[6]} carries "
                                         f"{owed[0]} die stages but this consumer owes {got}")
        self.errors.extend(self.die_mismatch)
        skipped = defaultdict(lambda: [0, 0])
        for k, (dp, mid) in die_exp.items():
            if self.die_bits.get(k, 0) != dp:
                why = die_why.get(k, "not applied (not a crossing, uncovered, no pad, or a DIEPAD error)")
                skipped[(mid, why)][0] += 1
                skipped[(mid, why)][1] += dp - self.die_bits.get(k, 0)
        self.die_expected = dict(
            expected=sum(dp for dp, _ in die_exp.values()), applied=sum(self.die_bits.values()),
            skipped=[dict(member=mid, reason=why, bits=v[0], stages=v[1]) for (mid, why), v in sorted(skipped.items())])
        if self.die_expected["expected"] != self.die_expected["applied"]:
            self.errors.append(f"DIEPAD expected {self.die_expected['expected']} die stages, applied {self.die_expected['applied']}: "
                               f"{sum(v[0] for v in skipped.values())} bit(s) of {len(skipped)} member/reason group(s) skipped "
                               f"(first: {self.die_expected['skipped'][0] if self.die_expected['skipped'] else None})")
        seen_f = set()
        for (ci, pn, i), d in self.sinks.items():
            if d[0] == "x" and len(d) > 7:
                L, j = self.bitpos[(d[1], d[6], d[2], d[3], d[4])]
                k = (d[6], L["iname"], j, d[7])
                if k not in seen_f:
                    seen_f.add(k)
                    st["pad_flops"] += d[7]

    def _r8_bad(self, kind, m, bit, src=None, asb=None, bound=None, part=None):
        """R8-ALL-MEMBERS 11-24: one stale R8 member bit (every one; the R8_STALE error lines stay capped at 30)"""
        if not hasattr(self, "r8_bad"):
            self.r8_bad = []
        self.r8_bad.append(dict(table=getattr(self, "_r8_origin", {}).get(m.get("id")), kind=kind, id=m.get("id"),
                                lane=m.get("lane"), bit=bit, rec_source=m.get("source"), rec_asbuilt=m.get("asbuilt"),
                                rec_bound=m.get("bound"), bind_source=src, bind_asbuilt=asb, bind_bound=bound,
                                sink=m.get("sink"), sink_port=m.get("sink_port"), sink_part=part or m.get("sink_part"),
                                landed=m.get("landed"), pad=m.get("pad")))

    def pad_trees(self):
        """asbuilt.land_pad_tree = true (QC-TOK 10-24, opt-in): realise the R8 landing pads as DELAY TREES instead of one
        chain per sink partition.  The landed depth of every sink bit is unchanged (bound + pad, the R8 table / compiler
        value); only WHERE the reset-less stages sit changes:
          * every lane bit (L, k) carries U(L, k) stages inserted upstream of it: in the source partition (a tapped delay
            line on the leaf driver bit, before the out boundary flop) or, for a forwarded bit, in the forwarding
            partition (a tap of the delay line on its incoming lane bit);
          * U(L, k) = the smallest pad still owed by any consumer reached through (L, k) (local sinks of L's destination
            and, recursively, every lane that forwards it), so a broadcast to replicas at different lane depths shares one
            line and the forwarded copies leave from the tap they need;
          * a sink's local pad becomes pad - U(its lane bit); one tapped line per (in-lane bit), length = largest tap.
        Hardened types stay one module: U is lowered to the minimum over the instances of the source type (per out bus
        bit) and of the destination type (per in bus bit) until a fixpoint, and every forwarded tap stays >= 0.
        bind verify proves the result independently (each sink's traced stage count = bound + pad)."""
        if self.pc:
            self.findings.append("PAD_TREE skipped: plan cells present (their lane reads are not modelled)")
            return
        allL = {}
        for p, ls in self.out_bus.items():
            for L in ls:
                allL[id(L)] = L
        for p, ls in self.in_bus.items():
            for L in ls:
                allL[id(L)] = L
        skip = {i for i, L in allL.items() if L.get("spine") or L.get("plan")}
        local = defaultdict(list)            # (lane id, k) -> pads owed by the destination's sinks (0 = unpadded read)

        def walk(d, top):
            if d[0] == "x":
                L, j = self.bitpos[(d[1], d[6], d[2], d[3], d[4])]
                local[(id(L), j)].append(d[7] if (top and len(d) > 7) else 0)
            elif d[0] in ("or", "and"):
                for x in d[1]:
                    walk(x, False)
        for (ci, pn, i), d in self.sinks.items():
            if isinstance(d, tuple) and d:
                walk(d, True)
        kids = defaultdict(list)             # (in lane id, k) -> [(out lane id, k')] forwarded from it
        for i, L in allL.items():
            for k, it in enumerate(L["items"]):
                if it[0] == "fwd":
                    kids[(id(it[1]), it[2])].append((i, k))
        R = {}

        def req(key):
            if key in R:
                return R[key]
            if key[0] in skip:
                R[key] = 0
                return 0
            c = list(local.get(key, ())) + [req(x) for x in kids.get(key, ())]
            R[key] = min(c) if c else 0
            return R[key]
        U = {}
        for i, L in allL.items():
            for k in range(len(L["items"])):
                U[(i, k)] = req((i, k))
        ptype = {p: self.parts[p]["type"] for p in self.parts}
        by_src, by_dst = defaultdict(list), defaultdict(list)
        for i, L in allL.items():
            if i in skip:
                continue
            for k in range(len(L["items"])):
                by_src[(ptype.get(L["src"]), L["oname"], k)].append((i, k))
                by_dst[(ptype.get(L["dst"]), L["iname"], k)].append((i, k))
        fwd_up = [((i, k), (id(it[1]), it[2])) for i, L in allL.items() for k, it in enumerate(L["items"]) if it[0] == "fwd"]
        rounds = 0
        while True:
            rounds += 1
            ch = 0
            for grp in list(by_src.values()) + list(by_dst.values()):
                m = min(U[x] for x in grp)
                for x in grp:
                    if U[x] != m:
                        U[x] = m
                        ch += 1
            for out_k, in_k in fwd_up:
                if U[in_k] > U[out_k]:
                    U[in_k] = U[out_k]
                    ch += 1
            if not ch or rounds > 200:
                break
        if rounds > 200:
            raise BindError("PAD_TREE: type uniformisation did not converge")
        self.ptree = U
        # flop count: per partition instance, one line per in-lane bit (largest tap) + one per source driver bit
        flops = chain = 0
        lines_in = defaultdict(int)
        for key, pads in local.items():
            if key[0] in skip:
                continue
            for x in pads:
                if x:
                    lines_in[key] = max(lines_in[key], x - U[key])
        for (i, k), U0 in U.items():
            if i in skip:
                continue
            it = allL[i]["items"][k]
            if it[0] == "fwd":
                up = (id(it[1]), it[2])
                lines_in[up] = max(lines_in[up], U0 - U[up])
        root = defaultdict(int)
        for (i, k), U0 in U.items():
            it = allL[i]["items"][k]
            if i not in skip and it[0] == "leaf" and U0:
                root[(allL[i]["src"],) + tuple(it[1:])] = max(root[(allL[i]["src"],) + tuple(it[1:])], U0)
        flops = sum(lines_in.values()) + sum(root.values())
        st = self.pad_stats
        st["tree"] = dict(pad_flops=flops, chain_pad_flops=st.get("pad_flops"), root_lines=len(root),
                          root_flops=sum(root.values()), fwd_lines=sum(1 for v in lines_in.values() if v),
                          hoisted_bits=sum(1 for v in U.values() if v), uniform_rounds=rounds)
        self.findings.append(f"PAD_TREE: {st.get('pad_flops')} chain pad flops -> {flops} tree flops "
                             f"(root lines {len(root)}, uniformisation rounds {rounds})")

    def depth(self, path, port):
        """bound landed depth (register stages incl. landing pads) per bit of input `port` of leaf `path`:
        {bit: stages}; a bit not on a crossing is 0 (same partition)."""
        ci = self.cell_index()[path]
        out = {}
        for i in range(len(self.F.cells[ci].ports[port])):
            d = self.sinks[(ci, port, i)]
            out[i] = (self.bitcyc[(d[1], d[6], d[2], d[3], d[4])] + (d[7] if len(d) > 7 else 0) + PB.extra(self, ci, port) +
                      self.station_relay_cycles().get((ci, port, i), 0)) if d[0] == "x" else 0
        return out

    def timing_depths(self, path, port):
        """Structured original/landed depths including explicit INNER changes; depth() keeps its old API."""
        import bind_timing
        return bind_timing.timing_depths(self, path, port)

    def cell_index(self):
        if not hasattr(self, "_cidx"):
            self._cidx = {c.path: i for i, c in enumerate(self.F.cells)}
        return self._cidx

    def plan_leaf_params(self):
        """PLAN-LEAF-PARAMS (S81-WREG-PARAM 11-24, COORD): partition_types[T].leaf_params = [{"module": RTL master,
        "params": {name: value}, "local_re": optional fullmatch on the leaf's path inside its partition}] sets RTL
        parameters PER INSTANCE on the matching leaves of every partition of plan type T, before the types form; the
        values reach the bound RTL as explicit overrides (.WREG(1)) and are recorded in param_regen.json with the hook's.
        This replaces a per-type verilog_define read by a file that other types share (S81 OT_S81SL_VP_WREG in
        ot_s81sl_vp.sv: TYPE_DEFINE_CONFLICT / NOEFFECT, c9 ROW-DROP 46273028): a type without leaf_params binds exactly as
        before.  Fail closed: an unknown key, a master that is no leaf of some partition of T, or a parameter the master
        does not declare is an error (the latter in regen_params).  -> ({leaf path: {param: value}}, record)."""
        out, rec = {}, []
        for tn in sorted(self.types):
            rules = self.types[tn].get("leaf_params")
            if not rules:
                continue
            parts = sorted(p for p, ps in self.parts.items() if ps.get("type") == tn)
            if not isinstance(rules, list) or not parts:
                self.errors.append(f"PLAN_LEAF_PARAMS {tn}: leaf_params must be a list on a type with partitions")
                continue
            for j, rule in enumerate(rules):
                bad = sorted(set(rule) - {"module", "params", "local_re", "note"}) if isinstance(rule, dict) else ["<not a dict>"]
                if bad or not rule.get("module") or not isinstance(rule.get("params"), dict) or not rule["params"]:
                    self.errors.append(f"PLAN_LEAF_PARAMS {tn}[{j}]: needs module + non-empty params (unknown keys {bad})")
                    continue
                rx = re.compile(rule.get("local_re") or ".*")
                n = 0
                for p in parts:
                    hit = [ci for ci in self.members.get(p, []) if self.F.cells[ci].kind == "leaf"
                           and self.F.cells[ci].module == rule["module"] and rx.fullmatch(self.rel_of(ci))]
                    if not hit:
                        self.errors.append(f"PLAN_LEAF_PARAMS {tn}[{j}]: no {rule['module']} leaf in partition {p}"
                                           + (f" matching {rule['local_re']}" if rule.get("local_re") else ""))
                    for ci in hit:
                        out.setdefault(self.F.cells[ci].path, {}).update(rule["params"])
                        n += 1
                rec.append(dict(type=tn, module=rule["module"], params=rule["params"], local_re=rule.get("local_re"),
                                partitions=len(parts), leaves=n))
        return out, rec

    def _param_hook_down(self):
        """strict mode (OT_BIND_PARAM_STRICT=1) and a failed param hook: the bind already stops with one PARAM_HOOK_PENDING line;
        the param_wrap / HARD_CORE_PARAM_ALL checks are skipped (every row would differ only because of the module defaults)"""
        pp = getattr(self, "param_pending", None)
        return bool(pp) and (os.environ.get("OT_BIND_PARAM_STRICT") == "1" or bool(pp.get("blocking")))

    def _param_wrap_check(self, tn, f, t):
        """HARD_CORE_PARAM_WRAP: the plan param_wrap rows vs the instance this bind emitted (skipped when _param_hook_down)"""
        import hard_core_param
        if Binder._param_hook_down(self):
            return
        for _m in hard_core_param.check_bound_text(tn, Path(f).read_text(), t.get("hard_cores")):
            self.errors.append(f"HARD_CORE_PARAM_WRAP {_m}")

    def _param_all_check(self, mod, out, fl):
        """HARD_CORE_PARAM_ALL gate (skipped when _param_hook_down)"""
        if not Binder._param_hook_down(self):
            self.errors.extend(mod.gate(self, out, fl))

    HOOK_SIBLINGS = ("coll_regen.py", "qc_fabric_transport.py")

    def _hook_tree_receipt(self, f):
        """The param hook and the sibling modules it imports come from asbuilt.base, which can be another tree than the bind's
        (QC-START 12-24: base bind_s5/repo ran the hook without the option-Z code, the plan key never reached it: 115 follow-up errors).
        Log path + sha of each, and refuse when the bind tree (OT_REPO_ROOT) has the same file with another sha, unless
        OT_BIND_HOOK_TREE_OK=1 names the override."""
        import hashlib
        tree = os.environ.get("OT_REPO_ROOT")
        rel = Path(*Path(f).parts[-5:]).parent                          # physical/die_plan/qwen_compute/bind
        rec, bad = {}, []
        for n in Binder.HOOK_SIBLINGS:
            hp = Path(f).parent / n
            if not hp.exists():
                continue
            sha = hashlib.sha256(hp.read_bytes()).hexdigest()
            rec[n] = dict(path=str(hp.resolve()), sha256=sha)
            tp = Path(tree) / rel / n if tree else None
            if tp is not None and tp.exists() and tp.resolve() != hp.resolve():
                tsha = hashlib.sha256(tp.read_bytes()).hexdigest()
                rec[n]["bind_tree_sha256"] = tsha
                if tsha != sha:
                    bad.append(f"{n}: asbuilt.base {sha[:12]} != bind tree {tsha[:12]}")
            print(f"bind: PARAM-HOOK {n} {hp.resolve()} sha256 {sha[:12]}")
        if bad and os.environ.get("OT_BIND_HOOK_TREE_OK") != "1":
            raise BindError("PARAM_HOOK_TREE hook loaded from asbuilt.base " + str(self.base) + " differs from the bind tree "
                            + str(tree) + " (" + "; ".join(bad) + "); fix asbuilt.base or set OT_BIND_HOOK_TREE_OK=1")
        return rec

    def regen_params(self):
        """asbuilt.param_regen {file, ...}: a die hook `regen(ctx)` that re-derives leaf parameters from the BOUND lane
        latencies (e.g. the collective calendar LS / face PHY / R from the SerDes and core<->face lanes) and returns
        {"params": {leaf path: {param: value}}, "record": {...}}; ctx = this binder (ctx.depth(path, port), ctx.F,
        ctx.base, ctx.ab).  Values replace the as-built parameters before the types are formed."""
        self.param_regen = None
        self.param_pending = None
        spec = self.ab.get("param_regen")
        plan_params, plan_record = self.plan_leaf_params()
        if not spec and not plan_params:
            return
        mod, r = None, dict(params={})
        if spec:
            import importlib.util
            f = Path(spec["file"])
            f = f if f.is_absolute() else Path(self.base) / f
            self.hook_receipt = Binder._hook_tree_receipt(self, f)           # QC-START 12-24: never silent which tree's hook ran
            m = importlib.util.spec_from_file_location("bind_param_regen", f)
            mod = importlib.util.module_from_spec(m)
            # A source-tree hook can prepend its own tools directory. Its imports
            # must not change where this binder resolves later generator imports.
            saved_path = sys.path[:]
            try:
                m.loader.exec_module(mod)
                try:
                    r = mod.regen(self)
                except Exception as e:      # the hook names the inconsistency (e.g. asymmetric relay legs)
                    msg = f"PARAM_REGEN {f.name}: {e}"
                    self.errors.append(msg)                  # AdvisoryErrors routes the stale pair image / K round trips classes
                    # KVC1 12-09: a failed hook must not drop the plan-type leaf_params (EX_ADD of kv3_hg_v1p2 vanished from the
                    # bound RTL of every bind under a stale pair image) and must be NAMED, not one anonymous advisory: the hook
                    # parameters stay at module defaults ("PENDING: pair image stale"), listed in rep["param_pending"];
                    # OT_BIND_PARAM_STRICT=1 makes it a blocking PARAM_HOOK_PENDING error.
                    self.param_pending = dict(hook=f.name, reason=msg[:300], status="PENDING: pair image stale",
                                              plan_leaf_params=sorted({k for ps in plan_params.values() for k in ps}))
                    # DIE-QC2 12-24 (rs0fix bind5): a derive that finds inputs needing a delay with none to give (st_b BT_LAT 1 vs r0 BT_LAT 3) is no stale pair
                    # image: leaving module defaults produced 104 HARD_CORE_PARAM_WRAP + 9 HARD_PINREG rows that hid the cause.  It stops the bind with the one PARAM_HOOK_PENDING
                    # line whatever OT_BIND_PARAM_STRICT says.
                    if HARD_HOOK_CAUSE in msg:
                        self.param_pending["blocking"] = True
                    if os.environ.get("OT_BIND_PARAM_STRICT") == "1" or self.param_pending.get("blocking"):
                        self.errors.append(f"PARAM_HOOK_PENDING {f.name}: hook parameters left at module defaults (pair image stale); cause: {msg[:300]}")
                    # KV-HG-V3 12-16 (COORD option 2): the rules whose inputs do not include the failed step (KV ECTL RESPONSE_LAT /
                    # QK_ISSUE_AGE from the landed krq / krs depths) apply on their own; before, every hg bound RTL kept
                    # the as-built 80 / 91 while the lanes land at 26 / 37 and the hardened quarters refuse 80 / 91.
                    pend_params, pend_record = {}, {}
                    import latency_policy
                    if latency_policy.is_pair_stale(msg):
                        import param_pending_rules
                        pend_params, pend_record = param_pending_rules.apply_pending(self)
                        if pend_record:
                            self.param_pending["applied_independent"] = pend_record
                    pend_status = "PENDING: pair image stale"
                    if pend_params:
                        pend_status += " (pair-image-independent rules applied: %s)" % ",".join(
                            sorted(k for k, v in pend_record.items() if "error" not in v))
                    if not plan_params and not pend_params:
                        self.param_regen = dict(file=str(spec.get("file", "")), changed=[], derived=[],
                                                record=dict(hook_failed=msg[:300], status=pend_status,
                                                            independent=pend_record))
                        return
                    r = dict(params=pend_params, record=dict(hook_failed=msg[:300], status=pend_status,
                                                             independent=pend_record))
            finally:
                sys.path[:] = saved_path
        else:
            spec = {}
        if spec and getattr(self, "param_pending", None) is None:
            # KV-HG-V3 12-17: the hook SUCCEEDED (e.g. the pair image was recompiled).  Nothing in the die hook chain is
            # guaranteed to set the ECTL law, and a bound RTL left at 80 / 91 would fail the core-constant check on every
            # hg type, so the law fills what the hook did not set (unconditional for qkd_ectl3_kiss_st cells) and a hook
            # value that contradicts it is an error.
            import param_pending_rules
            gap_params, gap_record = param_pending_rules.apply_pending(self)
            hp = {p: dict(ps) for p, ps in (r.get("params") or {}).items()}
            for path, ps in gap_params.items():
                for k, v in ps.items():
                    cur = hp.get(path, {}).get(k)
                    if cur is None:
                        hp.setdefault(path, {})[k] = v
                    elif str(cur) != str(v):
                        self.errors.append(f"PARAM_REGEN {path}.{k}: die hook {cur} != the ECTL law {v}")
            r = dict(r, params=hp, record=dict(r.get("record") or {}, law_rules=gap_record))
        if plan_params:
            # PLAN-LEAF-PARAMS: a plan-type leaf parameter and a die hook value for the same leaf parameter must agree
            hp = {p: dict(ps) for p, ps in (r.get("params") or {}).items()}
            for path, ps in plan_params.items():
                for k, v in ps.items():
                    if k in hp.get(path, {}) and str(hp[path][k]) != str(v):
                        self.errors.append(f"PLAN_LEAF_PARAMS {path}.{k}: plan {v} != param_regen hook {hp[path][k]}")
                        continue
                    hp.setdefault(path, {})[k] = v
            r = dict(r, params=hp)
        changed, derived = [], []
        # DIE-KV-97 11-09: asbuilt.param_regen.declare {RTL master: {param: default}} names parameters the as-built netlist
        # cannot show: those of a per-instance substitute master (substitute_inst, e.g. KV qkd_astk_ep_s_e EO_E / EO_RL;
        # param_defaults deliberately keys them apart from the predecessor) and a parameter added to the master after the
        # as-built elaboration with a default that keeps the as-built behaviour (KV qkd_kvs_attn_fl ZB_ADD 0).  Keyed by the
        # RTL master (c.module); absent = unchanged behaviour.
        declare = spec.get("declare") or {}
        for path, ps in r["params"].items():
            ci = self.cell_index().get(path)
            if ci is None:
                self.errors.append(f"PARAM_REGEN {path}: no such leaf")
                continue
            c = self.F.cells[ci]
            for k, v in ps.items():
                defaults = self.param_defaults.get((c.ytype, c.module), {})
                decl = declare.get(c.module) or {}
                if k not in c.params and k not in defaults and k not in decl:
                    self.errors.append(f"PARAM_REGEN {path}.{k}: not a parameter of the leaf")
                    continue
                old = str(c.params[k] if k in c.params else defaults[k] if k in defaults else decl[k]).strip('"')
                row = dict(inst=path, param=k, asbuilt=old, bound=v)
                derived.append(row)
                if old != str(v):
                    changed.append(row)
                c.params[k] = str(v)
        self.param_regen = dict(file=str(spec.get("file", "")), changed=changed, derived=derived, record=r.get("record", {}))
        if getattr(self, "hook_receipt", None):
            self.param_regen["hook_receipt"] = self.hook_receipt         # which tree's hook (and siblings) produced these values
        if plan_params:
            self.param_regen["plan_leaf_params"] = plan_record
        # DIE-HBM-92-LCHK: the hook's declared fixed-latency contracts (latency_consumers.py checks every instance)
        lc = r.get("latency_contracts") or getattr(mod, "LATENCY_CONTRACTS", None)
        if lc:
            self.param_regen["latency_contracts"] = list(lc)

    def bus_groups(self):
        """as-built timing groups for the planner (COORD R8): bits that must keep their as-built relative timing.
        landing: per sink leaf and source partition, its crossing input bits with their as-built register stages (bits
          with equal stages were same-cycle as built; different stages = a fixed as-built offset, e.g. valid one cycle
          ahead of data), the lanes they ride and the bound depth per bit (before / after landing pads);
        replica: per source pin, the sink partitions that received it at the SAME as-built depth (broadcast to replicas,
          e.g. heads hc0..hc3): their bound depths must stay equal too."""
        F = self.F

        def ranges(xs):
            xs = sorted(set(xs))
            out = []
            for x in xs:
                if out and out[-1][1] + 1 == x:
                    out[-1][1] = x
                else:
                    out.append([x, x])
            return out
        land = defaultdict(lambda: defaultdict(list))
        rep = defaultdict(lambda: defaultdict(set))
        for (ci, pn, i), d in self.sinks.items():
            if d[0] != "x":
                continue
            L, j = self.bitpos[(d[1], d[6], d[2], d[3], d[4])]
            b0 = self.bitcyc[(d[1], d[6], d[2], d[3], d[4])] + self.station_relay_cycles().get((ci, pn, i), 0)
            pad = (d[7] if len(d) > 7 else 0) + PB.extra(self, ci, pn)
            land[(ci, d[1])][(pn, f"{F.cells[d[2]].path}.{d[3]}", d[5], b0, b0 + pad,
                              L.get("lane") or ("spine" if L.get("spine") else "UNPLANNED"))].append((i, d[4]))
            rep[(d[2], d[3], d[4], d[5])][d[6]].add(b0 + pad)
        groups = []
        for (ci, sp), m in sorted(land.items(), key=lambda kv: (F.cells[kv[0][0]].path, kv[0][1])):
            mem = []
            for (pn, src, st, b0, b1, lane), bl in sorted(m.items()):
                mem.append(dict(sink_port=pn, sink_bits=ranges(x for x, _ in bl), source=src,
                                source_bits=ranges(y for _, y in bl), asbuilt_stages=st, bound_stages=b0,
                                landed_stages=b1, lane=lane,
                                **({"position_bank": PB.spec(self, ci, pn)} if PB.spec(self, ci, pn) else {})))
            off = {x["landed_stages"] - x["asbuilt_stages"] for x in mem}
            off0 = {x["bound_stages"] - x["asbuilt_stages"] for x in mem}
            groups.append(dict(sink=F.cells[ci].path, sink_part=self.cpart[ci], src_part=sp,
                               aligned_by_lanes=len(off0) == 1, aligned_landed=len(off) == 1,
                               asbuilt_stage_set=sorted({x["asbuilt_stages"] for x in mem}), members=mem))
        reps = []
        for (sci, spn, b, st), parts in rep.items():
            if len(parts) > 1:
                reps.append((F.cells[sci].path, spn, b, st, {p: sorted(v) for p, v in sorted(parts.items())}))
        rg = defaultdict(list)
        for path, spn, b, st, parts in reps:
            rg[(path, spn, st, tuple(sorted(parts)))].append((b, parts))
        replicas = []
        for (path, spn, st, ps), bl in sorted(rg.items()):
            depth = {p: sorted({x for _, pp in bl for x in pp[p]}) for p in ps}
            replicas.append(dict(source=f"{path}.{spn}", source_bits=ranges(b for b, _ in bl), asbuilt_stages=st,
                                 sink_parts=list(ps), bound_depths=depth,
                                 equal=len({x for v in depth.values() for x in v}) == 1))
        out = dict(schema="opentallas.die_plan.bus_groups.v1", die=self.plan["die"]["name"],
                    note=self.bus_groups.__doc__.split("\n\n")[0],
                    summary=dict(landing_groups=len(groups),
                                 landing_misaligned_by_lanes=sum(1 for g in groups if not g["aligned_by_lanes"]),
                                 landing_misaligned_after_pads=sum(1 for g in groups if not g["aligned_landed"]),
                                 replica_sets=len(replicas), replica_unequal=sum(1 for r in replicas if not r["equal"])),
                    landing=groups, replica=replicas)
        import bind_timing
        internal = bind_timing.changed_inner_groups(self)
        if internal:
            out['internal'] = internal
            out['summary']['internal_changed_edges'] = len(internal)
        return out

    def _rel_desc(self, p, d, inst_vals, where, nm=None):
        k = d[0]
        if k == "int":
            return ("int", (nm or self.rel_of)(d[1]), d[2], d[3], d[4])
        if k == "x":
            L, j = self.bitpos[(d[1], p, d[2], d[3], d[4])]
            if len(d) <= 7:
                return ("bus", L["iname"], j)
            # DIEPAD: the die stages of this lane bit are stations in the die top, not contents of the unit; a pad that is
            # all die stages reads like an unpadded bit, or equal units split by what stands in front of them
            die = getattr(self, "die_lane", {}).get((p, L["iname"], j), (0,))[0]
            return ("bus", L["iname"], j) + ((d[7] - die,) if d[7] - die or not die else ())
        if k == "strap":
            inst_vals[("strap",) + where] = d[1]
            return ("strap",)
        if k in ("or", "and"):
            return (k, tuple(self._rel_desc(p, x, inst_vals, where + (j,), nm) for j, x in enumerate(d[1])))
        if k == "clk":
            return ("clk", self.cport(p, d[1]))
        if k == "top" and self.ab.get("io_roles"):
            return ("top", self.io_role(p, d[1]), d[2])
        return d

    def io_bindings(self, p):
        """Partition-local IO roles; actual pad names remain per-instance.

        Opt in with asbuilt.io_roles [[fullmatch_regex, replacement], ...].
        This permits one PHY type at several die edges without sharing their
        pad nets. Direct leaf-driven die outputs are preserved as well.
        """
        if not hasattr(self, "_io_bindings"):
            self._io_bindings = {}
        if p in self._io_bindings:
            return self._io_bindings[p]
        rules = [(re.compile(a), b) for a, b in self.ab.get("io_roles", [])]
        names = set()
        for ci in self.members[p]:
            for pn, bits in self.F.cells[ci].ports.items():
                if self.G.dirs[ci].get(pn) == "input":
                    for i in range(len(bits)):
                        d = self.sinks[(ci, pn, i)]
                        for x in (d[1] if d[0] in ("or", "and") else [d]):
                            if x[0] == "top":
                                names.add(x[1])
        if self.ab.get("io_roles"):
            if not hasattr(self, "_io_outputs"):
                self._io_outputs = defaultdict(dict)
                for name, (direction, bits) in self.F.top_ports.items():
                    if direction != "output":
                        continue
                    drivers = [self.G.source(b) for b in bits]
                    owners = {self.cpart.get(d[1]) for d in drivers if d[0] == "pin"}
                    if len(owners) != 1 or None in owners or any(d[0] != "pin" or d[4] for d in drivers):
                        raise BindError(f"DIE_IO_OUTPUT {name}: requires direct leaf drivers in one partition")
                    self._io_outputs[next(iter(owners))][name] = drivers
            names.update(self._io_outputs.get(p, {}))
        result = {}
        for name in sorted(names):
            role = name
            for rx, repl in rules:
                if rx.fullmatch(name):
                    role = rx.sub(repl, name)
                    break
            if role in result:
                raise BindError(f"IO_ROLE_COLLISION {p}: {result[role]['name']} and {name} -> {role}")
            direction, bits = self.F.top_ports[name]
            result[role] = dict(name=name, direction=direction, width=len(bits),
                                drivers=getattr(self, "_io_outputs", {}).get(p, {}).get(name, []))
        self._io_bindings[p] = result
        return result

    def io_role(self, p, name):
        return next(role for role, v in self.io_bindings(p).items() if v["name"] == name)

    def clk_role(self, p, d):
        """asbuilt.clock_roles [[regex, replacement], ...] (KV-P5 15:59 type-split ask): the partition-local name of die
        clock domain d, e.g. clk_hbm_(WS|WN|ES|EN) -> clk_hbm, so per-quadrant copies of one type bind one module (the
        top connects each instance's role port to its own die clock).  A role shared by two domains of one partition
        keeps the domain names."""
        if not hasattr(self, "_roles"):
            self._roles = {}
        if p not in self._roles:
            rules = [(re.compile(a), b) for a, b in self.ab.get("clock_roles", [])]

            def role(x):
                for rx, b in rules:
                    if rx.fullmatch(x):
                        return rx.sub(b, x)
                return x
            m = {x: role(x) for x in self.clk_dom[p]}
            if len(set(m.values())) != len(m):
                m = {x: x for x in m}
            self._roles[p] = m
        return self._roles[p].get(d, d)

    def cport(self, p, d):
        """the partition module's clock port that carries die clock domain d"""
        return "clk" if d == self.default_domain(p) else f"clk_{sv_id(self.clk_role(p, d))}"

    def canon_names(self, p):
        """asbuilt.type_canon: structural names for comparing partition p with the other instances of its type.

        Named cells keep their relative name, minus the common parent prefix of all named cells ("@" marks a stripped
        name), so a leaf partition rooted one level up (glue_follows_sinks moved a slice-level $buf in) compares equal
        across leaf indices.  Auto-named cells (last path segment '$...': Yosys $auto$...$N, Slang $N) are named by a
        Weisfeiler-Lehman hash of their type, parameters, port shape, parent and the complete per-bit fan-in and
        intra-partition fan-out, refined to a fixpoint; cells still tied are individualised by the natural order of
        their original names and refined again.  A cell whose final hash is still not unique keeps its (stripped)
        original name.  The names only serve to FIND a correspondence: _canon_merge accepts it only when the complete
        signature (every cell, parameter key and per-bit connection) is equal under it, so no guess can merge
        different hardware."""
        F, G = self.F, self.G
        mem = self.members[p]
        raw = {ci: self.rel_of(ci) for ci in mem}

        def is_auto(r):             # '$...' hierarchy component ('.' may occur inside it: $auto$opt_expr.cc:768:...)
            return r.startswith("$") or ".$" in r
        named = [r for r in raw.values() if not is_auto(r)]
        pre = common_root(named) if named else ""
        base = {ci: ("@" + r[len(pre) + 1:] if pre and r.startswith(pre + ".") else r) for ci, r in raw.items()}
        autos = sorted(ci for ci in mem if is_auto(raw[ci]))
        if not autos:
            return base
        aset = set(autos)

        def h(x):
            return hashlib.sha256(repr(x).encode()).hexdigest()

        def parent(ci):             # the hierarchy above the auto component ('@' = the stripped common prefix)
            return base[ci][:base[ci].index("$")].rstrip(".")
        lab = {}
        for ci in autos:
            c = F.cells[ci]
            lab[ci] = h((parent(ci), c.module, getattr(c, "ytype", None), sorted(c.params.items()),
                         sorted((pn, G.dirs[ci].get(pn), len(b)) for pn, b in c.ports.items())))
        fan = defaultdict(list)

        def refs(cj, pn, i, d):
            if d and d[0] == "int" and d[1] in aset:
                fan[d[1]].append((cj, pn, i, d[2], d[3], d[4]))
            elif d and d[0] in ("or", "and"):
                for u in d[1]:
                    refs(cj, pn, i, u)
        for cj in mem:
            for pn, bits in F.cells[cj].ports.items():
                if G.dirs[cj].get(pn) == "input":
                    for i in range(len(bits)):
                        refs(cj, pn, i, self.sinks[(cj, pn, i)])
        ins = {ci: [(pn, i, self.sinks[(ci, pn, i)]) for pn, bits in sorted(F.cells[ci].ports.items())
                    if G.dirs[ci].get(pn) == "input" for i in range(len(bits))] for ci in autos}
        def refine(lab):
            n = len(set(lab.values()))
            for _ in range(64):
                if n == len(autos):
                    break
                nm = (lambda c: lab[c] if c in aset else base[c])
                new = {}
                for ci in autos:
                    fi = tuple((pn, i, self._rel_desc(p, d, {}, (), nm)) for pn, i, d in ins[ci])
                    fo = sorted((nm(cj), pn, i, sp, sb, st) for cj, pn, i, sp, sb, st in fan[ci])
                    new[ci] = h((lab[ci], fi, fo))
                lab = new
                m = len(set(lab.values()))
                if m == n:
                    break
                n = m
            return lab

        def natural(r):
            return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", r)]
        lab = refine(lab)
        for _ in range(8):
            # cells the refinement cannot tell apart (symmetric, e.g. two $procmux of one RTL case with the same
            # fan-in and fan-out): individualise by the natural order of their original names ($procmux$46183 <
            # $procmux$46186; Yosys numbers one module's cells in one order), then refine again.  Any wrong guess
            # only yields unequal signatures (kept split); _canon_merge accepts nothing the signature does not.
            tied = defaultdict(list)
            for ci in autos:
                tied[lab[ci]].append(ci)
            tied = {k: v for k, v in tied.items() if len(v) > 1}
            if not tied:
                break
            for k, v in tied.items():
                for rank, ci in enumerate(sorted(v, key=lambda ci: natural(raw[ci]))):
                    lab[ci] = h((k, "rank", rank))
            lab = refine(lab)
        count = defaultdict(int)
        for ci in autos:
            count[lab[ci]] += 1
        out = dict(base)
        for ci in autos:
            if count[lab[ci]] == 1:
                out[ci] = parent(ci) + "|$wl_" + lab[ci][:24]          # '|' never occurs in a cell path
        return out

    def _canon_merge(self, tn, ps, sigs):
        """asbuilt.type_canon: re-group the instances of type tn under canon_names; an instance whose canonical
        signature equals an earlier instance's takes that reference's relative names (self.local), after which its
        ordinary signature must equal the reference's exactly (else the renaming is undone: fail closed)."""
        cn = {p: self.canon_names(p) for p in ps}
        for p in ps:
            if len(set(cn[p].values())) != len(cn[p]):
                self.warns.append(f"TYPE_CANON {tn}: {p} canonical names not unique; type compared by raw names")
                return
        cs = {p: self.type_signature(p, cn[p])[0] for p in ps}
        refs = []
        merged = getattr(self, "type_canon_merged", [])
        self.type_canon_merged = merged
        for p in ps:
            ref = next((r for r in refs if cs[r] == cs[p]), None)
            if ref is None:
                refs.append(p)
                continue
            if sigs[p][0] == sigs[ref][0]:
                continue
            inv = {v: ci for ci, v in cn[ref].items()}
            old = {}
            for ci in self.members[p]:
                tgt = self.rel_of(inv[cn[p][ci]])
                if tgt != self.rel_of(ci):
                    old[ci] = self.local.get(ci)
                    self.local[ci] = tgt
            s = self.type_signature(p)
            if s[0] == sigs[ref][0]:
                sigs[p] = s
                merged.append(dict(type=tn, inst=p, ref=ref, renamed=len(old)))
            else:
                for ci, v in old.items():
                    if v is None:
                        self.local.pop(ci, None)
                    else:
                        self.local[ci] = v
                self.warns.append(f"TYPE_CANON {tn}: {p} vs {ref} canonical match not confirmed by the signature; kept split")
        if merged:
            self.warns.append(f"TYPE_CANON {tn}: " + ", ".join(f"{m['inst']}->{m['ref']} ({m['renamed']} renamed)"
                                                               for m in merged if m["type"] == tn))

    def strap_pad_site(self, tn, site):
        """PAD-RING 12-25: (plan type, record) of a strap_pads site, also for a split variant of the type; (None, None) = another kind"""
        base = getattr(self, "types", {}).get(tn, {}).get("split_of", tn)
        rec = getattr(self, "strap_pad_sites", {}).get(base, {}).get(site)
        return (base, rec) if rec is not None else (None, None)

    def r8_pad_width(self, tn, site=None):
        rec = self.strap_pad_site(tn, site)[1]
        if rec is not None:
            return max(4, int(rec["span"]).bit_length())
        width = self.lane_count_width(tn, site)
        if width is not None:
            return width
        import r8 as R8
        capacity = R8.strap_pad_capacity(getattr(self, "types", {}).get(tn, {}))
        record = getattr(self, "r8_sites", {}).get(tn, {}).get(site)
        # Only the used span needs a selector. A larger type capacity does not widen its unchanged short banks.
        return max(4, int(record["span"]).bit_length()) if record is not None else capacity.bit_length()

    def r8_strap_sites(self, by_type):
        """asbuilt.land_r8_strap_pads = true (OWNER 2026-10-28 KV R8 decision, opt-in): instances of one partition type
        whose R8 landing pads differ at a sink bit are NOT a type split.  Every such (leaf, port) bit set with one
        per-instance pad pattern is a strap SITE: fixed ot_dp_dly of the smallest pad (base) + one max-capacity
        ot_dp_dly_cnt #(DMAX = span) bank whose 4-bit count (pad - base) is the partition input strap_r8pad_<site>,
        tied per instance at the parent (G0 tie-value audit; per-type LEC tools/die_plan/r8_strap_lec.py).  The landed
        depth of every bit is unchanged (bound + its own pad).  A pad above r8.STRAP_PAD_MAX stays an ERROR.
        -> self.r8sp {(ci, port, bit): (site, base, span, count)}; self.r8_sites {type: {site: record}}"""
        import r8 as R8
        self.r8sp, self.r8_sites = {}, {}
        claimed = getattr(self, "strap_pad_bits", ({}, {}))[0]          # PAD-RING 12-25: bits a strap_pads row owns
        for tn, ps in sorted(by_type.items()):
            if len(ps) < 2:
                continue
            pads = defaultdict(dict)        # (rel, port, bit) -> {p: pad}
            where = defaultdict(dict)       # (rel, port, bit) -> {p: ci}
            for p in ps:
                for ci in self.members[p]:
                    r = self.rel_of(ci)
                    for pn, bits in self.F.cells[ci].ports.items():
                        if self.G.dirs[ci].get(pn) != "input":
                            continue
                        for i in range(len(bits)):
                            d = self.sinks[(ci, pn, i)]
                            if d[0] != "x" or (ci, pn, i) in claimed:
                                continue
                            pads[(r, pn, i)][p] = (d[7] - getattr(self, "die_bits", {}).get((ci, pn, i), 0)) if len(d) > 7 else 0   # DIEPAD: die stages are not unit stages
                            where[(r, pn, i)][p] = ci
            pattern = defaultdict(list)     # (rel, port, per-instance pads) -> [bits]
            for k, v in pads.items():
                if len(v) == len(ps) and len(set(v.values())) > 1:
                    pattern[(k[0], k[1], tuple(v[p] for p in ps))].append(k[2])
            per_port = defaultdict(int)
            sites = {}
            for (r, pn, pv), bits in sorted(pattern.items()):
                n = per_port[(r, pn)]
                per_port[(r, pn)] += 1
                site = short_id(f"strap_r8pad_{r}__{pn}" + (f"_{n}" if n else ""), 80)
                base, mx = min(pv), max(pv)
                capacity = R8.strap_pad_capacity(getattr(self, "types", {}).get(tn, {}))
                if mx > capacity:
                    self.errors.append(f"R8_STRAP_PAD {tn} {r}.{pn}: pad {mx} > strap capacity {capacity}")
                    continue
                counts = {p: pv[k] - base for k, p in enumerate(ps)}
                sites[site] = dict(leaf=r, port=pn, bits=sorted(bits), width=len(bits), base=base, span=mx - base,
                                   pads={p: pv[k] for k, p in enumerate(ps)}, counts=counts,
                                   used=sorted(set(counts.values())))
                for i in bits:
                    for p in ps:
                        self.r8sp[(where[(r, pn, i)][p], pn, i)] = (site, base, mx - base, counts[p])
            if sites:
                self.r8_sites[tn] = sites

    def inner_strap_sites(self, by_type):
        """asbuilt.land_inner_strap_pads = true (COORD 2026-10-28 21:38 TOK-QC ruling, opt-in; needs land_r8_strap_pads):
        the OWNER 10-28 strap-count delay bank for INTRA-partition kept stages.  An intra-partition edge (sink
        leaf.port[bit] <- source leaf.port[bit], both inside the partition) whose kept depth differs per instance of one
        type (e.g. QC CB16 INNER pads: the count-aligned crossing latencies upstream differ per instance) is NOT a type
        split when every instance has the same source leaf.port[bit] there: the bits with one per-instance depth pattern
        are a strap SITE = fixed ot_dp_dly of the smallest depth (base) + one ot_dp_dly_cnt #(DMAX = span) bank whose
        count (depth - base) is the partition input strap_r8pad_<site>, tied per instance at the parent (same r8pad
        manifest / G0 tie-value audit / r8_strap_lec as the R8 sites).  The kept depth of every bit is unchanged (the
        sinks keep their own depth, so bus_groups / bind_timing price the same cycles).  A span above r8.STRAP_PAD_MAX
        stays an ERROR; nested (OR / AND) intra sinks and edges whose source differs per instance stay type splits.
        -> self.isp {(ci, port, bit): (site, base, span, count)}; sites recorded in self.r8_sites with kind "inner";
        self.intra_dly of the type's instances is rebuilt without the stages only strap sites used."""
        import r8 as R8
        self.isp = dict(getattr(self, "strap_pad_bits", ({}, {}))[1])     # PAD-RING 12-25: bits a strap_pads source row owns
        for tn, ps in sorted(by_type.items()):
            if len(ps) < 2:
                continue
            dep = defaultdict(dict)         # (rel, port, bit) -> {p: (src rel, src port, src bit, kept depth)}
            where = defaultdict(dict)       # (rel, port, bit) -> {p: ci}
            for p in ps:
                for ci in self.members[p]:
                    r = self.rel_of(ci)
                    for pn, bits in self.F.cells[ci].ports.items():
                        if self.G.dirs[ci].get(pn) != "input":
                            continue
                        for i in range(len(bits)):
                            d = self.sinks[(ci, pn, i)]
                            if d[0] != "int" or (ci, pn, i) in self.isp:
                                continue
                            dep[(r, pn, i)][p] = (self.rel_of(d[1]), d[2], d[3], d[4])
                            where[(r, pn, i)][p] = ci
            pattern = defaultdict(list)     # (rel, port, src rel, src port, per-instance depths) -> [bits]
            for k, v in dep.items():
                if len(v) != len(ps) or len({x[:3] for x in v.values()}) != 1 or len({x[3] for x in v.values()}) < 2:
                    continue
                s = v[ps[0]]
                pattern[(k[0], k[1], s[0], s[1], tuple(v[p][3] for p in ps))].append(k[2])
            per_port = defaultdict(int)
            sites = self.r8_sites.get(tn, {})
            for (r, pn, sr, spn, pv), bits in sorted(pattern.items()):
                n = per_port[(r, pn)]
                per_port[(r, pn)] += 1
                site = short_id(f"strap_r8pad_{r}__{pn}__in" + (f"{n}" if n else ""), 80)
                base, mx = min(pv), max(pv)
                capacity = R8.strap_pad_capacity(getattr(self, "types", {}).get(tn, {}))
                if mx - base > capacity:
                    self.errors.append(f"INNER_STRAP_PAD {tn} {r}.{pn} <- {sr}.{spn}: depth span {mx - base} > strap "
                                       f"capacity {capacity}")
                    continue
                if site in sites:
                    raise BindError(f"INNER_STRAP_PAD {tn}: site name {site} collides")
                counts = {p: pv[k] - base for k, p in enumerate(ps)}
                sites[site] = dict(kind="inner", leaf=r, port=pn, src=f"{sr}.{spn}", bits=sorted(bits),
                                   width=len(bits), base=base, span=mx - base,
                                   pads={p: pv[k] for k, p in enumerate(ps)}, counts=counts,
                                   used=sorted(set(counts.values())))
                for i in bits:
                    for p in ps:
                        self.isp[(where[(r, pn, i)][p], pn, i)] = (site, base, mx - base, counts[p])
            if sites:
                self.r8_sites[tn] = sites
        self._drop_strapped_pipes()

    def _drop_strapped_pipes(self):
        if not self.isp:
            return
        # kept stages now used only by strap-site sinks leave the per-instance ot_dp_dly set
        parts = {self.cpart[k[0]] for k in self.isp}
        used = defaultdict(set)

        def walk(p, d):
            if d and d[0] == "int" and d[4]:
                used[p].add((d[1], d[2], d[4]))
            elif d and d[0] in ("or", "and"):
                for u in d[1]:
                    walk(p, u)
        for k, d in self.sinks.items():
            p = self.cpart.get(k[0])
            if p in parts and k not in self.isp:
                walk(p, d)
        for p in parts:
            self.intra_dly[p] = used.get(p, set())

    def lane_count_width(self, tn, site):
        for row in getattr(self, "types", {}).get(tn, {}).get("count_straps", ()):
            if row["name"] == site and site.startswith("strap_r8pad_lane_"):
                return int(row["width"])
        return None

    def bind_lane_counts(self, by_type):
        """A declared lane-count pin shares one receive pad bank across instances of a type."""
        prefix = "strap_r8pad_lane_"
        self.lane_count_pads = {}
        self.lane_count_sites = defaultdict(dict)
        for tn, ps in by_type.items():
            for row in self.types[tn].get("count_straps", ()):
                site = row["name"]
                if not site.startswith(prefix):
                    continue
                name = site.removeprefix(prefix)
                members = []
                for part in ps:
                    links = [L for L in self.in_bus[part] if L["iname"] == name and L.get("lane") and not L.get("spine")]
                    if len(links) != 1:
                        raise BindError(f"lane-count strap {part}.{site}: expected one inbound plan lane for {name}")
                    members.append((part, lane_pad(links[0])))
                span = max(1, max(pad for _, pad in members))
                width = self.lane_count_width(tn, site)
                if span >= 1 << width:
                    raise BindError(f"lane-count strap {tn}.{site}: depth {span} exceeds {width}-bit count")
                self.lane_count_pads.update({(part, name): (site, span) for part, _ in members})
                pads = dict(members)
                self.lane_count_sites[tn][site] = dict(base=0, span=span, pads=pads,
                                                      width=links[0]["width"] + 1, used=sorted(set(pads.values())))

    def check_types(self):
        self.tsig, self.tvals, self.tparams = {}, {}, {}
        split_more = []
        by_type = defaultdict(list)
        for p in self.members:
            by_type[self.parts[p]["type"]].append(p)
        self.by_type = by_type
        self.bind_lane_counts(by_type)
        import strap_pads as SP
        if any(SP.rows_of(self.types.get(tn)) for tn in by_type):      # PAD-RING 12-25: opt-in plan strap_pads
            try:
                *self.strap_pad_bits, self.strap_pad_sites, self.strap_pad_readers = SP.plan_sites(self, by_type, short_id)
                self.strap_out, outs = SP.out_sites(self, by_type, short_id)
                self.strap_out_bits, more = SP.out_bit_sites(self, by_type, short_id)      # QC gap registers 12-25: out_bus rows with bits
                late = {(p, bus, j): c for (p, bus), v in self.strap_out_bits.items() for _s, js, c in v if c for j in js}
                for key, (L, j) in (self.bitpos.items() if late else ()):       # the declared clocks of these bits: verify expects exactly them
                    self.bitcyc[key] += late.get((key[0], L.get("oname"), j), 0)
                for tn, new in more.items():
                    outs.setdefault(tn, {}).update(new)
                for tn, new in outs.items():
                    if set(new) & set(self.strap_pad_sites.get(tn, {})):
                        raise ValueError(f"{tn} strap_pads: strap names collide {sorted(set(new) & set(self.strap_pad_sites[tn]))}")
                    self.strap_pad_sites.setdefault(tn, {}).update(new)
            except ValueError as exc:
                raise BindError(str(exc)) from exc
        if self.ab.get("land_r8_strap_pads"):
            self.r8_strap_sites(by_type)
        if getattr(self, "strap_pad_sites", None):
            if not hasattr(self, "r8_sites"):
                self.r8sp, self.r8_sites = {}, {}
            self.r8sp.update(self.strap_pad_bits[0])
            for tn, sites in self.strap_pad_sites.items():
                self.r8_sites.setdefault(tn, {}).update(sites)
            self.isp = dict(self.strap_pad_bits[1])
            self._drop_strapped_pipes()
        if self.ab.get("land_inner_strap_pads"):
            if not hasattr(self, "r8_sites"):
                self.r8sp, self.r8_sites = {}, {}
            self.inner_strap_sites(by_type)
        for tn, ps in sorted(by_type.items()):
            sigs = {}
            for p in ps:
                sigs[p] = self.type_signature(p)
            if self.ab.get("type_canon") and any(sigs[q][0] != sigs[ps[0]][0] for q in ps[1:]):
                self._canon_merge(tn, ps, sigs)
            groups = []                 # instances with identical contents share one module
            for p in ps:
                for g in groups:
                    if sigs[g[0]][0] == sigs[p][0]:
                        g.append(p)
                        break
                else:
                    groups.append([p])
            if len(groups) > 1:
                ref = groups[0][0]
                s0 = sigs[ref][0]
                bad = []
                for g in groups[1:]:
                    p = g[0]
                    s = sigs[p][0]
                    diff = [k for k in s0 if s0[k] != s[k]]
                    detail = ""
                    if "leaves" in diff:
                        a, b = set(s0["leaves"].items()), set(s["leaves"].items())
                        detail = f" leaves only-in-{ref} {sorted(a - b)[:2]} only-in-{p} {sorted(b - a)[:2]}"
                    elif "conns" in diff:
                        ks = [k for k in s0["conns"] if s0["conns"].get(k) != s["conns"].get(k)][:2]
                        detail = f" e.g. input {ks}"
                    elif "obus" in diff or "ibus" in diff or "ft" in diff:
                        kk = "obus" if "obus" in diff else "ibus" if "ibus" in diff else "ft"
                        a, b = set(s0[kk]), set(s[kk])
                        detail = f" {kk} only-in-{ref} {[x[0] for x in sorted(a - b)][:3]} only-in-{p} {[x[0] for x in sorted(b - a)][:3]}"
                    bad.append(f"{p} ({', '.join(diff)}{detail})")
                msg = (f"TYPE_SPLIT {tn}: {len(ps)} instances bind as {len(groups)} variants (as-built contents differ "
                       f"from {ref}): " + "; ".join(bad[:3]) + (f" ... {len(bad) - 3} more" if len(bad) > 3 else ""))
                self.type_splits.append(dict(type=tn, variants=[list(g) for g in groups], detail=bad))
                (self.errors if self.strict_types else self.findings).append(msg)
                for k, g in enumerate(groups[1:], 1):
                    vt = f"{tn}__v{k}"
                    self.types[vt] = dict(self.types[tn], module=f"{self.types[tn]['module']}_v{k}", split_of=tn)
                    for p in g:
                        self.parts[p] = dict(self.parts[p], type=vt)
                    split_more.append((vt, g, sigs))
                ps = groups[0]
                by_type[tn] = ps
            self._type_vals(tn, ps, sigs)
        for vt, g, sigs in split_more:
            by_type[vt] = g
            self._type_vals(vt, g, sigs)
        # generated module names must be unique and must not shadow a leaf master (a plan type named after its hard
        # macro, e.g. a PHY partition): such a type gets a wrapper name, recorded as a finding
        leafmods = {c.module for ci, c in enumerate(self.F.cells) if self.G.kind[ci] == "leaf"}
        used = defaultdict(list)
        for tn in sorted(by_type):
            used[self.types[tn]["module"]].append(tn)
        for m, tns in sorted(used.items()):
            for tn in tns:
                new = m
                if len(tns) > 1:
                    # keep '__' of a split variant (T__v1) distinct from a plan type named T_v1 (sv_id would merge them)
                    new = f"{m}__{re.sub(r'[^A-Za-z0-9_]', '_', tn)}"
                if new in leafmods:
                    new = f"{new}_part"
                if new != m:
                    self.findings.append(f"MODULE_RENAME {tn}: plan module {m} -> {new} "
                                         f"({'shared by ' + ','.join(tns) if len(tns) > 1 else 'name of a leaf master'})")
                    self.types[tn] = dict(self.types[tn], module=new)

    def _type_vals(self, tn, ps, sigs):
        s0 = sigs[ps[0]][0]
        if True:
            # per-instance values: parameters where they differ across the type's instances (or always for straps)
            keys = set()
            for p in ps:
                keys |= set(sigs[p][1])
            params = {}
            for k in sorted(keys, key=repr):
                vals = [sigs[p][1].get(k) for p in ps]
                if k[0] in ("strap", "r8pad") or len(set(vals)) > 1:
                    params[k] = vals
            self.tsig[tn] = s0
            self.tvals[tn] = {p: sigs[p][1] for p in ps}
            self.tparams[tn] = params

    # ------------------------------------------------------------------------------------------ RTL emission
    def wavefront_plan(self):
        if self.plan.get("reset", {}).get("release") != "wavefront":
            return None
        if not hasattr(self, "_wavefront_plan"):
            import schema
            self._wavefront_plan = schema.Plan(self.plan, self.plan_dir / "die_plan.json")
        return self._wavefront_plan

    def reg_hard(self):
        """REGISTERED-PIN HARD PARTITIONS (COORD 2026-10-25 11:31, PATH-QC-PHYB; tools/die_plan/hard_pinreg.py): a plan
        type marked hard whose single hard core declares `registered_pins` (+ its lib) is the bare macro, and the
        macro's registered boundary pins ARE the partition's boundary registers (standard hard-PHY practice).  Such a
        partition gets NO ot_dp_st station on its side of any crossing; the neighbour keeps its station.  Latency: the
        macro's pin register takes the station's place in the lane's 2 boundary stages (latency table unchanged; its
        cycle is inside the macro, so bind_verify's transport trace expects one stage less per registered end).
        Fails closed: the lib must show setup+hold on every input and clock->q on every output (hard_pinreg.check_lib),
        every as-built crossing pin must be in the lib, and the partition must hold nothing that needs a flop (the one
        hard-core leaf only; no ft station, forwarding hop, lane pad, landing pad, kept transport stage, reset spine
        landing or plan cell).  Data-driven, no names; a plan without the key binds byte-identically.
        -> {part: dict(type, core, module, libs)}"""
        if getattr(self, "_reg_hard", None) is not None:
            return self._reg_hard
        import hard_pinreg as HP
        types, errs = HP.registered_types(self.plan)
        if errs:
            raise BindError("registered_pins: " + "; ".join(errs[:5]))
        res = {}
        if not types:
            self._reg_hard = res
            return res
        F, G = self.F, self.G
        ptype = {pp["name"]: pp["type"] for pp in self.plan["partitions"]}
        for p in sorted(self.members):
            tn = ptype.get(p)
            if tn not in types:
                continue
            e = types[tn]
            m = self.members[p]
            if len(m) != 1 or G.kind[m[0]] != "leaf" or (e.get("module") and F.cells[m[0]].module != e["module"]):
                raise BindError(f"registered_pins {p} ({tn}): the partition must hold exactly the hard core "
                                f"{e.get('module')}, found {[(F.cells[c].path, G.kind[c]) for c in m][:5]}")
            ci = m[0]
            skip = {b["pin"] for b in e.get("bump_ports", [])}
            ports = {pn: (G.dirs[ci].get(pn), len(bits)) for pn, bits in F.cells[ci].ports.items()}
            libs = []
            for lb, f in HP.lib_views(e, (self.base, self.plan_dir)):
                if f is None:
                    raise BindError(f"registered_pins {p} ({tn}): lib {lb} not found")
                ee, s = HP.check_lib(f, F.cells[ci].module, ports, skip)
                if ee:
                    raise BindError(f"registered_pins {p} ({tn}): lib check FAIL: {'; '.join(ee[:4])}")
                libs.append(dict(lib=lb, **s))
            bad = []
            if self.ft_bus.get(p):
                bad.append(f"{len(self.ft_bus[p])} ft slot hop(s)")
            if self.intra_dly.get(p):
                bad.append(f"{len(self.intra_dly[p])} kept transport stage(s)")
            if any(self.cpart.get(k[0]) == p for k in getattr(self, "isp", {})):
                bad.append("INNER strap-count bank(s)")
            for L in self.out_bus.get(p, []):
                if L.get("plan") or any(it[0] != "leaf" for it in L["items"]):
                    bad.append(f"out bus {L['oname']} forwards / plan-cell driven")
            for L in self.in_bus.get(p, []):
                if L.get("spine") or lane_pad(L):
                    bad.append(f"in bus {L['iname']} {'reset spine landing' if L.get('spine') else 'lane pad'}")
            if bad:
                raise BindError(f"registered_pins {p} ({tn}): needs flops a bare macro does not have: {bad[:5]}")
            res[p] = dict(type=tn, core=e["inst"], module=F.cells[ci].module, libs=libs)
        self._reg_hard = res
        return res

    def bump_pins(self):
        """declared HARD-IP LINE SIDE (B2, PATH-QC-B12 10-25): a plan type's contents[] / hard_cores[] entry may list
        `bump_ports` [{pin, dir, width}] = pins of that hard core that leave the die (its bumps, e.g. a UCIe PHY's
        link_* / far_*).  The as-built die has no line side, so these pins are ABSENT from the as-built netlist; the
        binder connects each one to a partition port bump_<leaf>_<pin> and to a die-top port <partition>_<pin> (sv_id names) of the
        same direction (no register, no logic: the bump is the hard IP's own pin).  Data-driven, no names; a plan
        without the declaration binds byte-identically.  -> {part: [dict(ci, rel, pin, dir, width, pport, dport)]}"""
        if getattr(self, "_bumps", None) is not None:
            return self._bumps
        F = self.F
        res = {}
        for p in sorted(self.members):
            t = self.types[self.parts[p]["type"]]
            for e in t.get("contents", []) + t.get("hard_cores", []):
                if not e.get("bump_ports"):
                    continue
                cands = [ci for ci in self.members[p] if self.G.kind[ci] == "leaf" and
                         (not e.get("module") or F.cells[ci].module == e["module"])]
                named = [ci for ci in cands if e["inst"] in (self.rel_of(ci), "u_" + self.rel_of(ci), F.cells[ci].path)]
                pick = named or cands
                if len(pick) != 1:
                    raise BindError(f"bump_ports {p}/{e['inst']} ({e.get('module')}): expected one bound hard-core leaf, "
                                    f"found {len(pick)}")
                ci = pick[0]
                rel = self.rel_of(ci)
                for b in e["bump_ports"]:
                    pin, d, w = b["pin"], b["dir"], int(b["width"])
                    if d not in ("input", "output") or w < 1:
                        raise BindError(f"bump_ports {p}/{e['inst']}.{pin}: dir {d!r} / width {w} invalid")
                    if pin in F.cells[ci].ports:
                        raise BindError(f"bump_ports {p}/{e['inst']}.{pin}: an as-built pin of {F.cells[ci].path}; a "
                                        "declared bump (hard-IP line side) must be absent from the as-built netlist")
                    res.setdefault(p, []).append(dict(ci=ci, rel=rel, pin=pin, dir=d, width=w,
                                                      pport=short_id(f"bump_{rel}__{pin}", 90),
                                                      dport=short_id(f"{sv_id(p)}__{pin}", 120)))
        # Multiple receivers in one partition may expose the same line-side pin (e.g. two signal bump pads).
        # Keep every existing unique die-port name byte-identical; disambiguate only collisions by bound leaf.
        names = [b["dport"] for bs in res.values() for b in bs]
        collisions = {n for n in names if names.count(n) > 1}
        for p, bs in res.items():
            for b in bs:
                if b["dport"] in collisions:
                    b["dport"] = short_id(f"{sv_id(p)}__{b['rel']}__{b['pin']}", 120)
        names = [b["dport"] for bs in res.values() for b in bs]
        if len(names) != len(set(names)):
            raise BindError(f"bump_ports: die-top port names collide {sorted(n for n in names if names.count(n) > 1)[:5]}")
        self._bumps = res
        return res

    def _head_err(self, msg, exc=None):
        """BIND-ALL-ERRORS head (build_buses): a die-level plan input error.  Default: raise BindError (first error,
        unchanged).  Collect mode (strict / --all-gaps): record it as a bind error and let the head go on with the input
        treated as absent, so one run also reaches emit; the bind FAILs on it either way."""
        if not getattr(self, "collect_gaps", False):
            if exc is not None:
                raise BindError(msg) from exc
            raise BindError(msg)
        self.errors.append(msg)

    def _gap(self, msg):
        """An emission gap (plan/source mismatch).  Default: raise at the first one (unchanged).  With --all-gaps
        (opt-in, self.collect_gaps) record it, skip that one item and go on, so one strict bind lists every gap;
        the bound top is then not emitted (cmd_bind reports each gap as its own EMIT error)."""
        if getattr(self, "collect_gaps", False):
            self.__dict__.setdefault("emit_gaps", []).append(str(msg))
            return
        raise BindError(msg)

    def _emit_one(self, tn, ps, out, files):
        """_emit_one_type + BIND-STREAM-LAUNCH 11-24: a type whose emit and per-type passes end with no gap of its own gets its
        final stream record OUT/native_topology.d/<type>.json at once (bind_stream.py), so its kit can start before the bind ends.
        Runs in the forked emit worker too (a file write only, no Binder state); a record failure never fails the bind."""
        n0, g0 = len(files), len(getattr(self, "emit_gaps", None) or [])
        r = Binder._emit_one_type(self, tn, ps, out, files)     # unbound call: test doubles carry only _emit_one
        ctx = getattr(self, "_stream", None)
        if ctx and (ctx.get("hold_all") or tn in (ctx.get("pre_refused") or ())):
            ctx = None                       # BIND-STREAM-FINAL: an error known before the emit names this type (or none is owned)
        if ctx and len(files) > n0 and len(getattr(self, "emit_gaps", None) or []) == g0:
            try:
                import bind_stream
                bind_stream.write_type(ctx, tn, self.types[tn]["module"], len(ps), files[n0:], ctx.get("lib", []),
                                       list(getattr(self, "extra_lib", [])),
                                       # out is OUT/rtl here (_emit_body writes out/bind_cells.sv); was OUT/rtl/rtl/ (never hashed)
                                       Path(out) / "bind_cells.sv" if Path(out).name == "rtl" else Path(out) / "rtl" / "bind_cells.sv",
                                       instance_params=self.instance_params(tn, ps))
            except Exception as exc:          # report only: the type then waits for the bind end as before
                print(f"bind: WARN BIND_STREAM {tn}: no stream record ({type(exc).__name__}: {exc})", flush=True)
        return r

    def _emit_one_type(self, tn, ps, out, files):
        """_emit_type_files; BIND-ALL-ERRORS: with collect_gaps a refusal in ANY per-type pass (reset localization, port /
        bank / inst taps, groups, ...) is this type's gap and the other types go on; default: raised unchanged."""
        if not getattr(self, "collect_gaps", False):
            return self._emit_type_files(tn, ps, out, files)
        try:
            return self._emit_type_files(tn, ps, out, files)
        except BindError as exc:
            for msg in getattr(exc, "errors", None) or [str(exc)]:
                self._gap(msg if tn in msg else f"{tn}: {msg}")

    def _emit_type_files(self, tn, ps, out, files):
        """one bound type of emit(): emit_type + the per-type RTL passes; appends the files it wrote to `files`.  The serial loop and
        the forked workers of bind_emit_par.py both call exactly this (FABLE-PIPELINE-R1)."""
        t = self.types[tn]
        if getattr(self, "collect_gaps", False):
            try:
                txt, pnames = self.emit_type(tn, ps[0])
            except BindError as exc:          # --all-gaps: this type stops at its gap(s); the other types go on
                for m in getattr(exc, "errors", None) or [str(exc)]:
                    self._gap(m if tn in m else f"{tn}: {m}")
                return
        else:
            txt, pnames = self.emit_type(tn, ps[0])
        if getattr(self, "clock_landings", None):
            try:
                txt = self.clock_landings.type_rtl(tn, txt, base=t.get("split_of", tn))
            except ValueError as exc:
                # DIE-QC-69: name the type (the landing message may not); --all-gaps records it and goes on
                err = BindError(f"{tn}: {exc}")
                if not getattr(self, "collect_gaps", False):
                    raise err from exc
                for e in (getattr(exc, "errors", None) or [dict(error=str(exc))]):   # BIND-ALL-ERRORS: one gap per error
                    self._gap(BindError(f"{tn}: {e['error']}"))
                return
        reset_localization = t.get("reset", {}).get("consumer_localization")
        if reset_localization:
            import reset_consumers
            import reset_tree as RT
            tree = t.get("clock", {}).get("landing_contract", {}).get("collector_tree")
            if tree is None and self.wavefront_plan() is not None:
                tree = RT.for_type(self.wavefront_plan(), t.get("split_of", tn))
            try:
                txt, receipt = reset_consumers.localize(
                    txt, reset_localization, tree, getattr(self, "_reset_consumer_roles", {}).get(tn, {}))
            except reset_consumers.ResetConsumerError as exc:
                raise BindError(f"control reset localization {tn}: {exc}") from exc
            self.__dict__.setdefault("_reset_consumer_changes", {})[tn] = receipt
        self.pnames[tn] = pnames
        f = out / f"{t['module']}.sv"
        f.write_text(txt)
        import native_istations
        native_istations.materialize(self, tn, f)
        try:        # STATION-RELAY 12-25: relay_depth rows on a native station (it exists only now)
            native_istations.apply_relay_rows(self, tn, f, sv_id)
        except ValueError as exc:
            raise BindError(str(exc)) from exc
        # FABLE-PD-QCC-0740: a plan hard-core param_wrap row must equal the instance this bind just emitted (module + params)
        import hard_core_param
        # QC-START 12-24: under OT_BIND_PARAM_STRICT=1 a failed param hook already stopped the bind with one PARAM_HOOK_PENDING line
        # naming its cause; every param_wrap row would then differ only because the parameters sit at module defaults.
        Binder._param_wrap_check(self, tn, f, t)
        for _m in hard_core_param.check_names(tn, t.get("hard_cores")):
            self.errors.append(f"HARD_CORE_PARAM_WRAP {_m}")
        # KV-HG-V3 12-16 (issue #129): a bound instance of a module with a g_param_mismatch guard must carry the values its
        # hardened cores were built at; name it here, not as a missing-module yosys error late in gen_lint.  OT_CORE_CONST_CHECK=0 off.
        if os.environ.get("OT_CORE_CONST_CHECK", "1") != "0" and getattr(self, "base", None):
            import core_const_check
            _found, _skip = core_const_check.check_for_bind(self.base, f.read_text(), f"type {tn} ")
            for _m in _found:
                self.errors.append(f"CORE_CONST_MISMATCH {_m}")
            if _skip and not getattr(self, "_core_const_skip_noted", False):
                self._core_const_skip_noted = True
                print(f"bind: WARNING {_skip}", flush=True)
        # KV-98 11-12 (COORD): port_relays apply AFTER station materialization so a relay can name a native u_ist_* flop
        # (the kit_istations stations only exist in the file once materialize has run).
        port_relays = t.get("reset", {}).get("port_relays")
        if port_relays:
            # KV-TYPES-5 11-08 (COORD 10:0x kv3_phy@7R): opt-in synchronous reset relays from the delivered reset
            # to far face registers of a native hard wrapper (tools/die_plan/reset_port_relays.py)
            import reset_port_relays
            try:
                txt2, receipt = reset_port_relays.apply(f.read_text(), port_relays)
            except reset_port_relays.PortRelayError as exc:
                raise BindError(f"reset port relays {tn}: {exc}") from exc
            f.write_text(txt2)
            self.__dict__.setdefault("_reset_port_relays", {})[tn] = receipt
        bank_taps = t.get("reset", {}).get("bank_taps")
        if bank_taps:
            # CBC-RULES-1119 (r713 rule 4): banks to the nearest equal-depth reset-tree tap (reset_port_relays.apply_bank_taps)
            import reset_port_relays
            try:
                txt2, receipt = reset_port_relays.apply_bank_taps(f.read_text(), bank_taps)
            except reset_port_relays.PortRelayError as exc:
                raise BindError(f"reset bank taps {tn}: {exc}") from exc
            f.write_text(txt2)
            self.__dict__.setdefault("_reset_bank_taps", {})[tn] = receipt
        inst_taps = t.get("reset", {}).get("inst_taps")
        if inst_taps:
            # RESET-RELAY-GEN-1530: any instance reset port to the equal-depth tap nearest its placed sinks (reset_leg_plan.py)
            import reset_port_relays
            try:
                txt2, receipt = reset_port_relays.apply_inst_taps(f.read_text(), inst_taps)
            except reset_port_relays.PortRelayError as exc:
                raise BindError(f"reset inst taps {tn}: {exc}") from exc
            f.write_text(txt2)
            self.__dict__.setdefault("_reset_inst_taps", {})[tn] = receipt
        lane_trees = t.get("reset", {}).get("lane_trees")
        if lane_trees:
            # KV-RESET 12-06: equal-depth relay tree on a lane-delivered reset net (lane_reset_tree.py; apply_lane_trees)
            import reset_port_relays
            try:
                txt2, receipt = reset_port_relays.apply_lane_trees(f.read_text(), lane_trees)
            except reset_port_relays.PortRelayError as exc:
                raise BindError(f"reset lane trees {tn}: {exc}") from exc
            f.write_text(txt2)
            self.__dict__.setdefault("_reset_lane_trees", {})[tn] = receipt
        timebase_trees = t.get("timebase_trees")
        if timebase_trees:
            # KV-RESET 12-06: forwarded-timebase tree (li_tb; ot_li_tb_root + ot_li_tb_relay stages only; timebase_tree.py)
            import timebase_tree
            try:
                txt2, receipt = timebase_tree.apply(f.read_text(), timebase_trees)
                proof = timebase_tree.prove(txt2, timebase_trees)
                if not proof["ok"]:
                    raise timebase_tree.TimebaseError("; ".join(proof["errors"][:3]))
            except timebase_tree.TimebaseError as exc:
                raise BindError(f"timebase trees {tn}: {exc}") from exc
            f.write_text(txt2)
            self.__dict__.setdefault("_timebase_trees", {})[tn] = receipt
        import bound_groups
        try:
            files.extend(bound_groups.materialize(self, tn, f))
        except (bound_groups.BoundGroupError, ValueError) as exc:
            raise BindError(str(exc)) from exc
        import hbm_spb_native
        try:
            files.extend(hbm_spb_native.materialize(self, tn, f))
        except (ValueError, KeyError, OSError) as exc:
            raise BindError(f"HBM SPB native {tn}: {exc}") from exc
        if tn in getattr(self, "_emitted_reset_trees", {}):
            import bound_reset_contract as BRC
            prov_file = out.parent / "provenance_bind.json"
            prov = json.loads(prov_file.read_text()) if prov_file.is_file() else None
            BRC.emitted(f, tn, self._emitted_reset_trees[tn], provenance=prov)
        # su_l0 12-25: a requested core_input_lockup that is not in the finished RTL, bit by bit, is an error (it was rc 0)
        import core_input_lockup_rtl
        lockup_errors = core_input_lockup_rtl.audit(self.plan, tn, f, t.get("hard_cores"))
        if lockup_errors:
            self.errors.extend(lockup_errors)
        files.append(f)

    def emit(self, out):
        """EMIT-HEARTBEAT-1123: _emit_body with a progress heartbeat (EmitBeat); the beat thread always stops"""
        sel = only_types_select(self.by_type, self.types)
        beat = EmitBeat(len(sel) if sel is not None else len(self.by_type))
        beat.beat(force=True)
        try:
            return self._emit_body(out, beat)
        finally:
            beat.stop()
            beat.phase = "done"
            beat.beat(force=True)

    def _emit_body(self, out, beat):
        import time as _time
        _t0 = _time.time()
        out = Path(out) / "rtl"            # generated RTL only; rewritten from scratch on every bind
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        cells = CELLS
        P = self.wavefront_plan()
        if P is not None:
            import gen_rtl
            import reset_tree as RT
            # Use the same control-only reset cells as physical kits, not another
            # synchronizer implementation. Datapath registers remain reset-less.
            cells += "\n" + wavefront_cells_text(driver=RT.relay_driver_any(P),
                                                 lockup=(P.reset.get("relay_lockup") or {}).get("form") or False,
                                                 root_nl=any((t.get("reset") or {}).get("root_entry_negedge") for t in P.types.values()))
            _wf_prewarm(P)
            _tw = _time.time()
            W = RT.wf_plan(P)
            print(f"bind: EMIT-HEAD wavefront reset plan {_time.time() - _tw:.1f} s", flush=True)
            if only_types_select(self.by_type, self.types) is None:          # a bind of some types does not build the die START
                late = start_settle_errors(self.plan, getattr(self, "_clock_landing_table", None), W["max_release"])
                if late:
                    self.errors.extend(late)
            missing = set(W["parts"]) - set(self.members)
            if missing:
                raise BindError(f"wavefront reset carriers lack bound partitions: {sorted(missing)[:10]}")
            (out.parent / "bind_reset.json").write_text(json.dumps(W, indent=1))   # NOT stamped: tests and readers compare it to wf_plan() exactly; bind_report.json names the plan
        if (((self.plan.get("clock") or {}).get("ft_hop_lockup") or (self.plan.get("clock") or {}).get("core_input_lockup"))
                or any(r.get("lockup") for t_ in (self.plan.get("partition_types") or {}).values()
                       for r in t_.get("relay_depth") or [])) \
                and "module ot_dp_lk " not in cells:
            cells += "\n" + ft_hop_lockup_cell()
        if self.ab.get(TS.KEY) is not None and f"module {TS.KEEP_MODULE} " not in cells:
            cells += "\n" + TS.KEEP_CELL                  # tail copies must survive opt_merge
        if self.ab.get(TS.KEY) is not None:
            try:
                TS.solo_types(TS.config(self.ab), self.types)
            except ValueError as exc:
                raise BindError(str(exc)) from exc
        lis_cfg = self._lis_config()
        if lis_cfg is not None:
            if not any(IS.selected(lis_cfg, tn) for tn in self.by_type):
                raise BindError(f"{IS.KEY}: types {[x.pattern for x in lis_cfg['types']]} match no bound type")
            if f"module {TS.KEEP_MODULE} " not in cells:
                cells += "\n" + TS.KEEP_CELL              # intra stations: keep stage regs (same cell as the tail split)
        if any(t.get("leaf_input_copies") for t in self.types.values()) and f"module {TS.KEEP_MODULE} " not in cells:
            cells += "\n" + TS.KEEP_CELL              # leaf_input_copies: the copies must survive opt_merge
        if getattr(self, "pc", None) is not None and self.pc.efs_cfg is not None and f"module {TS.KEEP_MODULE} " not in cells:
            cells += "\n" + TS.KEEP_CELL                  # EFAULT-STAGE: eq station regs (bind_efault_stage.py)
        import gen_rtl
        if any(t.get("reset_replicate") for t in (self.plan.get("partition_types") or {}).values()) \
                and "module ot_dp_rrelay " not in cells:      # S81-COLGEN-1: the kept 1-bit copy cell
            cells += "\n" + wavefront_cells_text_only(["ot_dp_rrelay"])
        import reset_replicate as RRP
        if RRP.uses_rtail(self.plan) and f"module {RRP.TAIL} " not in cells:
            cells += "\n" + RRP.TAIL_CELL                # KV-D23-REACH: reset spine relay copies (rsync form rows only)
        if (gen_rtl.uses_hold_hb4(self.plan) or core_input_uses_pad(self.plan)) and "module ot_dp_hd " not in cells:
            cells += "\n" + gen_rtl.HOLD_CELLS     # HOLDFORM-1 hold pads / latch_except_hb4 (absent = byte-identical cell file)
        cells = optional_gen_cells(self.plan, cells)  # ENTRY-FALL-BIND 11-24: the opt-in cells gen_rtl writes into ot_dp_cells.sv
        _fresh_write_text(out / "bind_cells.sv", cells)
        files = [out / "bind_cells.sv"]
        self._native_glue = None
        if self.ab.get("native_glue_types"):
            import bind_native_glue
            try:
                self._native_glue = bind_native_glue.NativeGlue(out / "native_glue", self.ab["native_glue_types"])
            except bind_native_glue.NativeGlueError as exc:
                raise BindError(str(exc)) from exc
        self.pnames = {}
        self.io_used = {}
        self.parent_id_ports = {}
        self.parent_id_values = {}
        # Fork independent types, then replay their state changes in sorted type order.
        # Scoped probes and explicit local serial diagnostics can still use the serial loop.
        import bind_emit_par
        _par = False
        emit_set = self.by_type
        only = only_types_select(self.by_type, self.types)
        if only is not None:
            emit_set = {tn: self.by_type[tn] for tn in only}
            self.probe_only = dict(requested=sorted(only_types_requested()), emitted=sorted(only),
                                   skipped=len(self.by_type) - len(only), of=len(self.by_type))
            print(f"bind: PROBE-ONLY (OT_BIND_ONLY_TYPES) emits {len(only)} of {len(self.by_type)} types: {sorted(only)}; "
                  f"scoped top probe_top/ (their instances only; OT_BIND_PROBE_TOP=0: none); this OUT is a probe, never a die bind", flush=True)
        self._emit_set = emit_set
        if getattr(self, "collect_gaps", False):
            self.__dict__.setdefault("emit_gaps", [])  # Workers append to a shared baseline in type order.
        print(f"bind: EMIT-HEAD {_time.time() - _t0:.1f} s before the types", flush=True)
        full_die = only is None and len(emit_set) > 1
        managed_full = full_die and os.environ.get("OT_HEAVY_PRIO") in ("die", "plan")
        require_parallel = full_die and (managed_full or (getattr(self, "strict_types", False)
                                                          and not bind_emit_par.serial_override()))
        emit_jobs = min(len(emit_set), bind_emit_par.jobs(scoped=only is not None, bounded=managed_full))
        if require_parallel and emit_jobs < 2:
            raise BindError("BIND_PARALLEL_REQUIRED: whole-die emit has fewer than two workers; "
                            "increase the fleet CPU/memory lease or remove the one-worker override")
        if emit_jobs > 1:
            try:
                bind_emit_par.run(self, out, files, emit_jobs, beat=beat)
                _par = True
            except bind_emit_par.ParUnsafe as exc:
                if require_parallel:
                    raise BindError(f"BIND_PARALLEL_REQUIRED: unsafe parallel merge; {exc}") from exc
                print(f"bind: emit parallel fell back to serial: {exc}", flush=True)
        if not _par:
            beat.done = 0
            beat.phase = "types serial"
            beat.start()
            for tn, ps in sorted(emit_set.items()):
                beat.phase = f"types serial, {tn}"
                self._emit_one(tn, ps, out, files)
                beat.done += 1
        beat.done, beat.phase = len(emit_set), "bound top"
        print(f"bind: EMIT-TYPES done at {_time.time() - _t0:.1f} s", flush=True)
        beat.start()
        if getattr(self, "_bound_core_resets", None):
            (out.parent / "bind_core_resets.json").write_text(
                json.dumps(dict(schema="opentallas.bind_core_resets.v1", types=self._bound_core_resets), indent=1) + "\n")
        if getattr(self, "_reset_consumer_changes", None):
            (out.parent / "bind_reset_consumers.json").write_text(
                json.dumps(self._reset_consumer_changes, indent=1) + "\n")
        if P is not None:
            # KV-RSTREACH 11-24: bind_reset.json core_resets are planned from the plan alone; check each
            # against the driver of that pin in the emitted type RTL (wavefront tap vs reset spine); a check
            # failure never fails the bind and leaves bind_reset.json as planned.
            import bind_reset_core_class
            try:
                texts = {}
                for tn in self.by_type:
                    tf = out / f"{self.types[tn]['module']}.sv"
                    if tf.is_file():
                        texts[tn] = tf.read_text(errors="replace")
                W0 = json.loads((out.parent / "bind_reset.json").read_text())
                # scoped / probe-only binds emit a subset: judge only the emitted types, name the rest
                R = bind_reset_core_class.check(
                    dict(W0, types={k: v for k, v in W0.get("types", {}).items() if k in texts}),
                    texts, getattr(self, "_bound_core_resets", {}))
                R["not_emitted"] = sorted(k for k, v in W0.get("types", {}).items()
                                          if v.get("core_resets") and k not in texts)
                _write_gate_json(out.parent / "bind_reset_core_class.json", R)
                print(f"BIND-RESET-CORE-CLASS mismatches={R['mismatches']} by_class={R['by_class']}")
                # COORD ruling 11-24: publish spine-driven core resets as spine consumers in bind_reset.json (what the
                # RTL does).  OT_BIND_RESET_SPINE_CLASS=0 keeps the plan-only contract (report only).
                if os.environ.get("OT_BIND_RESET_SPINE_CLASS", "1") != "0":
                    moved = bind_reset_core_class.apply_spine(W0, R, texts)
                    if moved:
                        (out.parent / "bind_reset.json").write_text(json.dumps(W0, indent=1))
                    print(f"BIND-RESET-CORE-CLASS published {moved} core reset(s) as spine consumers in bind_reset.json")
            except Exception as exc:  # noqa: BLE001 - report-only
                print(f"BIND-RESET-CORE-CLASS report-only not written: {type(exc).__name__}: {exc}")
        if self._native_glue is not None:
            files.extend(self._native_glue.files)
        if getattr(self, "emit_gaps", None):
            return files                          # --all-gaps: gaps recorded; no bound top from an incomplete type set
        # Validate the selected monitor depths before a probe without a top can return.
        if getattr(self, "pc", None) is not None and self.pc.efs_cfg is not None:
            import bind_efault_stage as ES
            try:
                ES.verify_fixed_depths(self.pc.efs_cfg, self.pc.efs_rec, only)
            except ValueError as exc:
                raise BindError(str(exc)) from exc
        scope = None
        if getattr(self, "probe_only", None):
            if os.environ.get("OT_BIND_PROBE_TOP", "1") == "0":
                return files                      # PROBE-ONLY-1123: no bound top from a type subset
            # SCOPED-TOP (BIND-SPEED-1124 #4, COORD 11-24: a --types bind wrote no strap manifest, so its kits died at gen): the
            # same top + strap / tie sidecars as a full bind, over the instances of the emitted types only.  The top goes to
            # OUT/probe_top/ (never rtl/: the whole-die checks key on rtl/*_bound_top.sv) and is never a die netlist.
            scope = {p for tn in self._emit_set for p in self.by_type[tn]}
            out_top = out.parent / "probe_top"
            out_top.mkdir(parents=True, exist_ok=True)
            f = out_top / f"{sv_id(self.plan['die']['name'])}_bound_top.sv"
        else:
            f = out / f"{sv_id(self.plan['die']['name'])}_bound_top.sv"
        self._top_scope = scope
        top_text = self.emit_top()
        if getattr(self, "clock_landings", None):
            self.clock_landings.top_scope = scope
            try:
                top_text = self.clock_landings.top_rtl(top_text, {tn:t["module"] for tn,t in self.types.items()})
            except ValueError as exc:
                if not (getattr(self, "collect_gaps", False) and getattr(exc, "errors", None)):
                    raise BindError(str(exc)) from exc
                for e in exc.errors:          # BIND-ALL-ERRORS: every bound-top landing error; no top from them
                    self._gap(f"TOP {e['error']}")
                return files
            (out.parent / "bind_clock_landings.json").write_text(
                json.dumps(self.clock_landings.manifest(), indent=1) + "\n")
        f.write_text(top_text)
        if scope is None:
            files.append(f)
        else:
            self.probe_only["scoped_top"] = dict(path=f"probe_top/{f.name}", instances=len(scope))
        if P is not None:
            self.write_wavefront_open_pads(P, f, top_text)
        import spare_ft
        try:
            slots = getattr(self, "spare_ft", {})
            if scope is not None:
                slots = {pn: sp for pn, sp in slots.items() if pn in scope}
            masters = {pn: self.types[self.parts[pn]["type"]]["module"] for pn in slots}
            self.spare_ft_ties = spare_ft.write_pads(slots, f, top_text, sv_id, masters)
        except ValueError as exc:
            raise BindError(str(exc)) from exc
        if P is not None and self._por_spec() and scope is None:      # the die reset pad gate is whole-die
            # PATH-KV-POR 10-25: fail-closed die reset pad gate on the emitted RTL (por_gate.py G1-G4)
            import por_gate
            rec = dict(rebinds=self.por_rebinds, analog=self.por_analog)
            _write_gate_json(out.parent / "bind_por.json", rec)
            g = por_gate.check(P, out, rec)
            _write_gate_json(out.parent / "bind_por_gate.json", g)
            if g["verdict"] != "PASS":
                raise BindError("die reset pad gate (por_gate.py): " + "; ".join(g["errors"][:6]))
        man = dict(schema="opentallas.parent_id_straps.v1", types=self.parent_id_ports,
                   instances=self.parent_id_values, added_data_cycles=0)
        cl = getattr(self, "clock_landings", None)
        cexp = cl.strap_expected() if cl is not None and getattr(cl, "strap", None) else {}
        if scope is not None:                 # SCOPED-TOP: the expected count-strap values of the instances in this top
            cexp = {q: v for q, v in cexp.items() if _in_scope(q, scope)}
        if cexp:
            # MESO-STRAP-1 (OWNER 12.15a): count straps strap_ca_* join the parent strap manifest (same 1.8 rules)
            man = json.loads(json.dumps(man))
            decl = cl.strap_declarations({tn: self.types[tn].get("split_of", tn) for tn in self.types})
            for tn, ports in decl.items():
                man["types"].setdefault(tn, {}).update({sp: dict(width=w, kind="count_strap") for sp, w in ports.items()})
            for q, ports in cexp.items():
                man["instances"].setdefault(q, {}).update({sp: dict(width=w, value=v, kind="count_strap")
                                                           for sp, (w, v) in ports.items()})
        r8v = getattr(self, "r8pad_values", {})
        if r8v:
            # OWNER 10-28 R8 pad-count straps strap_r8pad_* join the parent strap manifest (same tie rules)
            man = json.loads(json.dumps(man))
            for tn, ports in self.__dict__.get("r8pad_ports", {}).items():
                if ports:
                    man["types"].setdefault(tn, {}).update(ports)
            for q, ports in r8v.items():
                man["instances"].setdefault(q, {}).update({sp: dict(width=w, value=v, kind="r8pad_strap")
                                                           for sp, (w, v) in ports.items()})
        import landing_tie_children as LTC
        try:
            monitor_use = LTC.instance_use(self.plan)
            if scope is not None:
                monitor_use = {q: v for q, v in monitor_use.items() if _in_scope(q, scope)}
        except ValueError as exc:
            raise BindError(str(exc)) from exc
        if monitor_use:
            man = LTC.with_use_manifest(man, self.types, monitor_use)
        if any(man["types"].values()):
            _write_gate_json(out.parent / "bind_parent_id_straps.json", man)
        # tie-off audit (OWNER 10-25 option B): a literal on a partition pin is legal ONLY on a declared ID strap;
        # each strap bit then gets its own TIEHI/TIELO next to the pin (die_constant_cells.tcl; strap_ties_check.tcl)
        import straps as STR
        aud = STR.audit_top_ties(f.read_text(), man, {self.types[tn]["module"]: tn for tn in self.types},
                                 landing_ties=LTC.landing_ties(self.types), spare_ft_ties=self.spare_ft_ties)
        _write_gate_json(out.parent / "bind_tie_audit.json", aud)
        if aud["verdict"] != "PASS":
            raise BindError(f"tie-off audit: {aud['reason']}")
        rows = aud["rows"]
        if monitor_use:
            expected = {re.sub(r"[^A-Za-z0-9_]", "_", q): v for q, v in monitor_use.items()}
            monitor_aud = STR.audit_count_strap_values(f.read_text(), expected, prefix=LTC.MONITOR_USE_PREFIX)
            _write_gate_json(out.parent / "bind_monitor_use_audit.json", monitor_aud)
            if monitor_aud["verdict"] != "PASS":
                raise BindError(f"monitor use strap audit: {monitor_aud['reason']}")
        if cexp:
            # count-strap VALUE audit (COORD addition, 12.14a: extends this audit): literal == bind value, every pin
            # FLOW-STRIPBODY-R2 11-22: the top names instances by sv_id (s_7N_C__strip_S -> s_7N_C_strip_S)
            cva = STR.audit_count_strap_values(f.read_text(), {sv_id(q): v for q, v in cexp.items()})
            _write_gate_json(out.parent / "bind_count_strap_audit.json", cva)
            if cva["verdict"] != "PASS":
                raise BindError(f"count-strap tie-value audit (G0 ERROR): {cva['reason']}")
            # the netlist tie check takes count-strap values from the bind, not from the literals it just checked
            rows = [r for r in rows if not STR.COUNT_STRAP_RE.match(r[1])] + \
                STR.count_strap_rows({re.sub(r"[^A-Za-z0-9_]", "_", q): v for q, v in cexp.items()})
        if r8v:
            # R8 pad-count strap VALUE audit (G0 ERROR): every strap_r8pad_* pin tied to exactly its bind count
            rva = STR.audit_count_strap_values(f.read_text(), r8v, prefix="strap_r8pad_")
            _write_gate_json(out.parent / "bind_r8pad_strap_audit.json", rva)
            if rva["verdict"] != "PASS":
                raise BindError(f"R8 pad-strap tie-value audit (G0 ERROR): {rva['reason']}")
            rows = [r for r in rows if not r[1].startswith("strap_r8pad_")] + STR.count_strap_rows(r8v)
        if self.ab.get(TS.KEY) is not None:
            # KV-PAD-TAIL-SPLIT record: per type the split pads, tail copies and extra flops (= sum (copies - 1) x K)
            (out.parent / "bind_pad_tail_split.json").write_text(json.dumps(dict(
                schema="opentallas.die_plan.bind_pad_tail_split.v1", option=self.ab[TS.KEY],
                types=dict(sorted(getattr(self, "_pad_tail_split", {}).items()))), indent=1) + "\n")
        if self.ab.get(IS.KEY) is not None:
            # LAND-INTRA-STATIONS receipt: per type the stationed nets, cells, flops and the pre-GPL site rows
            (out.parent / "bind_intra_stations.json").write_text(json.dumps(dict(
                schema="opentallas.die_plan.bind_intra_stations.v1", option=self.ab[IS.KEY],
                types=dict(sorted(getattr(self, "_intra_stations", {}).items()))), indent=1) + "\n")
        if getattr(self, "pc", None) is not None and self.pc.efs_cfg is not None:
            # EFAULT-STAGE receipt: per bound type and staged ot_dp_efault cell the depth, AGE, chains and pre-GPL site rows
            (out.parent / "bind_efault_stage.json").write_text(json.dumps(dict(
                schema="opentallas.die_plan.bind_efault_stage.v1", option=self.ab["efault_stage"],
                types=dict(sorted(self.pc.efs_rec.items()))), indent=1) + "\n")
        if rows:
            (out.parent / "strap_ties_check.tcl").write_text(STR.tie_check_tcl(rows))
        self._open_clock_pin_gate(files)
        return files

    def _open_clock_pin_gate(self, files):
        """OPEN-CLOCK-PIN (open_clock_pins.py): no emitted instance of a plan view may leave a clock input open."""
        import open_clock_pins as OCP
        pins, missing = OCP.view_clock_pins(self.plan, self.base)
        if self.ab.get("core_splits"):
            import bind_core_split
            hidden = bind_core_split.view_hidden(self.ab["core_splits"])
            pins = {m: p - set(hidden.get(m, ())) for m, p in pins.items()}
        errors = [e for f in files for e in OCP.check_rtl(Path(f).read_text(), pins, missing)]
        if not errors:
            return
        if getattr(self, "collect_gaps", False):
            for e in errors:
                self._gap(e)
            return
        raise BindError(f"{len(errors)} open macro clock pin instance(s): " + "; ".join(errors[:5]))

    def _pname(self, k):
        if k[0] == "param":
            return short_id(f"P_{k[1]}__{k[2]}", 80)
        return short_id(f"S_{k[1]}__{k[2]}", 80)

    def input_link_depths(self, ci, pn, tn, record=False):
        # Use the same per-bit pipe depths for the rider integrity check and emission.
        F = self.F
        c = F.cells[ci]
        r = self.rel_of(ci)
        width = len(c.ports[pn])
        lpd = core_link_pipe_bits(self.plan, tn, c.module, pn, width) \
            if core_link_pipe(self.plan, tn, c.module, pn) else None
        rdm = relay_depth_map(self.plan, tn)
        rds = relay_depth_sink_map(self.plan, tn).get((sv_id(r), pn), [])
        rdo = [0] * width               # S81-COLGEN-3: bits whose depth comes from relay_depth (instance-level)
        if (self.plan.get("clock") or {}).get("core_link_pipe", {}).get("sources") or rdm or rds:
            sd = []
            for i_ in range(width):
                dd_ = self.sinks[(ci, pn, i_)]
                x_ = core_link_src_depth(self.plan, tn, F.cells[dd_[1]].module, dd_[2], dd_[3]) \
                    if dd_[0] == "int" else 0
                y_ = rdm.get((sv_id(self.rel_of(dd_[1])), dd_[2]), 0) if dd_[0] == "int" else 0
                if record and x_ and y_:
                    self._et_err(f"relay_depth {tn}: {self.rel_of(dd_[1])}.{dd_[2]} also has a core_link_pipe source depth")
                z_ = next((d_ for d_, l_, h_ in rds if i_ >= l_ and (h_ is None or i_ <= h_)), 0)
                if record and z_ and (x_ or y_):
                    self._et_err(f"relay_depth {tn}: sink {r}.{pn}[{i_}] also has a source-level pipe")
                if record and z_:
                    self.__dict__.setdefault("_rd_used", set()).add((tn, sv_id(r), pn))
                sd.append(x_ or y_ or z_)
                rdo[i_] = 1 if (y_ or z_) else 0
                if record and y_:
                    self.__dict__.setdefault("_rd_used", set()).add((tn, sv_id(self.rel_of(dd_[1])), dd_[2]))
            if any(sd):
                lpd = lpd or [0] * width
                for i_, x_ in enumerate(sd):
                    if record and x_ and lpd[i_]:
                        self._et_err(f"core_link_pipe {tn}/{c.module}.{pn}[{i_}]: port-level and source-level "
                                        "pipe on the same sink")
                    lpd[i_] = lpd[i_] or x_
        return lpd, rdo

    def _lob_annotate(self):
        """LAND-INTRA-STATIONS out-bus nets ("bus:<o>"): the D bound stations before u_bout_<o> are SOURCE cycles of
        the lane leaving that bus (like native internal stations): lane_pad() must not land them again at the receiver
        and the bound stage count carries them.  The plan must price them (lane fixed_cycles and latency row): a lane
        whose table is too short for 2 + ft + landing + source stations is a LAND_INTRA_LATENCY error."""
        cfg = self._lis_config()
        if cfg is None or not cfg["bus_depth"]:
            return
        lanes = {x["id"]: x for x in self.plan.get("lanes", [])}
        for part, pr in self.parts.items():
            if not IS.selected(cfg, pr.get("type", "")):
                continue
            for L in self.out_bus.get(part, []):
                D = cfg["bus_depth"].get(L.get("oname"))
                if not D or not L.get("lane") or L.get("spine"):
                    continue
                have = int(L.get("internal_source_cycles", 0)) + int(L.get("internal_kit_source_cycles", 0))
                base = 2 + sum(h["stations"] for h in L.get("ft", [])) + int(L.get("clock_landing_cycles", 0)) + have
                fixed = int(lanes.get(L["lane"], {}).get("fixed_cycles", 0))
                if int(L.get("cycles", 0)) < base + D or fixed < have + D:
                    self.errors.append(f"LAND_INTRA_LATENCY {L['lane']}: {part}.{L['oname']} carries {D} bound out-bus "
                                       f"station(s) but the plan prices cycles {L.get('cycles')} (need >= {base}+{D}) "
                                       f"fixed_cycles {fixed} (need >= {have}+{D}): add them to the lane")
                    continue
                L["internal_source_cycles"] = int(L.get("internal_source_cycles", 0)) + D

    def _wire_leaf(self, module):
        """BIN-COPY: {(out port, bit): (in port, bit)} of a declared pure-wiring leaf module, proven from its RTL
        (bind_wire_leaf); BindError when it is not pure wiring"""
        cache = self.__dict__.setdefault("_wire_leaf_maps", {})
        if module not in cache:
            import bind_wire_leaf as WL
            if "_wire_leaf_index" not in self.__dict__:
                self._wire_leaf_index = E.module_index(self.ab.get("rtl_roots", ["rtl"]), self.ab.get("files", []), self.base)
            try:
                cache[module] = WL.leaf_map(self.ab, self.base, module, self._wire_leaf_index)
            except ValueError as exc:
                raise BindError(f"land_pad_tail_split wire_leaves: {exc}") from exc
        return cache[module]

    def declare_bin_copy(self, tn, p, ci, pn, i, wl, op, ob, ip, ib):
        """BIN-COPY record (bind_bin_copies.json, read by bind_verify): sink leaf ci pin pn[i] no longer reads output
        op[ob] of the pure-wiring leaf wl but a copy of the in-boundary flop that feeds wl's input ip[ib]; for EVERY die
        instance of type tn (emit_type writes the module once), keyed by as-built path like the core-input pipe."""
        r, rw = self.rel_of(ci), self.rel_of(wl)
        rec = self.__dict__.setdefault("bin_copy_sinks", {})
        for q in (getattr(self, "by_type", {}) or {}).get(tn) or [p]:
            hit = [cq for cq in self.members[q] if self.rel_of(cq) == r]
            hw = [cq for cq in self.members[q] if self.rel_of(cq) == rw]
            if len(hit) != 1 or len(hw) != 1:
                raise BindError(f"land_pad_tail_split bin copy {tn}: leaves {r} / {rw} found {len(hit)}x / {len(hw)}x in "
                                f"partition {q} (type members must match its first partition {p})")
            wp = self.F.cells[hw[0]].path
            rec[f"{self.F.cells[hit[0]].path}.{pn}[{i}]"] = dict(through=f"{wp}.{op}[{ob}]", leaf_in=f"{wp}.{ip}[{ib}]",
                                                              module=self.F.cells[hw[0]].module)

    def _lis_config(self):
        """asbuilt.land_intra_stations, checked once (bind_intra_stations.config); None when absent"""
        if self.ab.get(IS.KEY) is None:
            return None
        if "_lis_cfg" not in self.__dict__:
            try:
                self._lis_cfg = IS.config(self.ab, self.base)
            except ValueError as exc:
                raise BindError(str(exc)) from exc
        return self._lis_cfg

    def _et_err(self, msg):
        """BIND-ALL-ERRORS: an emit_type refusal.  Default (no collect): raised unchanged.  Collecting (collect_gaps): recorded
        for this type; the caller skips that one item (bit / station / bus) and goes on, so one bind lists every refusal."""
        errs = getattr(self, "_et_errs", None)
        if errs is None:
            raise BindError(msg)
        errs.append(str(msg))

    def emit_type(self, tn, p):
        native = getattr(self, "_native_glue", None)
        if native is None:
            return Binder._emit_type_with_gaps(self, tn, p)
        import bind_native_glue
        try:
            with native.batch():
                return Binder._emit_type_with_gaps(self, tn, p)
        except bind_native_glue.NativeGlueError as exc:
            raise BindError(str(exc)) from exc

    def _emit_type_with_gaps(self, tn, p):
        """_emit_type; BIND-ALL-ERRORS: with collect_gaps every in-loop refusal of this type is collected and raised together
        as BindErrors (one gap each); an exception after collected errors is added as the last entry.  Default: unchanged."""
        if not getattr(self, "collect_gaps", False):
            return self._emit_type(tn, p)
        errs = self._et_errs = []
        try:
            out = self._emit_type(tn, p)
        except Exception as exc:
            if not errs:
                raise
            why = str(exc) if isinstance(exc, BindError) else f"{type(exc).__name__}: {exc}"
            raise BindErrors(errs + [f"{tn}: after {len(errs)} collected error(s): {why}"]) from exc
        finally:
            del self._et_errs
        if errs:
            raise BindErrors(errs)
        return out

    def _solo_core_split(self, p, tn, t, cfg, tab, cons, readers, psplit, psink, row):
        """SOLO-CORE (bind_pad_tail_split.py): fills psplit / psink for the named ports of the named cores.  cons = the
        splittable pins {(source cell, port, stages, bit): [(cell, pin, bit)]}, readers = all pins per pipe.  ValueError = stop."""
        F = self.F
        boxes = TS.core_boxes(
            (t.get("hard_cores") or []) + [c for c in t.get("contents") or [] if c.get("origin_um") and c.get("outline_um")])
        where = {u: key for key, us in cons.items() for u in us}
        cells = {ci: (F.cells[ci].module, self.rel_of(ci)) for ci in self.members[p]}
        row["solo"] = []
        for req in cfg["solo"][tn]:
            src, pin_of, bits, pks = req["from_um"], {}, defaultdict(dict), set()        # bits: bit -> {(core/port, 0): xy}
            for inst, ports in sorted(req["cores"].items()):
                ci = TS.solo_core(t.get("hard_cores"), inst, cells)
                for pn in ports:
                    if len(F.cells[ci].ports.get(pn, ())) != 1:
                        raise ValueError(f"solo core {inst}: {pn} is not a one-bit port")
                    key = where.get((ci, pn, 0))
                    if key is None:
                        raise ValueError(f"solo core {inst}: {pn} does not read a kept delay pipe of 2 or more stages "
                                         f"(its source: {self.sinks.get((ci, pn, 0))})")
                    xy = (tab.get(inst, {}).get(pn) or {})
                    xy = xy.get("", xy.get("0"))
                    if xy is None:
                        raise ValueError(f"solo core {inst}: no plan pin position of {pn}")
                    pin_of[f"{inst}/{pn}"] = (ci, pn, 0)
                    bits[key[3]][(f"{inst}/{pn}", 0)] = xy
                    pks.add(key[:3])
            names = sorted(f"{F.cells[q[0]].path}.{q[1]} ({q[2]} stages)" for q in pks)
            if len(pks) != 1:
                raise ValueError(f"solo: the pins of one entry read {len(pks)} pipes, one entry per pipe: {', '.join(names)}")
            pk = pks.pop()
            name = f"{F.cells[pk[0]].path}.{pk[1]}"
            if pk in psplit:
                raise ValueError(f"solo: the pipe {name} is already split (by \"pipes\" or another entry)")
            W, npin, ncopy = len(F.cells[pk[0]].ports[pk[1]]), sum(len(v) for v in bits.values()), 0
            psplit[pk] = dict(k=pk[2] - 1, shared=readers[pk] > npin, cent={}, solo={})
            for bit, pins in sorted(bits.items()):
                k, copies = TS.solo_split(pk[2], src, pins, boxes + req["avoid_um"], t["outline_um"], cfg,
                                          req["pin_um"])
                ncopy += len(copies)
                for g, c in enumerate(copies):
                    rec = dict(pins=[q[0] for q in c["pins"]], source=f"{name}[{bit}]", stages=pk[2], copy_stages=k, max_hop_um=c["hop_um"],
                               pin_um=c["pin_um"])
                    psplit[pk]["solo"][(bit, f"solo{g}")] = dict(seats=c["seats"], rec=rec)
                    row["solo"].append(rec)
                    for q in c["pins"]:
                        psink[pin_of[q[0]]] = (pk, bit, f"solo{g}")
                nm = short_id(f"d{pk[2]}_{self.rel_of(pk[0])}__{pk[1]}", 90)          # the first stage stands at from_um
                row.setdefault("sites", {})[f"u_{nm}_t.q" + (f"[{bit}]" if W > 1 else "")] = [round(src[0], 3), round(src[1], 3)]
            k = pk[2] - 1
            row["split_pipes"] += 1
            row["split_bits"] += len(bits)
            row["copies"] += ncopy
            row["extra_flops"] += ncopy * k - (0 if psplit[pk]["shared"] else k * W)
            row["shared_tail_pipes"] += int(psplit[pk]["shared"])
            row["tail_depths"][str(k)] = row["tail_depths"].get(str(k), 0) + 1

    def _emit_type(self, tn, p):
        t = self.types[tn]
        F, G = self.F, self.G
        mod = t["module"]
        params = self.tparams[tn]
        pdecl, pnames = [], {}
        if not hasattr(self, "parent_id_ports"):      # emit_type used without emit() (unit vehicles)
            self.parent_id_ports, self.parent_id_values = {}, {}
        id_decls = {}
        if any(d.get("parent_id_straps") or d.get("straps") for d in t.get("contents", []) + t.get("hard_cores", [])):
            from parent_id_straps import type_parent_id_straps, validate_parent_id_straps, validate_bound_id_bits
            try:
                id_decls = type_parent_id_straps(t)
            except ValueError as e:
                raise BindError(str(e)) from e
        # OWNER 10-30 (3)(B) plan/binder mapping: a hard core declaring physical_id_alias {strap: native} whose bound
        # leaf is a cut of the canonical RTL (native ID port, not the strap pin) binds the native leaf input to the
        # parent-tied partition strap of the declared alias; the hardened master carries the strap pin.
        alias_of = {(d.get("parent_id_leaf", d.get("inst")), native): strap
                    for d in t.get("contents", []) + t.get("hard_cores", [])
                    for strap, native in (d.get("physical_id_alias") or {}).items()}
        id_ports = {}
        tied_ids = set()
        # DIE-KV-64 11-03 (OWNER gen rule "no leaked straps"; ID-strap rule B applied at the type = the core parent): a type
        # in budgets.id_straps_in_type_types (or its unsplit base / split_of name) ties every plan-declared hard-core ID
        # strap INSIDE the type when all die instances carry the plan value; the type then has no strap_* ID ports.
        _tie = set((self.plan.get("budgets") or {}).get("id_straps_in_type_types") or [])
        tie_in_type = bool(_tie) and (tn in _tie or tn.split("__")[0] in _tie or t.get("split_of") in _tie)
        invalid_id_leaves = set()
        # strap parameters: one per (leaf, port), the port width, constant bits in place
        straps = defaultdict(dict)
        for k, vals in params.items():
            if k[0] == "strap":
                straps[(k[1], k[2])][k[3]] = vals
        cell_by_rel = {self.rel_of(ci): ci for ci in self.members[p]}
        for (r, pn), bitsv in sorted(straps.items()):
            ci = cell_by_rel[r]
            w = len(F.cells[ci].ports[pn])
            nm = short_id(f"S_{r}__{pn}", 80)
            v0 = ["0"] * w
            for b, vals in bitsv.items():
                v0[b] = vals[0] if vals[0] in "01" else "0"
            key = alias_of.get((r, pn), pn)
            if key in id_decls.get(r, {}):
                # OWNER 10-25 option B rule 1: the partition-level ID input is a declared strap, named strap_*
                nm = short_id(f"strap_{r}__{pn}", 80)
                actual_inputs = {name: len(bits) for name, bits in F.cells[ci].ports.items()
                                 if G.dirs[ci].get(name) == "input"}
                actual_master = F.cells[ci].module
                if key != pn:
                    if key in actual_inputs:
                        self._gap(f"parent ID {tn}.{r}: bound leaf has both {pn} and alias {key}")
                        invalid_id_leaves.add(r)
                        continue
                    actual_inputs[key] = actual_inputs.pop(pn)
                    actual_master = None      # bound leaf is an RTL cut; the plan master carries the strap pin
                try:
                    descriptor = next(d for d in t.get("contents", []) + t.get("hard_cores", [])
                                      if d.get("parent_id_leaf", d.get("inst")) == r
                                      and (d.get("parent_id_straps") or d.get("straps")))
                    validate_parent_id_straps(descriptor, actual_inputs, actual_module=actual_master)
                except ValueError as e:
                    self._gap(f"parent ID {tn}.{r}: {e}")
                    invalid_id_leaves.add(r)
                    continue
                expected = id_decls[r][key]["value"]
                try:
                    validate_bound_id_bits(bitsv, w, expected)
                except ValueError as e:
                    self._gap(f"parent ID {tn}.{r}.{pn}: {e}")
                    invalid_id_leaves.add(r)
                    continue
                if tie_in_type:
                    if any(len(set(vals)) != 1 for vals in bitsv.values()):
                        self._gap(f"parent ID {tn}.{r}.{pn}: id_straps_in_type needs one value on every instance")
                        invalid_id_leaves.add(r)
                        continue
                    nm = short_id(f"S_{r}__{pn}", 80)
                    pdecl.append(f"    parameter [{w - 1}:0] {nm} = {w}'b{format(expected, f'0{w}b')}")
                    tied_ids.add((r, key))
                    pnames[("strap", r, pn)] = (nm, w)
                    continue
                id_ports[nm] = dict(leaf=r, port=pn, width=w)
            else:
                pdecl.append(f"    parameter [{w - 1}:0] {nm} = {w}'b{''.join(reversed(v0))}")
            pnames[("strap", r, pn)] = (nm, w)
        used_ids = {(x["leaf"], alias_of.get((x["leaf"], x["port"]), x["port"])) for x in id_ports.values()} | tied_ids
        missing_ids = {(r, pn) for r, ids in id_decls.items() for pn in ids} - used_ids
        if missing_ids:
            self._gap(f"parent ID {tn}: declarations do not match bound known strap inputs {sorted(missing_ids)}")
        self.__dict__.setdefault("parent_id_ports", {})[tn] = id_ports   # test vehicles skip __init__ and emit
        for k, vals in params.items():
            if k[0] == "param":
                nm = short_id(f"P_{k[1]}__{k[2]}", 80)
                pdecl.append(f"    parameter {nm} = {vals[0]}")
                pnames[k] = (nm, None)
        ports = ["    input  wire clk", "    input  wire arst_n"]
        ports += [f"    input wire [{d['width'] - 1}:0] {nm}   // parent-tied ID strap (OWNER 10-25 B): quasi-static"
                  for nm, d in sorted(id_ports.items())]
        r8_ports = {}
        for k in sorted(params, key=repr):
            if k[0] == "r8pad":
                r8cw = self.r8_pad_width(tn, k[1])
                r8_ports[k[1]] = dict(width=r8cw, kind="r8pad_strap")
                pnames[k] = (k[1], r8cw)
                ports.append(f"    input wire [{r8cw - 1}:0] {k[1]}   // parent-tied R8 pad-count strap (OWNER 10-28): static")
        self.__dict__.setdefault("r8pad_ports", {})[tn] = r8_ports
        r8banks = {}                         # site -> output wire of the bank (one bank per site, W = site bits)
        # die IO inputs (pads) read by this partition's leaves: one partition port per die port, named io_<port>
        io = set()
        for ci in self.members[p]:
            for pn, bits in F.cells[ci].ports.items():
                if G.dirs[ci].get(pn) == "input":
                    for i in range(len(bits)):
                        d = self.sinks[(ci, pn, i)]
                        for x in (d[1] if d[0] in ("or", "and") else [d]):
                            if x[0] == "top":
                                io.add(x[1])
        if self.ab.get("io_roles"):
            bindings = self.io_bindings(p)
            self.io_used[tn] = sorted(bindings)
            for role, v in sorted(bindings.items()):
                ports.append(f"    {v['direction']} wire [{v['width'] - 1}:0] io_{sv_id(role)}   // die IO role {role}")
        else:
            self.io_used[tn] = sorted(io)
            for n in sorted(io):
                ports.append(f"    input  wire [{len(F.top_ports[n][1]) - 1}:0] io_{sv_id(n)}   // die IO {n}")
        doms = sorted(self.clk_dom[p] - {self.default_domain(p)}, key=lambda d: self.cport(p, d))
        for d in doms:
            ports.append(f"    input  wire {self.cport(p, d)}")
        bumps = {}
        for b in self.bump_pins().get(p, []):
            ports.append(f"    {b['dir']:6} wire [{b['width'] - 1}:0] {b['pport']}   // hard-IP line side (bump) "
                         f"{b['rel']}.{b['pin']} -> die port")
            bumps.setdefault(b["ci"], []).append((b["pin"], b["pport"]))
        decl, body = [], []
        P = self.wavefront_plan()
        rtree = None
        reg = p in self.reg_hard()          # registered-pin hard partition: no flop of ours inside (reg_hard)
        rst_for = lambda bus: "rst_n"     # LEAF-CLUSTERS: per-bus reset net of the bin/bout/ft flops (plain rst_n unless reset.leaf_clusters)
        inst_rst = {}                       # LEAF-CLUSTERS: leaf instance path -> rst_n_t<k> (reset.leaf_clusters[].insts)
        if reg:
            body.append("    wire rst_n = arst_n;  // registered-pin hard partition: the delivered reset, no synchroniser")
        elif P is not None:
            import reset_tree as RT
            ptn = t.get("split_of", tn)
            if P.types[ptn].get("hard"):
                # Native hard-partition reset depth is already in wf_plan.
                body.append("    wire rst_n = arst_n;  // delivered reset to the native hard partition")
            else:
                rtree = RT.for_type(P, ptn)
                import copy
                self.__dict__.setdefault("_emitted_reset_trees", {})[tn] = copy.deepcopy(rtree)
                ports += [f"    output wire {n}   // registered reset to neighbour" for n, _x, _y in RT.out_pins(P, ptn)]
                if RT.start_broadcast(P):              # OWNER DECISION 13c: START broadcast beside the reset
                    ports.append("    input  wire start_i   // START in (wavefront broadcast)")
                    ports += [f"    output wire {n}   // registered START to neighbour"
                              for n, _x, _y in RT.start_out_pins(P, ptn)]
                body += RT.rtl_lines(rtree)
                body.append(f"    wire rst_n = rst_n_t{RT.leaf_tap(P, ptn)};")
                _lc = RT.leaf_cluster_taps(P, ptn)
                if _lc:
                    rst_for = lambda bus, _lc=_lc: f"rst_n_t{_lc[bus]}" if bus in _lc else "rst_n"
                    body.append("    // reset.leaf_clusters: " + ", ".join(f"{b}->rst_n_t{k}" for b, k in sorted(_lc.items())))
                inst_rst = {n: f"rst_n_t{k}" for n, k in RT.leaf_cluster_inst_taps(P, ptn).items()}
                if inst_rst:
                    body.append("    // reset.leaf_clusters insts: " + ", ".join(f"{n}->{v}" for n, v in sorted(inst_rst.items())))
        else:
            body.append(f"    wire rst_n;\n    ot_reset_sync #(.ASYNC_STAGES({int(t.get('reset', {}).get('sync_stages', 2))})) "
                        f"u_rst_sync (.clk(clk), .async_rst_n(arst_n), .sync_rst_n(rst_n));")
        core_reset = {}
        # DIE-HBM-89 11-07: (leaf ci, leaf pin) -> plan core_resets insts it serves, written to bind_core_resets.json so
        # the component proof reads the leaf instance the bind actually chose (sub_core_leaf, reset_from_master, alias).
        core_reset_rows = {}
        localize_reset = bool(t.get("reset", {}).get("consumer_localization"))
        native_reset_roles = {}
        if rtree is not None:
            for target in rtree.get("core_resets", []):
                pin = target["pin"]
                # RESET-PIN0-LEAF 12-27 (DIE-KV): the pin table / LEF name a one-bit vector reset `rst_n[0]`, the netlist
                # master declares the port `rst_n`. Only bit 0, only when every member carrying the port has width 1.
                if pin.endswith("[0]") and not any(pin in F.cells[ci].ports for ci in self.members[p]):
                    widths = {len(F.cells[ci].ports[pin[:-3]]) for ci in self.members[p] if pin[:-3] in F.cells[ci].ports}
                    if widths == {1}:
                        pin = pin[:-3]
                        target = dict(target, pin=pin)
                hc = next((h for h in t.get("hard_cores", []) if h["inst"] == target["inst"] and h.get("bound_group")), None)
                if hc is not None:
                    import bound_groups
                    try:
                        group = bound_groups.reset_members(F.cells, self.members[p], self.rel_of, target, hc, rtree, RT.leaf_tap(P, ptn))
                    except bound_groups.BoundGroupError as exc:
                        raise BindError(str(exc)) from exc
                    for key in group:
                        if key in core_reset:
                            raise BindError("overlapping bound-group reset projection")
                        core_reset[key] = f"rst_n_t{target['tap']}"
                        core_reset_rows.setdefault(key, []).append(target["inst"])
                    continue
                rfm = next((h.get("reset_from_master") for h in t.get("hard_cores", []) if h["inst"] == target["inst"]), None)
                if rfm is not None:
                    # DIE-HBM-25 (HBM-047): the piece reset IS the reuse master's reset port; the master is bound as
                    # one leaf, so the wavefront tap drives that leaf's port.  Exact content name, one leaf, one target.
                    mpin = rfm.get("pin", pin)
                    candidates = [ci for ci in self.members[p] if mpin in F.cells[ci].ports and
                                  self.rel_of(ci) == rfm["content"]]
                    if len(candidates) != 1 or rfm.get("kind") != "port" or (candidates[0], mpin) in core_reset:
                        self._gap(f"wavefront core reset {tn}/{target['inst']}.{pin}: reset_from_master "
                                  f"{rfm.get('content')}.{mpin}: expected one unshared bound master leaf, found {len(candidates)}")
                        continue
                    core_reset[(candidates[0], mpin)] = f"rst_n_t{target['tap']}"
                    core_reset_rows.setdefault((candidates[0], mpin), []).append(target["inst"])
                    continue
                sub_hc = next((h for h in t.get("hard_cores", []) if h["inst"] == target["inst"]), None)
                sub_leaf = self.sub_core_leaf_of(sub_hc, t.get("split_of", tn)) if sub_hc and getattr(self, "sub_core_leaf", None) else None
                if sub_leaf:
                    # One leaf reset port feeds all subs of the parent through its glue: one tap, same release edge.
                    # DIE-QC-76 11-05: hard core field sub_core_leaf_pin = the leaf's own port for this sub (absent: the sub's
                    # pin name), so each sub keeps its tap; sub_leaf may be the leaf's full as-built path.
                    # DIE-HBM-89 11-07: asbuilt.sub_core_leaf_pin {plan sub-core inst: leaf port} names the leaf's own
                    # reset port when the plan core carries no sub_core_leaf_pin (exact table; the plan field wins).
                    lpin = sub_hc.get("sub_core_leaf_pin",
                                      (self.ab.get("sub_core_leaf_pin") or {}).get(target["inst"], pin))
                    found = [ci for ci in self.members[p] if lpin in F.cells[ci].ports and sub_leaf in (self.rel_of(ci), F.cells[ci].path)]
                    depth = {r["q"]: r["depth"] for r in rtree["relays"]}
                    roles = rtree.get("tap_roles", {})
                    if len(found) != 1:
                        self._gap(f"wavefront core reset {tn}/{target['inst']}.{pin}: sub_core_leaf {sub_leaf}: "
                                  f"expected one bound leaf, found {len(found)}")
                        continue
                    tap = target["tap"]
                    old = core_reset.setdefault((found[0], lpin), f"rst_n_t{tap}")
                    core_reset_rows.setdefault((found[0], lpin), []).append(target["inst"])
                    first = int(old[len("rst_n_t"):])
                    if depth.get(old) != depth.get(f"rst_n_t{tap}") or \
                            roles.get(first, "mission") != roles.get(tap, "mission"):
                        self._gap(f"wavefront core reset {tn}/{target['inst']}.{pin}: sub_core_leaf {sub_leaf}: "
                                  f"taps {first} and {tap} differ in release depth or START role")
                    continue
                candidates = [ci for ci in self.members[p] if pin in F.cells[ci].ports and
                              target["inst"] in {self.rel_of(ci), short_id("u_" + self.rel_of(ci), 90), F.cells[ci].path}]
                if not candidates:
                    modules = {c["module"] for c in t.get("hard_cores", []) if c["inst"] == target["inst"]}
                    candidates = core_reset_hierarchy_candidates(F.cells, self.members[p], target, modules)
                if not candidates and "." in target["inst"]:
                    modules = {c["module"] for c in t.get("hard_cores", []) if c["inst"] == target["inst"]}
                    candidates = core_reset_mapped_candidates(F.cells, F.dissolved, self.members[p], self.R.parts, p,
                                                              set(self.ab.get("dissolve", [])), target["inst"], pin,
                                                              modules)
                if not candidates:
                    # Plan-local matrix names commonly compact coordinate
                    # separators (u_t00 versus RTL u_t_0_0). Accept only a unique
                    # punctuation-only alias; never select a different replica.
                    modules = {c["module"] for c in t.get("hard_cores", []) if c["inst"] == target["inst"]}
                    # SU plan names flatten dots to underscores (u_suvm_u_vm8q_u_va).
                    # Keep all original tokens/digits, then retain the older matrix
                    # punctuation alias only if that exact flattening did not match.
                    key = target["inst"].replace(".", "_")
                    candidates = [ci for ci in self.members[p] if pin in F.cells[ci].ports and
                                  (not modules or F.cells[ci].module in modules) and
                                  self.rel_of(ci).replace(".", "_") == key]
                    if not candidates:
                        key = target["inst"].replace("_", "")
                        candidates = [ci for ci in self.members[p] if pin in F.cells[ci].ports and
                                      self.rel_of(ci).replace("_", "") == key]
                if not candidates:
                    modules = {c["module"] for c in t.get("hard_cores", []) if c["inst"] == target["inst"]}
                    candidates = [ci for ci in self.members[p] if pin in F.cells[ci].ports and F.cells[ci].module in modules]
                if not candidates and target.get("physical_inst", "").startswith("u_bound."):
                    # RESET-NESTED-CORE 12-27 (DIE-KV): the plan core is a hard macro inside one bound leaf (KV hg
                    # qkd_ectlk_q0..q3 in u_ectl). The leaf port takes the first target's tap, so the macro pins hang on
                    # an equal-depth relay copy and reset_tree.tcl can move each to its own tap. All taps of one leaf
                    # must share release depth and START role. If the emitted leaf port is wired to an RTL reset net
                    # (KV hg u_ectl: reset spine), that net wins, the macro pins keep the RTL reset
                    # (OT_RESET_CORE_KEPT) and bind_reset_core_class.json reports the mismatch.
                    inner = target["physical_inst"][len("u_bound."):]
                    nest = [ci for ci in self.members[p] if pin in F.cells[ci].ports and
                            inner.startswith(short_id("u_" + self.rel_of(ci), 90) + ".")]
                    if len(nest) == 1:
                        depth = {r["q"]: r["depth"] for r in rtree["relays"]}
                        roles = rtree.get("tap_roles", {})
                        tap = target["tap"]
                        old = core_reset.setdefault((nest[0], pin), f"rst_n_t{tap}")
                        core_reset_rows.setdefault((nest[0], pin), []).append(target["inst"])
                        first = int(old[len("rst_n_t"):])
                        if depth.get(old) != depth.get(f"rst_n_t{tap}") or \
                                roles.get(first, "mission") != roles.get(tap, "mission"):
                            self._gap(f"wavefront core reset {tn}/{target['inst']}.{pin}: nested in "
                                      f"{self.rel_of(nest[0])}: taps {first} and {tap} differ in release depth or START role")
                        continue
                if not candidates and target.get("physical_inst", "").startswith("u_bound."):
                    # RESET-NESTED-RTL 12-28 (DIE-KV): the macro sits in one bound leaf that has NO such reset port (KV hub_Wi
                    # host cores in u_host: their rst_n is an RTL flop of the leaf, host reset).  The die has no leaf port to
                    # drive; the block's reset_tree.tcl keeps that RTL reset (OT_RESET_CORE_KEPT).
                    inner = target["physical_inst"][len("u_bound."):]
                    encl = [ci for ci in self.members[p] if inner.startswith(short_id("u_" + self.rel_of(ci), 90) + ".")]
                    if len(encl) == 1 and pin not in F.cells[encl[0]].ports:
                        print(f"bind: RESET-NESTED-RTL {tn}/{target['inst']}.{pin}: reset inside leaf {self.rel_of(encl[0])}, not driven by a die tap")
                        continue
                if len(candidates) != 1:
                    self._gap(f"wavefront core reset {tn}/{target['inst']}.{pin}: expected one bound leaf, found {len(candidates)} "
                              f"(partition {p} root {getattr(self, 'root', {}).get(p)}; e.g. " + ", ".join(
                                  f"{F.cells[ci].path} rel {self.rel_of(ci)}" for ci in candidates[:3]) + ")")
                    continue
                core_reset[(candidates[0], pin)] = f"rst_n_t{target['tap']}"
                core_reset_rows.setdefault((candidates[0], pin), []).append(target["inst"])
        need_rst = False
        obus = sorted(self.out_bus[p], key=lambda L: L["oname"])
        ibus = sorted(self.in_bus[p], key=lambda L: L["iname"])
        lane_pad_instances = {}
        for L in ibus:
            n, W = L["iname"], L["width"]
            if L.get("spine"):
                ports.append(f"    input  wire [{W - 1}:0] {n}   // reset spine: {_bus_note(L, 'in')}")
                decl.append(f"    wire [{W - 1}:0] {n}_q;")
                body.append(f"    ot_dp_rsync #(.W({W}), .S({L['cycles']})) u_rs_{n} (.clk(clk), .a({n}), .q({n}_q));")
                continue
            ports.append(f"    input  wire [{W}:0] {n}   // {W} data + epoch [{W}]: {_bus_note(L, 'in')}")
            if reg:
                decl.append(f"    wire [{W - 1}:0] {n}_q;")
                body.append(f"    assign {n}_q = {n}[{W - 1}:0];  // registered hard pin: the macro's input register is "
                            f"the boundary register (epoch [{W}] unread: no flop here)")
                continue
            decl.append(f"    wire [{W - 1}:0] {n}_q;\n    wire {n}_eq;")
            din, dea = f"{n}[{W - 1}:0]", f"{n}[{W}]"
            import gen_rtl
            nhb = gen_rtl.hold_hb4(t, n)
            if nhb:
                # HOLDFORM-1 (gen_rtl.hold_pad): data + epoch through N kept HB4 per bit into the in-boundary flop
                hd, hb, w = gen_rtl.hold_pad(n, f"{n}[{W}:0]", W + 1, nhb)
                decl += hd
                body += hb
                din, dea = f"{w}[{W - 1}:0]", f"{w}[{W}]"
            pad = lane_pad(L)
            count = getattr(self, "lane_count_pads", {}).get((p, n))
            if pad > 0 or count:
                lane_pad_instances[sv_id(f"lpad_{n}")] = f"u_lpad_{n}"
                # the latency table's pad (R8 groups / replica depth): reset-less stages after the in-boundary flop,
                # data and epoch together, so the lane lands at its table cycles
                decl.append(f"    wire [{W - 1}:0] {n}_b;\n    wire {n}_eb;")
                body.append(f"    ot_dp_st #(.W({W})) u_bin_{n} (.clk(clk), .rst_n({rst_for(n)}), .d({din}), .ea({dea}), "
                            f".q({n}_b), .eq({n}_eb));")
                if count:
                    site, span = count
                    cw = r8_ports[site]["width"]
                    param = f", .CW({cw})" if cw != 4 else ""
                    decl.append(f"    wire [{W}:0] {n}_lane_pad_q;")
                    body.append(f"    ot_dp_dly_cnt #(.W({W + 1}), .DMAX({span}){param}) u_lpad_{n} (.clk(clk), "
                                f".strap_cnt({site}), .d({{{n}_eb, {n}_b}}), .q({n}_lane_pad_q));")
                    body.append(f"    assign {{{n}_eq, {n}_q}} = {n}_lane_pad_q;")
                else:
                    body.append(f"    ot_dp_dly #(.W({W + 1}), .D({pad})) u_lpad_{n} (.clk(clk), .d({{{n}_eb, {n}_b}}), "
                                f".q({{{n}_eq, {n}_q}}));  // lane pad: latency table {L['cycles']} cycles")
                continue
            body.append(f"    ot_dp_st #(.W({W})) u_bin_{n} (.clk(clk), .rst_n({rst_for(n)}), .d({din}), .ea({dea}), "
                        f".q({n}_q), .eq({n}_eq));")
        # driver wires: one per (cell, output port)
        drv_w = {}
        for ci in self.members[p]:
            c = F.cells[ci]
            for pn, bits in c.ports.items():
                if G.dirs[ci].get(pn) == "output":
                    nm = short_id(f"w_{self.rel_of(ci)}__{pn}", 90)
                    drv_w[(ci, pn)] = nm
                    decl.append(f"    wire [{len(bits) - 1}:0] {nm};")
        riders = getattr(getattr(self, "pc", None), "riders", None)
        rider_ports = defaultdict(dict)
        if riders:
            for (ci, port), (source, width) in sorted(riders.outputs.get(p, {}).items()):
                kind, name, pin = source
                if kind == "cell":
                    sig = f"pc_{name}__{pin}"
                else:
                    sig = drv_w.get((name, pin))
                    if sig is None:
                        sig = short_id(f"w_{self.rel_of(name)}__{pin}", 90)
                        decl.append(f"    wire [{width - 1}:0] {sig};")
                        rider_ports[name][pin] = sig
                        drv_w[(name, pin)] = sig
                drv_w[(ci, port)] = sig
        if rtree is not None and rtree.get("lock") and not rtree["lock"].get("tied"):
            # (a tied root stable counter, reset.source.hold, has no lock net: reset_tree emits .locked(1'b1))
            # PLL lock qualifier input of the root entry (reset_tree LOCK_SRC): the declared lock leaf output, as data
            lk = rtree["lock"]
            cand = [ci for ci in self.members[p] if (ci, lk["pin"]) in drv_w and self._por_inst_match(ci, lk["inst"])]
            if len(cand) != 1:
                raise BindError(f"reset lock {lk['inst']}.{lk['pin']} in root partition {p}: expected one bound leaf "
                                f"output, found {len(cand)}")
            decl.append(f"    wire {RT.LOCK_SRC};")
            body.append(f"    assign {RT.LOCK_SRC} = {drv_w[(cand[0], lk['pin'])]}[0];  // PLL lock -> u_rst_lockq "
                        "(own 2-flop synchroniser; data, never a reset)")
        if self.ab.get("io_roles"):
            for role, v in sorted(self.io_bindings(p).items()):
                if v["direction"] == "output":
                    exprs = [f"{drv_w[(d[1], d[2])]}[{d[3]}]" for d in v["drivers"]]
                    body.append(f"    assign io_{sv_id(role)} = {_concat(exprs)};")
        ub = []
        render = None
        if self.pc:
            render = self.pc.emit(p, tn, {L["iname"]: L["width"] for L in ibus},
                                  {L["oname"]: L["width"] for L in obus if L.get("plan")}, drv_w,
                                  {self.rel_of(ci): ci for ci in self.members[p]}, decl, body, ub)
        obus_tree = []
        # LAND-INTRA-STATIONS out-bus nets (asbuilt.land_intra_stations "bus:<o>"; absent = both stay empty)
        lob_cfg = self._lis_config()
        lob_bus = dict(lob_cfg["bus_depth"]) if lob_cfg is not None and IS.selected(lob_cfg, tn) else {}
        obus_lob = {}

        def out_ring(n, d):
            """PAD-RING 12-25: the out bus's own delay bank between its drivers and u_bout_<n>; without a row d itself"""
            ring = getattr(self, "strap_out", {}).get((p, n))
            some = getattr(self, "strap_out_bits", {}).get((p, n))
            if some:
                import strap_pads as SP
                w = next(L["width"] for L in obus if L["oname"] == n)
                sd, sbody, nb = SP.out_bits_rtl(n, w, [(s, self.strap_pad_site(tn, s)[1]) for s, _js, _count in some], d)
                decl.extend(sd)
                body.extend(sbody)
                return nb
            if not ring:
                return d
            import strap_pads as SP
            w = next(L["width"] for L in obus if L["oname"] == n)
            sd, sbody, nb = SP.bank_rtl(ring[0], dict(self.strap_pad_site(tn, ring[0])[1], bits=list(range(w)), width=w), src=d)
            decl.extend(sd)
            body.extend(sbody)
            return nb
        for L in obus:
            n, W = L["oname"], L["width"]
            if ((p, n) in getattr(self, "strap_out", {}) or (p, n) in getattr(self, "strap_out_bits", {})) and (reg or n in lob_bus):
                raise BindError(f"{tn} strap_pads: out_bus {n}: not possible on registered pins or land_intra_stations buses")
            ports.append(f"    output wire [{W}:0] {n}   // {W} data + epoch [{W}]: {_bus_note(L, 'out')}")
            if L.get("spine"):
                ports[-1] = f"    output wire [{W - 1}:0] {n}   // reset spine: {_bus_note(L, 'out')}"
                d = _concat([f"{drv_w[(it[1], it[2])]}[{it[3]}]" for it in L["items"]])
                body.append(f"    assign {n} = {d};  // reset spine (async; landed by ot_dp_rsync in the sink)")
                continue
            if L.get("plan"):
                body.append(f"    ot_dp_st #(.W({W})) u_bout_{n} (.clk(clk), .rst_n({rst_for(n)}), .d(pb_{n}), .ea(rst_n), "
                            f".q({n}[{W - 1}:0]), .eq({n}[{W}]));  // plan-cell driven")
                continue
            if reg:
                if getattr(self, "ptree", None) is not None and any(self.ptree[(id(L), k)] for k in range(W)):
                    self._et_err(f"registered_pins {p}: PAD_TREE taps on out bus {n} need flops a bare macro lacks")
                d = _concat([f"{drv_w[(it[1], it[2])]}[{it[3]}]" for it in L["items"]])
                if t.get("reset", {}).get("epoch_station"):
                    # QC-PHY-GEN 11-25 (form B, COORD/QC-ALLFIX): the epoch bit is registered by ONE station flop on clk instead of
                    # a combinational arst_n port-to-port feedthrough (phy_ucie_kv: 3 such paths, -337 ps, 1057 um).  Opt-in per type
                    # (reset.epoch_station); a plan without the key binds byte-identically.
                    decl.append(f"    reg {n}_ep_q;  // epoch station: the delivered reset level, one clk flop (reset.epoch_station)")
                    body.append(f"    always @(posedge clk) {n}_ep_q <= rst_n;")
                    body.append(f"    assign {n} = {{{n}_ep_q, {d}}};  // registered hard pin: the macro's output register is "
                                f"the boundary register; epoch [{W}] = the delivered reset level through one station flop")
                    continue
                body.append(f"    assign {n} = {{rst_n, {d}}};  // registered hard pin: the macro's output register is "
                            f"the boundary register; epoch [{W}] = the delivered reset level (no flop here)")
                continue
            if n in lob_bus:
                # LAND-INTRA-STATIONS out-bus nets: u_bout_<n> is emitted with its station chains (below)
                if getattr(self, "ptree", None) is not None:
                    self._et_err(f"{IS.KEY} {tn}: out bus {n}: stations on a PAD_TREE bus are not supported")
                obus_lob[n] = L
                continue
            if getattr(self, "ptree", None) is not None:
                obus_tree.append(L)          # PAD_TREE: emitted after the tap helpers exist (below)
                continue
            d = _concat([f"{drv_w[(it[1], it[2])]}[{it[3]}]" if it[0] == "leaf" else f"{it[1]['iname']}_q[{it[2]}]"
                         for it in L["items"]])
            d = out_ring(n, d)
            body.append(f"    ot_dp_st #(.W({W})) u_bout_{n} (.clk(clk), .rst_n({rst_for(n)}), .d({d}), .ea(rst_n), "
                        f".q({n}[{W - 1}:0]), .eq({n}[{W}]));")
        # plan feedthrough slots: the lane's stations in this partition (reset-less data + epoch), no leaf touches them
        for L, h in sorted(self.ft_bus[p], key=lambda x: x[1]["ibus"]):
            W, i, o, n = L["width"], h["ibus"], h["obus"], h["stations"]
            xt = set(h.get("xtap") or ())
            n -= len(xt)                     # HBM-VSN-XTAP 11-11: plan stations; the hop flops are emitted between them
            ports.append(f"    input  wire [{W}:0] {i}   // ft {h['slot']} lane {L['lane']}: {L['src']} -> {L['dst']}")
            ports.append(f"    output wire [{W}:0] {o}   // ft {h['slot']}: {n} station(s)")
            if n == 0:
                body.append(f"    assign {o} = {i};")
                continue
            prev = i
            import gen_rtl as _GH
            nhs = _GH.ft_hold_hb4(t, h["slot"])
            if nhs:
                # HOLDFORM-1 for ft slots (gen_rtl.hold_pad): data + epoch through N kept HB4 per bit into the first station
                hd, hb, prev = _GH.hold_pad(i, f"{i}[{W}:0]", W + 1, nhs)
                decl += hd
                body += hb
            lk = ft_hop_lockup(self.plan, tn)
            for k in range(n):
                nxt = o if k == n - 1 else f"{o}_s{k}"
                if k < n - 1:
                    decl.append(f"    wire [{W}:0] {nxt};")
                body.append(f"    ot_dp_st #(.W({W})) u_ft_{o}_{k} (.clk(clk), .rst_n({rst_for(o)}), .d({prev}[{W - 1}:0]), "
                            f".ea({prev}[{W}]), .q({nxt}[{W - 1}:0]), .eq({nxt}[{W}]));")
                prev = nxt
                if lk and k < n - 1 and k in xt:
                    # HBM-VSN-XTAP 11-11 cross-tap hop (schema.ft_hop_xtap): station k -> full-cycle flop -> station k+1
                    decl.append(f"    wire [{W}:0] {nxt}_x;")
                    body.append(f"    ot_dp_st #(.W({W})) u_fx_{o}_{k} (.clk(clk), .rst_n(1'b1), .d({nxt}[{W - 1}:0]), "
                                f".ea({nxt}[{W}]), .q({nxt}_x[{W - 1}:0]), .eq({nxt}_x[{W}]));")
                    prev = f"{nxt}_x"
                elif lk and k < n - 1 and ft_hop_latched(self.plan, tn, h["slot"], k):
                    # TYPE-SAFE-1 11-06 hop lockup (ft_hop_lockup docstring): station k -> latch -> station k+1
                    # (HBM-VSN-XTAP-2 11-12: only the listed hops when the type is in ft_hop_lockup.hops)
                    decl.append(f"    wire [{W}:0] {nxt}_l;")
                    body.append(f"    ot_dp_lk #(.W({W + 1})) u_fl_{o}_{k} (.clk(clk), .d({nxt}), .q({nxt}_l));")
                    prev = f"{nxt}_l"
        # intra-partition kept transport stages
        # KV-PAD-TAIL-SPLIT option (asbuilt.land_pad_tail_split, bind_pad_tail_split.py; absent = nothing below runs)
        try:
            ts_cfg = TS.config(self.ab)
        except ValueError as exc:
            raise BindError(str(exc)) from exc
        ts_on = ts_cfg is not None and TS.selected(ts_cfg, tn)
        if ts_on:
            try:
                TS.require_pin_tables(t.get("hard_cores"), self.plan_dir, tn)
            except ValueError as exc:
                raise BindError(str(exc)) from exc
        ts_tab = TS.pin_table(t.get("hard_cores"), self.plan_dir) if ts_on else {}
        ts_ltab = TS.leaf_table(t.get("hard_cores")) if ts_on else {}
        # KV-D23-REACH pipe tail split (sub-key "pipes": true): an intra-partition pipe whose last flop feeds pins of
        # several hard cores more than min_spread_um apart -> trunk D = N - K, the old name as the D = K tail of the readers
        # that are not split, one kept K-stage copy per (bit, consumer core).  Depth per sink stays N; self.sinks untouched.
        psplit, psink, pcopies, ps_row = {}, {}, {}, None
        if ts_on and (ts_cfg["pipes"] or tn in ts_cfg["solo"]):
            ps_row = dict(pipes=len(self.intra_dly[p]), split_pipes=0, split_bits=0, copies=0, extra_flops=0,
                          max_spread_um=0.0, tail_depths={}, shared_tail_pipes=0,
                          not_covered=dict(depth1=0, inner_strap=0, port_pipe=0, registered=0))
            ps_cons, ps_all = defaultdict(list), defaultdict(int)
            ps_isp = getattr(self, "isp", {})
            ps_srcpipe = bool((self.plan.get("clock") or {}).get("core_link_pipe", {}).get("sources"))
            ps_bad = defaultdict(set)
            ps_rdm, ps_rds = relay_depth_map(self.plan, tn), relay_depth_sink_map(self.plan, tn)   # S81-COLGEN-3 stages
            for ci in self.members[p]:
                if self.rel_of(ci) in invalid_id_leaves:
                    continue
                cm = F.cells[ci].module
                for pn, bits in F.cells[ci].ports.items():
                    if G.dirs[ci].get(pn) != "input":
                        continue
                    piped = pn in core_input_lockup(self.plan, tn, cm) or bool(core_link_pipe(self.plan, tn, cm, pn)) \
                        or (self.rel_of(ci), pn) in ps_rds
                    for i in range(len(bits)):
                        d = self.sinks[(ci, pn, i)]
                        if d[0] != "int" or not d[4]:
                            continue                         # only a pin whose sink IS the pipe (not through an OR / AND)
                        pk = (d[1], d[2], d[4])
                        ps_all[pk] += 1
                        why = ("registered" if reg else "inner_strap" if (ci, pn, i) in ps_isp else "port_pipe" if piped
                               or (ps_srcpipe and core_link_src_depth(self.plan, tn, F.cells[d[1]].module, d[2], d[3]))
                               or (self.rel_of(d[1]), d[2]) in ps_rdm
                               else "depth1" if d[4] < 2 else None)
                        if why is None:
                            ps_cons[pk + (d[3],)].append((ci, pn, i))
                        else:
                            ps_bad[why].add(pk + (d[3],))
            ps_bits = defaultdict(dict)                     # pipe -> {bit: (spread, {consumer ci: core}, {core: centroid})}
            for key in sorted(ps_cons, key=lambda k: (F.cells[k[0]].path, k[1], k[2], k[3])) if ts_cfg["pipes"] else ():
                by, per = {}, {}
                for ci, pn, i in ps_cons[key]:
                    inst, xy = TS.pin_xy(ts_tab, self.rel_of(ci), pn, i, len(F.cells[ci].ports[pn]))
                    if inst is None:
                        inst, xy = TS.leaf_xy(ts_ltab, self.rel_of(ci))
                    if inst is not None:
                        by.setdefault(inst, []).append(xy)
                        per[(ci, pn, i)] = inst
                ks = TS.tail_depth(1, by, ts_cfg)           # (1, spread) when the bit's pins are on >= 2 cores far apart
                if ks is not None:
                    ps_bits[key[:3]][key[3]] = (ks[1], per, TS.centroids(by))
            for why, keys in ps_bad.items():
                ps_row["not_covered"][why] = len(keys)
            for pk in sorted(ps_bits, key=lambda k: (F.cells[k[0]].path, k[1], k[2])):
                kd = TS.pipe_depth(pk[2], [v[0] for v in ps_bits[pk].values()], ts_cfg)
                if not kd:
                    continue
                nsplit = sum(len(v[1]) for v in ps_bits[pk].values())
                ncopy = sum(len(v[2]) for v in ps_bits[pk].values())
                shared = ps_all[pk] > nsplit                # some reader keeps the shared tail
                psplit[pk] = dict(k=kd, shared=shared, cent={b: v[2] for b, v in ps_bits[pk].items()})
                for b, v in ps_bits[pk].items():
                    for u, inst in v[1].items():
                        psink[u] = (pk, b, inst)
                W = len(F.cells[pk[0]].ports[pk[1]])
                ps_row["split_pipes"] += 1
                ps_row["split_bits"] += len(ps_bits[pk])
                ps_row["copies"] += ncopy
                ps_row["extra_flops"] += ncopy * kd - (0 if shared else kd * W)
                ps_row["shared_tail_pipes"] += int(shared)
                ps_row["max_spread_um"] = max(ps_row["max_spread_um"], round(max(v[0] for v in ps_bits[pk].values()), 3))
                ps_row["tail_depths"][str(kd)] = ps_row["tail_depths"].get(str(kd), 0) + 1
            if tn in ts_cfg["solo"]:
                try:
                    self._solo_core_split(p, tn, t, ts_cfg, ts_tab, ps_cons, ps_all, psplit, psink, ps_row)
                except ValueError as exc:
                    raise BindError(f"{TS.KEY} {tn}: {exc}") from exc
        dly_w = {}
        for (sci, spn, st) in sorted(self.intra_dly[p], key=lambda x: (F.cells[x[0]].path, x[1], x[2])):
            W = len(F.cells[sci].ports[spn])
            nm = short_id(f"d{st}_{self.rel_of(sci)}__{spn}", 90)
            dly_w[(sci, spn, st)] = nm
            sp = psplit.get((sci, spn, st))
            if sp is not None:
                decl.append(f"    wire [{W - 1}:0] {nm}_t;")
                body.append(f"    ot_dp_dly #(.W({W}), .D({st - sp['k']})) u_{nm}_t (.clk(clk), .d({drv_w[(sci, spn)]}), "
                            f".q({nm}_t));  // pipe trunk: shared stages of the {st}-stage pipe (tail split)")
                if sp["shared"]:
                    decl.append(f"    wire [{W - 1}:0] {nm};")
                    body.append(f"    ot_dp_dly #(.W({W}), .D({sp['k']})) u_{nm} (.clk(clk), .d({nm}_t), .q({nm}));  "
                                f"// pipe tail of the readers that are not split ({st} stages with the trunk)")
                continue
            decl.append(f"    wire [{W - 1}:0] {nm};")
            body.append(f"    ot_dp_dly #(.W({W}), .D({st})) u_{nm} (.clk(clk), .d({drv_w[(sci, spn)]}), .q({nm}));")
        orn = {}
        pads = {}
        PT = getattr(self, "ptree", None)
        tail_dec = self._tail_repl_plan(p, tn, t)      # TAIL-REPL: per-cluster copies of a landing pad's last stage
        taps = {}                            # (line src expr, name stem) -> {position: wire}

        def tap(src, stem, x):
            """position x (>= 0) of the tapped reset-less delay line on 1-bit `src` (PAD_TREE)"""
            if x < 0:
                self._et_err(f"PAD_TREE negative tap {x} on {src}")
                return src
            if x == 0:
                return src
            ln = taps.setdefault(src, {"stem": stem, "pos": {}})
            if x not in ln["pos"]:
                ln["pos"][x] = short_id(f"pt{x}_{stem}", 100)
            return f"{ln['pos'][x]}[0]"

        def emit_taps():
            for src, ln in taps.items():
                prev, at = src, 0
                for x in sorted(ln["pos"]):
                    nm = ln["pos"][x]
                    decl.append(f"    wire [0:0] {nm};")
                    body.append(f"    ot_dp_dly #(.W(1), .D({x - at})) u_{nm} (.clk(clk), .d({prev}), .q({nm}));  "
                                f"// pad tree: +{x} on {src}")
                    prev, at = f"{nm}[0]", x

        rider_bank_values = {}
        ring_tails = {}

        def strap_pad_pin(site, sig, j, ci, pn, i):
            """PAD-RING 12-25: one bank per site over the source bits, shared by all readers; the trail stages of a ring whose
            readers sit in several hard cores are one kept copy per (bit, core), seated like a landing pad tail copy"""
            import strap_pads as SP
            base_tn, rec = self.strap_pad_site(tn, site)
            if site not in r8banks:
                per, by = {}, defaultdict(dict)
                if ts_on and rec["trail"]:
                    byrel = {self.rel_of(c): c for c in self.members[p]}
                    for b, (r, pn2, i2) in self.strap_pad_readers[(base_tn, site)]:
                        inst, xy = TS.pin_xy(ts_tab, r, pn2, i2, len(F.cells[byrel[r]].ports[pn2]))
                        if inst is None:
                            inst, xy = TS.leaf_xy(ts_ltab, r)
                        if inst is not None:
                            per[(r, pn2, i2)] = inst
                            by[b].setdefault(inst, []).append(xy)
                split = len(set(per.values())) > 1
                sd, sbody, nb = SP.bank_rtl(site, rec, sig, split)
                decl.extend(sd)
                body.extend(sbody)
                r8banks[site] = (nb, rec["bits"])
                ring_tails[site] = (per, {b: TS.centroids(v) for b, v in by.items()}) if split else None
            nb, sb = r8banks[site]
            k = sb.index(j)
            if ring_tails[site] is None:
                return f"{nb}[{k}]"
            per, cent = ring_tails[site]
            tag = per.get((self.rel_of(ci), pn, i))
            ckey = (site, k, tag)
            if ckey not in ring_tails:
                nm = short_id(f"pd{rec['trail']}_{site}_{k}_{sv_id(tag) if tag else 'x'}_{rec['trail']}", 100)
                ring_tails[ckey] = nm
                decl.append(f"    wire [0:0] {nm};")
                ts_rec = self.__dict__.setdefault("_pad_tail_split", {}).get(tn)
                if ts_rec is not None and tag:
                    ts_rec.setdefault("sites", {}).update(TS.site_rows(f"u_{nm}", rec["trail"], cent[j][tag]))
                body.append(f"    {TS.KEEP_MODULE} #(.W(1), .D({rec['trail']})) u_{nm} (.clk(clk), .d({nb}[{k}]), "
                            f".q({nm}));  // landing pad tail copy for core {tag}: strap_pads trail")
            return f"{ring_tails[ckey]}[0]"

        def extend_rider_bank(ci, pn, bits, src, nb):
            if not riders:
                return
            for j, rider in enumerate(riders.groups.get((ci, pn), ())):
                if rider.anchor not in bits:
                    continue
                d = rider.desc
                if d[0] == "int":
                    value = f"{drv_w[(d[1], d[2])]}[{d[3]}]"
                else:
                    L, k = self.bitpos[(d[1], p, d[2], d[3], d[4])]
                    value = f"{L['iname']}_q[{k}]"
                rider_bank_values[(ci, pn, j)] = f"{nb}[{len(src)}]"
                src.append(value)

        def expr(d, ci, pn, i):
            nonlocal need_rst
            k = d[0]
            if k == "int":
                if (ci, pn, i) in lis:          # LAND-INTRA-STATIONS: the load reads its own station chain
                    return lis[(ci, pn, i)]
                if (ci, pn, i) in bcopy:        # BIN-COPY: the core reads its own copy of the in-boundary flop
                    return bcopy[(ci, pn, i)]
                sp = getattr(self, "isp", {}).get((ci, pn, i))
                if sp is not None:              # INNER strap site (COORD 10-28 21:38): fixed base + strap-count bank
                    site, base, span, _cnt = sp
                    if self.strap_pad_site(tn, site)[1] is not None:      # PAD-RING 12-25
                        return strap_pad_pin(site, drv_w[(d[1], d[2])], d[3], ci, pn, i)
                    if site not in r8banks:
                        sb = sorted(b for (c2, p2, b), v in self.isp.items() if c2 == ci and p2 == pn and v[0] == site)
                        nb = short_id(f"r8b_{site}", 100)
                        src = [f"{drv_w[(self.sinks[(ci, pn, b)][1], self.sinks[(ci, pn, b)][2])]}"
                               f"[{self.sinks[(ci, pn, b)][3]}]" for b in sb]
                        extend_rider_bank(ci, pn, sb, src, nb)
                        W = len(src)
                        prev = _concat(src)
                        if base:
                            decl.append(f"    wire [{W - 1}:0] {nb}_f;")
                            body.append(f"    ot_dp_dly #(.W({W}), .D({base})) u_{nb}_f (.clk(clk), .d({prev}), "
                                        f".q({nb}_f));  // INNER strap site {site}: fixed common depth {base}")
                            prev = f"{nb}_f"
                        decl.append(f"    wire [{W - 1}:0] {nb};")
                        bank_cw = r8_ports[site]["width"]
                        r8cw_param = f", .CW({bank_cw})" if bank_cw != 4 else ""
                        body.append(f"    ot_dp_dly_cnt #(.W({W}), .DMAX({span}){r8cw_param}) u_{nb} (.clk(clk), "
                                    f".strap_cnt({site}), .d({prev}), .q({nb}));  // INNER strap-count bank "
                                    f"(depth = {base} + {site})")
                        r8banks[site] = (nb, sb)
                    nb, sb = r8banks[site]
                    return f"{nb}[{sb.index(i)}]"
                ps = psink.get((ci, pn, i))
                if ps is not None and d[4] and (d[1], d[2], d[4]) == ps[0] and d is self.sinks[(ci, pn, i)]:
                    # KV-D23-REACH pipe tail split: this pin reads the K-stage copy of its own core (trunk + copy = d[4])
                    pk, pbit, tag = ps
                    ckey = (pk, pbit, tag)
                    if ckey not in pcopies:
                        kd, wn = psplit[pk]["k"], dly_w[pk]
                        nm = short_id(f"pd{kd}_{wn}_{pbit}_{sv_id(tag)}_{pk[2]}", 100)
                        pcopies[ckey] = nm
                        decl.append(f"    wire [0:0] {nm};")
                        solo = psplit[pk].get("solo", {}).get((pbit, tag))
                        if solo is not None:        # SOLO-CORE: seats walk to the core; no tail-copy marker (see TS)
                            rows = TS.solo_site_rows(f"u_{nm}", solo["seats"])
                            ps_row.setdefault("sites", {}).update(rows)
                            solo["rec"].update(inst=f"u_{nm}", sites=rows)
                            body.append(f"    {TS.KEEP_MODULE} #(.W(1), .D({kd})) u_{nm} (.clk(clk), .d({wn}_t[{pbit}]), "
                                        f".q({nm}));  // solo-core copy {tag}: pipe tail, as-built relative timing")
                            return f"{nm}[0]"
                        if tag in psplit[pk]["cent"].get(pbit, {}):
                            ps_row.setdefault("sites", {}).update(TS.site_rows(f"u_{nm}", kd, psplit[pk]["cent"][pbit][tag]))
                        body.append(f"    {TS.KEEP_MODULE} #(.W(1), .D({kd})) u_{nm} (.clk(clk), .d({wn}_t[{pbit}]), "
                                    f".q({nm}));  // landing pad tail copy for core {tag}: pipe tail, as-built relative timing")
                    return f"{pcopies[ckey]}[0]"
                w = dly_w[(d[1], d[2], d[4])] if d[4] else drv_w[(d[1], d[2])]
                return f"{w}[{d[3]}]"
            if k == "x":
                L, j = self.bitpos[(d[1], p, d[2], d[3], d[4])]
                sp = getattr(self, "r8sp", {}).get((ci, pn, i))
                if sp is not None:              # R8 strap-pad site (OWNER 10-28): fixed base + strap-count bank
                    site, base, span, _cnt = sp
                    if reg:
                        self._et_err(f"registered_pins {p}: R8 strap pad on {F.cells[ci].path}.{pn}[{i}] needs "
                                        "flops a bare macro lacks")
                    if self.strap_pad_site(tn, site)[1] is not None:      # PAD-RING 12-25
                        return strap_pad_pin(site, None, j, ci, pn, i)
                    if site not in r8banks:
                        sb = sorted(b for (c2, p2, b), v in self.r8sp.items() if c2 == ci and p2 == pn and v[0] == site)
                        src = []
                        for b in sb:
                            db = self.sinks[(ci, pn, b)]
                            Lb, jb = self.bitpos[(db[1], p, db[2], db[3], db[4])]
                            src.append(f"{Lb['iname']}_q[{jb}]")
                        nb = short_id(f"r8b_{site}", 100)
                        extend_rider_bank(ci, pn, sb, src, nb)
                        W = len(src)
                        prev = _concat(src)
                        if base:
                            decl.append(f"    wire [{W - 1}:0] {nb}_f;")
                            body.append(f"    ot_dp_dly #(.W({W}), .D({base})) u_{nb}_f (.clk(clk), .d({prev}), "
                                        f".q({nb}_f));  // R8 strap site {site}: fixed common pad {base}")
                            prev = f"{nb}_f"
                        decl.append(f"    wire [{W - 1}:0] {nb};")
                        bank_cw = r8_ports[site]["width"]
                        r8cw_param = f", .CW({bank_cw})" if bank_cw != 4 else ""
                        body.append(f"    ot_dp_dly_cnt #(.W({W}), .DMAX({span}){r8cw_param}) u_{nb} (.clk(clk), "
                                    f".strap_cnt({site}), .d({prev}), .q({nb}));  // R8 strap-count bank "
                                    f"(pad = {base} + {site})")
                        r8banks[site] = (nb, sb)
                    nb, sb = r8banks[site]
                    return f"{nb}[{sb.index(i)}]"
                die_add = getattr(self, "die_bits", {}).get((ci, pn, i), 0) if len(d) > 7 else 0
                if die_add and (reg or PT is not None or (ci, pn, i) in getattr(self, "r8sp", {}) or
                                (L["iname"], j, d[7]) in tail_dec):
                    self._et_err(f"DIEPAD {F.cells[ci].path}.{pn}[{i}]: die stages are not supported with registered pins, "
                                 "pad trees, strap banks or tail repl (tail split is supported: the die stages come off the trunk)")
                    die_add = 0
                if reg and len(d) > 7 and (d[7] if PT is None else d[7] - PT[(id(L), j)]):
                    self._et_err(f"registered_pins {p}: landing pad on {F.cells[ci].path}.{pn}[{i}] needs flops a "
                                    "bare macro lacks")
                if len(d) > 7 and PT is not None:      # PAD_TREE: tap of the in-lane bit's line
                    return tap(f"{L['iname']}_q[{j}]", f"{L['iname']}_{j}", d[7] - PT[(id(L), j)])
                if len(d) > 7 and (L["iname"], j, d[7]) in tail_dec and ci in tail_dec[(L["iname"], j, d[7])]:
                    # TAIL-REPL: stages 1..D-1 shared, last stage one copy per consumer-core cluster (same latency)
                    cl = tail_dec[(L["iname"], j, d[7])][ci]
                    key = (L["iname"], j, d[7], cl)
                    if key not in pads:
                        pre = d[7] - 1
                        if pre:
                            pk = (L["iname"], j, pre)
                            if pk not in pads:
                                pn_ = short_id(f"pd{pre}_{L['iname']}_{j}", 100)
                                pads[pk] = pn_
                                decl.append(f"    wire [0:0] {pn_};")
                                body.append(f"    ot_dp_dly #(.W(1), .D({pre})) u_{pn_} (.clk(clk), .d({L['iname']}_q[{j}]), "
                                            f".q({pn_}));  // landing pad: as-built relative timing")
                            src = f"{pads[pk]}[0]"
                        else:
                            src = f"{L['iname']}_q[{j}]"
                        nm = short_id(f"pd{d[7]}_{L['iname']}_c{cl}_{j}", 100)
                        pads[key] = nm
                        decl.append(f"    wire [0:0] {nm};")
                        body.append(f"    ot_dp_dly #(.W(1), .D(1)) u_{nm} (.clk(clk), .d({src}), "
                                    f".q({nm}));  // TAIL-REPL: last pad stage copy, consumer cluster {cl}")
                    return f"{pads[key]}[0]"
                if len(d) > 7 and d[7] - die_add == 0 and tsplit.get((L["iname"], j, d[7])) is None:
                    return f"{L['iname']}_q[{j}]"       # DIEPAD: every stage of this bit is a die-top station
                if len(d) > 7:          # landing pad (land_align): shared per (in-bus bit, pad)
                    key = (L["iname"], j, d[7] - die_add)
                    sp = tsplit.get((L["iname"], j, d[7]))
                    if sp is not None and die_add and d[7] - die_add < sp[0]:
                        sp = None       # DIEPAD: the unit keeps fewer stages than one tail copy: plain (unsplit) pad of what is left
                    if sp is not None and ci in sp[1]:
                        # KV-PAD-TAIL-SPLIT (opt-in asbuilt.land_pad_tail_split): shared trunk + one K-stage tail copy per
                        # consumer hard core; trunk + copy = d[7] stages, so the sink's depth is the shared pad's
                        kd, tag = sp[0], sp[1][ci]
                        bkey = (L["iname"], j, d[7]) + (tag,)
                        if bkey not in pads:
                            src = f"{L['iname']}_q[{j}]"
                            if d[7] - die_add > kd:          # DIEPAD: the die stages are the head of the trunk
                                src = f"{ts_trunk(L['iname'], j, d[7] - die_add - kd)}[0]"
                            nm = short_id(f"pd{kd}_{L['iname']}_{j}_{sv_id(tag)}_{d[7]}", 100)
                            pads[bkey] = nm
                            decl.append(f"    wire [0:0] {nm};")
                            ts_rec = self.__dict__.setdefault("_pad_tail_split", {}).get(tn)
                            if ts_rec is not None and tag in ts_cent.get(key, {}):
                                ts_rec.setdefault("sites", {}).update(TS.site_rows(f"u_{nm}", kd, ts_cent[key][tag]))
                            body.append(f"    {TS.KEEP_MODULE} #(.W(1), .D({kd})) u_{nm} (.clk(clk), .d({src}), "
                                        f".q({nm}));  // landing pad tail copy for core {tag}: as-built relative timing")
                        return f"{pads[bkey]}[0]"
                    if key not in pads:
                        nm = short_id(f"pd{d[7] - die_add}_{L['iname']}_{j}", 100)
                        pads[key] = nm
                        decl.append(f"    wire [0:0] {nm};")
                        body.append(f"    ot_dp_dly #(.W(1), .D({d[7] - die_add})) u_{nm} (.clk(clk), .d({L['iname']}_q[{j}]), "
                                    f".q({nm}));  // landing pad: as-built relative timing")
                    return f"{pads[key]}[0]"
                return f"{L['iname']}_q[{j}]"
            if k == "clk":
                return self.cport(p, d[1])
            if k == "rst":
                reset = core_reset.get((ci, pn), "rst_n")
                if (ci, pn) not in core_reset and F.cells[ci].path in inst_rst:
                    reset = inst_rst[F.cells[ci].path]
                if d[1] == "low":
                    return reset
                if reset != "rst_n":
                    return f"~({reset})"
                need_rst = True
                return "rst"
            if k == "rootpad":
                # declared analog load of the raw die reset pad (PLL por_n): only in the reset ROOT partition, where
                # arst_n IS the pad (its other load is the root synchroniser u_rst_root)
                if rtree is None or rtree.get("entry") != "sync" or self.wavefront_plan() is None or \
                        p != RT.wf_plan(self.wavefront_plan())["root"]:
                    self._et_err(f"die reset pad analog load {F.cells[ci].path}.{pn}[{i}] in partition {p}: the raw "
                                    "pad exists only in the reset root partition")
                return "arst_n"
            if k == "start":
                if rtree is None or rtree.get("start_tap") is None:
                    self._et_err(f"START consumer {F.cells[ci].path}.{pn}[{i}] in partition {p} (type {tn}): only "
                                    "a reset.start_role 'bootstrap' type publishes a local START tap; a mission type's "
                                    "control state is already START-gated")
                    return "1'b0"
                return f"start_t{rtree['start_tap']}"
            if k == "strap":
                nm, _w = pnames[("strap", self.rel_of(ci), pn)]
                return f"{nm}[{i}]"
            if k == "plan":
                if render is None:
                    self._et_err(f"plan-driven sink {self.F.cells[ci].path}.{pn}[{i}] in a partition without plan cells")
                    return "1'b0"
                return render(d[1])
            if k == "top" and d[1] in F.top_ports:
                role = self.io_role(p, d[1]) if self.ab.get("io_roles") else d[1]
                return f"io_{sv_id(role)}[{d[2]}]"
            if k == "literal":
                return f"1'b{d[1]}"
            if k in ("tied", "top", "err"):
                # never a constant: an unresolved bit stays an undriven wire, reported (bind_report proof)
                nm = f"ub_{len(ub)}"
                ub.append(nm)
                decl.append(f"    wire {nm};  // UNBOUND {k}: {self.F.cells[ci].path}.{pn}[{i}] (see bind_report errors)")
                return nm
            if k in ("or", "and"):
                key = d
                if key not in orn:
                    nm = f"{k}_{len(orn)}"
                    orn[key] = nm
                    decl.append(f"    wire {nm};")
                    ins = [expr(x, ci, pn, i) for x in d[1]]
                    body.append(f"    ot_dp_{k} #(.N({len(ins)})) u_{nm} (.a({_concat(ins)}), .y({nm}));  // re-emitted "
                                + ("fault OR" if k == "or" else "AND join"))
                return orn[key]
            self._et_err(f"no expression for {d}")
            return "1'b0"
        # DIE-KV-67 PC reset safe form (opt-in core_splits[].reset_gate): pin <= lane & nearest wavefront tap, one flop per
        # (leaf, driver); ot_dp_rgate traces through d, so the bind proof still sees the as-built driver.
        core_gate_ports, core_gates = {}, {}
        if self.ab.get("core_splits"):
            import bind_core_split
            core_gate_ports = bind_core_split.gate_ports(self.ab["core_splits"])

        import bind_core_split, bind_leaf_reset
        try:
            leaf_reset_rules = bind_leaf_reset.selected(self.ab.get("reset_gate_bindings"), tn, t.get("hard_cores", []))
        except ValueError as exc:
            raise BindError(f"LEAF_RESET {tn}: {exc}") from exc
        for rule in leaf_reset_rules:
            core_gate_ports[rule["module"]] = tuple(set(core_gate_ports.get(rule["module"], ())) | set(rule["ports"]))

        leaf_gates = {}

        def core_reset_gate(x, c, r, pn):
            try:
                anchor = bind_leaf_reset.resolve(leaf_reset_rules, c.module, r, pn)
            except ValueError as exc:
                raise BindError(f"LEAF_RESET {tn}: {exc}") from exc
            # Separate namespace keeps all existing hard-core gate identities stable.
            gates = leaf_gates if anchor is not None else core_gates
            prefix = "lrg" if anchor is not None else "prg"
            key = (r, x)
            if key not in gates:
                names = (anchor,) if anchor is not None else (r, r.removeprefix("u_"))
                hc = next((h for h in t.get("hard_cores", []) if h["inst"] in names), None)
                if rtree is None or hc is None:
                    raise BindError(f"CORE_SPLIT reset_gate {tn}/{r}: needs a wavefront tree and a plan hard core row")
                w, h = hc["outline_um"]
                o = hc["origin_um"]
                try:
                    tap_net = bind_core_split.gate_tap(rtree["relays"], (o[0] + w / 2, o[1] + h / 2), RT.consumer_count(rtree))
                except ValueError as exc:
                    raise BindError(f"CORE_SPLIT {tn}/{r}: {exc}") from exc
                nm = short_id(f"{prefix}_{sv_id(r)}_{len(gates)}", 100)
                gates[key] = nm
                decl.append(f"    wire {nm};")
                body.append(f"    ot_dp_rgate u_{nm} (.clk(clk), .d({x}), .run({tap_net}), .q({nm}));  "
                            f"// PC reset safe form: lane & wavefront tap")
            return gates[key]

        # KV-PAD-TAIL-SPLIT (opt-in asbuilt.land_pad_tail_split, bind_pad_tail_split.py; absent = nothing here runs):
        # (in-bus bit, pad) -> (K, {consumer leaf ci: hard core inst}) for the pads whose consumer pins sit on several
        # plan hard cores more than min_spread_um apart.  Only the emitted pad instances change; self.sinks is not touched.
        tsplit = {}
        ts_cent = {}
        bcopy = {}
        if ts_on:
            ts_r8 = getattr(self, "r8sp", {})
            ts_cons, ts_other = defaultdict(list), defaultdict(list)
            # REACH (class D 11-19, sub-keys "route" / "require_reach"; both absent = nothing below changes)
            ts_reach_on = ts_cfg["route"] or ts_cfg["require_reach"]
            ts_boxes = TS.core_boxes(t.get("hard_cores")) if ts_cfg["route"] else None
            ts_zero, ts_reach = defaultdict(list), {}
            ts_lpad = {L["iname"]: lane_pad(L) for L in self.in_bus[p] if not L.get("spine")} if ts_reach_on else {}

            def ts_reach_row(key, by):
                if not by or key[0] not in ts_lpad:
                    return
                have = key[2] + ts_lpad[key[0]]
                rr = TS.reach(have, by, ts_cfg, TS.src_xy(t, key[0]), ts_boxes)
                e = ts_reach.setdefault(key[0], dict(pads=0, need=0, min_pad=have, short=0, short_pads=0))
                e["pads"] += 1
                e["need"] = max(e["need"], rr["need"])
                e["min_pad"] = min(e["min_pad"], have)
                e["short"] = max(e["short"], rr["short"])
                e["short_pads"] += 1 if rr["short"] else 0

            def ts_walk(d, ci, pn, i):
                if d[0] in ("or", "and"):
                    for x in d[1]:
                        ts_walk(x, ci, pn, i)
                elif d[0] == "x" and (len(d) > 7 or (ci, pn, i) in ts_r8):
                    L, j = self.bitpos[(d[1], p, d[2], d[3], d[4])]
                    cls = ("r8_strap" if (ci, pn, i) in ts_r8 else "registered" if reg else "pad_tree" if PT is not None
                           else "position_bank" if PB.spec(self, ci, pn) else None)
                    if cls is None:
                        ts_cons[(L["iname"], j, d[7])].append((ci, pn, i))
                    else:
                        ts_other[(cls, L["iname"], j)].append((ci, pn, i))
                elif d[0] == "x" and ts_reach_on and not reg and PT is None and \
                        (d[1], p, d[2], d[3], d[4]) in self.bitpos:
                    # REACH record only: a crossing bit read with no landing pad (the in-boundary flop itself)
                    L, j = self.bitpos[(d[1], p, d[2], d[3], d[4])]
                    ts_zero[(L["iname"], j, 0)].append((ci, pn, i))

            for ci in self.members[p]:
                if self.rel_of(ci) in invalid_id_leaves:
                    continue
                for pn, bits in F.cells[ci].ports.items():
                    if G.dirs[ci].get(pn) == "input":
                        for i in range(len(bits)):
                            ts_walk(self.sinks[(ci, pn, i)], ci, pn, i)

            def ts_cores(us):
                by, per = {}, {}
                for ci, pn, i in us:
                    inst, xy = TS.pin_xy(ts_tab, self.rel_of(ci), pn, i, len(F.cells[ci].ports[pn]))
                    if inst is None:
                        inst, xy = TS.leaf_xy(ts_ltab, self.rel_of(ci))
                    if inst is not None:
                        by.setdefault(inst, []).append(xy)
                        per[ci] = inst
                return by, per

            ts_row = dict(pads=len(ts_cons), split_pads=0, copies=0, extra_flops=0, max_spread_um=0.0, tail_depths={},
                          shared_readers=0, not_covered=dict(r8_strap=0, registered=0, pad_tree=0, position_bank=0))
            for key in sorted(ts_zero):
                if key not in ts_cons:
                    ts_reach_row(key, ts_cores(ts_zero[key])[0])
            for key in sorted(ts_cons):
                by, per = ts_cores(ts_cons[key])
                if ts_reach_on:
                    ts_reach_row(key, by)
                ks = TS.tail_depth(key[2], by, ts_cfg, ts_boxes)
                if ks is None:
                    continue
                tsplit[key] = (ks[0], per)
                ts_cent[key] = TS.centroids(by)
                ts_row["split_pads"] += 1
                ts_row["copies"] += len(by)
                ts_row["extra_flops"] += (len(by) - 1) * ks[0]
                ts_row["max_spread_um"] = max(ts_row["max_spread_um"], round(ks[1], 3))
                ts_row["tail_depths"][str(ks[0])] = ts_row["tail_depths"].get(str(ks[0]), 0) + 1
                ts_row["shared_readers"] += sum(1 for ci, _pn, _i in ts_cons[key] if ci not in per)
            # TRUNK-CHAIN (FABLE-FIX-KV-PV 11-20): the trunks of one in-bus bit are ONE chain of kept stages.  Before, each split
            # pad had its own plain ot_dp_dly trunk from <bus>_q[j]; Yosys opt_merge then folded the stages of a deeper trunk into
            # the (* keep *) tail-copy flops of a shallower pad (same function: reg^n of the same bit), so the deeper pad's copies
            # read a flop sited at ANOTHER core's pins (kv3_pv_v8 D25e kits: 194 copy flops on 32 command buses, OT_TAIL_SITE
            # merged 32, TT setup -1223 ps on u_pd3_..pvg1_p2_12 -> ..pvg0_p2_13, 43 um apart).  Now trunk depth T of a bit starts
            # at the end of the next shallower trunk of that bit (kept stages, D = T - T_prev), equal depths share one trunk, and
            # no stage can merge into a copy.  Same depths, same flop count or fewer, same names (u_pd<T>_<bus>_<j>_t_<pad>).
            ts_depths, ts_trunks, ts_trunk_end = defaultdict(set), {}, {}
            for (tb, tj, tpad), (tk, _per) in tsplit.items():
                tdas = {getattr(self, "die_bits", {}).get(c, 0) for c in ts_cons[(tb, tj, tpad)]}      # DIEPAD: die stages leave the trunk
                if len(tdas) > 1:
                    self._et_err(f"DIEPAD {tb}[{tj}] pad {tpad}: the consumers of one tail-split pad owe different die stages {sorted(tdas)}")
                tda = min(tdas)
                if tpad - tda > tk:
                    ts_depths[(tb, tj)].add((tpad - tda - tk, tpad))

            def ts_trunk(bus, j, T):
                k = (bus, j, T)
                if k in ts_trunks:
                    return ts_trunks[k]
                rows = sorted(ts_depths[(bus, j)])
                prev = [x for x, _ in rows if x < T]
                pad_n = min(pd for x, pd in rows if x == T)
                if prev:
                    src, D = f"{ts_trunk(bus, j, prev[-1])}[0]", T - prev[-1]
                else:
                    src, D = f"{bus}_q[{j}]", T
                nm = short_id(f"pd{T}_{bus}_{j}_t_{pad_n}", 100)
                pads[(bus, j, pad_n, None)] = nm
                ts_trunks[k] = nm
                if ts_cfg["trunk_seats"]:
                    # TRUNK-SEATS (opt-in sub-key "trunk_seats"; QC-FEV1FLAT-RE 11-25): plan rows for the trunk stages, from the
                    # in-boundary flop (or the end of the shallower trunk) to the L1 centre of the pad's consumer pins
                    cp = [xy for v in ts_cores(ts_cons[(bus, j, pad_n)])[0].values() for xy in v]
                    ts_end = TS.l1_centre(cp)
                    ts_src = ts_trunk_end.get((bus, j, prev[-1])) if prev else TS.src_xy(t, bus)
                    ts_rec2 = self.__dict__.setdefault("_pad_tail_split", {}).get(tn)
                    if ts_src is not None and ts_rec2 is not None:
                        tr, th = TS.trunk_site_rows(f"u_{nm}", D, ts_src, ts_end)
                        ts_rec2.setdefault("sites", {}).update(tr)
                        tt = ts_rec2.setdefault("trunk_seats", dict(trunks=0, max_hop_um=0.0))
                        tt["trunks"] += 1
                        tt["max_hop_um"] = max(tt["max_hop_um"], th)
                    ts_trunk_end[(bus, j, T)] = ts_end
                decl.append(f"    wire [0:0] {nm};")
                body.append(f"    {TS.KEEP_MODULE} #(.W(1), .D({D})) u_{nm} (.clk(clk), .d({src}), "
                            f".q({nm}));  // landing pad trunk: shared stages of pad {pad_n} (tail split)")
                return nm
            for key in sorted(ts_other):
                by, _per = ts_cores(ts_other[key])
                if TS.tail_depth(1, by, ts_cfg) is not None:
                    ts_row["not_covered"][key[0]] += 1
            if ps_row is not None:
                ts_row["pipes_split"] = ps_row               # KV-D23-REACH: only with the "pipes" sub-key
            if ts_reach_on:
                ts_row["reach"] = dict(hop_um=ts_cfg["hop_um"], route=ts_cfg["route"],
                                       buses=dict(sorted(ts_reach.items())))
            self.__dict__.setdefault("_pad_tail_split", {})[tn] = ts_row
            ts_short = {b: e["short"] for b, e in sorted(ts_reach.items()) if e["short"]}
            if ts_cfg["require_reach"] and ts_short:
                self._et_err(f"land_pad_tail_split {tn}: landing pad shorter than the reach needs at hop "
                                f"{ts_cfg['hop_um']:g} um (bus: stages short) {ts_short}: raise the pad where its law "
                                "lives (R8 owner table, KV PV kv_pv_col_pads.py --min-pad / kv_pv_v_pads.py "
                                "--e-min-pad) or add lane cycles")
            if ts_cfg["wire_leaves"]:
                # BIN-COPY (N4.1, land_pad_tail_split.wire_leaves): an in-boundary flop bit (pad 0) that reaches the pins
                # of several far hard cores through a proven pure-wiring leaf gets one kept copy of that flop per core
                # (same d bit, same edge: 0 added cycles); the core pin reads its copy instead of the leaf output.
                import gen_rtl as _GR
                bc_cons, bc_via = defaultdict(list), {}
                for cj in self.members[p]:
                    if self.rel_of(cj) in invalid_id_leaves:
                        continue
                    for pn, bits in F.cells[cj].ports.items():
                        if G.dirs[cj].get(pn) != "input":
                            continue
                        for i in range(len(bits)):
                            d = self.sinks[(cj, pn, i)]
                            if d[0] != "int" or d[4] or F.cells[d[1]].module not in ts_cfg["wire_leaves"] or \
                                    (cj, pn, i) in getattr(self, "isp", {}):
                                continue
                            wl = d[1]
                            src = self._wire_leaf(F.cells[wl].module).get((d[2], d[3]))
                            if src is None:
                                continue
                            ds = self.sinks[(wl, src[0], src[1])]
                            if ds[0] != "x" or len(ds) > 7 or (wl, src[0], src[1]) in ts_r8 or reg or PT is not None \
                                    or PB.spec(self, wl, src[0]):
                                continue
                            L, j = self.bitpos[(ds[1], p, ds[2], ds[3], ds[4])]
                            if L.get("spine") or L.get("plan") or lane_pad(L) > 0 or _GR.hold_hb4(t, L["iname"]):
                                continue                       # the leaf does not read the in-boundary flop itself
                            bc_cons[(L["iname"], j)].append((cj, pn, i))
                            bc_via[(cj, pn, i)] = (wl, d[2], d[3], src[0], src[1])
                bc_row = dict(bits=0, copies=0, sinks=0, max_spread_um=0.0)
                for key in sorted(bc_cons):
                    by, per = ts_cores(bc_cons[key])
                    s_um = TS.bin_spread(by, ts_cfg)
                    if s_um is None:
                        continue
                    cent = TS.centroids(by)
                    names = {}
                    for tag in sorted(by):
                        nm = short_id(f"pd1_{key[0]}_{key[1]}_{sv_id(tag)}_0", 100)
                        if nm in pads.values() or nm in names.values():
                            self._et_err(f"land_pad_tail_split {tn}: bin copy name {nm} collides")
                        names[tag] = nm
                        decl.append(f"    wire [0:0] {nm};")
                        body.append(f"    {TS.KEEP_MODULE} #(.W(1), .D(1)) u_{nm} (.clk(clk), .d({key[0]}[{key[1]}]), "
                                    f".q({nm}));  // landing pad tail copy for core {tag}: copy of the in-boundary flop "
                                    f"u_bin_{key[0]} q[{key[1]}] (BIN-COPY, 0 added cycles)")
                        ts_row.setdefault("sites", {}).update(TS.site_rows(f"u_{nm}", 1, cent[tag]))
                    for cj, pn, i in bc_cons[key]:
                        if cj not in per:
                            continue                           # not a plan hard core: keeps reading the leaf output
                        bcopy[(cj, pn, i)] = f"{names[per[cj]]}[0]"
                        self.declare_bin_copy(tn, p, cj, pn, i, *bc_via[(cj, pn, i)])
                        bc_row["sinks"] += 1
                    bc_row["bits"] += 1
                    bc_row["copies"] += len(by)
                    bc_row["max_spread_um"] = max(bc_row["max_spread_um"], round(s_um, 3))
                ts_row["bin_copies"] = bc_row
        # LAND-INTRA-STATIONS (opt-in asbuilt.land_intra_stations, bind_intra_stations.py; absent = nothing here runs):
        # per bit of a named intra-partition driver -> load net (and its `with` companions) one ot_dp_dly_keep of D
        # stages, sited from the sites file; the D cycles are DECLARED per sink bit (bind_core_input_pipe.json, which
        # bind_verify adds to the as-built depth).  self.sinks is not touched.
        lis = {}
        lis_cfg = self._lis_config()
        if lis_cfg is not None and IS.selected(lis_cfg, tn):
            try:
                lis_nets = IS.type_sites(lis_cfg, tn)
            except ValueError as exc:
                raise BindError(str(exc)) from exc
            if reg:
                self._et_err(f"{IS.KEY} {tn}: registered_pins partition {p}: stations need flops a bare macro lacks")

            def lis_leaf(name, what):
                hit = [ci for ci in self.members[p]
                       if IS.leaf_match(name, self.rel_of(ci), short_id("u_" + self.rel_of(ci), 90))]
                if len(hit) != 1:
                    self._et_err(f"{IS.KEY} {tn}: {what} leaf {name}: {len(hit)} bound leaves in partition {p}")
                    return None
                return hit[0]

            lis_row = dict(nets=[], stages={}, cells=0, flops=0, sites={})
            lis_names = set()
            lob = {}
            for n, regs in lis_nets:
                D = n["stages"]
                lis_row["stages"][n["label"]] = D
                if n["bus"] is not None:
                    # OUT-BUS net: `D` chained D=1 stations per bus bit fed by the named leaf output, before u_bout_<bus>
                    L = obus_lob.get(n["bus"])
                    if L is None:
                        self._et_err(f"{IS.KEY} {tn}: {n['label']}: partition {p} has no plain out bus {n['bus']} "
                                        "(spine / plan-cell / registered-pin buses carry no stations)")
                        continue
                    for (si, sp_), _bus in n["members"]:
                        cs = lis_leaf(si, "src")
                        if cs is None:      # BIND-ALL-ERRORS: recorded
                            continue
                        lbl = f"{si}.{sp_}->{IS.BUS}{n['bus']}"
                        if G.dirs[cs].get(sp_) != "output":
                            self._et_err(f"{IS.KEY} {tn}: {lbl}: not a leaf output")
                            continue
                        cells = []
                        for k, it in enumerate(L["items"]):
                            anchor = L["items"][L.get("rider_anchors", {}).get(k, k)]
                            if anchor[0] != "leaf" or anchor[1] != cs or anchor[2] != sp_:
                                continue
                            if (n["bus"], k) in lob:
                                self._et_err(f"{IS.KEY} {tn}: {lbl}: bus bit {k} is stationed twice")
                                continue
                            if core_link_src_depth(self.plan, tn, F.cells[cs].module, sp_, anchor[3]):
                                self._et_err(f"{IS.KEY} {tn}: {lbl}[{it[3]}]: the driver bit already carries a core_link_pipe")
                                continue
                            prev = f"{drv_w[(it[1], it[2])]}[{it[3]}]"
                            for kk in range(D):
                                # LATCHECK reads the chain by this name (u_lob_<bus>__<tag>_<k>): no short_id (it folds __)
                                nm = f"lob_{sv_id(n['bus'])}__{sv_id(self.rel_of(cs))}__{sv_id(it[2])}_{it[3]}_{kk}"
                                if nm in lis_names or len(nm) > 100:
                                    self._et_err(f"{IS.KEY} {tn}: station name {nm} collides / is not a chain name")
                                lis_names.add(nm)
                                decl.append(f"    wire [0:0] {nm};")
                                body.append(f"    {TS.KEEP_MODULE} #(.W(1), .D(1)) u_{nm} (.clk(clk), .d({prev}), .q({nm}));  "
                                            f"// out-bus station {lbl}[{it[3]}] stage {kk}: +1 lane cycle (lane fixed_cycles)")
                                lis_row["sites"].update(IS.bus_stage_rows(f"u_{nm}", regs[kk]))
                                cells.append(f"u_{nm}")
                                prev = f"{nm}[0]"
                            lob[(n["bus"], k)] = prev
                        if not cells:
                            self._et_err(f"{IS.KEY} {tn}: {lbl}: the leaf output feeds no bit of out bus {n['bus']}")
                        lis_row["nets"].append(dict(src=f"{si}.{sp_}", dst=IS.BUS + n["bus"], group=n["label"],
                                                    width=len(cells) // D, stages=D, cells=cells))
                        lis_row["cells"] += len(cells)
                        lis_row["flops"] += len(cells)
                    continue
                for (si, sp_), (di, dp) in n["members"]:
                    cs, cd = lis_leaf(si, "src"), lis_leaf(di, "dst")
                    if cs is None or cd is None:      # BIND-ALL-ERRORS: recorded
                        continue
                    lbl = f"{si}.{sp_}->{di}.{dp}"
                    if G.dirs[cs].get(sp_) != "output" or G.dirs[cd].get(dp) != "input":
                        self._et_err(f"{IS.KEY} {tn}: {lbl}: not a leaf output -> leaf input pin pair")
                        continue
                    md = F.cells[cd].module
                    if dp in core_input_lockup(self.plan, tn, md) or core_link_pipe(self.plan, tn, md, dp):
                        self._et_err(f"{IS.KEY} {tn}: {lbl}: the load port already carries core_input_lockup / "
                                        "core_link_pipe")
                        continue
                    width = len(F.cells[cd].ports[dp])
                    cells = []
                    for i in range(width):
                        d = self.sinks[(cd, dp, i)]
                        if d[0] != "int" or d[1] != cs or d[2] != sp_ or d[4] or (cd, dp, i) in getattr(self, "isp", {}):
                            self._et_err(f"{IS.KEY} {tn}: {lbl}[{i}] is not a direct driver -> load net "
                                            f"(load reads {d[0]}{'' if d[0] != 'int' else ' ' + self.rel_of(d[1]) + '.' + d[2]})")
                            continue
                        if core_link_src_depth(self.plan, tn, F.cells[cs].module, sp_, d[3]):
                            self._et_err(f"{IS.KEY} {tn}: {lbl}[{i}]: the driver bit already carries a core_link_pipe")
                            continue
                        nm = short_id(f"lis{D}_{self.rel_of(cd)}__{dp}_{i}", 100)
                        if nm in lis_names:
                            self._et_err(f"{IS.KEY} {tn}: station name {nm} collides")
                        lis_names.add(nm)
                        decl.append(f"    wire [0:0] {nm};")
                        body.append(f"    {TS.KEEP_MODULE} #(.W(1), .D({D})) u_{nm} (.clk(clk), .d({drv_w[(cs, sp_)]}[{d[3]}]), "
                                    f".q({nm}));  // intra station {lbl}[{i}]: +{D} DECLARED cycle(s)")
                        lis[(cd, dp, i)] = f"{nm}[0]"
                        if riders and (cd, dp) in riders.groups:
                            self.__dict__.setdefault("_rider_lis_depth", {})[(cd, dp, i)] = D
                        self.declare_core_input_pipe(tn, p, cd, dp, D, bit=i)
                        lis_row["sites"].update(IS.site_rows(f"u_{nm}", regs))
                        cells.append(f"u_{nm}")
                    lis_row["nets"].append(dict(src=f"{si}.{sp_}", dst=f"{di}.{dp}", group=n["label"], width=width,
                                                stages=D, cells=cells))
                    lis_row["cells"] += width
                    lis_row["flops"] += width * D
            for bn, L in sorted(obus_lob.items()):
                W = L["width"]
                miss = [k for k in range(len(L["items"])) if (bn, k) not in lob]
                if miss:
                    self._et_err(f"{IS.KEY} {tn}: out bus {bn}: {len(miss)} d bit(s) carry no station, e.g. item "
                                    f"{miss[0]} (one bus = one latency: every bit must be covered)")
                    continue
                body.append(f"    ot_dp_st #(.W({W})) u_bout_{bn} (.clk(clk), .rst_n(rst_n), "
                            f".d({_concat([lob[(bn, k)] for k in range(len(L['items']))])}), .ea(rst_n), "
                            f".q({bn}[{W - 1}:0]), .eq({bn}[{W}]));  // d through {lob_bus[bn]} out-bus station stage(s)")
                lis_row.setdefault("out_bus", {})[bn] = lob_bus[bn]
            if any(bc in lis for bc in bcopy):
                self._et_err(f"{IS.KEY} {tn}: a stationed load pin is also a land_pad_tail_split bin-copy sink")
            self.__dict__.setdefault("_intra_stations", {})[tn] = lis_row
        insts = []
        lrf = None
        if self.types[tn].get("leaf_reset_from"):      # opt-in: a hard core's reset pin from another leaf's reset output
            import leaf_reset_from
            lrf = leaf_reset_from.Links(self.types[tn], tn, self._et_err)
        lov = None
        if self.types[tn].get("leaf_output_via"):      # opt-in: a leaf output bit takes a detour through another leaf (clock crossing)
            import leaf_output_via
            lov = leaf_output_via.Links(self.types[tn], tn, self._et_err)
        lic = None
        if self.types[tn].get("leaf_input_copies"):    # opt-in: kept copies of an in-boundary register bit with a wide fan-out
            import leaf_input_copies
            lic = leaf_input_copies.Copies(self.types[tn], tn, self._et_err)
        for ci in sorted(self.members[p], key=lambda ci: self.rel_of(ci)):
            c = F.cells[ci]
            r = self.rel_of(ci)
            if r in invalid_id_leaves:
                continue  # all-gaps only: ID error already recorded; never synthesize replacement straps
            conns = []
            for pn, bits in sorted(c.ports.items()):
                dd = G.dirs[ci].get(pn)
                if dd == "output":
                    conns.append((pn, self.pc.intercept(p, (r, sv_id(r)), pn, "output", drv_w[(ci, pn)], len(bits), body)
                                  if self.pc else drv_w[(ci, pn)]))     # PV-ELASTIC: plan_cells intercepts[] (absent = as before)
                elif dd == "input":
                    e = [expr(self.sinks[(ci, pn, i)], ci, pn, i) for i in range(len(bits))]
                    if pn in core_gate_ports.get(c.module, ()):
                        e = [core_reset_gate(x, c, r, pn) for x in e]
                    lpd, rdo = self.input_link_depths(ci, pn, tn, record=True)
                    # QC-PLAN-R8 11-20: on a core_input_lockup port the relay_depth stages (u_y_xd_*) go on the per-bit wires BEFORE the
                    # u_pc_nk pipe register (and latch): the pc register stays the last stage at the pin (core_input_anchor FIRM) and the
                    # relay stages split the long leg ahead of it (core_input_chain.tcl spreads d<N> + xd to the pc register); the per-bit
                    # declaration stays relay D + npipe.  Every other link pipe keeps its place after the lockup, so RTL without relay_depth
                    # rows is byte-identical.
                    attached = riders.groups.get((ci, pn), ()) if riders else ()
                    emit_width = len(bits) + len(attached)
                    if attached:
                        from bind_riders import emit_inputs
                        e, lpd, rdo = emit_inputs(self, attached, p, tn, ci, pn, e, lpd, rdo, expr,
                                                  drv_w, decl, body, lis, core_gate_ports, core_reset_gate,
                                                  rider_bank_values)
                    lp_pre = pn in core_input_lockup(self.plan, tn, c.module) and any(rdo)

                    def emit_lp(e, want):
                        """the link-pipe / relay_depth stages of the groups selected by want(rd_) on per-bit list e -> new e"""
                        if not (lpd and any(lpd)):
                            return e
                        if len(e) == 1 and emit_width > 1:     # the pipe / latch collapsed e to one bus: back to per-bit before indexing
                            e = [f"{e[0]}[{i_}]" for i_ in range(emit_width)]
                        e = list(e)
                        for k_, (depth, rd_) in enumerate(sorted({(x_, rdo[i_]) for i_, x_ in enumerate(lpd) if x_})):
                            if not want(rd_):
                                continue
                            idx = [i_ for i_, x_ in enumerate(lpd) if x_ == depth and rdo[i_] == rd_]
                            lp = short_id(f"lp_{sv_id(r)}_{pn}_{k_}", 100)
                            decl.append(f"    wire [{len(idx) - 1}:0] {lp};")
                            if rd_:
                                # relay_depth: D separate single-stage instances (u_y_xd_*), each its own relay_mid group
                                prev = _concat([e[i_] for i_ in idx])
                                for s_ in range(depth):
                                    last = s_ == depth - 1
                                    qn = lp if last else short_id(f"{lp}_s{s_}", 100)
                                    if not last:
                                        decl.append(f"    wire [{len(idx) - 1}:0] {qn};")
                                    lk_ = relay_depth_lockup(self.plan, tn, sv_id(r), pn)
                                    qf_ = short_id(f"{lp}_s{s_}_f", 100) if lk_ else qn
                                    if lk_:
                                        decl.append(f"    wire [{len(idx) - 1}:0] {qf_};")
                                    body.append(f"    ot_dp_dly #(.W({len(idx)}), .D(1)) "
                                                f"{short_id('u_y_xd_' + sv_id(r) + '_' + pn + '_' + str(k_) + '_' + str(s_), 100)} "
                                                f"(.clk(clk), .d({prev}), .q({qf_}));  "
                                                f"// relay_depth: stage {s_ + 1}/{depth} DECLARED on bits {idx[0]}..{idx[-1]}")
                                    if lk_:
                                        body.append(f"    ot_dp_lk #(.W({len(idx)})) "
                                                    f"{short_id('u_lk_xd_' + sv_id(r) + '_' + pn + '_' + str(k_) + '_' + str(s_), 100)} "
                                                    f"(.clk(clk), .d({qf_}), .q({qn}));  // relay_depth lockup latch")
                                    prev = qn
                            else:
                                # Keep the local register from merging into an identical distant consumer.
                                lp_mod = core_link_pipe_module(self.plan, tn)
                                body.append(f"    {lp_mod} #(.W({len(idx)}), .D({depth})) "
                                            f"{short_id('u_pc_lp_' + sv_id(r) + '_' + pn + '_' + str(k_), 100)} (.clk(clk), "
                                            f".d({_concat([e[i_] for i_ in idx])}), .q({lp}));  "
                                            f"// core_link_pipe: +{depth} DECLARED cycle(s) on bits {idx[0]}..{idx[-1]}")
                            for j_, i_ in enumerate(idx):
                                e[i_] = f"{lp}[{j_}]"
                                if i_ < len(bits):
                                    self.declare_core_input_pipe(tn, p, ci, pn, depth + int(core_input_pipe(
                                        self.plan, tn, c.module, pn) or 0)
                                        + (relay_depth_lockup_cycles(self.plan, tn, sv_id(r), pn) if rd_ else 0), bit=i_)   # LOCKUP-NEGEDGE
                        return e

                    if lp_pre:
                        e = emit_lp(e, bool)
                    if pn in core_input_lockup(self.plan, tn, c.module):
                        self.__dict__.setdefault("lockup_seen", set()).add(c.module)
                        self.__dict__.setdefault("typed_lockup_seen", set()).add((tn, c.module))
                        has_latch = core_input_latch(self.plan, tn, c.module, pn)
                        xbits = {i_ for i_ in core_input_latch_except_bits(self.plan, tn, c.module, pn) if i_ < emit_width} if has_latch else set()
                        if core_input_latch_dropped(self.plan, tn):
                            xbits = set(range(emit_width))  # no_latch: no bit gets a latch; the hb4 pads below still apply
                        if attached:
                            xbits.update(len(bits) + j for j, item in enumerate(attached) if item.anchor in xbits)
                        if xbits:
                            has_latch = False  # bit-level exception: the latch is emitted below for the other bits only
                        lk = short_id(f"lk_{sv_id(r)}_{pn}", 100)
                        if has_latch:
                            decl.append(f"    wire [{emit_width - 1}:0] {lk};")
                        npipe = core_input_pipe(self.plan, tn, c.module, pn)
                        if npipe:
                            pq = short_id(f"pq_{sv_id(r)}_{pn}", 100)
                            decl.append(f"    wire [{emit_width - 1}:0] {pq};")
                            body.append(f"    ot_dp_dly #(.W({emit_width}), .D({npipe})) "
                                        f"{short_id('u_pc_nk_' + sv_id(r) + '_' + pn, 100)} (.clk(clk), .d({_concat(e)}), "
                                        f".q({pq}));  // core_input_lockup pipe: +{npipe} DECLARED cycle(s)")
                            self.declare_core_input_pipe(tn, p, ci, pn, npipe)
                            e = [pq]
                        if xbits:
                            keep_ = [i_ for i_ in range(emit_width) if i_ not in xbits]
                            if len(e) == 1 and emit_width > 1:
                                e = [f"{e[0]}[{i_}]" for i_ in range(emit_width)]
                            e = list(e)
                            if keep_:
                                lk = short_id(f"lk_{sv_id(r)}_{pn}", 100)
                                decl.append(f"    wire [{len(keep_) - 1}:0] {lk};")
                                body.append(f"    ot_dp_lk #(.W({len(keep_)})) {short_id('u_lk_nk_' + sv_id(r) + '_' + pn, 100)} "
                                            f"(.clk(clk), .d({_concat([e[i_] for i_ in keep_])}), .q({lk}));  "
                                            f"// core_input_lockup (NK hold class), bits {sorted(xbits)} keep the pipe register only")
                                for j_, i_ in enumerate(keep_):
                                    e[i_] = f"{lk}[{j_}]"
                            for i_ in sorted(xbits):
                                npad = core_input_latch_except_hb4(self.plan, tn, c.module, pn,
                                                                   i_ if i_ < len(bits) else attached[i_ - len(bits)].anchor)
                                if npad:
                                    pw = short_id(f"lkpad_{sv_id(r)}_{pn}_{i_}", 100)
                                    decl.append(f"    wire {pw};")
                                    body.append(f"    ot_dp_hd #(.W(1), .N({npad})) "
                                                f"{short_id('u_hdly_lk_' + sv_id(r) + '_' + pn + '_' + str(i_), 100)} "
                                                f"(.a({e[i_]}), .y({pw}));  // latch_except_hb4: {npad} x HB4, no cycle")
                                    e[i_] = pw
                        if has_latch:
                            body.append(f"    ot_dp_lk #(.W({emit_width})) {short_id('u_lk_nk_' + sv_id(r) + '_' + pn, 100)} "
                                        f"(.clk(clk), .d({_concat(e)}), .q({lk}));  // core_input_lockup (NK hold class)")
                            e = [lk]
                    e = emit_lp(e, (lambda rd_: not rd_) if lp_pre else (lambda rd_: True))
                    if attached:
                        if len(e) == 1:
                            e = [f"{e[0]}[{i}]" for i in range(emit_width)]
                        for j, value in enumerate(e[len(bits):]):
                            wire = riders.wire(ci, pn, j)
                            decl.append(f"    wire {wire};")
                            body.append(f"    assign {wire} = {value};")
                        e = e[:len(bits)]
                    conns.append((pn, self.pc.intercept(p, (r, sv_id(r)), pn, "input", _concat(e), len(bits), body)
                                  if self.pc else _concat(e)))
            if riders:
                conns.extend(sorted(rider_ports.get(ci, {}).items()))
                for port in sorted(riders.leaf_inputs.get(ci, ())):
                    conns.append((port, _concat(riders.input_wires(p, "inst", ci, port))))
            conns += bumps.get(ci, [])
            if G.kind[ci] == "glue":
                native = getattr(self, "_native_glue", None)
                if native is not None and c.ytype in native.enabled:
                    import bind_native_glue
                    try:
                        insts.append(native.emit(c, dict(conns), short_id("g_" + r, 90)))
                    except bind_native_glue.NativeGlueError as exc:
                        raise BindError(str(exc)) from exc
                else:
                    try:
                        insts.append(_glue(c, dict(conns), r))
                    except BindError as exc:
                        self._gap(exc)
                continue
            ps = []
            for k, v in sorted(c.params.items()):
                if ("param", r, k) in pnames:
                    ps.append(f".{k}({pnames[('param', r, k)][0]})")
                else:
                    ps.append(f".{k}({v})")
            pstr = (" #(" + ", ".join(ps) + ")") if ps else ""
            if localize_reset:
                # Roles come from the actual bound source, never a reset-like pin name.
                clocks = {pn: value for pn, value in conns if pn in c.ports
                          and G.dirs[ci].get(pn) == "input" and len(c.ports[pn]) == 1
                          and self.sinks[(ci, pn, 0)][0] == "clk"}
                for pn, bits in c.ports.items():
                    if (G.dirs[ci].get(pn) == "input" and len(bits) == 1
                            and tuple(self.sinks[(ci, pn, 0)][:2]) == ("rst", "low")):
                        native_reset_roles[f"{short_id('u_' + r, 90)}.{pn}"] = dict(kind="control", clocks=clocks)
            if self.ab.get("core_splits"):
                import bind_core_split
                hide = bind_core_split.view_hidden(self.ab["core_splits"]).get(c.module, ())
                conns = [(pn, e) for pn, e in conns if pn not in hide]
            if lrf:
                conns = lrf.apply(r, conns)
            if lov:
                conns = lov.apply(r, conns)
            if lic:
                conns = lic.apply(r, lambda pn: [expr(self.sinks[(ci, pn, i)], ci, pn, i) for i in range(len(c.ports.get(pn) or ()))], conns, body, decl)
            import open_clock_pins as OCP
            if getattr(self, "_ocp_views", None) is None:
                self._ocp_views = OCP.view_clock_pins(self.plan, self.base)
            if c.module in self._ocp_views[0]:
                hide_ck = ()
                if self.ab.get("core_splits"):
                    hide_ck = bind_core_split.view_hidden(self.ab["core_splits"]).get(c.module, ())
                conns = OCP.complete(conns, self._ocp_views[0][c.module] - set(hide_ck))
            cs = ",\n".join(f"        .{pn}({e})" for pn, e in conns)
            insts.append(f"    // as-built {c.path}\n    {c.module}{pstr} {short_id('u_' + r, 90)} (\n{cs}\n    );")
        if lrf:
            decl.extend(lrf.finish())
        if lov:
            decl.extend(lov.finish())
        if lic:
            lic.finish()
        if self.pc:
            self.pc.intercept_check(p)     # PV-ELASTIC: an intercepts[] row that met no leaf pin is an error
        if ts_on and ts_cfg["r8_keep"]:
            # R8-KEEP (FABLE-FIX-QC-STRAP 11-21, sub-key "r8_keep": true; absent = nothing here runs): identical fixed pads of
            # several R8 strap sites stay one chain per site (ot_dp_dly_keep), so opt_merge cannot fold them into one flop
            # that drives every consumer core.  Depth per sink unchanged; self.sinks / R8 table untouched.
            r8k = TS.r8_keep(body)
            if r8k:
                self.__dict__.setdefault("_pad_tail_split", {}).setdefault(tn, {})["r8_keep"] = r8k
        if tsplit and len(set(pads.values())) != len(pads):
            self._et_err(f"land_pad_tail_split {tn}: landing pad wire names collide")
        if pcopies and (len(set(pcopies.values())) != len(pcopies) or set(pcopies.values()) & set(pads.values())):
            self._et_err(f"land_pad_tail_split {tn}: pipe tail copy wire names collide")
        if core_reset_rows:
            self.__dict__.setdefault("_bound_core_resets", {})[tn] = [
                dict(inst=i, leaf=short_id("u_" + self.rel_of(k[0]), 90), pin=k[1], reset=core_reset[k])
                for k, rows in sorted(core_reset_rows.items(), key=lambda kv: (self.rel_of(kv[0][0]), kv[0][1]))
                for i in rows]
        for L in obus_tree:
            n, W = L["oname"], L["width"]
            src = []
            for k, it in enumerate(L["items"]):
                U0 = PT[(id(L), k)]
                if it[0] == "leaf":
                    src.append(tap(f"{drv_w[(it[1], it[2])]}[{it[3]}]", f"{self.rel_of(it[1])}__{it[2]}_{it[3]}", U0))
                else:
                    src.append(tap(f"{it[1]['iname']}_q[{it[2]}]", f"{it[1]['iname']}_{it[2]}", U0 - PT[(id(it[1]), it[2])]))
            d = out_ring(n, _concat(src))
            body.append(f"    ot_dp_st #(.W({W})) u_bout_{n} (.clk(clk), .rst_n(rst_n), .d({d}), .ea(rst_n), "
                        f".q({n}[{W - 1}:0]), .eq({n}[{W}]));")
        emit_taps()
        if need_rst:
            decl.append("    wire rst = ~rst_n;")
        if localize_reset:
            self.__dict__.setdefault("_reset_consumer_roles", {})[tn] = native_reset_roles
        head = (f"// GENERATED by tools/die_plan/bind.py from die_plan {self.plan['die']['name']} + the as-built die "
                f"({self.ab['top']}), partition type {tn}.  Do not edit.\n"
                f"// {len(self.by_type[tn])} instance(s); leaves = the as-built modules unchanged; intra-partition nets as built;\n"
                + ("// REGISTERED-PIN HARD PARTITION (bind.py reg_hard): the macro's registered pins are the boundary registers;\n"
                   "// no station on this side (the neighbour keeps its boundary station); out epoch = the delivered reset level.\n"
                   if reg else
                   "// every crossing registered on both sides (ot_dp_st, data + epoch); one clock, one reset synchroniser.\n") +
                "`timescale 1ns/1ps\n`default_nettype none\n")
        pblock = (" #(\n" + ",\n".join(pdecl) + "\n)") if pdecl else ""
        text = head + f"module {mod}{pblock} (\n" + "\n".join(_strip_comment_comma(ports)) + "\n);\n" + "\n".join(decl) + \
            "\n" + "\n".join(body) + "\n" + "\n".join(insts) + f"\nendmodule\n`default_nettype wire\n"
        if t.get("relay_depth"):
            used = getattr(self, "_rd_used", set())
            generated, missing, station = [], [], []
            import native_istations
            for row in t["relay_depth"]:
                target = sv_id(row["inst"])
                sink = row.get("side") == "sink"
                port = row.get("port", "i" if sink else "o")
                if (tn, target, port) in used:
                    continue
                if sink and port == "d" and target in lane_pad_instances:
                    generated.append(row)
                elif sink and port == "d" and native_istations.relay_station(self, tn, target):
                    station.append(row)                 # applied after native_istations.materialize
                else:
                    missing.append(f"{row['inst']}.{port}")
            if station:
                relay_depth_sink_map(self.plan, tn)     # the same bits twice: refused
                self.__dict__.setdefault("_station_relay", {})[tn] = station
            if generated:
                # A lane pad is emitted above, so it has no as-built leaf entry.
                # Apply the same per-bit sink stages supported by kit-rtl.
                import kit_relay_depth
                try:
                    text, _ = kit_relay_depth.apply(
                        text, tn, generated, lambda inst: lane_pad_instances[sv_id(inst)], sv_id
                    )
                except ValueError as exc:
                    raise BindError(str(exc)) from exc
            if missing:
                self._et_err(f"relay_depth {tn}: {len(missing)} row(s) matched no internal sink: {missing[:6]}")
        rb_rep = []
        if t.get("relay_branch"):
            # S81-RLYBR-1 11-19 (COORD family class): one copy of a relay per far sink branch, same stage count (relay_branch.py);
            # before reset_replicate, so every copy gets its own per-instance reset region
            import relay_branch
            try:
                text, rb_rep = relay_branch.apply(text, t["relay_branch"])
            except relay_branch.BranchError as exc:
                raise BindError(f"relay_branch {tn}: {exc}") from exc
            self.__dict__.setdefault("_relay_branch_rows", {})[tn] = rb_rep
        if t.get("reset_replicate"):
            # S81-COLGEN-1 11-14 (FABLE-TYPES-S81-COL C2): per-region copies of a named reset / flush driver, equal latency
            import reset_replicate
            try:
                text, rows = reset_replicate.apply(text, t["reset_replicate"], reset_replicate.positions_from_plan(t))
            except reset_replicate.ReplicateError as exc:
                raise BindError(f"reset_replicate {tn}: {exc}") from exc
            self.__dict__.setdefault("_reset_replicate_rows", {})[tn] = rows
            # FABLE-FIX-KV-LOCKUP-INERT 11-25: report-only read-back of lockup_regions rows on the bound text (bind_report warnings)
            for _w in reset_replicate.inert_check(rows, tn):      # KVT-PVRST 12-01: report-only
                self.warns.append(_w)
                print(f"bind: WARNING {_w}", flush=True)
            for _w in reset_replicate.lockup_region_check(text, t["reset_replicate"], reset_replicate.positions_from_plan(t), tn):
                self.warns.append(_w)
                print(f"bind: WARNING {_w}", flush=True)
        if rb_rep:
            import relay_branch
            same = relay_branch.copies_distinct(text, rb_rep)
            if same:      # flattened synthesis (opt_merge) would fold the copy back into the relay
                self._et_err(f"relay_branch {tn}: copy inputs identical to the relay (no per-instance reset region): {same[:4]}")
        if t.get("pair_cdc"):     # KV-ROM pair link: synchronisers / clock + reset receiver of the forwarded pads (pair_cdc.py)
            import pair_cdc
            try:
                text = pair_cdc.bind_text(text, t, self.ab, self.base)
            except pair_cdc.PairCdcError as exc:
                raise BindError(f"pair_cdc {tn}: {exc}") from exc
        import pair_cdc
        try:          # KV die: the link's one epoch strobe must wait for the ROM die's reset
            _w = pair_cdc.require_hold(self.plan["die"]["name"], tn, text)
        except pair_cdc.PairCdcError as exc:
            raise BindError(f"pair_cdc {exc}") from exc
        if _w:
            self.warns.append(_w)
            print(f"bind: WARNING {_w}", flush=True)
        return text, pnames

    def default_domain(self, p):
        t = self.types[self.parts[p]["type"]]
        d = t.get("clock", {}).get("domain")
        if d:
            return d
        doms = sorted(self.clk_dom[p])
        return doms[0] if len(doms) == 1 else self.ab.get("default_clock", "core")

    def _inst_overrides(self, p, record=True):
        """-> (ov, parent_ids) of partition p as the bound top instantiates it: the parameter overrides (#(...)) and the
        parent ID / R8 pad strap pins.  record=False (BIND-STREAM-LAUNCH: the per-type instance parameters of a type record,
        before / without a bound top) computes the same values without recording them for the top manifests."""
        tn = self.parts[p]["type"]
        pn = self.pnames[tn]
        ov = []
        parent_ids = []
        for k, (nm, w) in sorted(pn.items(), key=lambda kv: kv[1][0]):
            if k[0] == "r8pad":
                cnt = self.tvals[tn][p].get(k)
                if type(cnt) is not int or not 0 <= cnt < (1 << w):
                    raise BindError(f"R8 strap pad {p}.{nm}: count {cnt} is not a {w}-bit constant")
                parent_ids.append((nm, f"{w}'b{cnt:0{w}b}"))
                if record:
                    self.__dict__.setdefault("r8pad_values", {}).setdefault(sv_id(p), {})[nm] = (w, cnt)
                continue
            if k[0] == "strap":
                r, port = k[1], k[2]
                ci = {self.rel_of(c): c for c in self.members[p]}[r]
                width = len(self.F.cells[ci].ports[port])
                v = ["0"] * width
                for kk, val in self.tvals[tn][p].items():
                    if kk[0] == "strap" and kk[1] == r and kk[2] == port:
                        v[kk[3]] = val if val in "01" else "0"
                if nm in self.__dict__.get("parent_id_ports", {}).get(tn, {}):
                    actual_bits = {kk[3]: val for kk, val in self.tvals[tn][p].items()
                                   if kk[0] == "strap" and kk[1] == r and kk[2] == port}
                    parameter_bits = {kk[3] for kk in self.tparams[tn]
                                      if kk[0] == "strap" and kk[1] == r and kk[2] == port}
                    if not parameter_bits or set(actual_bits) != parameter_bits or any(val not in "01" for val in actual_bits.values()):
                        raise BindError(f"parent ID {p}.{r}.{port}: unknown or missing as-built ID parameter bits")
                    literal = ''.join(reversed(v))
                    value = int(literal, 2)
                    if port == "sid" and self.parts[p].get("id_straps", {}).get(nm) != value:
                        raise BindError(f"parent ID {p}.{r}.{port}: plan strap does not match bound value {value}")
                    parent_ids.append((nm, f"{width}'b{literal}"))
                    if record:
                        self.__dict__.setdefault("parent_id_values", {}).setdefault(p, {})[nm] = dict(width=width, value=value)
                else:
                    ov.append(f".{nm}({width}'b{''.join(reversed(v))})")
            else:
                ov.append(f".{nm}({self.tvals[tn][p].get(k)})")
        return ov, parent_ids

    def instance_params(self, tn, ps):
        """{bound instance name: '#(...)' or ''} of type tn, exactly the strings bound_instance_params reads off the bound top"""
        res = {}
        for q in ps:
            ov, _ = self._inst_overrides(q, record=False)
            res[sv_id(q)] = ("#(" + ", ".join(ov) + ")") if ov else ""
        return res

    def emit_top(self):
        die = sv_id(self.plan["die"]["name"])
        doms = sorted({d for p in self.members for d in self.clk_dom[p]} | {self.ab.get("default_clock", "core")})
        P = self.wavefront_plan()
        rst_port = "rst_n"
        if P is not None:
            import reset_tree as RT
            rst_port = RT.die_reset_port(P)       # the die reset pad (PATH-KV-POR) or rst_n
        ports = [f"    input  wire {sv_id(rst_port)}"] + [f"    input  wire clk_{sv_id(d)}" for d in doms]
        if P is not None:
            if RT.start_broadcast(P):
                ports.insert(1, "    input  wire start")
        if self.ab.get("io_roles"):
            io = sorted({v["name"] for p in self.members for v in self.io_bindings(p).values()})
            ports += [f"    {self.F.top_ports[n][0]} wire [{len(self.F.top_ports[n][1]) - 1}:0] {sv_id(n)}" for n in io]
        else:
            io = sorted({n for tn in self.by_type for n in self.io_used.get(tn, [])})
            ports += [f"    input  wire [{len(self.F.top_ports[n][1]) - 1}:0] {sv_id(n)}" for n in io]
        bumps = self.bump_pins()
        ports += [f"    {b['dir']:6} wire [{b['width'] - 1}:0] {b['dport']}" for p in sorted(bumps) for b in bumps[p]]
        import pair_cdc
        try:
            ckrst = pair_cdc.die_ports({p: self.types[self.parts[p]["type"]] for p in self.members}, self.members)
            for _p, _l, _n, _f in pair_cdc.check_rom_lane(self.plan, self.members):
                print(f"bind: PAIR_ROM_LANE {_p} reset lane {_l}: {_n} cycles, flush {_f}", flush=True)
        except pair_cdc.PairCdcError as exc:
            raise BindError(f"pair_cdc: {exc}") from exc
        ports += [f"    {pair_cdc.port_text(d, n)}" for _, d, n in ckrst]
        wires, insts = [], []
        reset_in, reset_out = {}, {}
        P = self.wavefront_plan()
        start_in = {}
        if P is not None:
            import reset_tree as RT
            dclk = lambda p: f"clk_{sv_id(self.default_domain(p))}"   # noqa: E731  die reset relays (reset.die_relays)
            wires, reset_in, reset_out = RT.wf_die_rtl(P, clk=dclk)
            if RT.start_broadcast(P):
                sl, start_in, sout = RT.wf_die_start(P, clk=dclk)
                wires += sl
                for q, d in sout.items():
                    reset_out.setdefault(q, {}).update(d)
        conn = defaultdict(list)            # part -> [(port, wire)]
        import spine_relays                 # reset.spine_relays (KV host reset spine stages); {} without the key
        raw_reset = dict(reset=(self.plan.get("reset") or {}))
        sp_links = [(L["src"], L["oname"], L["dst"], short_id(f"x_{L['src']}__{L['oname']}__{L['dst']}", 120))
                    for L in self.links if L.get("spine")]
        try:
            sp_take, sp_src = spine_relays.top_nets(raw_reset, sp_links)
        except ValueError as exc:
            raise BindError(str(exc)) from exc
        if sp_src:
            wires += spine_relays.die_rtl(raw_reset, sp_src, f"clk_{sv_id(self.default_domain(sorted(self.members)[0]))}")
        insts_pre, self.die_report = [], []
        for L in self.links:
            hops = L.get("hops") or [(L["src"], L["oname"], L["dst"], L["iname"])]
            for sp, sb, dp, db in hops:
                nm = short_id(f"x_{sp}__{sb}__{dp}", 120)
                wires.append(f"    wire [{L['width'] - (1 if L.get('spine') else 0)}:0] {nm};" +
                             (f"  // lane {L['lane']}" if L.get("lane") else "  // reset spine" if L.get("spine") else ""))
                conn[sp].append((sb, nm))
                dlane = {j: v for (dd, iname, j), v in getattr(self, "die_lane", {}).items() if dd == dp and iname == db}
                if dlane and not L.get("spine"):
                    # DIEPAD 12-24: die-top pad stations in front of the sink input (street next to the unit face)
                    groups = defaultdict(list)
                    for j, (add, _src) in sorted(dlane.items()):
                        groups[add].append(j)
                    plans = {add: DP.plan_stations(self.plan, sp, dp, add) for add in groups}
                    uid = short_id(f"{sp}__{sb}__{dp}", 80)
                    w2, i2, nm_dp = DP.top_chain(nm, L["width"] + 1, groups, plans, f"clk_{sv_id(self.default_domain(dp))}", uid)
                    wires += w2
                    insts_pre.extend(i2)
                    self.die_report.append(dict(lane=nm, src=sp, dst=dp, iname=db, bits={str(a): b for a, b in groups.items()},
                                                plans={str(a): plans[a] for a in plans}))
                    conn[dp].append((db, nm_dp))
                    continue
                conn[dp].append((db, sp_take.get((dp, nm), nm) if L.get("spine") else nm))
        import spare_ft
        for p, sp in getattr(self, "spare_ft", {}).items():
            conn[p].extend(spare_ft.connections(sp))
        die_tb = self.plan["die"].get("timebase")
        if die_tb:
            # KV-RESET 12-06: the die-top root of the forwarded timebase, wired into every listed part (timebase_tree.die_wiring)
            import timebase_tree
            try:
                tb_wires, tb_conn = timebase_tree.die_wiring(die_tb, {p: self.parts[p]["type"] for p in self.members}, self.types,
                                                             {x.split()[-1] for x in ports})
            except timebase_tree.TimebaseError as exc:
                raise BindError(f"die timebase: {exc}") from exc
            wires += tb_wires
            for p, lst in tb_conn.items():
                conn[p].extend(lst)
        scope = getattr(self, "_top_scope", None)
        for p in sorted(self.members):
            if scope is not None and p not in scope:
                continue                      # SCOPED-TOP: instances of the emitted types only (each block as in the full top)
            tn = self.parts[p]["type"]
            t = self.types[tn]
            ov, parent_ids = self._inst_overrides(p)
            dd = self.default_domain(p)
            cs = [f"        .clk(clk_{sv_id(dd)})", f"        .arst_n({reset_in.get(p, 'rst_n')})"]
            cs += [f"        .{nm}({expr})" for nm, expr in parent_ids]
            if p in start_in:
                cs.append(f"        .start_i({start_in[p]})")
            cs += [f"        .{port}({net})" for port, net in sorted(reset_out.get(p, {}).items())]
            for d in sorted(self.clk_dom[p] - {dd}, key=lambda d: self.cport(p, d)):
                cs.append(f"        .{self.cport(p, d)}(clk_{sv_id(d)})")
            for n in self.io_used.get(tn, []):
                actual = self.io_bindings(p)[n]["name"] if self.ab.get("io_roles") else n
                cs.append(f"        .io_{sv_id(n)}({sv_id(actual)})")
            cs += [f"        .{b['pport']}({b['dport']})" for b in bumps.get(p, [])]
            cs += [f"        .{n}({n})" for q, _, n in ckrst if q == p]
            for port, w in sorted(conn[p]):
                cs.append(f"        .{port}({w})")
            pstr = (" #(" + ", ".join(ov) + ")") if ov else ""
            insts.append(f"    {t['module']}{pstr} {sv_id(p)} (\n" + ",\n".join(cs) + "\n    );")
        used = {(r["dst"], r["iname"]) for r in self.die_report}
        lost = sorted({(dd, iname) for (dd, iname, _j) in getattr(self, "die_lane", {})} - used)
        if lost and scope is None:
            self.errors.append(f"DIEPAD: die stages owed on {len(lost)} lane(s) never emitted in the top, e.g. {lost[0]}")
        insts = insts_pre + insts
        return (f"// GENERATED by tools/die_plan/bind.py: bound die top of {self.plan['die']['name']} (as-built "
                f"{self.ab['top']} re-partitioned by the plan).  Do not edit.\n`timescale 1ns/1ps\n`default_nettype none\n"
                # non-ANSI header: the strict port-bind (tools/die_port_bind.py) reads die-top ports from body declarations
                f"module {die}_bound_top (" + ", ".join(x.split()[-1] for x in ports) + ");\n" +
                "".join(x + ";\n" for x in ports) + "\n".join(wires) + "\n" + "\n".join(insts) +
                f"\nendmodule\n`default_nettype wire\n")

    def write_wavefront_open_pads(self, P, f, top_text):
        """KV-KITS-2 (COORD 10-27 03:41): the wavefront open outs of the bound top as <top>.pads.json instance entries
        (one writer for bind and gen_rtl: reset_tree.write_wf_open_pads)."""
        import reset_tree as RT
        try:
            n = RT.write_wf_open_pads(P, f, top_text, sv_id, only=getattr(self, "_top_scope", None))
        except ValueError as exc:
            raise BindError(str(exc)) from exc
        if n:
            self.wavefront_open_outs = n
        return n

    # ------------------------------------------------------------------------------------------ report
    def report(self):
        F, G = self.F, self.G
        kinds = defaultdict(int)
        for k in G.kind:
            kinds[k] += 1
        open_out = 0
        open_list = []
        loaded = set()
        for (ci, pn, i), d in self.sinks.items():
            pass
        used = set()
        for net, ls in G.loads.items():
            used.add(net)
        for ci in self.cpart:
            c = F.cells[ci]
            for pn, bits in c.ports.items():
                if G.dirs[ci].get(pn) == "output" and all(isinstance(b, str) or b not in used for b in bits):
                    pin = f"{c.path}.{pn}"
                    if any(rx.fullmatch(pin) for rx in self.R.ignore_out):
                        continue
                    open_out += 1
                    if len(open_list) < 50:
                        open_list.append(pin)
        lat = []
        rh = getattr(self, "_reg_hard", None) or {}
        for L in self.links:
            st = L["stages"]
            bound = bound_lane_depth(L)
            lat.append(dict(lane=L["lane"], src=L["src"], dst=L["dst"], bus_out=L["oname"], bus_in=L["iname"],
                            width=L["width"], planned_width=L.get("cap"), param=L.get("param"),
                            leaves=_seg_summary(L, F), source_bits=_source_bits(L, F), source_bit_order="lsb_first", forwarded=sum(1 for it in L["items"] if it[0] == "fwd"),
                            asbuilt_stages=[min(st), max(st)], bound_stages=bound,
                            plan_cycles=L.get("cycles", 2), delta=bound - max(st)))
            if L.get("rider_anchors"):
                lat[-1]["rider_bits"] = len(L["rider_anchors"])
            if L.get("internal_kit_dest_core_cycles"):
                # QC-SU-LPAD-1: the receiver kit's core pin-face chain carries these stages (bind_verify credits them)
                lat[-1]["dest_core_cut"] = int(L["internal_kit_dest_core_cycles"])
            if L.get("internal_dest_soft_cycles"):
                lat[-1]["dest_soft_cut"] = int(L["internal_dest_soft_cycles"])
            if L["src"] in rh or L["dst"] in rh:
                # the macro's registered pin is that end's boundary stage (bound_stages unchanged, 1:1)
                lat[-1]["macro_pin_reg_ends"] = [e for e in ("src", "dst") if L[e] in rh]
            if L["lane"] and bound != L.get("cycles") and not self.lane_tolerates(L["lane"], bound - int(L.get("cycles") or 0)):
                self.errors.append(f"LANE_CYCLES {L['lane']}: bound {bound} != latency table {L.get('cycles')}")
        types = {tn: dict(instances=len(ps), module=self.types[tn]["module"],
                          leaves=len(self.tsig[tn]["leaves"]), params=len([k for k in self.tparams[tn] if k[0] == "param"]),
                          straps=len({(k[1], k[2]) for k in self.tparams[tn] if k[0] == "strap"}),
                          out_buses=len(self.tsig[tn]["obus"]), in_buses=len(self.tsig[tn]["ibus"]))
                 for tn, ps in sorted(self.by_type.items())}
        c = self.counts
        rep = dict(schema=SCHEMA, die=self.plan["die"]["name"], top=self.ab["top"],
                   cells=dict(kinds), dissolved=len(F.dissolved), partitions=len(self.members), types=types,
                   load_bits=dict(c), crossings=len(self.links), crossing_bits=sum(L["width"] for L in self.links),
                   lanes=dict(planned=sum(1 for _ in self.plan.get("lanes", [])),
                              carrying=sum(1 for L in self.links if L["lane"]),
                              unused=len(self.lanes_unused), unused_examples=self.lanes_unused[:40],
                              lane_bits=sum(L["width"] for L in self.links if L["lane"]),
                              unplanned_bits=sum(self.unplanned.values()),
                              unplanned_pairs={f"{a}->{b}": n for (a, b), n in sorted(self.unplanned.items())},
                              unplanned_bit_list=self.unplanned_bits,
                              reset_spine_bits=dict(self.spine_bits),
                              landing_alignment=self.pad_stats,
                              **({'whole_word_lanes': self.whole_word_lanes} if getattr(self, 'whole_word_lanes', None) else {}),
                              **({'tail_repl': self.tail_repl_stats} if getattr(self, 'tail_repl_stats', None) else {}),
                              ft_hops=sum(len(L["ft"]) for L in self.links),
                              forwarded_bits=sum(self.forwarded.values()),
                              forwarding_partitions=dict(sorted(self.fwd_parts.items(), key=lambda kv: -kv[1])[:60]),
                              forwarded_pairs={f"{a}->{b}": n for (a, b), n in sorted(self.forwarded.items())}),
                   unmapped=self.n_unmapped, open_outputs=open_out, open_output_examples=open_list,
                   proof=dict(unbound=c.get("undriven", 0) + c.get("source_unmapped", 0) + sum(self.unplanned.values()),
                              tied=c.get("tied", 0),
                              undriven=c.get("undriven", 0), multiply_bound=c.get("multi_driven", 0),
                              straps=c.get("strap", 0), plan_driven=c.get("plan_driven", 0)),
                   errors=self.errors[:2000], n_errors=len(self.errors), warnings=self.warns[:500],
                   advisories=list(getattr(self, "advisories", []))[:5000], n_advisories=len(getattr(self, "advisories", [])),
                   advisory_by_class=_count_cls(getattr(self, "advisories", [])))
        if self.R.internal_primitive_constants:
            rep["internal_primitive_literals"] = c.get("internal_primitive_literals", 0)
        if getattr(self, "glue_moved", None):
            rep["glue_moved"] = {f"{a}->{b}": n for (a, b), n in sorted(self.glue_moved.items())}
        return rep, lat


def _strip_comment_comma(ports):
    """port list lines may carry // comments: put the comma before the comment."""
    out = []
    for i, ln in enumerate(ports):
        last = i == len(ports) - 1
        if "//" in ln:
            a, b = ln.split("//", 1)
            out.append(a.rstrip() + ("" if last else ",") + "   //" + b)
        else:
            out.append(ln + ("" if last else ","))
    return out


def _source_bits(L, F):
    """Exact payload order used by emit_type's LSB-first concatenation, not run counts."""
    return [["leaf", F.cells[it[1]].path, it[2], it[3]] if it[0] == "leaf"
            else ["forward", it[1].get("lane"), it[2]] for it in L["items"]]


def _seg_summary(L, F):
    """a bus's payload as runs: 'path.port[n]' per leaf pin (F given) or 'port[n]', 'fwd <in bus>[n]'"""
    runs = []
    for it in L["items"]:
        k = (("leaf", F.cells[it[1]].path + "." + it[2] if F else it[2]) if it[0] == "leaf" else ("fwd", "fwd " + it[1]["iname"]))
        if runs and runs[-1][0] == k:
            runs[-1][1] += 1
        else:
            runs.append([k, 1])
    return [f"{k[1]}[{n}]" for k, n in runs]


def _bus_note(L, side):
    sg = _seg_summary(L, None)
    segs = ", ".join(sg[:3]) + (" ..." if len(sg) > 3 else "")
    if L.get("spine"):
        return f"reset spine {L['src']} -> {L['dst']}, released after {L['cycles']} clocks"
    if L.get("plan"):
        return f"lane {L['lane']}, {L.get('cycles', 2)} cycles: plan-cell bus {L['src']} -> {L['dst']}"
    lane = f"lane {L['lane']}, {L.get('cycles', 2)} cycles" if L.get("lane") else \
        "UNPLANNED direct" if L.get("unplanned") else "direct (plan has no lanes)"
    return f"{lane}: {L['src']} {segs} -> {L['dst']}" if side == "in" else f"{lane}: {segs} -> {L['dst']}"


_CONST_BIT = re.compile(r"1'b([01xzXZ])")


def _const_run(vals):
    """constant bits (LSB first, each '0'/'1'/'x'/'z') -> one short literal: {N{1'b0}} for a uniform run, else N'b..."""
    n = len(vals)
    if n == 1:
        return f"1'b{vals[0]}"
    if len(set(vals)) == 1:
        return f"{{{n}{{1'b{vals[0]}}}}}"
    return f"{n}'b" + "".join(reversed(vals))


def _concat(bits):
    """per-bit expressions (LSB first) -> one SV expression, runs of one vector merged into slices and runs of
    constant bits merged into one short literal (TOK-DS 10-26: a 8,528-bit {1'b0, 1'b0, ...} pin connection made a
    51k-char line that Verilator rejects, 'Too many preprocessor tokens on a line').  Same bits, same order."""
    runs = []
    for b in bits:
        m = re.fullmatch(r"(\w+)\[(\d+)\]", b)
        k = _CONST_BIT.fullmatch(b)
        if k:
            if runs and runs[-1][0] is None:
                runs[-1][1].append(k.group(1).lower())
            else:
                runs.append([None, [k.group(1).lower()], None])
            continue
        if m and runs and runs[-1][0] == m.group(1) and runs[-1][2] + 1 == int(m.group(2)):
            runs[-1][2] += 1
            continue
        if m:
            runs.append([m.group(1), int(m.group(2)), int(m.group(2))])
        else:
            runs.append([b, None, None])
    parts = []
    for v, lo, hi in reversed(runs):
        if v is None:
            parts.append(_const_run(lo))
        elif lo is None:
            parts.append(v)
        elif lo == hi:
            parts.append(f"{v}[{lo}]")
        else:
            parts.append(f"{v}[{hi}:{lo}]")
    return parts[0] if len(parts) == 1 else "{" + ", ".join(parts) + "}"


_GLUE_BIN = {"$and": "&", "$or": "|", "$xor": "^", "$xnor": "~^", "$add": "+", "$sub": "-", "$mul": "*",
             "$eq": "==", "$ne": "!=", "$eqx": "===", "$nex": "!==", "$lt": "<", "$le": "<=", "$gt": ">", "$ge": ">=",
             "$logic_and": "&&", "$logic_or": "||", "$shl": "<<", "$shr": ">>", "$sshl": "<<<", "$sshr": ">>>"}
_GLUE_UN = {"$buf": "", "$not": "~", "$neg": "-", "$pos": "", "$reduce_and": "&", "$reduce_or": "|", "$reduce_xor": "^",
            "$reduce_xnor": "~^", "$reduce_bool": "|", "$logic_not": "!"}


def _glue(c, conns, r):
    """a Yosys cell of a dissolved parent, re-emitted as SV (the parent's own glue logic, generated from its RTL)."""
    t, P = c.ytype, c.yparams
    sg = lambda k: P.get(k, "0").strip("0") != ""   # noqa: E731
    nm = short_id("g_" + r, 90)
    src = f"  // {c.src}" if c.src else ""

    def op(x, signed):
        return f"$signed({x})" if signed else x
    if t in _GLUE_BIN:
        a, b = op(conns["A"], sg("A_SIGNED")), op(conns["B"], sg("B_SIGNED") and t not in ("$shl", "$shr", "$sshl", "$sshr"))
        return f"    assign {conns['Y']} = {a} {_GLUE_BIN[t]} {b};{src}"
    if t in _GLUE_UN:
        return f"    assign {conns['Y']} = {_GLUE_UN[t]}{op(conns['A'], sg('A_SIGNED'))};{src}"
    if t == "$mux":
        return f"    assign {conns['Y']} = {conns['S']} ? {conns['B']} : {conns['A']};{src}"
    if t in ("$dff", "$adff", "$sdff", "$dffe", "$adffe", "$sdffe", "$sdffce", "$aldff", "$aldffe"):
        clkpol = "posedge" if P.get("CLK_POLARITY", "1").endswith("1") else "negedge"
        lines = []
        q = conns["Q"]
        w = int(P.get("WIDTH", "1"), 2) if re.fullmatch(r"[01]+", str(P.get("WIDTH", "1"))) else 1
        kp = "(* keep *) " if getattr(c, "keep", False) and os.environ.get("OT_BIND_KEEP_THROUGH", "1") != "0" else ""
        lines.append(f"    {kp}reg [{w - 1}:0] {nm}_q;\n    assign {q} = {nm}_q;")
        en = ""
        if "EN" in conns:
            en = f"if ({'' if P.get('EN_POLARITY', '1').endswith('1') else '!'}{conns['EN']}) "
        if t.startswith("$aldff"):
            # Slang uses asynchronous-load FFs even for some constant-reset RTL.
            # Preserve the actual load data and event polarity; never turn this
            # into a synchronous reset or treat dynamic AD as a reset constant.
            apol = P.get("ALOAD_POLARITY", "1").endswith("1")
            lines.append(f"    always @({clkpol} {conns['CLK']} or {'posedge' if apol else 'negedge'} {conns['ALOAD']})\n"
                         f"        if ({'' if apol else '!'}{conns['ALOAD']}) {nm}_q <= {conns['AD']}; else {en}{nm}_q <= {conns['D']};{src}")
        elif t.startswith("$adff"):
            apol = P.get("ARST_POLARITY", "1").endswith("1")
            av = P.get("ARST_VALUE", "0")
            lines.append(f"    always @({clkpol} {conns['CLK']} or {'posedge' if apol else 'negedge'} {conns['ARST']})\n"
                         f"        if ({'' if apol else '!'}{conns['ARST']}) {nm}_q <= {len(av)}'b{av}; else {en}{nm}_q <= {conns['D']};{src}")
        elif t.startswith("$sdff"):
            spol = P.get("SRST_POLARITY", "1").endswith("1")
            sv = P.get("SRST_VALUE", "0")
            lines.append(f"    always @({clkpol} {conns['CLK']})\n"
                         f"        if ({'' if spol else '!'}{conns['SRST']}) {nm}_q <= {len(sv)}'b{sv}; else {en}{nm}_q <= {conns['D']};{src}")
        else:
            lines.append(f"    always @({clkpol} {conns['CLK']}) {en}{nm}_q <= {conns['D']};{src}")
        return "\n".join(lines)
    raise BindError(f"glue cell {c.path} type {t} (in a dissolved parent) is not supported: map that parent whole")


# ------------------------------------------------------------------------------------------------ CLI
_AB_OVERRIDE = {}


def load_plan(path):
    raw = json.loads(Path(path).read_text())
    if _AB_OVERRIDE.get("path"):
        ab = json.loads(Path(_AB_OVERRIDE["path"]).read_text())
        raw["asbuilt"] = ab
    if "asbuilt" not in raw:
        raise BindError(f"{path}: no `asbuilt` section (README: As-built binding)")
    _gate_manifest_paths(raw["asbuilt"], Path(_AB_OVERRIDE.get("path") or path), bool(_AB_OVERRIDE.get("path")))
    if _AB_OVERRIDE.get("path"):
        # Validate declared paths before normalizing them for internal consumers.
        ab = raw["asbuilt"]
        ab.setdefault("base", str(E.REPO))
        if ab.get("map_file") and not Path(ab["map_file"]).is_absolute():
            ab["map_file"] = str(Path(_AB_OVERRIDE["path"]).parent / ab["map_file"])
    return raw


def _gate_manifest_paths(ab, mpath, override):
    """TOK-SCHED 10-25: a manifest that lives in this repository must bind this checkout's sources only: every path
    repository-relative and inside the repository (tools/die_plan/manifest_paths.py).  The S81 main manifest once read
    a frozen worktree via absolute paths (12,800 false multi-driven nets).  Manifests outside the repository
    (scratch diagnostics) are not gated; --allow-external-paths records an explicit diagnostic exception."""
    import manifest_paths
    if not manifest_paths._inside(mpath, E.REPO):
        return
    errs = manifest_paths.check(ab, mpath.parent, E.REPO, override=override)
    if not errs:
        return
    if _AB_OVERRIDE.get("allow_external_paths"):
        print(f"bind: WARNING {mpath}: {len(errs)} external manifest path(s) allowed by --allow-external-paths "
              f"(diagnostic only, not a result of record): {errs[0]}", file=sys.stderr)
        return
    raise BindError(f"{mpath}: {len(errs)} absolute or out-of-repository manifest path(s), first: {errs[0]} "
                    f"(tools/die_plan/manifest_paths.py lists all; make them repository-relative)")


def plan_base(path, raw):
    b = raw["asbuilt"].get("base")
    if _AB_OVERRIDE.get("path") and b and not Path(b).is_absolute():
        return str((Path(_AB_OVERRIDE["path"]).parent / b).resolve())
    if b:
        return str((Path(path).parent / b).resolve()) if not Path(b).is_absolute() else b

    return str(E.REPO)


def _write_provenance(a, step):
    """closure order rule 3 (OWNER 10-25): every bind result names the commit and the repository-relative plan and
    manifest it was made from (out/provenance_<step>.json; tools/die_plan/manifest_paths.py --result checks it)."""
    import manifest_paths
    rec = manifest_paths.provenance(E.REPO)

    def rel(p):
        if not p:
            return None
        try:
            return str(Path(p).resolve().relative_to(E.REPO.resolve()))
        except ValueError:
            return str(Path(p).resolve())
    try:                    # P-KIT-BIND-PLAN-MISMATCH: the plan content the bind was made from (kit_wave run-item refuses a spec of another plan)
        plan_sha = hashlib.sha256(Path(a.plan).read_bytes()).hexdigest() if a.plan else None
    except OSError:
        plan_sha = None
    rec.update(step=step, plan=rel(a.plan), plan_sha256=plan_sha, manifest=rel(getattr(a, "asbuilt", None)),
               external_paths_allowed=bool(_AB_OVERRIDE.get("allow_external_paths")))
    rec["inputs"] = [x for x in (rec["plan"], rec["manifest"]) if x]
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / f"provenance_{step}.json").write_text(json.dumps(dict(provenance=rec), indent=1) + "\n")


def _in_scope(q, scope):
    """SCOPED-TOP: instance name q (plan partition name, its sv_id, or a dotted / __ path below it) belongs to a scoped partition"""
    if q in scope:
        return True
    ids = {sv_id(p) for p in scope}
    return sv_id(q) in ids or any(q.startswith(p + ".") or sv_id(q).startswith(sv_id(p) + "__") for p in scope)


def only_types_requested():
    """PROBE-ONLY-1123 (OPUS-FIX-S81-SVC-R9 / COORD 11-23: a svc probe waited on a full 403-type bind): OT_BIND_ONLY_TYPES=a,b (or
    bind/all --types a,b) -> names, fnmatch patterns, or exact ^identifier$ selectors; None means a full bind."""
    selectors = os.environ.get("OT_BIND_ONLY_TYPES", "").split(",")
    requested = set()
    for selector in selectors:
        selector = selector.strip()
        if selector:
            exact = re.fullmatch(r"\^([A-Za-z0-9_]+)\$", selector)
            requested.add(exact.group(1) if exact else selector)
    return requested or None


def only_types_select(by_type, types):
    """the bound types a probe-only bind emits: a requested name / pattern matches the type, its split base (split_of) or its
    variant base (T__vN -> T).  None = a full bind.  A request that matches nothing is a BindError (a typo never binds nothing)."""
    import fnmatch
    req = only_types_requested()
    if req is None:
        return None
    def keys(tn):
        t = types.get(tn) or {}
        return {tn, t.get("split_of") or tn, tn.split("__v")[0]}
    sel = {tn for tn in by_type if any(fnmatch.fnmatchcase(k, r) for k in keys(tn) for r in req)}
    miss = sorted(r for r in req if not any(fnmatch.fnmatchcase(k, r) for tn in by_type for k in keys(tn)))
    if miss:
        raise BindError(f"OT_BIND_ONLY_TYPES: {miss} match no bound type (bound: {sorted(by_type)[:20]}...)")
    return sel


def probe_only_filter(errs, probe):
    """PROBE-ONLY-1123: a whole-die gate run on a probe OUT keeps only the findings of the emitted types (the others have no bound
    module there: svc probe 79 x LF_CS_DEPTH 'no bound module file'); a full bind keeps every finding"""
    if not probe:
        return list(errs)
    keep = set(probe.get("emitted") or [])
    return [e for e in errs if (str(e).split() + ["", ""])[1].rstrip(":") in keep]


def _module_types(B):
    """bound module -> set of the types owning a cell of that module (partition members of every type, emitted or not)"""
    mt = defaultdict(set)
    for tn, ps in B.by_type.items():
        for p in ps:
            for ci in B.members[p]:
                mt[B.F.cells[ci].module].add(tn)
    return mt


def _path_types(B):
    """SCOPED-BIND-OOS 11-24: as-built cell path -> set of the types owning it (partition members of every type, emitted or not)"""
    pt = defaultdict(set)
    for tn, ps in B.by_type.items():
        for p in ps:
            for ci in B.members[p]:
                pt[B.F.cells[ci].path].add(tn)
    return pt


_TYPE_WORD = re.compile(r"\btypes? ([A-Za-z_][\w$]*)")


def _error_owner_types(e, known, path_types):
    """SCOPED-BIND-OOS 11-24: the bound types an error names -> set (empty = cannot tell).  Token 1 as TYPE or TYPE/..., else every
    `type T` phrase naming a known type (UNDRIVEN_OPEN path.port (module, type T): ...), else token 1 as an as-built instance path
    (longest owned prefix of path.port[..])."""
    toks = str(e).split()
    tok = (toks + ["", ""])[1].rstrip(":,")
    tn = tok.split("/", 1)[0]
    if tn in known:
        return {tn}
    named = {m for m in _TYPE_WORD.findall(str(e)) if m in known}
    if named and toks[0] == "UNPLANNED":
        # written before check_types() splits a type: the instance concerned may be any variant T__vN, so all of them are refused
        named |= {k for k in known if re.sub(r"__v\d+$", "", k) in named}
    if named:
        return named
    if path_types and tok:
        q = re.sub(r"\[[^\]]*\]$", "", tok)
        while q:
            if q in path_types:
                return set(path_types[q])
            if "." not in q:
                break
            q = q.rsplit(".", 1)[0]
    return set()


def pre_emit_lines(errs, refused, unattributed):
    """Log lines for the errors known before the emit: every error in full with the types whose stream records it withholds.  A scoped
    bind turns findings on other types into warnings later, so the log is the place where their text always survives."""
    owners = defaultdict(set)
    for tn, es in refused.items():
        for e in es:
            owners[str(e)].add(tn)
    out = [f"bind: BIND_STREAM pre-emit: {e} [withholds: {', '.join(sorted(owners[str(e)])) or 'every type'}]" for e in errs]
    if refused:
        out.append(f"bind: BIND_STREAM withheld types: {', '.join(sorted(refused))}")
    seen = {str(e) for e in errs}
    return out + [f"bind: BIND_STREAM {e}" for e in unattributed if str(e) not in seen]


def probe_scope_split(errs, probe, known_types, module_types=None, path_types=None, *, define_outside=()):
    """SCOPED-BIND-NONEMIT 11-23: on a probe-only OUT (OT_BIND_ONLY_TYPES / --types) an error that names a bound type the probe did NOT
    emit is out of scope: it becomes a WARN-OUT-OF-SCOPE warning and never blocks the in-scope outputs (native_topology.json, receipt).
    An untyped LATCH_EXCEPT_MODULE key is mapped through module_types (bound module -> owning types, from the bind's partition members):
    out of scope only when it maps to types and none of them is emitted; it stays an error when any owner is emitted or the module
    cannot be mapped (COORD).  Errors that name an emitted type, or no type at all, stay errors.  A full bind (probe None) keeps
    every error.  -> (errors, warnings)
    SCOPED-BIND-OOS 11-24 (FABLE-RC-QC e066364e: 4 lanes lost an 80-min full-die bind each): the owning types also come from a
    `type T` phrase (UNDRIVEN_OPEN ... (module, type T)) or an as-built instance path in token 1 (path_types); out of scope only
    when every owner is a known non-emitted type.  The full-die bind stays the gate of record."""
    if not probe:
        return list(errs), []
    keep_t = set(probe.get("emitted") or [])
    known = set(known_types or ())
    mt = module_types or {}
    keep, warn = [], []
    for e in errs:
        toks = str(e).split()
        code, tok = (toks + ["", ""])[0], (toks + ["", ""])[1].rstrip(":")
        tn = tok.split("/", 1)[0]
        if code == "LATCH_EXCEPT_MODULE" and "/" not in tok:
            owners = set(mt.get(tok) or ())
        elif code == "TYPE_DEFINE_CONFLICT":
            # The human-readable error truncates the affected-type map. Use the complete elab receipt.
            owners = set(define_outside)
        else:
            owners = _error_owner_types(e, known, path_types)
        out = bool(owners) and owners <= known and not (owners & keep_t)
        (warn if out else keep).append(f"WARN-OUT-OF-SCOPE {e}" if out else e)
    return keep, warn


def _path_owner(path, path_types):
    """longest owned prefix of an as-built path (bit index stripped) -> set of types (empty = none)"""
    q = re.sub(r"\[[^\]]*\]$", "", str(path or ""))
    while q and path_types:
        if q in path_types:
            return set(path_types[q])
        if "." not in q:
            break
        q = q.rsplit(".", 1)[0]
    return set()


def attribution_inputs(out, errs=()):
    """BIND-ATTR-CLASSES 11-24: the bind OUT sidecars the type attribution reads -> kwargs for attribute_errors.
    type_defines.json: `outside` (types a conflicting define changes) + the requesting types of every added define;
    bind_lane_asbuilt.json: lane -> its src/dst endpoint types (LANE_ASBUILT names a lane, never a type)."""
    out = Path(out)
    kw = dict(define_outside=(), define_requesters=(), lane_types={})
    try:
        if (out / "type_defines.json").is_file() and any(str(e).startswith("TYPE_DEFINE_CONFLICT ") for e in errs):
            td = json.loads((out / "type_defines.json").read_text())
            kw["define_outside"] = tuple(td.get("outside") or ())
            added = set(td.get("added") or ())
            kw["define_requesters"] = tuple(sorted({r["type"] for r in td.get("rows") or ()
                                                    if r.get("define") in added and r.get("type")}))
    except (OSError, ValueError, KeyError, TypeError):
        pass
    try:
        if (out / "bind_lane_asbuilt.json").is_file() and any(str(e).startswith("LANE_ASBUILT") for e in errs):
            la = json.loads((out / "bind_lane_asbuilt.json").read_text())
            kw["lane_types"] = {r["lane"]: tuple(t for t in (r.get("src_type"), r.get("dst_type")) if t)
                                for r in la.get("lanes") or () if r.get("lane")}
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return kw


def attribute_errors(errs, known_types, path_types, module_types=None, tied_pins=None, define_outside=(), *,
                     define_requesters=(), lane_types=None):
    """BIND-TYPE-RECEIPT 11-24 (COORD ruling, S81 iqf/seqhost refused BIND_STALE for svc_lo UNDRIVEN_OPEN/TIED): each bind error ->
    the bound types it belongs to (the same owner rules as probe_scope_split: token-1 type, `type T` phrase, as-built instance
    path at either end, LATCH_EXCEPT_MODULE module owners, TYPE_DEFINE_CONFLICT elab receipt; TIED_TOTAL = the owners of every tied
    pin).  -> (refused {type: [errors]}, unattributed [errors]).  An error owned by no known type is unattributed and blocks all.
    BIND-ATTR-CLASSES 11-24 (COORD, S81 c8 1114 errors): LANE_ASBUILT <lane> -> the lane's src/dst endpoint types (lane_types from
    bind_lane_asbuilt.json); LANE_ASBUILT_TOTAL -> the owners of every off-table lane (any unowned -> unattributed);
    TYPE_DEFINE_CONFLICT -> the types it changes outside scope + the requesting types; TIED / TIED_TOTAL pins by longest owned
    path prefix."""
    known = set(known_types or ())
    mt = module_types or {}
    refused, unattributed = defaultdict(list), []
    tie_owners = None
    for e in errs:
        toks = str(e).split()
        code, tok = (toks + ["", ""])[0], (toks + ["", ""])[1].rstrip(":")
        if code == "TIED_TOTAL":
            if tie_owners is None:
                tie_owners = set()
                for (path, _port, _module) in (tied_pins or {}):
                    o = _path_owner(path, path_types)
                    if not o:
                        tie_owners = None
                        break
                    tie_owners |= o
            owners = set(tie_owners or ())
        elif code == "LATCH_EXCEPT_MODULE" and "/" not in tok:
            owners = set(mt.get(tok) or ())
        elif code == "TYPE_DEFINE_CONFLICT":
            owners = set(define_outside) | set(define_requesters)
        elif code == "LANE_ASBUILT":
            owners = set((lane_types or {}).get(tok, ()))
        elif code == "LANE_ASBUILT_TOTAL":
            lanes = [str(x).split()[1].rstrip(":") for x in errs if str(x).startswith("LANE_ASBUILT ")]
            owned = [set((lane_types or {}).get(ln, ())) for ln in lanes]
            owners = set().union(*owned) if lanes and all(owned) else set()
        else:
            owners = _error_owner_types(e, known, path_types)
        if owners and owners <= known:
            for t in sorted(owners):
                refused[t].append(str(e))
        else:
            unattributed.append(str(e))
    return dict(refused), unattributed


def probe_tie_findings(tied_pins, emitted, known_types, path_types):
    """Reapply the tie cap after restricting a probe's exact per-pin records to its owners."""
    details = []
    scoped_bits = scoped_pins = outside_bits = 0
    for (path, port, _module), bits in sorted(tied_pins.items()):
        owners = path_types.get(path, set())
        if owners and owners <= known_types and not (owners & emitted):
            outside_bits += len(bits)
            continue
        scoped_bits += len(bits)
        scoped_pins += 1
        for bit, value, driver in bits[:max(0, 200 - len(details))]:
            details.append(f"TIED {path}.{port}[{bit}] = {value} ({driver})")
    if scoped_bits > 200:
        details.append(f"TIED_TOTAL {scoped_bits} probe-scope tied bits on {scoped_pins} leaf pins "
                       "(TIED lines capped at 200; full list bind_tied.json)")
    return details, outside_bits


def cmd_elab(a):
    raw = load_plan(a.plan)
    import manifest_paths
    missing = manifest_paths.required_prefer_files(raw["asbuilt"], plan_base(a.plan, raw))
    if missing:
        raise BindError(f"{a.plan}: {len(missing)} required preferred RTL file(s) missing before elaboration; "
                        "restore the declared source instead of falling back to an automatic stub:\n" + "\n".join(missing))
    _write_provenance(a, "elab")
    import type_define_effect as TDE
    # BIND-ELAB-PAR 11-23: with OT_BIND_TYPE_DEFINES=on the define-variant elabs start in a bounded pool
    # (OT_BIND_ELAB_JOBS) as soon as the base elab knows its sources, instead of one by one after it (S81 c7a: 2 h 21 m
    # of serial ~31-min variant elabs).  Same elab calls, same directories, same files.
    pre = (TDE.Prestart(raw, raw["asbuilt"], plan_base(a.plan, raw), a.out, a.mem, E.elab)
           if TDE.mode() == "on" and TDE.has_defines(raw) else None)
    try:
        rec = (E.elab(raw["asbuilt"], plan_base(a.plan, raw), a.out, a.mem, on_sources=pre.on_sources) if pre is not None
               else E.elab(raw["asbuilt"], plan_base(a.plan, raw), a.out, a.mem))
    except BaseException:
        if pre is not None:
            pre.close()
        raise
    # TYPE-DEFINES-1123: a per-type verilog_defines entry read by a kept (top / dissolved) module is realized by one
    # define-on trial with checked scope when explicitly enabled. Default mode reports unapplied requests.
    # OUT/type_defines.json records the closure assessment used by bind.
    if TDE.mode() != "off" and TDE.has_defines(raw):
        td = TDE.elab_pass(raw, raw["asbuilt"], plan_base(a.plan, raw), a.out, a.mem, Rules(raw["asbuilt"]).part_of,
                           E.elab, load_asbuilt_netlist, E.flatten, prestart=pre)
        rec["type_defines"] = {k: td[k] for k in ("verdict", "added", "realized", "no_change", "outside") if k in td}
    _ELABORATED.add(str(Path(a.out).resolve()))
    print(json.dumps({k: (v if k not in ("ambiguous", "undefined") else len(v)) for k, v in rec.items() if k != "settings"}))
    return 0


def load_asbuilt_netlist(out):
    """the elaborated as-built netlist of a bind dir: OUT/asbuilt.json, else OUT/asbuilt.json.gz (a packaged cached
    elaboration ships gzipped: GitHub rejects files > 100 MB; the KV bind9_asbuilt netlist is 262 MB raw)"""
    import gzip
    out = Path(out)
    for q in (out / "asbuilt.json", out / "asbuilt.json.gz"):
        if q.is_file():
            with (gzip.open(q, "rt") if q.suffix == ".gz" else open(q)) as f:
                return json.load(f)
    raise BindError(f"{out}: no asbuilt.json or asbuilt.json.gz (run bind.py elab, or stage the packaged cached elaboration)")


_LRP_INDEX = {}      # id(Binder) -> {type: (type dict, {local reset pin: [module or None]})}  (Binder._local_reset_pin)


def _wf_prewarm(P):
    """BIND-SPEED-1124 (S81 C10: the emit spent ~25 min before its first type worker): RT.wf_plan(P) solves the reset tree of every
    soft type of the die one by one; solve them first in reset_tree.prewarm's fork pool, into the process-wide RESET-TREE-CACHE that
    wf_plan's for_type then reads (same Plan object, same keys).  Results are the cached trees a serial for_type stores.
    OT_BIND_RESET_PREWARM=0: off."""
    if os.environ.get("OT_BIND_RESET_PREWARM", "1") == "0":
        return
    import reset_tree as RT
    try:
        sol = RT.wf_solve(P)
        need = sorted({P.parts[n]["type"] for n in P.parts if n not in sol["hard"]})
        if len(need) < 2:
            return
        st = RT.prewarm(P, need)
        print(f"bind: EMIT-HEAD reset prewarm {st['todo']} of {len(need)} type tree(s) in {st['jobs']} worker(s), {st['seconds']} s"
              f"{RT.prewarm_note(st)}", flush=True)
    except Exception as exc:  # noqa: BLE001 - a prewarm failure only costs time: wf_plan solves on demand (and raises its own error)
        print(f"bind: EMIT-HEAD reset prewarm skipped: {type(exc).__name__}: {exc}", flush=True)


def _reset_anchor_prewarm(B, raw):
    """BIND-SPEED-1124 (S81 C10 bind: RESET_ANCHOR solved 184 anchored reset trees one by one, ~25 min of the bind head): solve them
    first in reset_tree.prewarm's fork pool, on a Plan over a COPY of the plan, into the process-wide RESET-TREE-CACHE.  The anchor
    pass then reads them through the same cache key (same plan text, folder, tools, env); a type whose block changed in between
    misses and is solved as before.  OT_BIND_RESET_PREWARM=0: off."""
    P = B.wavefront_plan()
    if P is None or os.environ.get("OT_BIND_RESET_PREWARM", "1") == "0":
        return
    import copy
    import reset_anchor
    import reset_tree as RT
    import schema
    anchored = [tn for tn, t in raw.get("partition_types", {}).items() if (t.get("clock") or {}).get(reset_anchor.KEY)]
    if len(anchored) < 2:
        return
    try:
        st = RT.prewarm(schema.Plan(copy.deepcopy(B.plan), B.plan_dir / "die_plan.json"), anchored)
        print(f"bind: RESET-ANCHOR prewarm {st['todo']} anchored type tree(s) in {st['jobs']} worker(s), {st['seconds']} s"
              f"{RT.prewarm_note(st)}", flush=True)
    except Exception as exc:  # noqa: BLE001 - a prewarm failure only costs time: the anchor pass solves on demand
        print(f"bind: RESET-ANCHOR prewarm skipped: {type(exc).__name__}: {exc}", flush=True)


_ELABORATED = set()              # OUT folders whose netlist this process elaborated


def _elab_trial(a):
    import svc_arrival_check as SAC
    return getattr(a, "trial", False) or SAC.trial_from_env()


def elab_fresh_stop(out, res, trial):
    """print and record what elab_fresh found; a finding ends the bind before its long part (--trial: marked instead) -> res"""
    stop = EF.finish(out, res, trial)
    for w, lines in (("STOP" if stop else "DO_NOT_COUNT", res["stop"]), ("WARNING", res["report"])):
        for ln in lines[:30]:
            print(f"bind: {w} {ln}", flush=True)
        if len(lines) > 30:
            print(f"bind: {w} ... {len(lines) - 30} more", flush=True)
    if not stop:
        print(f"bind: ELAB_FRESH {'DO_NOT_COUNT' if res['stop'] else 'NOT CHECKED' if res['report'] else 'OK'}: {res['sources']} source file(s), "
              f"checked {', '.join(res['checked']) or 'nothing'}; {out / EF.RECORD}", flush=True)
        return res
    _fresh_write_text(out / "bind_report.json", json.dumps(_stamp_plan(dict(errors=stop[:2000], n_errors=len(stop), crossings=None, crossing_bits=None)), indent=1) + "\n")
    raise BindError(f"{len(stop)} difference(s) between the elaborated netlist in {out} and the tree / manifest of this bind (all in {EF.RECORD}): {EF.REFRESH}")


def _bind_through_landings(a, *, report_open_inputs=True):
    """cmd_bind up to and including align_landings (R8 table read): -> (raw, out dir, Binder, yjs, input_topology).  Shared by `bind` and
    `r8-prepass` (BIND-SPEED-1118).  Also returns the elab netlist and the input topology the rest of `bind` still reads."""
    from time import monotonic
    phase_start = monotonic()

    def phase(name):
        nonlocal phase_start
        now = monotonic()
        print(f"bind: HEAD {name} {now - phase_start:.1f} s", flush=True)
        phase_start = now

    raw = load_plan(a.plan)
    _write_provenance(a, "bind")
    out = Path(a.out)
    (out / "native_topology.json").unlink(missing_ok=True)
    import kit_topology
    input_topology = kit_topology.native_contract(raw,getattr(a, "asbuilt",None),a.plan)
    trial, fresh = _elab_trial(a), None
    if str(out.resolve()) not in _ELABORATED:             # ELAB-FRESH 12-25: a netlist this process did not elaborate itself
        fresh = elab_fresh_stop(out, EF.check_record(out, raw["asbuilt"], plan_base(a.plan, raw)), trial)
        phase("compared the elaboration record with this tree and manifest")
    yjs = load_asbuilt_netlist(out)
    phase("loaded netlist and topology")
    if fresh is not None:
        more, n = EF.ports(yjs, raw["asbuilt"], plan_base(a.plan, raw), EF.type_defines(out))
        elab_fresh_stop(out, dict(fresh, stop=fresh["stop"] + more, modules=n, checked=fresh["checked"] + ["ports"]), trial)
        phase(f"compared the ports of {n} elaborated modules")
    B = Binder(raw, yjs, Path(a.plan).parent, plan_base(a.plan, raw))
    phase("built die graph")
    # ELAB-PORT-WIDTH 11-24 (COORD, S81-SVC-TIED): every cell's connected port widths vs its master's declared widths
    # under its own parameters (slang reuses the first instance's ABI for an unlisted parameterized leaf).  Report only:
    # OUT/elab_port_width.json; a hit is a silent mis-bind.
    import elab_port_width as EPW
    for _m in EPW.bind_report(yjs, B.ab, out):
        print(f"   {_m}")
    import type_define_effect as TDE          # TYPE-DEFINES-1123: every requested per-type define took effect
    _td_err, _td_warn = TDE.bind_check(raw, B.ab, out, B.base, trial=trial)
    B.errors.extend(_td_err)
    B.warns.extend(_td_warn)
    for _m in _td_err + _td_warn:
        print(f"   {_m}")
    B.src_key = E.stage_src_key(B.base, out, B.ab.get("stage_hash_roots"))
    B.source_plan = Path(a.plan).resolve()
    import taps as _taps_pd
    _taps_pd.PLAN_DIR = str(B.source_plan.parent)   # KW-FIX-45 11-12 (COORD): sink_bins/ resolve under the PLAN folder first
    B.strict_types = bool(getattr(a, "strict", False))
    # BIND-ALL-ERRORS 11-23: a STRICT bind collects every EMIT gap (all types; every landing START stage / bus of a
    # type) instead of stopping at the first; same checks, any error still FAILs.  --all-gaps does it for non-strict.
    B.collect_gaps = bool(getattr(a, "all_gaps", False) or getattr(a, "strict", False))
    # RELAY-ANCHOR (DIE-QC-97 11-10): plan START/local reset names anchored by site are re-picked onto the tree this
    # bind builds before the landings read them (reset_anchor.py); no anchor in the plan = no change, no receipt.
    if any("reset_tree_anchor" in (t.get("clock") or {}) for t in raw.get("partition_types", {}).values()):
        import reset_anchor
        import taps as _taps
        _reset_anchor_prewarm(B, raw)
        receipts, ra_err = reset_anchor.resolve_plan(raw, B.wavefront_plan(), _taps._root())
        B.errors.extend(ra_err)
        for r in receipts:
            for m in (r or {}).get("remaps", []):
                print(f"   RESET_ANCHOR {r['type']}: {m['name']} -> {m['to']} (depth {m['depth']}, moved {m['moved_um']} um; "
                      f"inputs changed: {','.join(r['changed_inputs']) or 'none'})")
        _fresh_write_text(out / "bind_reset_anchor.json", json.dumps(dict(receipts=receipts, errors=ra_err), indent=1) + "\n")
    if B.ab.get("clock_landing_table"):
        import clock_landings as CL
        landing_base = Path(B.base).resolve()
        landing_path = (landing_base / B.ab["clock_landing_table"]).resolve()
        try:
            landing_path.relative_to(landing_base)
            landing_bytes = landing_path.read_bytes()      # parsed AND hashed from the same read
            B._clock_landing_table = json.loads(landing_bytes.decode())
            CL.expand_station_types(B, B._clock_landing_table)
            B.clock_landings = CL.Landings(raw, B._clock_landing_table, plan_path=B.source_plan, collect=B.collect_gaps)
            # the sidecar the as-built names is an INPUT of the bound top: record its path and sha256 in bind_clock_landings.json
            # (STRAP-AGREE compares it with the sidecar a START solve reads; 12-23: the a5e bind recorded nothing)
            B.clock_landings.sidecar = dict(path=str(B.ab["clock_landing_table"]), sha256=hashlib.sha256(landing_bytes).hexdigest())
            from scoped_bind_inputs import clock_landing_libraries
            B.extra_lib.extend(str(landing_base / f) for f in clock_landing_libraries(B._clock_landing_table))
        except (ValueError, OSError) as exc:
            if getattr(exc, "errors", None):     # BIND-ALL-ERRORS: every table error, listed, then the stop
                write_all_errors(out, [f"CLOCK_LANDING {e['error']}" for e in exc.errors], ())
            raise BindError(f"clock landing: {exc}") from exc
    phase("checked interfaces and reset anchors")
    B.map_cells()
    phase("mapped die cells")
    B.analyse(report_open_inputs=report_open_inputs)
    phase("classified net sources")
    if getattr(B, "clock_landings", None):
        import clock_landings as CL
        try:
            B.clock_landings.validate_observer(B)
        except (CL.LandingError, ValueError) as exc:
            raise BindError(f"clock landing: {exc}") from exc
    B.build_buses()
    if getattr(B, 'reset_carriers', None):
        _fresh_write_text(out / "bind_reset_carriers.json", json.dumps(B.reset_carriers, indent=1) + "\n")
    B.align_landings()
    if B.pc and B.pc.riders:
        B.pc.riders.resolve()
    phase("assigned lanes and aligned landings")
    return raw, out, B, yjs, input_topology


R8_FAIL_FAST_PREFIXES = ("R8_STALE", "R8_UNCOVERED", "R8_TABLE")


def write_r8_all(out, B):
    """R8-ALL-MEMBERS 11-24 (COORD, KV A5r: 538 stale members, the bind printed 30): every stale / uncovered R8 member, one
    row per (table, kind, member) with its bit count, lane, recorded vs this bind's source / as-built / bound and the
    pad -> OUT/r8_stale_all.json + OUT/r8_stale_all.tsv, plus one R8_STALE_TOTAL error (verdict unchanged: any row
    FAILs).  -> the rows (none: no file, no error)."""
    bad = getattr(B, "r8_bad", None) or []
    if not bad:
        return []
    rows, at = [], {}
    for r in bad:
        k = (r["table"], r["kind"], r["id"])
        if k not in at:
            at[k] = dict(r, bits=0, bit_list=[], bind_bounds=[])
            rows.append(at[k])
        g = at[k]
        g["bits"] += 1
        if r["bit"] is not None:
            g["bit_list"].append(r["bit"])
        if r["bind_bound"] not in g["bind_bounds"]:
            g["bind_bounds"].append(r["bind_bound"])
    for g in rows:
        g.pop("bit")
        g["bind_bound"] = g["bind_bounds"][0] if len(g["bind_bounds"]) == 1 else None
        g["delta"] = (g["bind_bound"] - g["rec_bound"]) if isinstance(g["bind_bound"], int) and \
            isinstance(g["rec_bound"], int) else None
    by_table, by_kind = {}, {}
    for g in rows:
        by_table[str(g["table"])] = by_table.get(str(g["table"]), 0) + 1
        by_kind[g["kind"]] = by_kind.get(g["kind"], 0) + 1
    out = Path(out)
    _fresh_write_text(out / "r8_stale_all.json", json.dumps(dict(
        schema="opentallas.r8_stale_all.v1", members=len(rows), bits=len(bad), by_table=by_table, by_kind=by_kind,
        table_sha=(getattr(B, "pad_stats", {}) or {}).get("table_sha"),
        extra_tables=(getattr(B, "pad_stats", {}) or {}).get("extra_tables"), rows=rows), indent=1) + "\n")
    cols = ("table", "kind", "id", "lane", "rec_asbuilt", "rec_bound", "bind_bound", "delta", "pad", "bits", "rec_source",
            "bind_source", "bind_asbuilt")
    _fresh_write_text(out / "r8_stale_all.tsv", "\t".join(cols) + "\n" + "".join(
        "\t".join("" if g.get(c) is None else str(g.get(c)) for c in cols) + "\n" for g in rows))
    msg = (f"R8_STALE_TOTAL {len(rows)} member(s) / {len(bad)} bit(s): "
           + ", ".join(f"{k} {v}" for k, v in sorted(by_table.items())) + f"; full list {out / 'r8_stale_all.tsv'}")
    if msg not in B.errors and msg not in (getattr(B, "advisories", None) or ()):
        B.errors.append(msg)
    print(msg, flush=True)
    return rows

_ERR_STAGE = re.compile(r"\b(writer|reader) START (?:raw reset (\w+)|stage (\d+))")
_ERR_TAG = re.compile(r"\[stage (\d+)\]$")


def error_records(errors, types=()):
    """BIND-ALL-ERRORS 11-23: one record per bind error: class (first word), type, bus, START side, stage and raw reset
    when the message names them (EMIT <type>: <type>.<bus>: writer START stage <i> ...), plus the full message."""
    types = set(types)
    recs = []
    for e in errors:
        e = str(e)
        r = dict(cls=e.split(" ", 1)[0].rstrip(":"), type=None, bus=None, side=None, stage=None, raw=None, error=e)
        m = re.match(r"(?:EMIT\s+)?([A-Za-z_]\w*):\s+(?:([A-Za-z_]\w*)\.(\w+):\s)?", e)
        if m and (m.group(1) in types or (m.group(2) and m.group(2) == m.group(1))):
            r["type"] = m.group(1)
            r["bus"] = m.group(3)
        st = _ERR_STAGE.search(e)
        if st:
            r["side"] = st.group(1)
            r["raw"] = st.group(2)
            tag = _ERR_TAG.search(e)
            r["stage"] = int(st.group(3)) if st.group(3) else int(tag.group(1)) if tag else None
        recs.append(r)
    return recs


LATENCY_LAST_ENV = "OT_BIND_LATENCY_LAST"


def latency_last_advisory(msg, environ=None):   # kept: the old single-class API (now the whole latency policy)
    return LP.is_advisory(msg, environ)


def _count_cls(msgs):
    c = {}
    for m in msgs:
        k = LP.klass(m)
        c[k] = c.get(k, 0) + 1
    return c


def write_all_errors(out, errors, types=(), advisories=()):
    """OUT/bind_errors_all.json (every error, structured) + a one-line summary per class / type on stdout"""
    recs = error_records(errors, types)
    by_cls, by_type = {}, {}
    for r in recs:
        by_cls[r["cls"]] = by_cls.get(r["cls"], 0) + 1
        if r["type"]:
            by_type[r["type"]] = by_type.get(r["type"], 0) + 1
    _fresh_write_text(Path(out) / "bind_errors_all.json", json.dumps(dict(
        schema="opentallas.bind_errors_all.v1", verdict="FAIL" if recs else "PASS", n_errors=len(recs),
        by_class=by_cls, by_type=by_type, errors=recs,
        advisories=[dict(cls=LP.klass(x), advisory=True, error=str(x)) for x in advisories],
        n_advisories=len(advisories), advisory_by_class=_count_cls(advisories)), indent=1) + "\n")
    if advisories:
        print(f"BIND_LATENCY_ADVISORY {len(advisories)} advisory finding(s) (latency is advisory; OT_LATENCY_STRICT=1 makes them errors); classes "
              + ", ".join(f"{k}={v}" for k, v in sorted(_count_cls(advisories).items())) + f"; full list {Path(out) / 'bind_errors_all.json'}")
    if recs:
        print(f"BIND_ALL_ERRORS {len(recs)} error(s) on {len(by_type)} type(s); classes "
              + ", ".join(f"{k}={v}" for k, v in sorted(by_cls.items())) + f"; full list {Path(out) / 'bind_errors_all.json'}")
    return recs


def pad_table_stop(a, raw, out, B, plan_sha):
    """PAD-TABLE-STOP 12-25 (pad_table_check.py): a pad the bind would leave out silently stops it here, before the long part.  Full and scoped binds, strict or not.
    -> 1 when the bind stops, None when it goes on"""
    (out / PTC.MARKER).unlink(missing_ok=True)
    (out / PTC.RECORD).unlink(missing_ok=True)
    st = getattr(B, "pad_stats", None) or {}
    if st.get("mode") != "r8" or not getattr(B, "r8_tables", None):
        return None
    rows, bg, needed = write_r8_all(out, B), None, None
    if rows:
        import land_r8_derive as DR
        bg = B.bus_groups()
        try:
            text, _sm = DR.derive(raw, bg, DR.options(json.loads(Path(st["table"]).read_text())), plan_sha)
            DR.write_atomic(out / "r8_derived.json", text)
            needed = PTC.Needed(json.loads(text)["members"])
        except Exception as exc:             # noqa: BLE001 - no derivation: the needed pads are not known, and the entries stop the bind
            needed = PTC.Needed(error=f"r8 derivation failed: {type(exc).__name__}: {str(exc)[:200]}")
    part_types = {p: B.parts[p]["type"] for p in B.members}      # types as planned: check_types() splits them into T__v<n> later
    res = PTC.check(rows, B.r8_tables, part_types, PTC.own_types(set(part_types.values()), only_types_requested()), plan_sha,
                    parent=_GATE_PLAN.get("parent"), needed=needed)
    import svc_arrival_check as SAC
    stop = PTC.finish(out, res, plan_sha, getattr(a, "trial", False) or SAC.trial_from_env())
    B.warns.extend(res["warn"])
    B.pad_table_summary = dict(stop=len(res["stop"]), warn=len(res["warn"]), tables=res["tables"], no_plan=res["no_plan"], record=PTC.RECORD, trial=bool(res["stop"]) and not stop)
    word = "STOP" if stop else "DO_NOT_COUNT" if res["stop"] else None
    print(f"bind: PAD_TABLE {len(res['stop'])} finding(s) on types of this bind, {len(res['warn'])} warning(s); all in {out / PTC.RECORD}", flush=True)
    for w, lines in ((word, res["stop"]), ("WARNING", res["warn"])):
        for ln in lines[:30]:
            print(f"bind: {w} {ln}", flush=True)
        if len(lines) > 30:
            print(f"bind: {w} ... {len(lines) - 30} more", flush=True)
    for t in res["no_plan"]:
        print(f"bind: PAD_TABLE_NAMES_NO_PLAN {t['file']}: {t['padded_entries']} pad(s) on types of this bind; nobody can tell whether the table was made for this plan "
              f"(write plan_binding.plan_sha256; this will stop a bind)", flush=True)
    if not stop:
        return None
    B.errors.extend(stop)
    _fresh_write_text(out / "bus_groups.json", json.dumps(bg or B.bus_groups(), indent=0))
    _fresh_write_text(out / "bind_report.json", json.dumps(_stamp_plan(dict(errors=B.errors[:2000], n_errors=len(B.errors), pad_table=B.pad_table_summary,
                                                                          crossings=None, crossing_bits=None)), indent=1) + "\n")
    write_all_errors(out, B.errors, B.types, getattr(B, "advisories", ()))
    print(f"bind: STOP stale landing pads: {PTC.REFRESH}", flush=True)
    return 1


def r8_fail_fast(a, raw, out, B):
    """R8-FAIL-FAST 11-20 (COORD, KV D26 R3e: a 2 h strict bind ended on 30 R8_STALE only, because a compose step moved 12 lanes
    +2 cycles and nobody re-derived r8_ev.json).  The R8 table is read in the bind head (align_landings) and no later step can
    clear an R8 error, so a STRICT bind whose head already holds R8_STALE / R8_UNCOVERED / R8_TABLE stops right there: it writes
    OUT/bus_groups.json and the table derived from it (OUT/r8_derived.json, the options of the current table, as `r8-prepass`),
    a bind_report.json carrying the head errors (a gate reading BIND_ERRORS sees them, never a stale report), prints the table
    diff and returns 1.  Install the derived table (after checking it) and bind once more.  --r8-keep-going (or
    OT_BIND_R8_KEEP_GOING=1) restores the full run.  -> None when the bind continues."""
    if not getattr(a, "strict", False) or getattr(a, "r8_keep_going", False) or os.environ.get("OT_BIND_R8_KEEP_GOING") == "1":
        return None
    r8err = [e for e in B.errors if e.startswith(R8_FAIL_FAST_PREFIXES)]
    if not r8err:
        return None
    write_r8_all(out, B)                       # R8-ALL-MEMBERS: every stale member, not the first 30
    r8err = [e for e in B.errors if e.startswith(R8_FAIL_FAST_PREFIXES)]
    bg = B.bus_groups()
    _fresh_write_text(out / "bus_groups.json", json.dumps(bg, indent=0))
    st = getattr(B, "pad_stats", {}) or {}
    ff = dict(head_r8_errors=len(r8err), other_head_errors=len(B.errors) - len(r8err), derived=None)
    if st.get("mode") == "r8" and st.get("table"):
        import land_r8_derive as DR
        old_t = json.loads(Path(st["table"]).read_text())
        text, _sm = DR.derive(raw, bg, DR.options(old_t), hashlib.sha256(Path(a.plan).read_bytes()).hexdigest())
        target = out / "r8_derived.json"
        DR.write_atomic(target, text)
        d = DR.diff(old_t, json.loads(text))
        ff.update(r8_table=str(st["table"]), derived=str(target), members_old=d["members_old"], members_new=d["members_new"],
                  changed=d["changed"], added=d["added"], removed=d["removed"], equal=d["equal"])
    _fresh_write_text(out / "bind_report.json", json.dumps(dict(errors=B.errors, n_errors=len(B.errors), r8_fail_fast=ff,
                                                          crossings=None, crossing_bits=None), indent=1) + "\n")
    print("R8_FAIL_FAST " + json.dumps(ff))
    for e in B.errors[:30]:
        print("  ", e)
    return 1


def _seal_gate(who):
    """FLEET-OPS 11-25 (F-06 hook): report-only for an hour, then blocking: a symlink under physical/ that leads into another lane's scratch tree.  -> 4 when blocked, else 0; never raises"""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fleet"))
        import seal_gate
        return seal_gate.gate(str(E.REPO), who)
    except Exception as exc:                 # noqa: BLE001 -- a broken gate never stops a bind
        print(f"bind: WARN seal gate off ({type(exc).__name__}: {exc})", flush=True)
        return 0


def start_settle_errors(raw, landing, max_release):
    """BIND-SETTLE-STOP 12-25 (DIE-S81: 1245 cycles pass at release 331, bound 1222, and must stop at release 357, bound 1248): the die START may leave the root landing only
    after the last partition has left reset.  plan_gate_pre.check_startsettle says so (START-SETTLE), but a bind with OT_PLAN_GATE_PRE=off or =warn went on.  Uses the
    release this bind has just solved.  -> error lines; no landing table or no collector depths = nothing to compare, said in one printed line"""
    import plan_gate_pre
    import spine_relays
    rel = int(max_release) + spine_relays.release_extra(raw)
    need = plan_gate_pre.start_settle_bound(landing, rel)
    if need is None:
        print("bind: START_SETTLE not compared: the as-built has no landing table with collector boot depths", flush=True)
        return []
    have = int((landing.get("count_aligned") or {}).get("root_settle_cycles") or 64)
    print(f"bind: START_SETTLE root_settle_cycles {have}, bound {need} at release {rel}", flush=True)
    return [] if have >= need else [f"START_SETTLE root_settle_cycles {have} < {need} (last reset release {rel} + ring training + collector depths): START can leave the root "
                                    f"landing before the last partition leaves reset; set count_aligned.root_settle_cycles >= {need} in the landing table"]


def unknown_plan_keys(raw):
    """UNKNOWN-KEYS (S81-GROWTH-PLAN 12-22): keys of the plan that THIS tool's schema does not know, by name -> [(key, count, first path)].
    A bind on a tool older than the plan (rt 395038ab57c8 had no reset.far_parent_pins) read the key as nothing, solved another reset
    wavefront and failed 8 binds hours later with 'declared parent is not the solved wavefront parent'.  Independent of OT_PLAN_GATE_PRE."""
    import re
    import schema as _S
    seen = {}
    for e in _S.validate_structure(raw):
        m = re.search(r"^(.*): unknown key '([^']+)'", e)
        if m and (m.group(1), m.group(2)) == ("$", "asbuilt"):
            continue                        # cmd_bind itself puts the as-built into raw (raw["asbuilt"] = ab): not a key of the plan file
        if m:
            k = seen.setdefault(m.group(2), [0, m.group(1)])
            k[0] += 1
    return sorted((k, n, p) for k, (n, p) in seen.items())


def _qc_lane_boot(B, rep, files, out):
    """QC su lane cores with loadable memory wait (qc_lane_boot_check.py): a bind that holds them needs proven boot values, or it stops."""
    import bind_release as BR
    import qc_lane_boot_check as LB
    land = B.ab.get("land_r8")
    land = (Path(land) if Path(land).is_absolute() else Path(B.base) / land) if land else \
        B.plan_dir / "r8" / f"{B.plan['die']['name']}_r8_landing.json"
    cores = [h for t in getattr(B, "types", {}).values() for h in t.get("hard_cores") or []]
    errs, rec = LB.bind_gate(files, B.ab, B.base, land, cores, trial=BR.is_trial())
    mark = out / "DO_NOT_COUNT_LANE_BOOT.json"
    mark.unlink(missing_ok=True)
    if rec is None:
        return
    rep["qc_lane_boot"] = rec
    B.errors.extend(errs)
    print(f"bind: QC_LANE_BOOT {rec['verdict']}" + (" DO_NOT_COUNT" if "DO_NOT_COUNT" in rec else ""), flush=True)
    if "DO_NOT_COUNT" in rec:
        _fresh_write_text(mark, json.dumps(rec, indent=1) + "\n")


def _xgo_frame_stop(raw, base, types, out):
    """XGO-FRAME 12-26 (COORD, S81-LINT): a column type whose frame takes parts of one x word on different clock edges is not built.  bind: the types named by
    --types, before the long read; kit-rtl: the kit's own type.  A whole-die bind goes on, its columns meet the stop at kit-rtl."""
    import bind_release
    import xgo_frame_check
    stop = xgo_frame_check.build_gate(raw, base, types, out, trial=bind_release.is_trial())
    if stop:
        raise BindError(f"XGO-FRAME {len(stop)} finding(s): " + "; ".join(stop[:12]))


def cmd_bind(a):
    want = [s.strip().removeprefix("^").removesuffix("$") for s in os.environ.get("OT_BIND_ONLY_TYPES", "").split(",") if s.strip()]
    if any("*" in s or "?" in s or "[" in s or s.startswith("col_h") for s in want):
        import ft_leg_gate as _FL
        _raw = load_plan(a.plan)
        _xgo_frame_stop(_raw, plan_base(a.plan, _raw), _FL.resolve_targets(_raw.get("partition_types") or {}, want), Path(a.out))
        del _raw
    if _seal_gate("bind") == 4:
        print("bind: REFUSED: a symlink under physical/ leads into another scratch tree (ot-tree-fork --seal-check; OT_SEAL_GATE=0 disables)", flush=True)
        return 4
    import kit_topology
    raw, out, B, yjs, input_topology = _bind_through_landings(a)
    _unk = unknown_plan_keys(raw)
    if _unk and os.environ.get("OT_UNKNOWN_KEYS", "refuse") != "warn":
        print("bind: REFUSED: the plan has keys this tool does not know (a tool older than the plan reads them as nothing): "
              + "; ".join(f"{k} x{n} at {p}" for k, n, p in _unk[:12]) + " (use a newer rt; OT_UNKNOWN_KEYS=warn to override)", flush=True)
        return 4
    import ft_leg_gate           # S81-OUTLINE-FIT 12-24: the type(s) this bind builds (--types) are not routed: ft leg > OT_FT_LEG_MAX_UM fails
    try:
        ft_leg_gate.check(raw, ft_leg_gate.resolve_targets(raw.get("partition_types") or {}, os.environ.get("OT_BIND_ONLY_TYPES")))
    except ft_leg_gate.FtLegError as exc:
        print("bind: REFUSED: " + str(exc), flush=True)
        return 4
    except Exception as exc:      # noqa: BLE001 - a plan this gate cannot read is a refusal with a reason, not a traceback
        print("bind: REFUSED: ft_leg_gate cannot read the plan: %s: %s" % (type(exc).__name__, str(exc)[:200]), flush=True)
        return 4
    import capture_pin_gate      # QC su_c 12-26: capture registers of the built type(s) over 200 um from their pins: warns; OT_CAPTURE_PIN_STOP=1 refuses
    if capture_pin_gate.bind_check(raw, os.environ.get("OT_BIND_ONLY_TYPES"), path=a.plan):
        return 4
    plan_read_sha = hashlib.sha256(Path(a.plan).read_bytes()).hexdigest()      # the plan this bind just read
    stop = r8_fail_fast(a, raw, out, B)
    if stop is None:
        stop = pad_table_stop(a, raw, out, B, plan_read_sha)
    if stop is not None:
        return stop
    B._stream = None
    try:                                     # BIND-STREAM-LAUNCH 11-24: per-type topology records while this bind runs (bind_stream.py)
        import bind_stream
        B._stream = bind_stream.start(out, kit_topology.bind_receipt(raw, getattr(a, "asbuilt", None), input_topology),
                                      a.plan, getattr(a, "asbuilt", None))
        _ss = json.loads((out / "asbuilt_sources.json").read_text()) if (out / "asbuilt_sources.json").exists() else {}
        B._stream["lib"] = [str(f) for f in rebase_lib_paths(_ss.get("lib", []), B.base)]
    except Exception as exc:                 # report only: no stream = kits wait for the bind end as before
        B._stream = None
        print(f"bind: WARN BIND_STREAM off ({type(exc).__name__}: {exc})", flush=True)
    B.uniform_inner()
    B.regen_params()
    import param_expect                         # asbuilt.param_regen.expect (opt-in): bound value = named value = calendar image, also when the hook failed
    B.errors.extend(param_expect.errors(B))
    if B.ab.get("leaf_ties"):
        import bind_leaf_ties
        B.errors.extend(bind_leaf_ties.errors(B))
    import kv_guard_link_check as KGL           # after the leaf parameters: the values the bound RTL gets
    B.errors.extend(KGL.errors(B))
    import kv_boot_loader_check as KBL          # image lengths: the host's boot loader against the KV boot dispatcher
    B.errors.extend(KBL.errors(B, out))
    import kv_base_check                        # same reason: the hook has just raised the V ports' DQ / RT (acts only in a tree that declares a KV base)
    B.errors.extend(kv_base_check.port_errors(B))
    try:
        B.position_bank_layout = PB.layout(B)
    except ValueError as exc:
        B.errors.append(f"POSITION_BANK {exc}")
    B.check_types()
    omit_sinks = getattr(a, "omit_sink_sidecar", False)
    if omit_sinks and not only_types_select(B.by_type, B.types):
        raise BindError("--omit-sink-sidecar requires a resolved nonempty type scope")
    if getattr(B, "r8sp", None) or getattr(B, "isp", None) or B.lane_count_pads or getattr(B, "strap_out", None) or getattr(B, "strap_out_bits", None):
        # OWNER 10-28 R8 strap pads: the strap-count bank master (rtl/common, LEC'd per used constant)
        B.extra_lib.append(str(Path(B.base).resolve() / "rtl/common/ot_dp_dly_cnt.sv"))
        if any(x["form"] == "ring" for v in getattr(B, "strap_pad_sites", {}).values() for x in v.values()):
            import kit_dly_ram                   # PAD-RING 12-25: the ring cell + the SRAM black box, unless the bind lists the SRAM
            have = {Path(str(f)).stem.removesuffix("_bb") for f in
                    list((getattr(B, "_stream", None) or {}).get("lib", [])) + list(B.extra_lib)}
            B.extra_lib += [f for f in kit_dly_ram.strap_ring_sources(B.base) if Path(f).stem.removesuffix("_bb") not in have]
    if B.ab.get("land_pad_tree"):
        B.pad_trees()
    files = []
    emit_stop = None
    try:
        if B._stream is not None and B.errors:
            # BIND-STREAM-FINAL 11-24 (S81 c8s svc_*: 848 analyse-phase UNDRIVEN_OPEN, the bind died before finish(), the records
            # stayed final): errors known before the emit (UNDRIVEN_OPEN, TIED, LF_CS_DEPTH, TYPE_DEFINE_*, ...) withhold the
            # records of the types they name; an error that names no type withholds every record (the end receipt rule)
            try:
                _akw = attribution_inputs(out, B.errors)
                _pre, _pun = attribute_errors(B.errors, set(B.by_type), _path_types(B), _module_types(B),
                                              getattr(B, "tied_pins", {}), _akw.pop("define_outside"), **_akw)
            except Exception as exc:
                _pre, _pun = {}, [f"attribution failed: {type(exc).__name__}: {exc}"]
            B._stream["pre_refused"] = sorted(_pre)
            B._stream["hold_all"] = bool(_pun)
            print(f"bind: BIND_STREAM {len(B.errors)} pre-emit error(s): "
                  + (f"{len(_pun)} name no type -> no stream records" if _pun else f"records withheld for {len(_pre)} type(s)"),
                  flush=True)
            for _ln in pre_emit_lines(B.errors, _pre, _pun):
                print(_ln, flush=True)
        files = B.emit(out)
    except BindError as e:
        B.errors.extend(f"EMIT {g}" for g in getattr(B, "emit_gaps", []))   # --all-gaps: gaps before the stop
        B.errors.append(f"EMIT {e}")
        emit_stop = str(e).split("\n")[0][:300]
    else:
        B.errors.extend(f"EMIT {g}" for g in getattr(B, "emit_gaps", []))   # --all-gaps: every recorded gap
        if getattr(B, "emit_gaps", None) and not getattr(a, "all_gaps", False):
            files = []                       # strict default: downstream sees exactly what a first-error stop left it
    if B.ab.get("txdp_pair") and files:         # opt-in: link delays of both dies against the one pair image, from the emitted netlist
        import txdp_pair_bind
        B.errors.extend(txdp_pair_bind.errors(B.ab["txdp_pair"], B.types, B.base, out, _elab_trial(a),
                                              only_types_select(B.by_type, B.types)))
    n_tied = sum(len(v) for v in B.tied_pins.values())
    if n_tied > 200:
        # the per-bit TIED list is capped at 200 lines; state the true count so a strict report is honest
        B.errors.append(f"TIED_TOTAL {n_tied} tied bits on {len(B.tied_pins)} leaf pins in "
                        f"{len(B.tied_by_port)} (type.port <- source) classes (TIED lines capped at 200; "
                        f"full list bind_tied.json)")
    _fresh_write_text(out / "bind_tied.json", json.dumps(
        [dict(path=k[0], port=k[1], module=k[2], bits=[b[0] for b in v], values="".join(str(b[1]) for b in v),
              sources=sorted({b[2] for b in v})) for k, v in sorted(B.tied_pins.items())], indent=0) + "\n")
    parent_ft_ties = [dict(type=B.parts[p]["type"], module=B.types[B.parts[p]["type"]]["module"], instance=p,
                           port=n + "_i", scope="parent_spare_ft", bits=list(range(sl["width"] + 1)),
                           n=sl["width"] + 1, value=0)
                      for p, slots in sorted(getattr(B, "spare_ft", {}).items()) for n, sl in sorted(slots.items())]
    _census = undriven_census(getattr(B, "open_inputs", []), getattr(B, "tied_bits_by_part", {}), B.parts,
                              getattr(B, "open_inputs_declared", {}), getattr(B, "declared_tied", {}))
    _fresh_write_text(out / "bind_open_inputs.json", json.dumps(
        dict(schema="opentallas.bind_open_inputs.v1", undriven=getattr(B, "open_inputs", []),
             unjudged=getattr(B, "open_inputs_unjudged", [])[:5000],
             rule_cells=getattr(B, "open_inputs_rule", []), nested=getattr(B, "open_inputs_nested", []),
             nested_unjudged=getattr(B, "open_inputs_nested_unjudged", []),
             n_undriven=sum(r["n"] for r in getattr(B, "open_inputs", [])),
             census=_census,
             **{k: B.counts.get("open_input_" + k, 0) for k in ("dead", "bump", "tied")}), indent=1) + "\n")
    print(undriven_census_line(raw["die"]["name"], _census), flush=True)
    _fresh_write_text(out / "bind_declared_ties.json", json.dumps(
        [dict(type=k[0], module=k[1], port=k[2], bits=sorted(set(v)), n=len(v)) for k, v in sorted(B.declared_tied.items())] + parent_ft_ties,
        indent=0) + "\n")
    rep, lat = B.report()
    if getattr(B, "pad_table_summary", None):
        rep["pad_table"] = B.pad_table_summary
    if B.instance_path_params:
        rep["instance_path_params"] = B.instance_path_params
    if getattr(B, "_reg_hard", None):
        rep["registered_pins"] = {p: dict(v, stations_removed=len(B.in_bus.get(p, [])) + len(B.out_bus.get(p, [])),
                                          station_bits_removed=sum(L["width"] + 1 for L in B.in_bus.get(p, []) +
                                                                   B.out_bus.get(p, [])))
                                  for p, v in sorted(B._reg_hard.items())}
    srcs = json.loads((out / "asbuilt_sources.json").read_text()) if (out / "asbuilt_sources.json").exists() else {}
    srcs["lib"] = rebase_lib_paths(srcs.get("lib", []), B.base)
    B.errors.extend(lockup_key_errors(B.plan, getattr(B, "lockup_seen", set()),
                                      getattr(B, "typed_lockup_seen", set())))
    import core_input_lockup_rtl
    B.errors.extend(core_input_lockup_rtl.unmatched(B.plan, getattr(B, "lockup_seen", set()), not getattr(B, "probe_only", None)))
    fl = [str(f) for f in srcs.get("lib", [])] + B.extra_lib + [str(f) for f in files]
    _fresh_write_text(out / "bind.f", "\n".join(fl) + "\n")
    E.bindf_record(out, B.base, fl)                  # BINDF-PORTABLE-1129: tree root + content hashes of every bind.f source
    import pair_programme_pending                    # KV-HUB-HGI 12-25: the KV link image is not final: the type with the link leaf needs the record's TXDP and gets a mark
    _ppe, _ppw = pair_programme_pending.check_binder(B, only_types_select(B.by_type, B.types), fl, _elab_trial(a), out)
    B.errors.extend(_ppe)
    B.warns.extend(_ppw)
    _qc_lane_boot(B, rep, fl + [str(f) for k in ("full", "tops") for f in srcs.get(k) or []], out)
    # HCPARAM-ALL 11-15: every hard core, built parameters vs the parameters the bound RTL really instantiates (nested + defaults)
    import hard_core_param_all
    Binder._param_all_check(B, hard_core_param_all, out, fl)
    if getattr(B, "hcparam_stats", None):
        rep["hard_core_param_all"] = B.hcparam_stats
    strict_info = None
    if B.strict_types:
        # BIND-STRICT-SRC: bind.f inside the declared source tree, group masters listed, no unknown parameter overrides
        import bind_strict_src
        roots = bind_strict_src.allowed_roots(E.REPO, out, a.plan, B.base, B.ab, getattr(a, "allow_src_root", None) or [])
        serrs, strict_info = bind_strict_src.check(fl, [str(f) for f in srcs.get("lib", [])], B.extra_lib,
                                                   [str(f) for f in files], getattr(B, "bound_group_products", []), roots)
        strict_info["allowed_roots"] = [str(r) for r in roots]
        strict_info["allow_src_root_flag"] = list(getattr(a, "allow_src_root", None) or [])
        B.errors.extend(serrs)
        # VIEW-DEFINES (COORD r535, S81 D5c 11-17): the die elab blackboxes hard cores, so a view built under another
        # define set than the die one (for a define its RTL reads) is invisible here; compare each view bind_defines
        import view_define_check
        verrs, strict_info["view_defines"] = view_define_check.gate(raw, B.ab, B.base)
        B.errors.extend(verrs)
        # BUNDLE-DEPTH (COORD 11-20, FABLE-FIX-S81-SLICEC): one valid / data bundle at one relay depth, else the data lands
        # a cycle off its valid (D8i / J3 c1x_C t9 t10 eg_*, iq_C t1 cfg_*); functional, always blocking
        import bundle_depth_check
        berrs, strict_info["bundle_depth"] = bundle_depth_check.gate(raw)
        B.errors.extend(berrs)
    rep["files"] = [str(f) for f in files]
    if getattr(B, "probe_only", None):
        if omit_sinks:
            B.probe_only["omitted_sidecars"] = ["bind_sinks.json"]
        rep["probe_only"] = B.probe_only            # PROBE-ONLY-1123: kit_rtl of these types only; never a die bind / sign-off input
        _fresh_write_text(out / "BIND_PROBE_ONLY.json", json.dumps(B.probe_only, indent=1) + "\n")
    else:
        (out / "BIND_PROBE_ONLY.json").unlink(missing_ok=True)
    rep["findings"] = B.findings
    rep["extra_lib"] = B.extra_lib
    if strict_info is not None:
        rep["strict_src"] = strict_info
    rep["parent_variants"] = B.F.parent_variants
    rep["variants"] = dict(instances=len(B.variants), removed_input_bits=dict(getattr(B, "variant_removed", {})),
                           list=B.variants[:500])
    rep["type_splits"] = B.type_splits
    if B.ab.get("core_splits"):
        # KW-FIX-24: the split leaves have no source; bind_verify stubs them from this record (interface as emitted)
        import bind_core_split
        rep["core_split_ifaces"] = bind_core_split.emitted_ifaces(B.F.cells, B.ab["core_splits"])
    r8_sites = getattr(B, "r8_sites", {})
    if B.lane_count_sites:
        r8_sites = {tn: {**r8_sites.get(tn, {}), **B.lane_count_sites.get(tn, {})}
                    for tn in sorted(r8_sites.keys() | B.lane_count_sites.keys())}   # sorted: set order follows the hash seed
    if r8_sites:
        rep["r8_strap_sites"] = dict(types=len(r8_sites), sites=sum(len(v) for v in r8_sites.values()),
                                     bits=sum(x["width"] for v in r8_sites.values() for x in v.values()),
                                     used_constants=sorted({(x["width"], x["span"], c) for v in r8_sites.values()
                                                            for x in v.values() for c in x["used"]}),
                                     list=r8_sites)
    rep["bound_groups"] = getattr(B, "bound_group_records", {})
    if getattr(B, "inner_uniform_stats", None):
        rep["inner_uniform"] = B.inner_uniform_stats
    if getattr(B, "position_bank_layout", None):
        rep["position_banks"] = B.position_bank_layout
    rep["type_canon_merged"] = getattr(B, "type_canon_merged", [])
    if getattr(B, "subtype_receipts", None):
        rep["subtype_bind"] = B.subtype_receipts
    if getattr(B, "param_pending", None):
        rep["param_pending"] = B.param_pending
        print(f"bind: PARAM-PENDING hook {B.param_pending['hook']} failed ({B.param_pending['status']}): its parameters stay at module defaults; "
              f"plan leaf_params applied: {B.param_pending['plan_leaf_params']}")
    if B.param_regen:
        rep["param_regen"] = B.param_regen
        _fresh_write_text(out / "param_regen.json", json.dumps(B.param_regen, indent=1))
    if B.rewire_stats:
        rep["rewires"] = dict(file=B.ab["rewires"]["file"], bits=B.rewire_stats)
    if B.pc:
        rep["plan_cells"] = dict(file=B.ab["plan_cells"], **B.pc.stats)
        if B.pc.riders:
            demand = B.pc.riders.demand()
            if demand:
                rep["rider_channel_demand"] = demand
    rep["tied_by_port"] = dict(sorted(B.tied_by_port.items(), key=lambda kv: -kv[1]))
    names = {}
    for ci, p in B.cpart.items():
        if B.G.kind[ci] != "glue":
            import bound_groups
            scope = bound_groups.scope_for_member(B.types[B.parts[p]["type"]], B.rel_of(ci))
            names[f"{sv_id(p)}.{scope}{short_id('u_' + B.rel_of(ci), 90)}"] = B.F.cells[ci].path
    _fresh_write_text(out / "bind_names.json", json.dumps(names, indent=0))
    if not omit_sinks:
        sinks = {}
        for (ci, pn, i), d in B.sinks.items():
            sinks[f"{B.F.cells[ci].path}.{pn}[{i}]"] = _desc_json(B, d, B.cpart.get(ci))
    try:
        bumps = B.bump_pins()
    except BindError:
        bumps = {}                          # already reported as an EMIT error
    if not omit_sinks:
        for _, bs in sorted(bumps.items()):
            for b in bs:
                if b["dir"] == "input":     # the die-top port drives the hard core's line-side input (bind_verify)
                    for i in range(b["width"]):
                        sinks[f"{B.F.cells[b['ci']].path}.{b['pin']}[{i}]"] = ["top", b["dport"]]
    if bumps:
        rep["bump_ports"] = [dict(die_port=b["dport"], dir=b["dir"], width=b["width"], partition=p,
                                  leaf=f"{sv_id(p)}.{short_id('u_' + b['rel'], 90)}", pin=b["pin"], part_port=b["pport"])
                             for p, bs in sorted(bumps.items()) for b in bs]
    if omit_sinks:
        print("bind: omitted bind_sinks.json for scoped placement (no whole-die sink proof)", flush=True)
    else:
        _fresh_write_text(out / "bind_sinks.json", json.dumps(sinks))
        try:
            import bind_share
            bind_share.share_identical(str(out / "bind_sinks.json"))   # KIT-SLIM-1118: identical per-attempt copies share one inode
        except ImportError:
            pass
    B.declare_station_relays()                   # STATION-RELAY 12-25: before the record is written, after every emit
    pipe_text = core_input_pipe_text(getattr(B, "core_input_pipe", None), emit_stop)
    if pipe_text is not None:                    # QC-NK-HOLD A+P: declared added cycles (bind_verify / compiler / TOK)
        _fresh_write_text(out / "bind_core_input_pipe.json", pipe_text)
    if getattr(B, "bin_copy_sinks", None):       # BIN-COPY (N4.1): sinks re-pointed past a pure-wiring leaf (bind_verify)
        _fresh_write_text(out / "bind_bin_copies.json", json.dumps(dict(
            schema="opentallas.die_plan.bind_bin_copies.v1", sinks=B.bin_copy_sinks), indent=1, sort_keys=True) + "\n")
    bg = B.bus_groups()
    rep["bus_groups"] = bg["summary"]
    # VPORT-LIMITS (KV-PV 12-25): landed round trips / request wait of every KV V port vs the DQ / RT the port is bound with
    import vport_limits
    _vp_rec, _vp_errs = vport_limits.bind_check(B, bg, only_types_select(B.by_type, B.types), out,
                                                trial=True if getattr(a, "trial", False) else None, plan_sha=plan_read_sha)
    if _vp_rec is not None:
        _fresh_write_text(out / "bind_vport_limits.json", json.dumps(_vp_rec, indent=1) + "\n")
        rep["vport_limits"] = {k: _vp_rec[k] for k in ("errors", "trial", "findings", "complete", "FIRST_INPUT_AGE")}
        B.errors.extend(_vp_errs)
    # REDUCER-ALIGN 12-27: the slice reducer samples all 8 lanes in one edge (full strict binds stop; trial / scoped report)
    if not omit_sinks:
        import reducer_align
        import svc_arrival_check as _SAC
        reducer_align.bind_gate(B.plan, sinks, rep, B.errors, True if getattr(a, "trial", False) else _SAC.trial_from_env(),
                                only_types_select(B.by_type, B.types) is not None)
    # DIE-HBM-92-LCHK F4: R8 on every bind + declared fixed-latency contracts vs the landed deltas (bind correctness)
    import latency_consumers as LC
    lc = LC.check(LC.binder_leaves(B, yjs), bg, B.param_regen, B.ab, raw,
                  LC.r8_options(B.ab, B.base), src_root=B.base)
    _fresh_write_text(out / "bind_latency_consumers.json", json.dumps(lc, indent=1, default=str) + "\n")
    rep["latency_consumers"] = dict(stats=lc["stats"], r8={k: v for k, v in lc["r8"].items() if k != "messages"},
                                    advisory=[f"{x['module']} n={x['n']} {sorted(x['params'])}" for x in lc["advisory"]][:50])
    B.errors.extend(lc["errors"])
    # BIND-TOL: a bad latency tolerance (tol / elastic_receivers) fails closed in every mode (LATENCY_TOL_* are not latency-advisory classes)
    B.errors.extend(LT.validate(raw))
    # LATCHECK-1 11-12: AS-BUILT lane latency (bound RTL stages + the stations the kit will insert, source AND receiver
    # side, + landing K + receiver pad) must equal the latency table on every lane.  A hard error: no opt-out, waiver
    # or baseline; every failing lane is listed (bind_lane_asbuilt.json holds all of them).
    if files and any((out / "rtl").glob("*_bound_top.sv")):
        import lane_asbuilt_latency as LAL
        la_recs, la_errs = LAL.bind_check(B, out, lat)
        la_sum = LAL.summary(la_recs)
        receipt = out / "bind_lane_asbuilt.json"
        receipt_text = json.dumps(dict(summary=la_sum, lanes=la_recs), indent=1) + "\n"
        _fresh_write_text(receipt, receipt_text)
        rep["lane_asbuilt"] = la_sum
        import lane_consts
        measured = lane_consts.derive(raw["die"]["name"], la_recs, lane_consts.load_registry(), receipt,
                                      hashlib.sha256(receipt_text.encode()).hexdigest(), param_regen=B.param_regen or {})
        if measured["consts"]:
            rep["lane_consts"] = measured
        packages = lane_consts.canonical_latency_packages(raw, B.base)
        if packages:
            rep["latency_packages"] = packages
            for package in packages:
                print(lane_consts.format_latency_package(package))
        B.errors.extend(la_errs)
        ip_warn, ip_info = LAL.internal_pipe_check(raw, out)      # S81-COLGEN-3: relay_depth cycles: WARNING naming S81-DIE-R3
        if ip_info:
            rep["lane_asbuilt"]["internal_pipe"] = ip_info
        B.warns.extend(ip_warn)
        if la_errs:
            B.errors.append(f"LANE_ASBUILT_TOTAL {len(la_errs)} of {la_sum['lanes']} lanes deliver off the latency table "
                            f"(classes {la_sum['classes']}; full list bind_lane_asbuilt.json)")
    # BIND-EQDEPTH 11-23: equal-depth align groups (plan latency.align_groups): every bit of a group carries ONE stage
    # count per partition (bound landed depth + the lane's LATCHECK as-built delta), optional in+out budget.  Hard error.
    import align_groups as AG
    ag_rep, ag_errs = AG.bind_check(B, raw, la_recs if files and any((out / "rtl").glob("*_bound_top.sv")) else None)
    if ag_rep is not None:
        _fresh_write_text(out / "bind_align_groups.json", json.dumps(ag_rep, indent=1) + "\n")
        rep["align_groups"] = ag_rep["summary"]
        B.errors.extend(ag_errs)
    # LF-CS-GATE (S81-LEAF-FLOOR-2 11-12, COORD): plan leaf station depth == bound depth per (type, class); strict
    if B.ab.get("leaf_cs_depth_gate"):
        import leaf_cs_depth as LCD
        _lcd_errs = []
        rep["leaf_cs_depth"] = LCD.bind_gate(raw, out, _lcd_errs)
        _lcd_kept = probe_only_filter(_lcd_errs, getattr(B, "probe_only", None))
        rep["leaf_cs_depth"] = LCD.probe_scope(rep["leaf_cs_depth"], _lcd_kept, getattr(B, "probe_only", None))     # P-FALSE-GREEN
        B.errors.extend(_lcd_kept)
    # TOK-VERIFY-1 / COORD 11-10: signed landing phase class (WNEG=1 rings flip +3 -> +2 at zero phase).  ADVISORY
    # (targets, not gates): reported here and in landing_phase_sign.json, never a bind error.  Arrivals at the rings
    # (routed clock, TT + FF, OCV-derated) come from OT_LANDING_PHASE_ARRIVALS; without them every ring is UNMEASURED.
    try:
        import landing_phase_sign as LPS
        _lb = out.parent if (out.parent / "bind_clock_landings.json").is_file() else out
        if (_lb / "bind_clock_landings.json").is_file():
            lps = LPS.run(_lb, os.environ.get("OT_LANDING_PHASE_ARRIVALS") or None,
                          float(os.environ.get("OT_LANDING_PHASE_MARGIN_PS", "100")))
            (_lb / "landing_phase_sign.json").write_text(json.dumps(lps, indent=1) + "\n")
            rep["landing_phase_sign"] = LPS.summary(lps)
            if os.environ.get("OT_DIE_SIGNOFF_RECORD"):      # die sign-off record (COORD 11-10): same section
                LPS.write_die_record(os.environ["OT_DIE_SIGNOFF_RECORD"], lps, detail=str(_lb / "landing_phase_sign.json"))
    except Exception as exc:                # advisory: a failure is recorded, never raised
        rep["landing_phase_sign"] = dict(gate="ADVISORY", verdict="ERROR", error=str(exc)[:300])
    if getattr(B, "probe_only", None):           # SCOPED-BIND-NONEMIT 11-23: non-emitted types' findings are warnings on a probe OUT
        path_types = _path_types(B)
        known_types = set(B.by_type)
        emitted_types = set(B.probe_only["emitted"])
        define_receipt = out / "type_defines.json"
        define_outside = ()
        if define_receipt.is_file() and any(e.startswith("TYPE_DEFINE_CONFLICT ") for e in B.errors):
            try:
                define_outside = json.loads(define_receipt.read_text()).get("outside") or ()
            except (OSError, ValueError):
                pass  # keep the global error when the exact affected types cannot be established
        remaining = [e for e in B.errors if not e.startswith(("TIED ", "TIED_TOTAL "))]
        B.errors[:], _oos = probe_scope_split(remaining, B.probe_only, known_types, _module_types(B), path_types,
                                             define_outside=define_outside)
        ties, outside_bits = probe_tie_findings(B.tied_pins, emitted_types, known_types, path_types)
        B.errors.extend(ties)
        if outside_bits:
            _oos.append(f"WARN-OUT-OF-SCOPE TIED_TOTAL {outside_bits} tied bits on non-emitted types "
                        "(full list bind_tied.json)")
        rep["warnings"] = _oos + B.warns[:500]       # first and never cut: 498 GLUE_SOURCE_AMBIGUOUS lines had pushed them out of the report
        B.warns.extend(_oos)
        rep["probe_only"]["out_of_scope_warnings"] = len(_oos)
        if _oos:
            print(f"bind: {len(_oos)} WARN-OUT-OF-SCOPE finding(s) on types the probe did not emit (not errors)", flush=True)
    if files:                                    # RING-WRITER-STOP 12-26: write stages of the bound rings == what strap K counts (a LITE ring raises no fault)
        import start_reg_rows
        _bound = (getattr(B, "probe_only", None) or {}).get("emitted")
        B.errors.extend(start_reg_rows.bind_stops(raw, {t: B.types[t] for t in (B.by_type if _bound is None else _bound)}, out / "rtl"))
    write_r8_all(out, B)                         # R8-ALL-MEMBERS (--r8-keep-going / non-strict): the full list too
    rep["errors"], rep["n_errors"] = B.errors[:2000], len(B.errors)
    _fresh_write_text(out / "bus_groups.json", json.dumps(bg, indent=0))
    # SVC-SCHED/GATE: the static svc score exchange needs every node's operands in the same cycle on the BOUND lanes.
    # The bind only records (it never fails here); row_gate.py / publish_apply.py block svc-touching events on it.
    svc_arrival_stop = []
    if raw["die"]["name"] == "s81":
        _scoped = bool(only_types_requested())       # OT_BIND_ONLY_TYPES / --types: scoped unit bind
        try:
            import svc_arrival_check as SAC
            _slices = SAC.bound_slices(_path_types(B), (getattr(B, "probe_only", None) or {}).get("emitted") or ()) if _scoped else None
            _dec = SAC.bind_decision(out, B.base, plan_read_sha, allow=getattr(a, "allow_torn_words", None) or None, scoped=_scoped,
                                     slices=_slices, trial=True if getattr(a, "trial", False) else None)
        except Exception as exc:  # noqa: BLE001 - the check itself could not be loaded: loud, stops a full bind
            _dec = dict(summary=dict(verdict="UNDETERMINED", error=f"{type(exc).__name__}: {exc}"[:300], scoped=_scoped),
                        logs=[f"bind: SVC-ARRIVAL CHECK RAISED: {type(exc).__name__}: {exc}"[:400]],
                        stop=[] if _scoped else [f"SVC_ARRIVAL_CHECK_RAISED {type(exc).__name__}: {exc}"[:400]])
        rep["svc_arrival"] = _dec["summary"]
        for _ln in _dec["logs"]:
            print(_ln, flush=True)
        if _dec["stop"]:   # SVC-ARRIVAL-STOP: full binds stop (rc 1, bind_report errors); scoped binds stop on torn words of their own slices
            svc_arrival_stop = list(_dec["stop"])
            B.errors.extend(f"SVC_ARRIVAL_STOP {ln}" for ln in svc_arrival_stop)
            rep["errors"], rep["n_errors"] = B.errors[:2000], len(B.errors)
        print(f"bind: svc arrival {rep['svc_arrival']}", flush=True)
        import svc_arrival_check as SAC
        _opt = SAC.zero_cycle_options(B.ab.get("defines"), {t: d.get("verilog_defines") for t, d in (raw.get("partition_types") or {}).items()}, out, _scoped)
        if _opt:           # SVC-OPTIONS 12-25: the four options only together, and die-wide never in a full bind
            for _ln in _opt:
                print(f"bind: STOP {_ln}", flush=True)
            svc_arrival_stop += _opt
            B.errors.extend(_opt)
            rep["errors"], rep["n_errors"] = B.errors[:2000], len(B.errors)
    # LOCAL-RESET-RAW-1: landing_local_resets raw names re-picked on this bind's relay set (clock_landings._local_resets); the plan
    # write-back is local_reset_writeback.py PLAN bind_local_reset_rederived.json OUT.  No re-pick = no file.
    _lr = getattr(getattr(B, "clock_landings", None), "local_reset_rederived", None)
    if _lr:
        _fresh_write_text(out / "bind_local_reset_rederived.json", json.dumps(_lr, indent=1) + "\n")
        for _k, _rows in sorted(_lr.items()):
            for _r in _rows:
                print(f"   LOCAL_RESET_RAW {_k}: {_r['name']} {_r['was']} -> {_r['raw']}")
    if files and any((out / "rtl").glob("*_bound_top.sv")):     # ENTRY-FALL-BIND 11-24: report-only leaf source check (never an error)
        try:
            # every bound file instantiates leaves (ot_dp_rrelay_fn sits in the partition wrappers s81p_<type>.sv, not in the top)
            _cells = "\n".join(f.read_text(errors="replace") for f in sorted((out / "rtl").glob("*.sv")))   # bind_cells.sv + top + wrappers
            _top = _cells
            _known = set(E.module_index(B.ab.get("rtl_roots", ["rtl"]), B.ab.get("files", []), B.base)) | set(macro_views(B.base))
            _known |= set(plan_row_views([h for t_ in (raw.get("partition_types") or {}).values() for h in (t_.get("hard_cores") or [])], B.base))
            rep["leaf_sources"] = leaf_source_report(_top, _cells, _known)
        except Exception as exc:                                   # report only: a failure is recorded, never raised
            rep["leaf_sources"] = dict(gate="REPORT", verdict="ERROR", error=str(exc)[:300])
        if rep["leaf_sources"].get("missing"):
            print(f"bind: WARN leaf modules without a source (report only, kit_rtl will refuse them): {rep['leaf_sources']['missing'][:10]}",
                  flush=True)
    try:                                     # ADV-STN-SRC-HOP post-bind (KV-PV-REBUILD), decided HERE: before the error attribution and the one final bind_report.json write
        import adv_stn_src_hop as _SH
        _why = _SH.postbind_skip(getattr(a, "strict", False), bool(B.errors), bool(only_types_requested()))
        if _why:
            print(f"bind: ADV_STN_SRC_HOP post-bind check SKIPPED: {_why}", flush=True)
        else:
            _sh = _SH.postbind(raw, a.plan, out, bind_types=rep.get("types"))
            for _l in _sh["lines"]:
                print(f"bind: ADV_STN_SRC_HOP {_l}", flush=True)
            rep["adv_stn_src_hop"] = {k: _sh[k] for k in ("mode", "gate", "verdict", "n_fail", "n_warn", "receipt")}
            if _sh["errors"]:                # a FAIL is a bind error naming its type: attributed below, only those types are refused
                B.errors.extend(_sh["errors"])
                rep["errors"], rep["n_errors"] = B.errors[:2000], len(B.errors)
    except Exception as exc:                 # the check could not run: an error under an explicit =gate, a log line otherwise (the default is advisory)
        if os.environ.get("OT_ADV_STN_SRC_HOP_POSTBIND", "").strip().lower() != "gate":
            print(f"bind: WARN ADV_STN_SRC_HOP post-bind check could not run ({type(exc).__name__}: {exc})", flush=True)
        else:
            B.errors.append(f"ADV_STN_SRC_HOP not checked: {type(exc).__name__}: {str(exc)[:200]}")
            rep["errors"], rep["n_errors"] = B.errors[:2000], len(B.errors)
    _refused, _unatt = {}, []
    if B.errors:                             # BIND-TYPE-RECEIPT 11-24: attribute every error to its types (receipt per type below)
        try:
            _akw = attribution_inputs(out, B.errors)
            _refused, _unatt = attribute_errors(B.errors, set(B.by_type), _path_types(B), _module_types(B),
                                                getattr(B, "tied_pins", {}), _akw.pop("define_outside"), **_akw)
        except Exception as exc:             # cannot attribute -> every error blocks (the old rule)
            _refused, _unatt = {}, list(B.errors)
            print(f"bind: WARN TYPE_RECEIPT attribution failed ({type(exc).__name__}: {exc}); no receipt", flush=True)
        rep["type_receipt"] = dict(refused={t: len(v) for t, v in sorted(_refused.items())}, n_unattributed=len(_unatt),
                                   unattributed_examples=_unatt[:20],
                                   verdict="NONE (unattributed errors block every type)" if _unatt else
                                   f"PARTIAL ({len(_refused)} types refused, {len(set(B.by_type) - set(_refused))} clean)")
        print(f"bind: TYPE_RECEIPT {rep['type_receipt']['verdict']}", flush=True)
    try:                                     # BIND-STREAM-LAUNCH: a streamed type that a bind error names is withdrawn (final false)
        import bind_stream
        _wd = bind_stream.finish(getattr(B, "_stream", None), B.errors, refused=None if _unatt else set(_refused))
        if _wd:
            rep["stream_withdrawn"] = _wd
            print(f"bind: BIND_STREAM withdrew {len(_wd)} streamed types named by bind errors: {_wd[:20]}", flush=True)
    except Exception as exc:
        print(f"bind: WARN BIND_STREAM finish: {type(exc).__name__}: {exc}", flush=True)
    rep["advisories"] = list(B.advisories)[:5000]                 # LATENCY-ADVISORY: the checks above ran after rep was first built
    rep["n_advisories"] = len(B.advisories)
    rep["advisory_by_class"] = _count_cls(B.advisories)
    _fresh_write_text(out / "bind_report.json", json.dumps(_stamp_plan(rep), indent=1))
    try:                                     # BIND-STREAM-ENDED 11-25: the end marker a kit-store snapshot keeps (blob mtimes do not)
        import bind_stream
        bind_stream.mark_ended(getattr(B, "_stream", None))
    except Exception as exc:
        print(f"bind: WARN BIND_STREAM mark_ended: {type(exc).__name__}: {exc}", flush=True)
    write_all_errors(out, B.errors, B.types, getattr(B, "advisories", ()))     # BIND-ALL-ERRORS: the full list (bind_report keeps the first 2000)
    try:                                     # BIND-GEN-TOOLSKEW (FLOW-FIX-0400): the tool sha + reset/relay generator hashes this bind ran with; kit prep compares them with the gen rt
        import bind_tool_stamp
        bind_tool_stamp.stamp(out)
    except Exception as _e:                  # a stamp failure never fails a bind
        print(f"   BIND_TOOL_STAMP skipped: {type(_e).__name__}: {_e}")
    if not B.errors:
        import kit_topology
        kit_topology.write_bind_receipt(raw,out,getattr(a, "asbuilt",None),input_topology)
    elif not _unatt and _refused:
        # BIND-TYPE-RECEIPT: every error is owned by named types -> the receipt is written, those types are refused in it
        # (kit_topology.bind_matches, kit-rtl and the wave bind stage refuse them); every other type is clean and launches
        import kit_topology
        kit_topology.write_bind_receipt(raw,out,getattr(a, "asbuilt",None),input_topology,
                                        refused={t: v[:5] for t, v in sorted(_refused.items())})
    if getattr(B, "die_report", None) or (getattr(B, "die_expected", None) or {}).get("expected"):
        _fresh_write_text(out / "bind_die_pads.json", json.dumps(dict(
            schema="die_pads_v1", max_hop_um=DP.MAX_HOP_UM, lanes=getattr(B, "die_report", []), expected_stages=B.die_expected,
            stations=sum(len(p["stations"]) for r in getattr(B, "die_report", []) for p in r["plans"].values()),
            stages=sum(s["D"] * len(r["bits"][a]) for r in getattr(B, "die_report", []) for a, p in r["plans"].items() for s in p["stations"])), indent=1))
    _fresh_write_text(out / "bind_latency.json", json.dumps(dict(schema=SCHEMA, die=raw["die"]["name"],
                                                           note="per crossing bus: as-built stages (relays / landings "
                                                                "removed) vs bound stages (2 boundary flops)",
                                                           buses=lat, landing_pads=B.land_pads,
                                                           **_reset_latency_meta(out, B.wavefront_plan() is not None)),
                                    indent=1))
    pr = rep["proof"]
    print(json.dumps(dict(partitions=rep["partitions"], types=len(rep["types"]), crossings=rep["crossings"],
                          crossing_bits=rep["crossing_bits"], errors=rep["n_errors"], **pr)))
    for e in B.errors[:30]:
        print("  ", e)
    rider_error = bool(B.pc and B.pc.riders and any(e.startswith("PLAN_RIDER_") for e in B.errors))
    if svc_arrival_stop:
        print("bind: STOP svc arrival (override: --allow-torn-words FILE or OT_ALLOW_TORN_WORDS=FILE, a list of exact words):\n  " + "\n  ".join(svc_arrival_stop), flush=True)
    return 1 if rider_error or svc_arrival_stop or (B.errors and a.strict) else 0


UNNORMALIZED_MARKS = ("fixed_cycles must equal", "native stations exceed priced lane depth")
APPLY_ROW_CMD = ("python3 -I tools/die_plan/row_normalize.py apply-row --base BASE --ops ROW.ops.json --out PLAN --tree TREE "
                 "--asbuilt AB --bind-out OUT")


def unnormalized_error(e):
    """APPLY-ROW 11-29: the native-station price errors NORMALIZE's REPRICE derives away (station depth moved, lane not repriced)."""
    return any(m in str(e) for m in UNNORMALIZED_MARKS)


def unnormalized_message(e):
    if os.environ.get("OT_APPLY_ROW") == "1":
        return (f"r8-prepass: FAIL {e}\n  the plan WAS normalized (row_normalize.py apply-row) and the lane still mis-prices: the row "
                f"sets this lane's fixed_cycles / stations itself; fix the row (fixed_cycles = source + destination stations)")
    return (f"r8-prepass: FAIL plan not normalized: {e}\n  the row's consequences (REPRICE: station depth -> lane fixed_cycles, "
            f"R8 tables) were not derived.  Never run r8-prepass by hand on a row plan; run the whole row in order with\n    "
            f"{APPLY_ROW_CMD}\n  (ops -> normalize plan -> elab -> r8-prepass -> tables -> bind)")


def cmd_r8_prepass(a):
    """BIND-SPEED-1118: the R8 table is a function of the bind (land_r8_derive.py), and the R8 table is read right after the
    bus build; everything after it (param_regen, check_types, emit of every type, reports) never changes a bound depth.  So
    the compose step 1 of land_r8_derive (a strict bind that fails R8_STALE) does not need the whole bind: run the head
    (map_cells .. align_landings), write OUT/bus_groups.json exactly as a bind does, derive the table from it with the options of
    the current table, write it to --r8-out (atomic, new inode), print what changed.  Non-R8 errors seen in the head (UNPLANNED,
    POSITION_BANK ...) are printed too: the full bind would fail on them as well.  Exit 0 = derived, 3 = head errors that no
    table can fix."""
    import land_r8_derive as DR
    # The following strict bind writes the presence-only leaf-body report.
    # Keep the driver and input audits that determine the bus table and exit status.
    try:
        raw, out, B, _yjs, _topology = _bind_through_landings(a, report_open_inputs=False)
    except ValueError as e:
        if not unnormalized_error(e):
            raise
        print(unnormalized_message(e))
        return 2
    st = getattr(B, "pad_stats", {}) or {}
    bg = B.bus_groups()
    _fresh_write_text(out / "bus_groups.json", json.dumps(bg, indent=0))
    if st.get("mode") != "r8":
        print("r8-prepass: asbuilt.land_align is not r8; nothing to derive")
        return 0
    like = Path(st["table"])
    old = json.loads(like.read_text())
    text, sm = DR.derive(raw, bg, DR.options(old), hashlib.sha256(Path(a.plan).read_bytes()).hexdigest())
    new = json.loads(text)
    d = DR.diff(old, new)
    target = Path(a.r8_out) if getattr(a, "r8_out", None) else out / "r8_derived.json"
    DR.write_atomic(target, text)
    write_r8_all(out, B)                       # R8-ALL-MEMBERS: the full stale list beside the derived table
    r8err = [e for e in B.errors if e.startswith(("R8_STALE", "R8_UNCOVERED", "R8_TABLE"))]
    other = [e for e in B.errors if e not in r8err]
    print(json.dumps(dict(r8_table=str(like), derived=str(target), members_old=d["members_old"], members_new=d["members_new"],
                          changed=d["changed"], added=d["added"], removed=d["removed"], equal=d["equal"],
                          head_r8_errors=len(r8err),
                          stale=st.get("stale", 0), uncovered=st.get("uncovered", 0), other_errors=len(other))))
    for e in other[:30]:
        print("  ", e)
    return 3 if other else 0


def declared_strap_file(out, top):
    """KV-KITS-2 (COORD ruling KV-KITS-1 ASK5): the declared parent ID straps (bind_parent_id_straps.json, OWNER 10-25
    option B) as the strict port-bind's --strap-file: [[master, port]] for every strap port of every instance in the
    manifest, the master read from the bound top.  None when the die declares no straps."""
    mf = out / "bind_parent_id_straps.json"
    if not mf.exists():
        return None
    man = json.loads(mf.read_text())
    text = Path(top).read_text()
    inst_m = {m.group(2): m.group(1) for m in re.finditer(r"^    (\w+)(?: #\(.*?\))? (\w+) \(\n", text, re.S | re.M)}
    straps = set()
    for inst, ports in man.get("instances", {}).items():
        name = sv_id(inst)
        if name not in inst_m:
            raise BindError(f"declared strap instance {name} not in the bound top {top}")
        straps |= {(inst_m[name], port) for port in ports}
    sf = out / "port_bind_straps.json"
    sf.write_text(json.dumps(dict(source=str(mf), straps=sorted([list(x) for x in straps])), indent=1) + "\n")
    return sf


def cmd_portbind(a):
    """the strict port-bind check (tools/die_port_bind.py, owner NO STUBS rule) on the bound top: indexed against the
    as-built source tree (asbuilt base: rtl roots, files, prefer) + the generated RTL + the plan-cell / variant files."""
    import subprocess
    raw = load_plan(a.plan)
    ab = raw["asbuilt"]
    base = Path(plan_base(a.plan, raw)).resolve()
    out = Path(a.out).resolve()
    rep = json.loads((out / "bind_report.json").read_text())
    top = next((out / "rtl").glob("*_bound_top.sv"))
    # die_port_bind indexes relative to its own repo root: run a copy in a root that mirrors the as-built base
    root = out / "portbind_root"
    if root.exists():
        shutil.rmtree(root)
    (root / "tools").mkdir(parents=True)
    shutil.copy(HERE.parent / "die_port_bind.py", root / "tools" / "die_port_bind.py")
    for x in base.iterdir():
        if x.name != "tools":
            (root / x.name).symlink_to(x)
    absf = lambda f: str(Path(f) if Path(f).is_absolute() else base / f)
    cmd = [sys.executable, str(root / "tools" / "die_port_bind.py"), str(top), "--top", top.stem]
    for r in ab.get("rtl_roots", ["rtl"]):
        cmd += ["--rtl-root", r]
    # BIND-TEST-RED-1129: the tool's own library RTL fails closed when absent (a sparse clone without rtl/lib); it used to
    # reach die_port_bind as a missing file and come back as the design defect "child ot_reset_sync (no RTL)", no path named
    rs = E.REPO / "rtl/lib/ot_reset_sync.sv"
    if not rs.is_file():
        raise BindError(f"portbind: tool library {rs} not found (sparse clone? git sparse-checkout add rtl/lib)")
    for f in [f for f in ab.get("files", []) if Path(absf(f)).is_file()] + rep.get("extra_lib", []) + \
            [f for f in rep["files"] if f != str(top)] + [str(rs)]:
        cmd += ["--rtl-file", absf(f)]
    # KV-PLAN-2 11-09 (KV bind9c2: qkd_kvs_pcc/pcf(+_h_head_p) "no RTL"): source the strict check needs but the
    # elaboration must not see, e.g. the real RTL of hard cores the binder splits (core_splits leaves have no elab
    # source; their signed RTL lives under results/).  Every listed path must exist: a missing one fails closed.
    for f in ab.get("portbind_files", []):
        if not Path(absf(f)).is_file():
            raise BindError(f"asbuilt portbind_files: {absf(f)} not found")
        cmd += ["--rtl-file", absf(f)]
    for f in ab.get("prefer", []) + ab.get("portbind_prefer", []):
        if Path(absf(f)).is_file():
            cmd += ["--prefer", absf(f)]
    # DIE-HBM-97 11-09: newer leaves of hard cores whose RTL of record is newer than the as-built base (the HBM
    # p37 core overlays set LDCS / THC and reach ot_s81_kp4_enc_la): alternates only, never a default pick
    for f in ab.get("portbind_alt_files", []):
        cmd += ["--alt-file", absf(f)]
    for d in ab.get("defines", []):
        cmd += ["--define", d]
    for m in ab.get("portbind_allow_model", []):
        cmd += ["--allow-model", m]
    sf = declared_strap_file(out, top)
    if sf is not None:
        cmd += ["--strap-file", str(sf)]
    cmd += ["--out", str(out / "port_bind_strict.json")]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=root)
    _fresh_write_text(out / "port_bind_strict.txt", r.stdout + r.stderr)
    shutil.rmtree(root)
    print((r.stdout.strip().splitlines() or [r.stderr[-500:]])[0])
    return r.returncode


SIM_FILE = re.compile(r"_sim\.s?v$")
PKG_DEF = re.compile(r"^\s*package\s+([A-Za-z_]\w*)\s*;", re.M)
PKG_USE = re.compile(r"\b([A-Za-z_]\w*)::")


MACRO_VIEW_DIRS = ("physical/asap7_memory_macros_v2", "physical/asap7_memory_macros",  # bind_smoke.MACRO_DIRS order
                   # FLOW-18 10-31 (DIE-S81-42 seqhost__t1): the p192 contact-pitch SH masters
                   # ot_sram_1r1w2c_16x{257,289}_m1_p192 live only here; last, so the older roots still win a name
                   "physical/asap7_memory_macros_pa")


DIRECTIVE_RE = re.compile(r"^\s*`(ifdef|ifndef|elsif|else|endif|define|undef)\b[ \t]*([A-Za-z_]\w*)?(\([^)\n]*\))?[ \t]*([^\n]*)", re.M)
MACRO_USE_RE = re.compile(r"`([A-Za-z_]\w*)")


def kit_object_defines(text, defines=(), seed=None, func=None):
    """FLOW-18 10-31 (DIE-S81-42 08:45 seqhost__t1: kit_rtl.f had no ot_sram_1r1w2c_16x257/289_m1_p192 black box): the
    RTL instantiates its SRAM masters through object-like macros (`OT_SH_M257 u_mem(...)), which E.instantiated never
    sees.  -> {name: value} of the object-like `define's active in `text` under the kit defines (`defines`: "N" or
    "N=V"; `seed`: macros already known), honouring `ifdef/`ifndef/`elsif/`else/`endif.  A function-like macro's name
    only marks the macro defined here; its body goes in `func` when that dict is given."""
    vals = dict(seed or {})
    for d in defines:
        n, _, v = str(d).partition("=")
        vals.setdefault(n.strip(), v.strip())
    stack = []                                   # [active, taken] per open conditional
    for m in DIRECTIVE_RE.finditer(text):
        kw, name, args, rest = m.group(1), m.group(2), m.group(3), (m.group(4) or "").strip()
        on = all(a for a, _ in stack)
        if kw in ("ifdef", "ifndef"):
            c = (name in vals) == (kw == "ifdef")
            stack.append([on and c, c])
        elif kw == "elsif" and stack:
            outer = all(a for a, _ in stack[:-1])
            c = not stack[-1][1] and name in vals
            stack[-1] = [outer and c, stack[-1][1] or c]
        elif kw == "else" and stack:
            outer = all(a for a, _ in stack[:-1])
            stack[-1] = [outer and not stack[-1][1], True]
        elif kw == "endif" and stack:
            stack.pop()
        elif kw == "define" and on and name:
            vals[name] = "" if args else rest
            if func is not None:
                if args:
                    func[name] = rest
                else:
                    func.pop(name, None)
        elif kw == "undef" and on and name:
            vals.pop(name, None)     # func keeps it: xs4 `undef's its ROM macro at end of file, after the module body
    return vals


def expand_object_macros(body, vals, depth=4):
    """`NAME -> its object-like value (nested up to `depth`); unknown macros stay as they are."""
    for _ in range(depth):
        new = MACRO_USE_RE.sub(lambda m: vals[m.group(1)] if vals.get(m.group(1)) else m.group(0), body)
        if new == body:
            break
        body = new
    return body


def expand_function_macros(body, func):
    """`NAME(args) -> its body with the argument list dropped, for finding the module it instantiates (S81 xs4:
    `OT_S81SL_XS4_ROM("pq_stream3") u_stream3 (...) names ot_rom_4096x72_m8).  Parameters stay unsubstituted, so this
    result is for the closure scan only, never for synthesis."""
    if not func:
        return body
    out, i = [], 0
    for m in re.finditer(r"`(" + "|".join(re.escape(n) for n in sorted(func, key=len, reverse=True)) + r")\s*\(", body):
        if m.start() < i:
            continue
        depth, j, quoted = 1, m.end(), False
        while j < len(body) and depth:
            c = body[j]
            if quoted:
                j += c == "\\"
                quoted = c != '"'
            elif c == '"':
                quoted = True
            elif c in "()":
                depth += 1 if c == "(" else -1
            j += 1
        if depth:
            continue
        out += [body[i:m.start()], func[m.group(1)]]
        i = j
    return "".join(out) + body[i:]


def macro_views(base):
    """QC-CORES-4 10-27 (coll_n LEC UNPROVEN, INFRA-FIRST-QC item 8): {module: view dir} of every hardened memory macro
    (<root>/<m>/<m>.lef) under the macro view roots, first root wins.  The kit closure indexes RTL roots only, so a macro
    module also defined by a same-named KIT-LEVEL successor wrapper under rtl/ (rtl/lib/sram_p192_1019/*__p192*.sv:
    module ot_sram_1r1w_64x512_m1_r2c2 -> ot_sram_1r1w_64x512_m1_r2c2_p192_mir) was descended as RTL: the wrapper went
    in kit_rtl.f, its _p192_mir child had no index entry and was silently dropped (E.instantiated filters by the
    index) -> no bb/view in the kit, synth bound the base liberty cell, LEC elaboration failed."""
    out = {}
    for r in MACRO_VIEW_DIRS:
        rp = Path(base) / r
        if not rp.is_dir():
            continue
        for lef in sorted(rp.glob("*/*.lef")):
            if lef.stem == lef.parent.name and lef.stem not in out:
                out[lef.stem] = lef.parent
    return out


def plan_row_views(hard_cores, base):
    """DIE-KV-67 11-04: {module: view dir} of the plan's hard_cores rows that bind a view (<dir>/<module>.lef).
    KV-102 r249 11-16: a plan row may name its view relative to the die source tree (kv3_hub_C ahub ->
    physical/die_plan/qwen_kvsys/kvgeom7q_views/qkd_ahub/qkd_ahub.lef); it resolves against base, as plan_base does."""
    out = {}
    for hc in hard_cores or []:
        if not isinstance(hc, dict) or not hc.get("lef"):
            continue
        lef = Path(str(hc["lef"]))
        if not lef.is_absolute():
            lef = Path(base) / lef
        if lef.stem == hc.get("module") and lef.is_file():
            out.setdefault(lef.stem, lef.parent)
    return out


def _balanced(text, i):
    """text[i:] starts just after an opening parenthesis -> the text up to its matching close."""
    j, depth = i, 1
    while depth and j < len(text):
        depth += {"(": 1, ")": -1}.get(text[j], 0)
        j += 1
    return text[i:j - 1]


def _named_param_overrides(body, children):
    """{child module: {parameter}} set by name (#(.P(v))) on the instances of `children` in a module body."""
    out = {}
    if not children:
        return out
    pat = re.compile(r"\b(" + "|".join(re.escape(c) for c in sorted(children)) + r")\s*#\s*\(")
    for m in pat.finditer(body):
        out.setdefault(m.group(1), set()).update(re.findall(r"\.(\w+)\s*\(", _balanced(body, m.end())))
    return out


def _named_port_conns(body, children):
    """{child module: {port}} connected by name (.p(x)) on the instances of `children` in a module body (P-MODULE-INDEX-DUP);
    an instance with no named connection (positional / .*) adds nothing."""
    out = {}
    if not children:
        return out
    pat = re.compile(r"\b(" + "|".join(re.escape(c) for c in sorted(children)) + r")\s*(#\s*\()?")
    for m in pat.finditer(body):
        j = m.end()
        if m.group(2):
            j += len(_balanced(body, j)) + 1
        k = re.match(r"\s*\\?[\w$]+\s*(?:\[[^\]]*\]\s*)*\(", body[j:])
        if not k:
            continue
        ports = set(re.findall(r"\.(\w+)\s*\(", _balanced(body, j + k.end())))
        if ports:
            out.setdefault(m.group(1), set()).update(ports)
    return out


def _declared_ports(path, name):
    """port names module `name` declares in `path`: its header list (ANSI or not) and body input/output/inout statements"""
    t = E.module_body(path, name)
    got = set()
    i = 0
    h = re.match(r"\s*#\s*\(", t)
    if h:
        i = h.end() + len(_balanced(t, h.end())) + 1
    lp = re.match(r"\s*\(", t[i:])
    if lp:
        for item in _balanced(t, i + lp.end()).split(","):
            ids = re.findall(r"[A-Za-z_]\w*", re.sub(r"\[[^\]]*\]", " ", item.split("=")[0]))
            if ids:
                got.add(ids[-1])
    for st in re.findall(r"\b(?:input|output|inout)\b([^;]*);", t):
        for item in st.split(","):
            ids = re.findall(r"[A-Za-z_]\w*", re.sub(r"\[[^\]]*\]", " ", item.split("=")[0]))
            if ids:
                got.add(ids[-1])
    return got


def _port_compatible(cands, name, ports):
    """distinct files of cands (resolved, in order) whose `name` declares every port in ports; [] when ports is empty"""
    if not ports:
        return []
    out, seen = [], set()
    for c in cands:
        r = str(Path(c).resolve())
        if r in seen:
            continue
        seen.add(r)
        try:
            if ports <= _declared_ports(c, name):
                out.append(c)
        except (OSError, ValueError):
            continue
    return out


def _declared_params(path, name):
    """parameter names a module declares: its #( ... ) header list and its body parameter/localparam statements."""
    t = E.module_body(path, name)
    got = set()
    h = re.match(r"\s*#\s*\(", t)
    if h:
        got |= set(re.findall(r"(\w+)\s*=(?!=)", _balanced(t, h.end())))
    for st in re.findall(r"\b(?:parameter|localparam)\b([^;]*);", t):
        got |= set(re.findall(r"(\w+)\s*=(?!=)", st))
    return got


def kit_closure(names, idx, prefer, picks=None, views=None, wide=None, widened=None, defines=None):
    """E.closure for a G3 kit (KV-P6 18:51 hub_Wi): (1) a module with a hardened view (macro dir <m>/<m>.lef) is a
    HARD MACRO: its black box (<m>_bb.v, else the model) goes in the list, its lef/libs in the manifest, no descent;
    (2) a *_sim.sv definition is never picked while a non-sim candidate exists.  -> files, missing, macros
    QC-KITS 10-25: descends only into the NEEDED module bodies (not every module of a picked file: a file picked for
    one module dragged in the instantiations of its unrelated siblings, e.g. sle_ctl got ot_v41_attn_eng_ctl_endpoint_phys
    + ot_hdc_fastfp, two different ot_hdc_qadd -> yosys Re-definition of module at the kit preflight).  `picks`
    (optional dict) receives {module: file} for every needed module (kit_strip_dups keeps those definitions)."""
    E.validate_preferred_files(prefer)
    seen, files, missing, macros = set(), [], set(), {}
    picks = {} if picks is None else picks
    # DIE-S81-23 10-29 (S81 LP census lacked VE/CN/FP4QDQ helpers): E.instantiated keeps only names in the SELECTED
    # index, so a child defined outside the manifest's rtl_roots/files was dropped silently (no missing entry; synthesis
    # failed much later).  `wide` (optional repo-wide module_index) closes that gap: such a child is taken from `wide`
    # when it has exactly one non-sim definition (or a preferred one), recorded in `widened` {module: file}; ambiguous
    # -> a missing entry.  Names in neither index (types, keywords, cells) keep the old behaviour.
    wide = wide or {}
    widened = {} if widened is None else widened
    need = {}                                    # module -> parameter names its instantiators set (KITPARAM)
    pneed = {}                                   # module -> port names its instantiators connect by name (P-MODULE-INDEX-DUP)
    moved = set()                                # files the KITPARAM rule picked over another definition
    # FLOW-18 10-31: with `defines` (the kit defines, as-built manifest), a child named through an object-like macro
    # (`OT_SH_M257 u_mem(...)) is found too: the module body is also scanned with the file's active `define values
    # expanded (added to the plain scan, never replacing it).  defines=None keeps the old behaviour.
    mdefs = {}
    # QC-CORES-4 10-27: a module with a hardened view under MACRO_VIEW_DIRS (`views`, macro_views(base)) is a HARD MACRO
    # even when a same-named successor wrapper exists under rtl/: a kit binds a successor only explicitly (its plan type
    # places that successor master), never by the closure's file pick.  Instantiations are looked up in idx + views, so
    # a macro reached only through a wrapper is a hard macro too (bb + view), never silently dropped.
    views = views or {}
    known = set(idx) | set(views) | set(wide)
    todo = list(names)
    while todo:
        n = todo.pop()
        if n in seen:
            continue
        seen.add(n)
        cands = idx.get(n, [])
        outside = False
        if not cands and n not in views and n in wide:
            cands, outside = list(wide[n]), True
        hard = [f for f in cands if Path(f).parent.name == n and (Path(f).parent / f"{n}.lef").is_file()]
        if hard or n in views:
            d = Path(hard[0]).parent if hard else Path(views[n])
            bb, mdl = d / f"{n}_bb.v", d / f"{n}.v"
            macros[n] = dict(dir=str(d.resolve()), lef=str((d / f"{n}.lef").resolve()),
                             libs=[str(x.resolve()) for x in sorted(d.glob(f"{n}*.lib"))],
                             bb=str(bb.resolve()) if bb.is_file() else None, model=str(mdl.resolve()) if mdl.is_file() else None)
            f = macros[n]["bb"] or macros[n]["model"]
            if f and f not in files:
                files.append(f)
            if f:   # S81-SERDES-PHY-1 10-31: the black box wins over a behavioural model in a picked RTL file (kit_strip_dups)
                picks[n] = f
            continue
        nonsim = [f for f in cands if not SIM_FILE.search(f)]
        sub = dict(idx)
        if outside:
            sub[n] = nonsim or cands
            if len(sub[n]) > 1 and not any(Path(c).resolve() == Path(q).resolve() for c in sub[n] for q in prefer):
                # P-MODULE-INDEX-DUP 11-29 (S81 ot_s81sl_kv_leaf__t2: dsfd_su_t_ikr defined in dsfd_su_t_kvcn.sv (KV ports ck/go/eps/
                # p_v/p_d/fault) and dsfd_su_t_cn_ik.sv (QN ports i_go/i_eps/o_f), neither in the manifest): of several definitions
                # outside the selected index, keep the ones declaring every port the picked instantiating bodies connect by name.
                # Exactly one distinct file left = a deterministic pick (an incompatible one could never elaborate); none or
                # several left (or no named connections seen) = the missing entry as before.
                ok = _port_compatible(sub[n], n, pneed.get(n))
                if len(ok) == 1:
                    print(f"kit-rtl: {n} from {ok[0]} (outside the selected index; the only one of {len(sub[n])} "
                          f"definitions declaring ports {sorted(pneed[n])})", file=sys.stderr)
                    sub[n] = ok
                else:
                    missing.add(f"{n} (outside the selected index, {len(sub[n])} definitions: add one to the manifest)")
                    continue
        elif nonsim and len(nonsim) < len(cands):
            sub[n] = nonsim
        # DIE-HBM-91 11-08 (KITPARAM, HBM q_su31 "Can't find object for defparam WCOPY", q_b110 "defparam RING"):
        # a PROVISIONAL child's RTL is closed with the die bind's preferences, which name an older copy of a module
        # (r18h5_bundle ot_hbm_su_static_data_store.sv: replicated_bank without WCOPY; rtl/hdc/v41x/ot_hdc_v41x_sfu.sv:
        # ot_hdc_v41x_ins without RING) while the picked instantiator (rtl/ ot_hbm_su_static_pinned_bank.sv,
        # ot_su12_sfu_sp2.sv) sets that parameter by name, so the kit can never elaborate.  When several definitions
        # exist (index + preferred files) and some do not declare every parameter the picked instantiating bodies set
        # by name, only the compatible ones stay candidates and the incompatible preferred files lose their preference
        # for this module.  A pick that is compatible, or with no compatible alternative, is unchanged.
        prefer_n = prefer
        if need.get(n):
            nc = list(dict.fromkeys(list(sub.get(n, [])) + [str(q) for q in prefer if Path(q).is_file()
                                                           and Path(q).suffix.lower() in (".v", ".sv")
                                                           and E.module_body(q, n)]))
            if len({str(Path(c).resolve()) for c in nc}) > 1:
                ok = [c for c in nc if need[n] <= _declared_params(c, n)]
                if ok and len(ok) < len(nc):
                    bad = {str(Path(c).resolve()) for c in nc if c not in ok}
                    sub = dict(sub)
                    sub[n] = ok
                    prefer_n = [q for q in prefer if str(Path(q).resolve()) not in bad]
                    moved.add(str(Path(ok[0]).resolve()))
                    print(f"kit-rtl: {n} from {ok[0]} (declares {sorted(need[n])}); not from "
                          f"{sorted(bad)[:2]}", file=sys.stderr)
        f, _ = E.pick(sub, n, prefer_n)
        if f is None:
            missing.add(n)
            continue
        picks[n] = f
        if outside:
            widened[n] = f
        if f not in files:
            files.append(f)
        body = E.module_body(f, n)
        found = E.instantiated(body, known)
        if defines is not None and "`" in body:
            if f not in mdefs:
                fn = {}
                mdefs[f] = (kit_object_defines(E._strip(Path(f).read_text(errors="replace")), defines, func=fn), fn)
            vals, fn = mdefs[f]
            found |= E.instantiated(expand_object_macros(expand_function_macros(body, fn), vals), known)
        for c, ps in _named_param_overrides(body, found).items():
            need.setdefault(c, set()).update(ps)
        for c, ps in _named_port_conns(body, found).items():
            pneed.setdefault(c, set()).update(ps)
        todo += sorted(found)
    _kitparam_same_file(files, picks, moved)
    return files, sorted(missing), macros


def _module_src(path, name):
    """whole `module name ... endmodule` of path, comments stripped, whitespace collapsed ('' if absent)"""
    m = re.search(r"^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+" + re.escape(name) + r"\b.*?\bendmodule\b",
                  E._strip(Path(path).read_text(errors="replace")), re.S | re.M)
    return " ".join(m.group(0).split()) if m else ""


def _kitparam_same_file(files, picks, moved):
    """DIE-HBM-92-GEN 11-08 (HBM q_hub_ne kit_rtl "different source files named ot_hgi_coll_reduce_static.sv"): the
    KITPARAM rule took ot_hgi_coll_reduce_static from rtl/ (declares LOCAL_CTRL) while its sibling
    ot_hgi_coll_reduce_static_state_lane, reached first through other instantiators, was picked from the preferred
    r18h5_bundle file of the same name; kit_dedupe then refused the two same-named files.  A file that shares its name
    with a KITPARAM-picked file and supplies only modules that file defines BYTE-IDENTICALLY (comments/whitespace aside)
    is dropped, those modules taken from the KITPARAM file.  Any differing definition keeps both (fails closed as
    before); kits where the KITPARAM rule moved nothing are unchanged."""
    for y in sorted(moved):
        for x in [f for f in files if Path(f).name == Path(y).name and str(Path(f).resolve()) != y]:
            mods = sorted(m for m, f in picks.items() if f == x)
            if mods and all(_module_src(x, m) and _module_src(x, m) == _module_src(y, m) for m in mods):
                yf = next((f for f in files if str(Path(f).resolve()) == y), y)
                for m in mods:
                    picks[m] = yf
                files.remove(x)
                print(f"kit-rtl: {', '.join(mods)} from {yf} (identical to {x}, same file as a KITPARAM pick)",
                      file=sys.stderr)


def kit_strip_dups(fl, kd, picks):
    """QC-KITS 10-25: a module defined in more than one kit file (a needed file also carries an unrelated sibling that
    another needed file defines too) would stop yosys (Re-definition of module) -- the as-built elab hides it with
    read_verilog -overwrite (last read wins).  The definition kept is the one the closure picked for that module (else
    the first in the list); every other file gets a KIT/dedup copy with that module removed (original unchanged), in
    its place in the list.  -> files, {copy: record}"""
    defs = {}
    for f in fl:
        for m in E.MOD_RE.finditer(E._strip(Path(f).read_text(errors="replace"))):
            defs.setdefault(m.group(1), [])
            if f not in defs[m.group(1)]:
                defs[m.group(1)].append(f)
    drop = defaultdict(set)                      # file -> modules to remove from it
    for m, fs in defs.items():
        if len(fs) < 2:
            continue
        keep = next((f for f in fs if m in picks and Path(f).resolve() == Path(picks[m]).resolve()), fs[0])
        for f in fs:
            if f != keep:
                drop[f].add(m)
    out, rec = [], {}
    for f in fl:
        if f not in drop:
            out.append(f)
            continue
        t = Path(f).read_text(errors="replace")
        new = t
        for m in sorted(drop[f]):
            new, k = re.subn(r"^[ \t]*(?:\(\*[^\n]*?\*\)\s*)?module\s+" + re.escape(m) + r"\b.*?^[ \t]*endmodule\b[^\n]*\n?",
                             "", new, count=1, flags=re.S | re.M)
            if k != 1:
                raise BindError(f"kit-rtl: cannot strip duplicate module {m} from {f}")
        d = Path(kd) / "dedup"
        d.mkdir(exist_ok=True)
        c = d / Path(f).name
        c.write_text(new)
        rec[str(c)] = dict(original=str(f), removed=sorted(drop[f]),
                           original_sha256=hashlib.sha256(t.encode()).hexdigest()[:16])
        out.append(c)
    return out, rec


def kit_packages(files, roots, base):
    """the package files the kit's sources reference (pkg::x / import pkg::*), transitively, in dependency order --
    they must precede their users in the filelist (KV-P6 18:51: ot_qfd_emb_pkg missing -> yosys 'unexpected import')."""
    uses = {f: set(PKG_USE.findall(E._strip(Path(f).read_text(errors="replace")))) for f in files}
    # packages live beside their users: index the kit files' own directories first, the whole RTL roots only when a
    # referenced *pkg* name is still unresolved
    pidx = _pkg_index(sorted({str(Path(f).resolve().parent) for f in files}), base, recurse=False)
    want = {u for us in uses.values() for u in us if "pkg" in u.lower()}
    if want - set(pidx):
        key = (tuple(roots), str(base))
        if key not in _PKG_CACHE:
            _PKG_CACHE[key] = _pkg_index(roots, base)
        pidx = {**_PKG_CACHE[key], **pidx}
    order, seen = [], set()

    def need(f, us=None):
        for u in sorted(us if us is not None else set(PKG_USE.findall(E._strip(Path(f).read_text(errors="replace"))))):
            if u in pidx and u not in seen:
                seen.add(u)
                need(pidx[u])               # its own imports first
                order.append(Path(pidx[u]))
    for f in files:
        need(f, uses[f])
    return order                            # kit_dedupe keeps the first (package-first) occurrence


_PKG_CACHE = {}


def _pkg_index(roots, base, recurse=True):
    pidx = {}
    for r in roots:
        rp = Path(r) if Path(r).is_absolute() else Path(base) / r
        g = rp.rglob if recurse else rp.glob
        for p in (sorted(list(g("*.sv")) + list(g("*.v"))) if rp.is_dir() else [rp]):
            if E.SKIP_DIR.search(str(p)):
                continue
            try:
                t = p.read_text(errors="replace")
            except OSError:
                continue
            if "package" in t:
                for m in PKG_DEF.finditer(E._strip(t)):
                    pidx.setdefault(m.group(1), str(p.resolve()))
    return pidx


BODY_IMPORT = re.compile(r"^[ \t]+import\s+([A-Za-z_]\w*)::\*\s*;[ \t]*$", re.M)


KIT_INCLUDE = re.compile(r'^([ \t]*)`include\s+"([^"]+)"[^\n]*$', re.M)


def kit_inline_includes(fl, kd):
    """gen.py phys flattens the kit RTL into KIT/rtl/, so a source `include "sub/x.svh"` (resolved by the simulator
    relative to the including file) no longer opens in the kit (QC-KITS 10-25: qwen_compute glue, SELRANGE "Can't open
    include file ovl_release_rope/ovl_release_img.svh").  A file with includes is copied into KIT/inline/ with each
    include replaced by the included text (recursively, relative to the including file; original sources unchanged);
    the copy takes the original's place in the list.  A missing include is a BindError.  -> files, {copy: record}"""
    def expand(path, depth, seen, cond0=0):
        if depth > 8:
            raise BindError(f"kit-rtl: `include nesting > 8 at {path}")
        t = path.read_text(errors="replace")
        cond = [cond0]      # `ifdef/`ifndef nesting depth at the current line (the defines are not evaluated here)

        def sub(m, in_cond):
            q = (path.parent / m.group(2)).resolve()
            if not q.is_file():
                # DIE-HBM-94 11-08 (HBM q_spb0, NE_io, vsN0): the repo-wide child fallback can bring a file from outside its own
                # include directory (reform_1104b/ot_s81_kp4_enc_la.sv -> s81_link/ot_s81_gf1024.svh).  Search the directories of the
                # kit file list, as a simulator -I list would; one distinct content only, else the old error.
                hits = {}
                for d in {Path(x).parent for x in fl}:
                    c = d / m.group(2)
                    if c.is_file():
                        hits.setdefault(c.read_bytes(), c.resolve())
                if len(hits) != 1:
                    if in_cond:
                        # DIE-S81-87 11-12 (S81 serdes kit_rtl, ot_s81_kp4_enc.sv `ifdef OT_S81_KP4_ENC_LA_MUTPOW `include
                        # "..._mat_mut.svh"): a missing include inside a conditional region may be an inactive branch; keep the
                        # line untouched (the synth read still fails closed if that branch is active).  Unconditional: error.
                        return m.group(0)
                    raise BindError(f'kit-rtl: {path}: `include "{m.group(2)}" not found next to the including file')
                q = next(iter(hits.values()))
            seen.append(str(q))
            return f'{m.group(1)}// kit-rtl inlined `include "{m.group(2)}"\n' + expand(q, depth + 1, seen, cond[0]) + "\n"
        lines = []
        for ln in t.split("\n"):
            code = ln.split("//", 1)[0]
            m = KIT_INCLUDE.match(ln)
            if m:
                lines.append(sub(m, cond[0] > 0))
                continue
            lines.append(ln)
            for d in re.findall(r"`(ifdef|ifndef|endif)\b", code):
                cond[0] += -1 if d == "endif" else 1
        return "\n".join(lines)
    out, rec = [], {}
    for f in fl:
        f = Path(f)
        t = f.read_text(errors="replace")
        if not KIT_INCLUDE.search(t):
            out.append(f)
            continue
        seen = []
        new = expand(f, 0, seen)
        d = Path(kd) / "inline"
        d.mkdir(exist_ok=True)
        c = d / f.name
        c.write_text(new)
        rec[str(c)] = dict(original=str(f), includes=seen, original_sha256=hashlib.sha256(t.encode()).hexdigest()[:16])
        out.append(c)
    return out, rec


def kit_inline_imports(fl, kd):
    """Yosys read_verilog rejects a package import inside a module body ('unexpected TOK_IMPORT'): such a file is
    copied into KIT/inline/ with each `import P::*;` replaced by P's body (the tools/emb_hbm_synth_sources.py transform,
    original sources unchanged); the copy takes the original's place in the list.  -> files, {copy: record}"""
    pk = {}
    for f in fl:
        t = Path(f).read_text(errors="replace")
        for m in re.finditer(r"^\s*package\s+(\w+)\s*;(.*?)^\s*endpackage\b", t, re.S | re.M):
            pk[m.group(1)] = m.group(2)
    out, rec = [], {}
    for f in fl:
        t = Path(f).read_text(errors="replace")
        hits = [m for m in BODY_IMPORT.finditer(t) if m.group(1) in pk]
        if not hits:
            out.append(f)
            continue
        new = BODY_IMPORT.sub(lambda m: pk[m.group(1)] if m.group(1) in pk else m.group(0), t)
        d = Path(kd) / "inline"
        d.mkdir(exist_ok=True)
        c = d / Path(f).name
        c.write_text(new)
        rec[str(c)] = dict(original=str(f), packages=sorted({m.group(1) for m in hits}),
                           original_sha256=hashlib.sha256(t.encode()).hexdigest()[:16])
        out.append(c)
    return out, rec


def library_profile_unindexed(profile, idx, wide, base):
    """S81-RCK-3 11-06: a captured child module outside the manifest index is taken from the repo-wide rtl/ index when
    unique (DIE-S81-23 dependency walk, 'unindexed_sources').  A profile row whose original is exactly that unique
    repo-wide file (S81 serdes: ot_s81_kp4_dec_native_flat_lp.sv) is part of the captured closure, so it enters the
    index the profile is checked against; anything else (ambiguous, other file, already indexed) is left to
    kit_library_profile.apply, which refuses it.  -> idx (copy)"""
    try:
        doc = json.loads(Path(profile).read_text())
    except (OSError, ValueError):
        return idx
    out = {m: list(fs) for m, fs in idx.items()}
    for row in doc.get("replacements") or []:
        if not isinstance(row, dict) or not isinstance(row.get("original"), str) or not isinstance(
                row.get("original_modules"), list) or not row["original_modules"]:
            continue
        old = Path(row["original"])
        old = str(old.resolve() if old.is_absolute() else (Path(base) / old).resolve())
        mods = row["original_modules"]
        if any(m in out for m in mods):
            continue
        if all([str(Path(f).resolve()) for f in (wide or {}).get(m, [])] == [old] for m in mods):
            for m in mods:
                out[m] = [old]
    return out


def kit_library_select(profile, tn, idx, prefer, wide, defines, base):
    """KW-FIX-22 11-06 (kit-rtl --library-profile): an explicit, hash-pinned candidate library (kit_library_profile.apply)
    replaces captured as-built sources in the kit closure index, the preferred list AND the repo-wide fallback index, so
    neither the bind's own bind.f preference nor the rtl/ scan can bring the captured (stale) file back.  The captured
    bind output is never edited.  -> idx, prefer, wide, defines, receipt"""
    import kit_library_profile as KLP
    idx = library_profile_unindexed(profile, idx, wide, base)
    try:
        idx, prefer, receipt = KLP.apply(profile, tn, idx, prefer, list(defines), base)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        raise BindError(f"kit-rtl {tn}: library profile {profile}: {exc}") from exc
    E.validate_preferred_files(prefer)
    olds = {row["original"] for row in receipt["replacements"]}
    new_wide = {}
    for m, fs in (wide or {}).items():
        keep = [f for f in fs if str(Path(f).resolve()) not in olds]
        if keep:
            new_wide[m] = keep
    for row in receipt["replacements"]:
        for m in row["replacement_modules"]:
            if m in new_wide or m in (wide or {}):
                new_wide[m] = [row["replacement"]]
    return idx, prefer, new_wide, list(receipt["defines"]), receipt


def kit_library_verify(tn, receipt, closure_files, picks, filelist, dedup=None):
    """KW-FIX-22: fail closed unless every profile replacement is the source the closure actually selected: each
    replacement file is in the closure, no captured original is in the closure or the final filelist (directly or as a
    dedup copy), and every reached module of a replaced file was picked from its replacement.  -> per-row record"""
    sel = {str(Path(f).resolve()) for f in closure_files}
    final = {str(Path(f).resolve()) for f in filelist}
    copied = {str(Path(r["original"]).resolve()) for r in (dedup or {}).values() if r.get("original")}
    rows = []
    for row in receipt["replacements"]:
        old, new = row["original"], row["replacement"]
        if old in sel or old in final or old in copied:
            raise BindError(f"kit-rtl {tn}: library profile: captured original {old} still selected (stale RTL)")
        if new not in sel:
            raise BindError(f"kit-rtl {tn}: library profile replacement {new} was not selected by the kit closure")
        reached = sorted(m for m in row["replacement_modules"] if m in picks)
        bad = [m for m in reached if str(Path(picks[m]).resolve()) != new]
        if not reached or bad:
            raise BindError(f"kit-rtl {tn}: library profile replacement {new} not picked for {bad or row['replacement_modules']}")
        rows.append(dict(original=old, replacement=new, replacement_sha256=row["replacement_sha256"], modules=reached))
    return rows


def bindf_prefer(out, base):
    """QC-A0 10-24: the RTL files the bind itself listed (OUT/bind.f, relative to the source tree) win every module-name
    ambiguity in the kit closure.  A later tree that adds a second definition of a bound module (the A0 snapshot dirs
    rtl/physical/a0_rc1[45]_selected_2000/ sort before rtl/physical/qfd_tile_*) must not silently swap the bound
    module for another RTL in the G3 kit."""
    # BINDF-PORTABLE-1129: lines of a moved / removed tree map onto this tree when the recorded content hash matches
    return [p for p in E.bindf_paths(out, base)[0] if Path(p).is_file()]


RESET_SYNC = "ot_reset_sync"
_PARAM_DECL = re.compile(r"\bparameter\s+(?:(?:integer|int|logic|bit|signed|unsigned)\s+)*(?:\[[^\]]*\]\s*)?(\w+)\s*=")


def _module_text(text, name):
    m = re.search(r"^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+" + re.escape(name) + r"\b(.*?)^\s*endmodule\b", text, re.S | re.M)
    return m.group(1) if m else None


def _reset_sync_params(texts):
    """{param} named by every `ot_reset_sync #(...)` instance in the texts; a positional override raises."""
    used = set()
    for text in texts:
        for m in re.finditer(r"\b" + RESET_SYNC + r"\s*#\s*\(", text):
            if re.search(r"\bmodule\s+$", text[max(0, m.start() - 40):m.start()]):
                continue                     # the module's own parameter header, not an instance
            i, depth = m.end(), 1
            while depth and i < len(text):
                depth += {"(": 1, ")": -1}.get(text[i], 0)
                i += 1
            args = text[m.end():i - 1]
            names = re.findall(r"\.(\w+)\s*\(", args)
            if args.strip() and not names:
                raise ValueError(f"positional {RESET_SYNC} parameter override #({args.strip()[:40]})")
            used.update(names)
    return used


def kit_reset_sync(tn, rs, sources):
    """-> the tool's rtl/lib/ot_reset_sync.sv to append, or None when the bind's own closure already defines the module.

    DIE-HBM-90-TNAME 11-07 (class (f), HBM q_hub_nw kit_rtl "different source files named ot_reset_sync.sv": main
    rtl/lib vs hbm-bind-6/tip2 r18h5_bundle/rtl/lib): the bundle's leaves (ot_hbm_svc_async_fifo, _stack_fault,
    _sm4pc_cdc_rel_id, _wb_cutthrough_cdc) instantiate ot_reset_sync and the closure picks the bundle copy, an older
    version of the same module (main adds OUTPUT_COPIES/TREE, defaults = the old body).  The kit always appended the
    tool copy as well, so two definitions met.  The bind of record's copy is the one its leaves were bound with: it
    stays, and the tool copy is added only when no closure source defines the module.  The kept copy must declare every
    parameter any kit source sets on an ot_reset_sync instance (bind.py's u_rst_sync uses ASYNC_STAGES), else this
    fails closed; a positional override fails closed too."""
    rs = Path(rs).resolve()
    rs_bytes = rs.read_bytes() if rs.is_file() else None
    own = []
    for f in sources:
        f = Path(f)
        if f.resolve() == rs or not f.is_file() or f.read_bytes() == rs_bytes:
            continue                         # a byte-identical copy collapses in kit_dedupe as before
        body = _module_text(E._strip(f.read_text(errors="replace")), RESET_SYNC)
        if body is not None:
            own.append((f, body))
    if not own:
        if rs_bytes is None:
            raise BindError(f"kit-rtl {tn}: selected reset synchronizer source {rs} is missing")
        return rs
    try:
        used = _reset_sync_params([E._strip(Path(f).read_text(errors="replace")) for f in sources if Path(f).is_file()])
    except ValueError as exc:
        raise BindError(f"kit-rtl {tn}: {exc}") from exc
    for f, body in own:
        missing = sorted(used - set(_PARAM_DECL.findall(body)))
        if missing:
            raise BindError(f"kit-rtl {tn}: the bound closure's {RESET_SYNC} ({f}) lacks parameter(s) {missing} that "
                            f"kit sources set; the tool copy {rs} would be a second definition")
    print(f"kit-rtl {tn}: {RESET_SYNC} from the bound closure ({own[0][0]}); tool copy {rs} not added", file=sys.stderr)
    return None


def kit_tree_mix(tn, kd):
    """HBM-HUB-RTL-1 11-11 (class of hbm-hub-gather-phase: q_hub kit took ot_hbm_hc_q_static from rtl/ and its reader
    from r18h5_bundle, whose PERIOD default the rtl/ parent did not set -> $fatal at GATHER_PHASE 174): lint the kit
    file-list for rtl/ <-> r18h5_bundle parent/child edges whose two copies of the child differ in a parameter the parent
    leaves unset (kit_tree_mix_lint.py; an edge proven equivalent in physical/die_plan/hbm/kit_tree_mix_proofs.json
    passes).  Writes kit_tree_mix.json.  Advisory (owner 11-03 targets, not gates) unless OT_KIT_TREE_MIX=strict."""
    import os
    import kit_tree_mix_lint as KTM
    rp = HERE.parents[1] / "physical/die_plan/hbm/kit_tree_mix_proofs.json"
    reg = json.loads(rp.read_text()).get("proofs", []) if rp.is_file() else []
    r = KTM.lint(kd / "kit_rtl.f", reg)
    (kd / "kit_tree_mix.json").write_text(json.dumps(r, indent=1) + "\n")
    for x in r["mix_param"]:
        print(f"kit-rtl {tn}: WARN KIT_TREE_MIX {x['parent']}[{x['parent_tree']}] -> {x['child']}[{x['child_tree']}] "
              f"unset params differ {x['unset_param_diff']}", file=sys.stderr)
    if r["mix_param"] and os.environ.get("OT_KIT_TREE_MIX") == "strict":
        raise BindError(f"kit-rtl {tn}: {len(r['mix_param'])} rtl/<->bundle parameter mix(es), see kit_tree_mix.json")
    return dict(file="kit_tree_mix.json", mixed_edges=r["mixed_edges"], safe_mix=r["safe_mix"],
                proven=r["proven"], mix_param=len(r["mix_param"]))


def kit_dedupe(tn, fl):
    """Flatten kit sources; identical copies collapse, disjoint module-only collisions get byte-exact aliases."""
    from kit_assembly import dedupe_sources
    try:
        return dedupe_sources(fl, Path(fl[0]).parent / "source_alias") if fl else []
    except ValueError as exc:
        raise BindError(f"kit-rtl {tn}: {exc}") from exc



def _type_strict_report(out, kd, key, tn, rep, stream_rep, instances=(), partitions=()):
    """BIND-STREAM-SNAP-2 11-24 (COORD, S81 c8s svc_hi_*_rs: 'whole-unbound input proof' read OUT/bind_report.json): the strict
    mapping report the whole-unbound proof hashes.  A clean global bind: its bind_report.json (unchanged).  A running bind (final
    stream record = the type emitted with no gap of its own) or an ended bind whose partial receipt keeps this type clean: a
    per-type report KIT/bind_report_type.json (0 errors / unbound / tied / undriven for THIS type, with its basis); the global
    bind_report stays the gate of record and a type the bind end withdraws or refuses voids the kit at its next check."""
    probe_ties = bool(stream_rep is None and not rep.get("n_errors") and rep.get("probe_only") and (rep.get("proof") or {}).get("tied"))
    if stream_rep is None and not rep.get("n_errors") and not probe_ties:
        return out / "bind_report.json"
    if probe_ties:
        basis = _probe_ties_elsewhere(Path(out), key, tn, rep, instances, partitions)
    elif stream_rep is not None:
        basis = dict(kind="bind_stream_record", records=stream_rep.get("stream_records"))
    else:
        import kit_topology as _KT
        ok, why = _KT.receipt_type_clean(out, key, tn)
        if not ok:
            raise ValueError(f"no per-type strict basis: {why}")
        basis = dict(kind="partial_type_receipt", why=why, receipt_sha256=hashlib.sha256((out / "native_topology.json").read_bytes()).hexdigest(),
                     global_n_errors=rep.get("n_errors"))
    doc = dict(schema="opentallas.bind_report_type.v1", type=key, n_errors=0, errors=[], unmapped=0,
               proof=dict(unbound=0, tied=0, undriven=0, multiply_bound=0), basis=basis)
    p = Path(kd) / "bind_report_type.json"
    p.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    return p


def _probe_ties_elsewhere(out, key, tn, rep, instances, partitions):
    """PROBE-TIES 12-26 (COORD, PVSO t1: 6720 ties, all on other types' instances): a probe-scope bind drops the findings of the types it did not
    emit but keeps the die-wide proof.tied.  Per-type basis only when every tied bit is attributed to an instance of ANOTHER plan type; the type's
    own instances, an unattributed path, an incomplete bind_tied.json or any other open proof count still refuses."""
    proof = rep.get("proof") or {}
    if rep.get("errors") != [] or rep.get("unmapped") != 0 or any(proof.get(k) != 0 for k in ("unbound", "undriven", "multiply_bound")):
        raise ValueError("no per-type strict basis: the probe bind has open errors / unmapped / unbound / undriven counts")
    data = (out / "bind_tied.json").read_bytes()
    rows = json.loads(data)
    ptype = {p["name"]: p["type"] for p in partitions}
    own = set(instances) | {n for n, t in ptype.items() if t in (tn, key)}
    if not own:
        raise ValueError(f"no per-type strict basis: no instance of {key} known")
    bits = sum(len(r["bits"]) for r in rows)
    if bits != proof["tied"]:
        raise ValueError(f"no per-type strict basis: bind_tied.json lists {bits} bits, proof.tied is {proof['tied']}")
    names = (out / "bind_names.json").read_bytes()
    owners = {}
    for short, path in json.loads(names).items():      # "<partition>.<cell>" -> as-built cell path: the bind's own ownership
        owners.setdefault(path, set()).add(short.split(".", 1)[0])
    for r in rows:
        on = owners.get(r["path"], set())
        if not on or not on <= set(ptype) or on & own:
            raise ValueError(f"no per-type strict basis: tied input {r['path']}.{r['port']} is on "
                             + (f"an instance of {tn}" if on & own else "no plan partition instance"))
    return dict(kind="probe_ties_other_types", tied_bits_elsewhere=bits, own_instances=sorted(own),
                bind_tied_sha256=hashlib.sha256(data).hexdigest(), bind_names_sha256=hashlib.sha256(names).hexdigest(),
                bind_report_sha256=hashlib.sha256((out / "bind_report.json").read_bytes()).hexdigest())


def kit_native_station_geometry(out, bound_type, bound_text, kit):
    """Carry native FIRM station sites with bound RTL through the kit wrapper.

    Native binding already inserted/priced these registers.  Dropping their placement
    sidecar makes GPL cluster them near the producer and silently recreates long hops.
    A native chain without complete geometry is an error, not an unplaced fallback.
    """
    stations = set(re.findall(r"^\s*ot_dp_st\s+#\([^\n]*?\)\s+(u_ist_\w+)\s*\(", bound_text, re.M))
    if not stations:
        return None
    source = Path(out) / "native_internal_stations" / bound_type
    tcl, receipt = source / "istations.tcl", source / "receipt.json"
    if not tcl.is_file() or not receipt.is_file():
        raise BindError(f"kit-rtl {bound_type}: native station RTL requires {source}/istations.tcl and receipt.json")
    try:
        evidence = json.loads(receipt.read_text())
        # kit_istations also records fixed macro/cell sites in this list.
        # They carry no RTL station; malformed station rows must still fail.
        declared = [name for row in evidence["entries"]
                    if not ("cell" in row and "site" in row and "stations" not in row)
                    for name in row["stations"]]
    except (ValueError, KeyError, TypeError) as exc:
        raise BindError(f"kit-rtl {bound_type}: invalid native station placement receipt: {exc}") from exc
    if len(declared) != len(set(declared)) or set(declared) != stations:
        raise BindError(f"kit-rtl {bound_type}: native station geometry/RTL mismatch: "
                        f"missing {sorted(stations-set(declared))[:5]}, extra {sorted(set(declared)-stations)[:5]}")
    text = tcl.read_text()
    # KV-PLAN-R6 11-21: exact_bank_sites receipts are written as is_exact_bank {NAME} W {{x y} ...} fw fh tag idx
    # (kit_istations.py); without it every exact-bank native station read as missing (kv3_sys_c o_dcal_dob).
    missing = [name for name in sorted(stations) if not re.search(r"^\s*(?:is_place|is_bits|is_exact_bank)\s+[^\n]*?(?<![\w])" + re.escape(name) + r"(?![\w])", text, re.M)]
    if missing:
        raise BindError(f"kit-rtl {bound_type}: native station sites missing from istations.tcl: {missing[:5]}")
    for source_file, target_name in ((tcl, "istations.tcl"), (receipt, "native_station_receipt.json")):
        shutil.copyfile(source_file, Path(kit) / target_name)
    plan_file = source / "plan.json"
    plan_name = None
    if plan_file.is_file():
        # Native materialization stores source-ordered regs_um here; reset assignment needs
        # those exact sites rather than the public plan's face-to-core ordering.
        plan_name = "native_station_plan.json"
        shutil.copyfile(plan_file, Path(kit) / plan_name)
    return dict(stations=len(stations), tcl="istations.tcl", receipt="native_station_receipt.json", plan=plan_name,
                source=str(source), rtl_cycles_changed=0)


NATIVE_GLUE_INST = re.compile(r"\b(ot_bind_native_[0-9a-f]{24})\b")


def kit_native_glue(tn, fl, out):
    """FLOW-KITFAIL-2 10-29 (S81-KITS-A kv_leaf preflight: module_closure "ot_bind_native_<h> ... has no definition"):
    the bind's native-glue helpers (bind_native_glue.NativeGlue, OUT/rtl/native_glue/<module>.sv) are instantiated by
    the bound module as g_* cells, which the u_* leaf closure never sees.  Append the helper file of every
    ot_bind_native_* module the kit files reference (helpers are single-primitive leaves: no further closure).
    Returns (filelist, added module names); a kit without native glue keeps its filelist unchanged."""
    have = {Path(f).name for f in fl}
    need = set()
    for f in fl:
        if Path(f).suffix in (".sv", ".v") and Path(f).is_file():
            need.update(NATIVE_GLUE_INST.findall(Path(f).read_text(errors="ignore")))
    add = []
    for m in sorted(need):
        if f"{m}.sv" in have:
            continue
        src = next((d / f"{m}.sv" for d in (out / "rtl" / "native_glue", out / "native_glue") if (d / f"{m}.sv").is_file()), None)
        if src is None:
            raise BindError(f"kit-rtl {tn}: native glue {m} is instantiated but {out}/rtl/native_glue/{m}.sv is missing")
        add.append(src.resolve())
    return list(fl) + add, [p.stem for p in add]


KIT_DEAD_METHOD = ("bind.py kit-rtl: plan bits beyond the bound payload width are not connected in the generated "
                   "wrapper")
_KIT_LAND_INST = re.compile(r"\b(ot_dp_clk_landing\w*)\s*(?:#\s*\((?:[^()]|\([^()]*\))*\)\s*)?(u_\w+)\s*\((.*?)\)\s*;", re.S)
_KIT_LAND_D = re.compile(r"\.d\s*\(((?:[^()]|\([^()]*\))*)\)")


def kit_landed_ports(btxt):
    """DIE-S81-51/SPARE 11-03: identifiers read by the .d of a forwarded-clock landing ring (ot_dp_clk_landing*) in the
    bound module text, plus <bus> of every ring instance named u_cland_<bus> -- the buses gen_phys declares as landing
    (land_slots.json).  Over-approximate on purpose: a landed bus only loses the spare station chain."""
    out = set()
    for m in _KIT_LAND_INST.finditer(btxt):
        if m.group(2).startswith("u_cland_"):
            out.add(m.group(2)[len("u_cland_"):])
        d = _KIT_LAND_D.search(m.group(3))
        if d:
            out |= set(re.findall(r"\b[A-Za-z_]\w*\b", re.sub(r"\[[^\]]*\]", "", d.group(1))))
    return out


KIT_STAGED_PREFIX = re.compile(r"^(?P<root>.*?/kit-store/snaps/[0-9a-f]+/root|.*?/kit_inputs)(?P<orig>/.+)$")
KIT_SRC_TOP = ("rtl", "physical")      # repository top-level dirs a bound RTL source lives under
KIT_GENERATED_TOP = lambda c: c.startswith("_")   # generated workspaces inside a source tree (_postbind/...): never repository sources


def kit_staged_original(p):
    """a kit-store staged copy (<scratch>/kit-store/snaps/<id>/root/<abs> or <W>/kit_inputs/<abs>) -> the original absolute
    path it stands for; any other path unchanged.  kit_store rewrites bind.f to the staged paths but keeps the json
    (asbuilt base) byte-identical, so the bind's recorded base must be compared with the original path."""
    m = KIT_STAGED_PREFIX.match(str(p))
    return Path(m.group("orig")) if m else Path(p)


def _rel_under(q, root):
    for a, b in ((q, Path(root)), (q.resolve(), Path(root).resolve())):
        try:
            return a.relative_to(b)
        except ValueError:
            pass
    return None


def kit_rebase_path(p, old_base, new_tree, keep=(), moved=None):
    """an absolute source path the bind recorded -> the same repository-relative path in the kit's own tree (else unchanged).
    KITRTL-PATHS 11-16: (1) a kit-store staged copy is matched by its original path; (2) a path in ANOTHER source tree
    (asbuilt_sources.json lib/full of the bind whose as-built netlist this bind reused: tapfix1 listed 100 files of
    run/b/B6gF2s4/src) maps by its repository-relative part (from the first rtl/ or physical/ component) when the kit tree
    has that file.  Paths under `keep` (bind out, kit dir) are generated files and never move.  `moved` collects the
    foreign-tree rebases {recorded path: kit path}.
    P-KIT-REBASE-POSTBIND 11-28: generated outputs win over the old_base rule.  (a) `keep` is checked FIRST: a bind out or kit
    dir that lies under old_base stays put.  (b) a path under old_base whose first relative component is a generated
    workspace (KIT_GENERATED_TOP: `_`-prefixed, e.g. publish_apply's <copy>/_postbind/out) is not a repository source and the
    kit tree has no such dir: it stays put.  77f2: asbuilt in <tree>_postbind_<stamp> (old_base = the copy), src_tree = the
    tree, bind.f naming <copy>/_postbind/out/rtl/*.sv -> was rebased to <tree>/_postbind/out/... (missing) on the bind host."""
    q = Path(p)
    if not q.is_absolute():
        return str(p)
    orig = kit_staged_original(q)
    for k in keep:
        if _rel_under(q, k) is not None or _rel_under(orig, kit_staged_original(k)) is not None:
            return str(p)
    for cand in (q, orig):
        r = _rel_under(cand, old_base)
        if r is not None:
            if r.parts and KIT_GENERATED_TOP(r.parts[0]):
                return str(p)
            return str(Path(new_tree) / r)
    if _rel_under(orig, new_tree) is not None:
        return str(p)
    parts = orig.parts
    for i, c in enumerate(parts[2:], 2):
        if c in KIT_SRC_TOP:
            tgt = Path(new_tree).joinpath(*parts[i:])
            if tgt.is_file():
                if moved is not None:
                    moved[str(q)] = str(tgt)
                return str(tgt)
            break
    return str(p)


def kit_src_moved_rows(moved, fl):
    """the foreign-tree rebases (kit_rebase_path moved=) that reached the kit filelist, for kit_rtl.json: recorded path,
    original path, kit path and whether the bytes match (None when the recorded copy is gone)."""
    import filecmp
    used = {str(Path(x).resolve()) for x in fl}
    rows = []
    for rec, kit in sorted(moved.items()):
        if str(Path(kit).resolve()) not in used:
            continue
        same = filecmp.cmp(rec, kit, shallow=False) if Path(rec).is_file() else None
        rows.append(dict(recorded=rec, source=str(kit_staged_original(rec)), kit=kit, same_bytes=same))
    return rows


def kit_filelist_outside(files, roots):
    """filelist paths (resolved) that lie in none of the roots"""
    rr = [Path(r).resolve() for r in roots]
    bad = []
    for f in files:
        p = Path(f).resolve()
        if not any(p == r or r in p.parents for r in rr):
            bad.append(str(p))
    return bad


def kit_leaf_modules(btxt, bound_primitives):
    """the modules the bound text BTXT instantiates whose sources the kit needs, without the binder's own cells; the cells of a
    pair_cdc row stand behind a keep attribute and are added by name"""
    import pair_cdc
    return sorted((set(re.findall(r"^\s+(\w+)\s+(?:#\(.*?\)\s+)?u_\w+\s*\(", btxt, re.M)) -
                   set(re.findall(r"^module\s+(\w+)", btxt, re.M)) - bound_primitives -
                   {"ot_dp_st", "ot_dp_dly", "ot_dp_dly_keep", "ot_dp_or", "ot_dp_and", "ot_dp_rsync", "ot_reset_sync", "ot_dp_rrelay", "ot_dp_rrelay_nl", "ot_dp_rgate", "ot_dp_rsync_s2", "ot_dp_rsync_s3", "ot_dp_lockq", "ot_dp_rtail"}) | pair_cdc.kit_leaves(btxt))


OPEN_CONTENT_MARKER = "ROM_CONTENT_PENDING_DO_NOT_SIGN.txt"


def open_content_findings(sources):
    """OPEN-ROM 12-27 (COORD, #1935): a source whose folder holds OPEN_CONTENT_MARKER (a ROM filled with a trial or bench
    programme) -> one finding per folder.  A kit that reads it is marked DO_NOT_COUNT (kit_rtl.json do_not_count, which
    gen_phys carries into the kit): it is never signed."""
    out = {}
    for f in sources:
        d = Path(f).parent
        if (d / OPEN_CONTENT_MARKER).is_file():
            out[str(d)] = f"ROM_CONTENT_OPEN {d.name}: {' '.join((d / OPEN_CONTENT_MARKER).read_text().split())[:300]}"
    return [out[k] for k in sorted(out)]


def add_open_content_mark(man, sources):
    """put open_content_findings(sources) into man["do_not_count"], keeping what is there; -> the findings"""
    found = open_content_findings(sources)
    if found:
        d = man.get("do_not_count") or {}
        man["do_not_count"] = dict(d, flag=d.get("flag") or "ROM_CONTENT_OPEN", findings=list(d.get("findings") or []) + found)
    return found


def cmd_kit_rtl(a):
    """bind.py kit-rtl PLAN --out BIND_OUT --type T [--variant V] [--kit DIR]  (COORD 18:04 G3 KIT RTL OWNERSHIP)
    The G3 kit RTL of plan partition type T = the BOUND partition module (bind.py output: as-built leaves, boundary
    flops, landing pads, regenerated parameters) inside a port-only plan wrapper named like the plan type module, with
    the plan's exact pins (gen_rtl.wrapper order: clk, R4 tap pins, arst_n, buses [width + epoch], ft slots _i/_o).
    A bound port is matched to the plan bus of the same name; a bound port narrower than the plan bus uses the low data
    bits + the plan epoch bit; spare plan input bits are unread, spare plan OUTPUT bits are driven 0 and listed (no
    input is ever tied).  Bound-only pins (die IO io_*, reset spines ri_*, extra clock roles clk_*) stay wrapper pins.
    Writes DIR/<plan module>.sv, DIR/kit_rtl.f (absolute paths: wrapper, bound module, bind_cells, the leaf sources the
    bound module reaches) and DIR/kit_rtl.json; gen.py phys --kit-rtl T=DIR/kit_rtl.f consumes the filelist."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import gen_rtl
    import schema as SC
    raw = load_plan(a.plan)
    try:
        # DIE-HBM-92-GEN 11-08: Plan.path = the plan file, as gen phys loads it.  merged_core_clocks.plan_pins resolves a
        # merged-clock core's pins_file against the plan dir; without the path every such core (HBM q_b100..q_b103,
        # q_b101_nw hcol taps) raised 'actual clock pin geometry required' here although its pins_file exists.
        P = SC.Plan(raw, Path(a.plan))         # full G0 plan: epochs + R4 tap pins as gen_rtl.wrapper emits them
    except KeyError:
        P = None                               # a bind-only plan (no floorplan): data/ctl buses carry an epoch, no taps
    out = Path(a.out)
    tn = a.type
    if tn not in raw["partition_types"]:
        raise BindError(f"kit-rtl: no partition type {tn} in the plan")
    t = raw["partition_types"][tn]
    import bind_stream
    stream_rep = None
    if bind_stream.newer_than_context(out) is not None:
        # BIND-STREAM-LAUNCH 11-24: the bind of this OUT is still running; a type with a final stream record is kit-ready now
        stream_rep = bind_stream.report(out, a.variant or tn)
        if stream_rep is None:
            raise BindError(f"kit-rtl: the bind of {out} is still running and type {a.variant or tn} has no final stream record "
                            f"(native_topology.d/); wait for its emit or the bind end")
        rep = stream_rep
    else:
        rep = json.loads((out / "bind_report.json").read_text())
    component_report = None
    source_postcheck = getattr(a, "source_postcheck", None)
    if source_postcheck:
        if not a.asbuilt or not a.src_tree or a.variant or stream_rep is not None:
            raise BindError("kit-rtl: source postcheck requires exact explicit asbuilt and source tree of a finished typed probe")
        import bind_source_postcheck
        try:
            source_postcheck_sha = bind_source_postcheck.verify(
                source_postcheck, plan=a.plan, asbuilt=a.asbuilt, bind_out=out, type_name=tn, source_root=a.src_tree)
        except (OSError, ValueError, KeyError) as exc:
            raise BindError(f"kit-rtl {tn}: retained source postcheck: {exc}") from exc
    elif getattr(a, "component_proof", None):
        import bind_component
        proof = json.loads(Path(a.component_proof).read_text())
        try:
            component_report = bind_component.verify(
                a.component_proof, context_plan=proof["context_plan"], prepared_plan=a.plan,
                bind_out=out, type_name=tn, instance=a.instance, asbuilt=a.asbuilt)
        except ValueError as exc:
            raise BindError(str(exc)) from exc
    elif rep.get("n_errors", 0):
        import kit_topology as _KT                 # BIND-TYPE-RECEIPT: a bind whose errors are all owned by OTHER types
        _ok, _why = _KT.receipt_type_clean(out, a.variant or tn, tn)
        if not _ok:
            raise BindError(f"kit-rtl: failing global bind needs an explicit verified LOCAL component proof ({_why})")
        print(f"kit-rtl {tn}: {_why}", flush=True)
    key = a.variant or tn
    _po = rep.get("probe_only") or {}
    if _po and key not in _po.get("emitted", []) and tn not in _po.get("emitted", []):
        raise BindError(f"kit-rtl: {out} is a PROBE-ONLY bind of {_po.get('emitted')}; type {key} was not emitted (stale rtl/ files)")
    _why_vs = _viewsha_scope_refusal(out, tn, key)
    if _why_vs:
        raise BindError(f"kit-rtl: {_why_vs}")
    if component_report is not None and key != tn:
        raise BindError("kit-rtl: LOCAL component proof does not authorize a different type variant")
    variants = sorted(k for k in rep["types"] if k == tn or k.startswith(tn + "__"))
    if key not in rep["types"]:
        raise BindError(f"kit-rtl: bound type {key} not in {out}/bind_report.json (variants: {variants})")
    bmod = rep["types"][key]["module"]
    _xgo_frame_stop(raw, a.src_tree or plan_base(a.plan, raw), [tn], Path(a.kit) if a.kit else out / "kit_rtl" / tn)
    abi_reference = getattr(a, "svc_lane_abi", None)
    if abi_reference:
        import svc_lane_abi
        try:
            abi_lanes = svc_lane_abi.check_type(abi_reference, out, tn, bmod, a.instance)
        except (OSError, ValueError, KeyError) as exc:
            raise BindError(f"KIT_SVC_LANE_ABI: {exc}") from exc
        if abi_lanes:
            print(f"KIT_SVC_LANE_ABI PASS {tn}: {','.join(abi_lanes)}", flush=True)
    bfile = out / "rtl" / f"{bmod}.sv"
    btxt = bfile.read_text()
    import bound_reset_contract as BRC
    try:
        bound_reset_source = BRC.source(bfile, key, out, E.REPO)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        raise BindError(f"kit-rtl {tn}: captured reset identity: {exc}") from exc
    # The generic plan wrapper has early-core clocks as well as grid clocks.
    # Connect them to real native leaf clock pins in a private kit source copy.
    import gen_phys
    import kit_core_clocks
    try:
        btxt, kit_core_swaps = kit_core_clocks.swap_native_cores(btxt, t.get("hard_cores"))
        btxt, kit_core_adapters = kit_core_clocks.adapt_core_ports(btxt, t.get("hard_cores"))
        # QC-SLECTL-B 11-05: a hard core with param_wrap is one paramod instance of the bound module; the private kit copy
        # instantiates its generated named wrapper master instead (param_wrap.py; no logic, no cycles)
        import param_wrap
        btxt, kit_param_wraps, kit_wrap_srcs = param_wrap.wrap_bound(btxt, t.get("hard_cores"))
        # KV-HG-SPLIT-1 11-12: soft instances of a module that is also a hard core master here use a renamed exact copy
        import soft_clone
        btxt, kit_soft_clones = soft_clone.clone_bound(btxt, t.get("soft_clones"))
        # DIE-QC-69: a hard core nested in a bound leaf (QC RED u_u_red.u_core) declares its physical_inst in the plan
        phys = {c["inst"]: c["physical_inst"] for c in t.get("hard_cores", []) or [] if c.get("physical_inst")}
        core_rows = [(r[0], phys.get(r[1], r[1])) + tuple(r[2:]) for r in (gen_phys.core_tap_rows(P, tn) if P else [])]
        # DIE-HBM-90-TNAME 11-07: the plan masters of each tapped core, so a native-body leaf maps its clock entries
        masters = {}
        for c in t.get("hard_cores", []) or []:
            masters.setdefault(phys.get(c["inst"], c["inst"]), set()).update(
                m for m in (c.get("module"), c.get("physical_master")) if m)
        btxt, kit_core_clock_rows = kit_core_clocks.wire(btxt, bmod, core_rows,
                                                         leaf_id=lambda inst: short_id("u_" + inst, 90),
                                                         core_masters=masters)
        # S81-LNB-1 11-08 (opt-in plan partition_types[T].ln_copies, class LN-BROADCAST): per-lane kept copies of the vp
        # coefficient words + per-lane reset relay bits, 0 added cycles (kit_ln_copies.py); absent = byte-identical
        import kit_ln_copies
        btxt, kit_ln_mods, kit_ln_rep = kit_ln_copies.apply(btxt, t.get("ln_copies"),
                                                             [out / "rtl" / "native_glue", out / "native_glue"])
        # KIT-RD-1 11-20 (COORD): the plan's relay_depth rows against the bound text: rows the bind already emitted are kept,
        # sink-side rows the bound module lacks are staged here (D DECLARED cycles, receipt kit_relay_depth.json), anything
        # else stops the kit naming the row (S81 proof6: 4 k_li_r sink rows were dropped without a word)
        import kit_relay_depth
        btxt, kit_rd_rep = kit_relay_depth.apply(btxt, tn, t.get("relay_depth"), lambda inst: short_id("u_" + sv_id(inst), 90),
                                                 sv_id)
        kit_relay_depth.check_branch(btxt, tn, t.get("relay_branch"), lambda inst: short_id("u_" + sv_id(inst), 90))
        # RESET-RELAY-GEN-1530: reset.inst_taps rows the earlier bind never saw are applied here (idempotent: a sink already
        # on its tap counts as bound); a row that cannot apply stops the kit naming it
        if (t.get("reset") or {}).get("inst_taps"):
            import reset_port_relays          # PortRelayError is a ValueError: the kit-rtl handler below names the kit
            btxt, kit_it_rep = reset_port_relays.apply_inst_taps(btxt, t["reset"]["inst_taps"])
            kit_rd_rep = dict(kit_rd_rep or dict(schema="opentallas.kit_relay_depth.v1", type=tn, rows=[]), inst_taps=kit_it_rep)
        # KV-PCIN-R2 12-03 (opt-in plan partition_types[T].transport_keep, class MERGED-TRANSPORT-COPY): declared transport
        # copies that opt_merge would fold into one flop become ot_dp_dly_keep, 0 added cycles; absent = byte-identical
        import kit_transport_keep
        btxt, kit_tk_rep = kit_transport_keep.apply(btxt, t.get("transport_keep"), (out / "rtl" / "bind_cells.sv").read_text()
                                                    if t.get("transport_keep") else "")
        # SLE-CTL-RTL 12-22 (opt-in plan partition_types[T].pad_lookahead, class PAD-LOOKAHEAD): a soft leaf with a look-ahead
        # form holds the last `pre` stages of the R8 pad in front of it (one kept chain per reader, select products
        # registered); pad + leaf depth per bit unchanged, 0 added cycles (kit_pad_lookahead.py); absent = byte-identical
        import kit_pad_lookahead
        btxt, kit_pl_mods, kit_pl_rep = kit_pad_lookahead.apply(btxt, tn, t.get("pad_lookahead"), lambda inst: short_id("u_" + sv_id(inst), 90))
    except ValueError as exc:
        raise BindError(f"kit-rtl {tn}: {exc}") from exc
    bports = [(m.group(1), int(m.group(2)) + 1 if m.group(2) else 1, m.group(3)) for m in
              re.finditer(r"^\s*(input|output)\s+wire\s+(?:\[(\d+):0\]\s+)?(\w+)", btxt, re.M)]
    bmap = {n: (d, w) for d, w, n in bports}
    import spare_ft
    try:
        spare_ft.check_native_kit(spare_ft.declared(raw, {tn}), bmap, btxt, out)
    except ValueError as exc:
        raise BindError(f"kit-rtl {tn}: {exc}") from exc
    eps = gen_rtl.bus_epochs(P) if P else {}
    plan = []                                  # (dir, name, width incl epoch, data width, epoch?)
    for b in t.get("buses", []):
        ep = eps.get((tn, b["name"]), b.get("kind", "data") in ("data", "ctl"))
        plan.append(("input" if b["dir"] == "in" else "output", gen_rtl.sv_id(b["name"]), b["width"] + int(ep), b["width"], ep))
    for sl in t.get("ft_slots", []):
        for sfx, d in (("_i", "input"), ("_o", "output")):
            ep = eps.get((tn, sl["name"] + sfx), True)
            plan.append((d, gen_rtl.sv_id(sl["name"] + sfx), sl["width"] + int(ep), sl["width"], ep))
    taps = [n for n, _x, _y in SC.tap_grid(P, tn)[1:]] if P else []
    ctaps = [n for n, *_ in SC.core_taps(P, tn)] if P else []
    ports = [("input  wire clk", "clock entry: spine tap 0")] + \
        [(f"input  wire {n}", "R4 spine tap (clock_taps.tcl moves the nearest sinks onto it)") for n in taps] + \
        [(f"input  wire {n}", "EARLY core tap (CP2): clock_taps.tcl hangs the core clock pins on it") for n in ctaps]
    taps = taps + ctaps
    ports.append(("input  wire arst_n", "die reset"))
    conns, body, spare, narrow, missing = [".clk(clk)", ".arst_n(arst_n)"], [], [], [], []
    seen = {"clk", "arst_n"}
    unbound_inputs = []
    for tap in taps:
        seen.add(tap)  # already declared in the plan wrapper above
        if tap in bmap:
            if bmap[tap] != ("input", 1):
                raise BindError(f"kit-rtl {tn}: planned clock tap {tap} is not a scalar input in {bmod}")
            conns.append(f".{tap}({tap})")
    for d, n, W, Wd, ep in plan:
        ports.append((f"{d:6} wire [{W - 1}:0] {n}", f"plan bus: {Wd} data" + (f" + epoch [{Wd}]" if ep else "")))
        if n not in bmap:
            missing.append(n)
            if d == "input":
                unbound_inputs.append(dict(port=n,width=W))
            if d == "output":
                body.append(f"    assign {n} = {W}'d0;  // plan bus with no bound bit (spare lane)")
                spare.append(dict(port=n, bits=W))
            continue
        seen.add(n)
        bd, bw = bmap[n]
        if (bd == "input") != (d == "input"):
            raise BindError(f"kit-rtl {tn}: {n} is {bd} in {bmod} but {d} in the plan")
        bwd = bw - 1 if ep else bw              # bound data width (bound ports carry the epoch at the top bit)
        if bwd > Wd:
            raise BindError(f"kit-rtl {tn}: bound {n} carries {bwd} data bits > plan width {Wd}")
        if bwd < Wd:
            narrow.append(dict(port=n, plan=Wd, bound=bwd))
        if d == "input":
            sig = f"{{{n}[{W - 1}], {n}[{bwd - 1}:0]}}" if ep and bwd else (f"{n}[{W - 1}]" if ep else f"{n}[{bwd - 1}:0]")
            conns.append(f".{n}({sig})")
        else:
            w = f"b_{n}"
            body.append(f"    wire [{bw - 1}:0] {w};")
            if ep:
                body.append(f"    assign {n}[{W - 1}] = {w}[{bw - 1}];" + (f"\n    assign {n}[{bwd - 1}:0] = {w}[{bwd - 1}:0];" if bwd else ""))
            else:
                body.append(f"    assign {n}[{bwd - 1}:0] = {w}[{bwd - 1}:0];")
            if bwd < Wd:
                body.append(f"    assign {n}[{Wd - 1}:{bwd}] = {Wd - bwd}'d0;  // spare plan bits (bound carries {bwd})")
                spare.append(dict(port=n, bits=Wd - bwd))
            conns.append(f".{n}({w})")
    # QC-A0 10-24 (CP1-R10 face_guard: coll_ftc kit FAILed dropped 8 / shared 8 = the spare bits of narrow ft slots: unread
    # input bits + constant output bits): the spare bits of an ft slot whose _i and _o are BOTH narrow / unbound by the
    # same bits ride the slot's own station chain (stations x ot_dp_st, keep) from S_i to S_o, so every plan pin bit is
    # registered at its face like a bound bit.  Spare bits of other buses keep the rule above (listed in spare_out_bits).
    spare_in = {}
    for d, n, W, Wd, ep in plan:
        if d != "input":
            continue
        if n not in bmap:
            spare_in[n] = (0, W)                         # whole bus (data + epoch) unread
        else:
            bwd = bmap[n][1] - 1 if ep else bmap[n][1]
            if bwd < Wd:
                spare_in[n] = (bwd, Wd)
    # DIE-S81-51/SPARE 11-03 (KW-FIX-4 face_guard class land_slot): the _i of an ft slot that feeds a forwarded-clock
    # landing ring in the bound module is a declared LANDING bus (gen_phys land_slots.json: D ICG slot flops per bit).
    # Its spare bits never reach the ring, so a station chain there reads as 1 load against D: they stay unread
    # (declared dead below) and the _o spare bits stay tied 0 (spare_out_bits).  Other ft slots keep the chain.
    landed = kit_landed_ports(btxt)
    spare_pass, spare_landed = [], []
    for sl in t.get("ft_slots", []):
        ni, no = gen_rtl.sv_id(sl["name"] + "_i"), gen_rtl.sv_id(sl["name"] + "_o")
        k = max(1, int(sl.get("stations", 1)))
        so = next((x for x in spare if x["port"] == no), None)
        if ni not in spare_in or so is None:
            continue
        if ni in landed:
            spare_landed.append(dict(slot=sl["name"], bits=spare_in[ni][1] - spare_in[ni][0]))
            continue
        lo, hi = spare_in[ni]
        if hi - lo != so["bits"]:
            continue
        wd = hi - lo
        if no in bmap:
            old_a = f"    assign {no}[{hi - 1}:{lo}] = {wd}'d0;  // spare plan bits (bound carries {lo})"
        else:
            old_a = f"    assign {no} = {hi}'d0;  // plan bus with no bound bit (spare lane)"
        if old_a not in body:
            continue
        i = body.index(old_a)
        chain = [f"    // spare ft bits {sl['name']} [{hi - 1}:{lo}]: {k} station(s) S_i -> S_o (registered at both faces)"]
        prev = f"{ni}[{hi - 1}:{lo}]"
        # OPUS-FIX-S81-LEAF-TAPHOLD-R2 11-23 (opt-in slot key hold_hb4_spare, absent / false = byte-same): the spare bits get the
        # slot's HOLDFORM-1 pad (hold_hb4 x HB4 per bit) in front of their first station, like the bound bits.  S81 leaf t39 k1
        # final GRT DB: ft3_i[595] / [596] -> u_ft_spare_ft3_o_s0 were the 2 worst FF hold ends (-62 ps) after hold_hb4 3.
        nsp = gen_rtl.ft_hold_hb4(t, sl["name"]) if sl.get("hold_hb4_spare") else 0
        if nsp:
            hd, hb, prev = gen_rtl.hold_pad(f"sp_{ni}", prev, wd, nsp)
            chain += hd + hb
        lk = ft_hop_lockup(raw, tn)
        xt = set(ft_hop_xtap(raw, tn, sl["name"])) if lk else set()
        for j in range(k):
            q = f"{no}[{hi - 1}:{lo}]" if j == k - 1 else f"sp_{no}_s{j}"
            if j < k - 1:
                chain.append(f"    wire [{wd - 1}:0] {q};")
            chain.append(f"    ot_dp_st #(.W({wd})) u_ft_spare_{no}_s{j} (.clk(clk), .rst_n(1'b1), .d({prev}), .ea(1'b0), "
                         f".q({q}), .eq());")
            prev = q
            if lk and j < k - 1 and j in xt:      # HBM-VSN-XTAP 11-11 cross-tap hop flop, as the bound stations
                chain.append(f"    wire [{wd - 1}:0] {q}_x;")
                chain.append(f"    ot_dp_st #(.W({wd})) u_fx_spare_{no}_s{j} (.clk(clk), .rst_n(1'b1), .d({q}), .ea(1'b0), "
                             f".q({q}_x), .eq());")
                prev = f"{q}_x"
            elif lk and j < k - 1 and ft_hop_latched(raw, tn, sl["name"], j):   # TYPE-SAFE-1 hop lockup
                chain.append(f"    wire [{wd - 1}:0] {q}_l;")
                chain.append(f"    ot_dp_lk #(.W({wd})) u_fl_spare_{no}_s{j} (.clk(clk), .d({q}), .q({q}_l));")
                prev = f"{q}_l"
        body[i:i + 1] = chain
        spare.remove(so)
        spare_pass.append(dict(slot=sl["name"], bits=wd, stations=k, **(dict(hold_hb4=nsp) if nsp else {})))
    # DIE-S81-51/SPARE 11-03: the spare bits of a NARROW plan input (bound port narrower than the plan bus) that no
    # spare station chain reads are structurally unconnected in this wrapper: declared proven-dead (kit dead_inputs.json
    # via gen_phys, face_guard dead_declared = 0 loads + 0 drivers, any load still FAILs class dead).
    chained = {gen_rtl.sv_id(x["slot"] + "_i") for x in spare_pass}
    unbound_inputs = [x for x in unbound_inputs if x['port'] not in chained]
    dead_in = [f"{x['port']}[{i}]" for x in unbound_inputs for i in range(x['width'])] + [f"{x['port']}[{i}]" for x in narrow if x["port"] not in chained and bmap[x["port"]][0] == "input"
               for i in range(x["bound"], x["plan"])]
    extra = []
    for d, w, n in bports:
        if n in seen:
            continue
        extra.append(dict(port=n, dir=d, width=w))
        ports.append((f"{d:6} wire [{w - 1}:0] {n}", "bound-only pin (die IO / reset spine / clock role): not a plan bus"))
        conns.append(f".{n}({n})")
    # per-instance parameters (straps) of the bound module, as the bound top passes them: one hardened kit = one value set
    if component_report is not None:
        # One native instance: its own verified header defaults are its exact
        # binding. Do not borrow another cohort's (possibly incomplete) top.
        pinst = {component_report["instance"]: ""}
    else:
        _topf = Path(out) / "rtl" / f"{sv_id(raw['die']['name'])}_bound_top.sv"
        if _topf.is_file():
            pinst = bound_instance_params(out, raw["die"]["name"], bmod)
        else:
            # BIND-STREAM-LAUNCH 11-24 (COORD: QC FWCPL2 / KV PCPACK R3 scoped binds emit no die top): the type's own final record
            # of this bind run carries the per-instance parameters the top would pass (Binder.instance_params, same strings)
            _why = []
            pinst = bind_stream.instance_params(out, key, bmod, _why)
            if pinst is None:
                raise BindError(f"kit-rtl {tn}: no bound top {_topf.name} and no final type record with instance parameters "
                                f"({'; '.join(_why)[:300]})")
    if a.instance:
        if a.instance not in pinst:
            raise BindError(f"kit-rtl {tn}: instance {a.instance} of {bmod} not in the bound top ({sorted(pinst)[:8]})")
        pset = pinst[a.instance]
    elif len(set(pinst.values())) > 1:
        # DIE-QC-97 11-09: a LOGIC value-set difference is a plan fix: tools/die_plan/param_class_split.py splits the
        # plan type into one type per value set (+ sidecar), then rebind -> every split type kits here generically
        raise BindError(f"kit-rtl {tn}: instances of {bmod} carry different parameters {sorted(set(pinst.values()))[:3]}: "
                        "pass --instance (one kit per value set) or split the plan type per value set "
                        "(tools/die_plan/param_class_split.py) and rebind")
    else:
        pset = next(iter(pinst.values()), "")
    mod = t["module"]
    # WAVE-PREPNR-1115: the LOGICAL work-root path (absolute, symlinks kept). realpath here wrote scratch3 paths into kit_rtl.json /
    # kit_rtl*.f on a host whose work root is a symlink; a roam host has no such path (kit_topology FileNotFoundError).
    kd = Path(os.path.abspath(a.kit)) if a.kit else (out / "kit_rtl" / tn).resolve()
    kd.mkdir(parents=True, exist_ok=True)
    native_geometry = kit_native_station_geometry(out, key, btxt, kd)
    import hbm_spb_native
    try:
        spb_geometry = hbm_spb_native.kit_geometry(out, key, btxt, kd)
    except (ValueError, KeyError, OSError) as exc:
        raise BindError(f"kit-rtl HBM SPB {tn}: {exc}") from exc
    native_bound_source, native_bound_module = bfile, bmod
    if bmod == mod or kit_core_swaps or kit_core_adapters or kit_param_wraps or kit_ln_rep or kit_pl_rep or (kit_rd_rep or {}).get("applied") or kit_soft_clones or kit_core_clocks.rtl_wired(kit_core_clock_rows):  # private kit-only source; source bind is immutable
        nb = bmod + "_bound" if bmod == mod else bmod + "_coreclk"
        (kd / f"{nb}.sv").write_text(re.sub(rf"\b(module|endmodule\s*:)\s+{bmod}\b", rf"\1 {nb}", btxt))
        bfile, bmod = kd / f"{nb}.sv", nb
    txt = (f"// GENERATED by tools/die_plan/bind.py kit-rtl: G3 kit RTL of plan type {tn} = bound module {bmod}\n"
           f"// ({out.name}) inside a port-only plan wrapper.  Do not edit.\n`timescale 1ns/1ps\n`default_nettype none\n"
           f"module {mod} (\n" + "\n".join(f"    {d}{',' if i < len(ports) - 1 else ' '}  // {c}" for i, (d, c) in
                                             enumerate(ports)) + "\n);\n" + "\n".join(body) + "\n" +
           f"    {bmod} {pset + ' ' if pset else ''}u_bound (\n        " + ",\n        ".join(conns) + "\n    );\nendmodule\n`default_nettype wire\n")
    (kd / f"{mod}.sv").write_text(txt)
    dead_doc = None
    if dead_in:
        dead_doc = dict(schema="opentallas.kit_dead_inputs.v1", bits=dead_in, proof=dict(
            verdict="PASS", method=KIT_DEAD_METHOD,
            receipt=dict(wrapper=str(kd / f"{mod}.sv"), sha256=hashlib.sha256(txt.encode()).hexdigest(),
                         narrow_buses=[x for x in narrow if bmap[x["port"]][0] == "input"])))
        if unbound_inputs:
            import kit_dead_inputs as KDI
            receipt=dead_doc['proof']['receipt']
            receipt['unbound_input_buses']=unbound_inputs
            try:
                receipt['unbound_source_proof']=KDI.unbound_receipt(unbound_inputs,missing,
                    _type_strict_report(out, kd, key, tn, rep, stream_rep, sorted(pinst), raw['partitions']),native_bound_source,native_bound_module)
                dead_doc['proof']['method'] += '; complete unbound ports re-proved as literal unread declarations'
                KDI.refresh(dict(dead_inputs=dead_doc,narrow_buses=narrow,unbound_input_buses=unbound_inputs,
                                 plan_buses_unbound=missing),kd/f'{mod}.sv')
            except (ValueError,OSError) as exc:
                raise BindError(f'kit-rtl {tn}: whole-unbound input proof: {exc}') from exc
    if kit_core_clock_rows or kit_core_swaps or kit_core_adapters or kit_param_wraps:
        (kd / "kit_core_clocks.json").write_text(json.dumps(dict(rows=kit_core_clock_rows, cycles_changed=0,
                                                                 **({"native_core_swaps": kit_core_swaps} if kit_core_swaps else {}),
                                                                 **({"native_port_adapters": kit_core_adapters} if kit_core_adapters else {}),
                                                                 **({"param_wraps": kit_param_wraps} if kit_param_wraps else {})),
                                                            indent=1) + "\n")
    # leaf sources: the as-built RTL closure of the bound module's leaves (the same index + closure the verify lint uses)
    ab0 = raw["asbuilt"]
    base = plan_base(a.plan, raw)
    # GENBUG (COORD r107): kit-rtl resolves every source against the kit's OWN source tree.  The plan's asbuilt.base is an absolute
    # path baked at bind time (B6gsl: run/b/B6gsl/src, whose ot_dp_clk_landing.sv was stale: GEN_LINT failed on the LOCAL defparam
    # while the kit's src_rel2 copy was right).  --src-tree DIR (env OT_KIT_SRC_TREE) replaces the base; the filelist is then checked.
    src_tree = getattr(a, "src_tree", None) or os.environ.get("OT_KIT_SRC_TREE")
    old_base = base
    rebase = lambda p: p
    src_moved = {}
    if src_tree:
        st = Path(src_tree).resolve()
        if not (st / "rtl").is_dir():
            raise BindError(f"kit-rtl {tn}: --src-tree {st} has no rtl/")
        base = str(st)
        rebase = lambda p: kit_rebase_path(p, old_base, st, keep=(out, kd), moved=src_moved)   # bind.f, extra_lib, asbuilt files
    # The bind's own extra library (the clock-landing cells ot_dp_clk_landing / ot_dp_landing_collect added when a
    # landing table is selected) is a source of the bound leaves too, not only a tie-breaker.
    prefer = [rebase(str(Path(base) / f) if not Path(f).is_absolute() else f) for f in ab0.get("prefer", [])] + \
        [rebase(x) for x in rep.get("extra_lib", [])] + [rebase(x) for x in (bindf_prefer(out, base) if stream_rep is None else
                                                                               [f for f in stream_rep["bind_f"] if Path(f).is_file()])]
    E.validate_preferred_files(prefer)
    idx = E.module_index(ab0.get("rtl_roots", ["rtl"]), [rebase(x) for x in ab0.get("files", [])] + [rebase(x) for x in rep.get("extra_lib", [])], base)
    # Generated bind cells are carried by the kit's bind_cells.sv, not by the
    # source-tree leaf index. In particular ot_dp_lk appears in D26 lockup kits.
    bind_cells = (out / "rtl" / "bind_cells.sv").read_text()
    bound_primitives = set(re.findall(r"^\s*module\s+(\w+)", bind_cells, re.M))
    leafm = kit_leaf_modules(btxt, bound_primitives)
    if spb_geometry:
        leafm = [name for name in leafm if name != 'ot_hbm_spb0_regs']
    picks = {}
    rtl_all = Path(base) / "rtl"
    wide = E.module_index([str(rtl_all)], [], base) if rtl_all.is_dir() else {}
    kit_defines = ab0.get("defines", [])
    lib_profile = None
    if getattr(a, "library_profile", None):
        idx, prefer, wide, kit_defines, lib_profile = kit_library_select(a.library_profile, tn, idx, prefer, wide,
                                                                        kit_defines, base)
    widened = {}
    views = macro_views(base)
    # S81-SERDES-PHY-2 10-31: a macro view generated after the bind (S81 PMA abstracts) lives in the kit tool checkout,
    # not in the frozen bind source base: the base wins, the tool checkout only adds views the base lacks
    for m, d in macro_views(Path(__file__).resolve().parents[2]).items():
        views.setdefault(m, d)
    # DIE-KV-67 11-04: a plan row that binds a view (a provisional overlay row) is a hard macro of this kit even when the
    # module has no source under the manifest's RTL roots (KV PCC / PCF live in results/kv_host_regen_1/rtl_rf3)
    for m, d in plan_row_views(t.get("hard_cores"), base).items():
        views.setdefault(m, d)
    if kit_wrap_srcs:   # QC-SLECTL-B: generated wrapper masters (a hardened view in `views` still wins: black box)
        wf = kd / "param_wrap_cores.sv"
        wf.write_text("".join(kit_wrap_srcs[m] for m in sorted(kit_wrap_srcs)))
        for m in kit_wrap_srcs:
            idx[m] = [str(wf.resolve())]
        leafm = sorted(set(leafm) | {x["base"] for x in kit_param_wraps})
    if kit_pl_rep:      # SLE-CTL-RTL: the look-ahead leaf forms are a kit file of their own; the closure takes them from it
        pf = kd / "kit_pad_lookahead.sv"
        pf.write_text(kit_pl_mods)
        for m in kit_pl_rep["leaf_modules"]:
            idx[m] = [str(pf.resolve())]
    if kit_soft_clones:  # KV-HG-SPLIT-1: master = exact renamed text of the one non-sim definition of its base
        def _clone_base(m):
            fs = sorted({str(Path(f).resolve()) for f in idx.get(m, []) if not SIM_FILE.search(str(f))})
            fs = [f for f in fs if any(Path(f) == Path(q).resolve() for q in prefer)] or fs
            if len(fs) != 1:
                raise ValueError(f"soft clone base {m}: {len(fs)} definitions {fs[:3]}")
            return Path(fs[0]).read_text(), fs[0]
        try:
            clone_txt, kit_soft_clones = soft_clone.clone_sources(kit_soft_clones, _clone_base)
        except ValueError as exc:
            raise BindError(f"kit-rtl {tn}: {exc}") from exc
        cf = kd / "soft_clone_cores.sv"
        cf.write_text(clone_txt)
        (kd / "soft_clones.json").write_text(json.dumps(dict(schema="opentallas.kit_soft_clones.v1", type=tn,
                                                             rows=kit_soft_clones, cycles_changed=0), indent=1) + "\n")
        for r in kit_soft_clones:
            idx[r["master"]] = [str(cf.resolve())]
    cl, cl_missing, macros = kit_closure(leafm, idx, prefer, picks, views=views, wide=wide, widened=widened,
                                         defines=kit_defines)
    if widened:
        print(f"kit-rtl {tn}: {len(widened)} child module(s) outside the manifest index taken from rtl/: "
              + ", ".join(f"{k}={v}" for k, v in sorted(widened.items())[:10]), file=sys.stderr)
    if cl_missing:
        raise BindError(f"kit-rtl {tn}: leaf modules without a source {sorted(cl_missing)[:10]}")
    files = [Path(f).resolve() for f in cl]
    if spb_geometry:
        files.append(Path(spb_geometry['rtl']).resolve())
    pkgs = kit_packages(files + [bfile], ab0.get("rtl_roots", ["rtl"]), base)
    # The runtime may contain only tools. The explicit kit tree owns fallback RTL.
    reset_root = Path(base) if src_tree else E.REPO        # REPO-ROOT-1123: $OT_REPO_ROOT, else the tool checkout
    rs = reset_root / "rtl" / "lib" / "ot_reset_sync.sv"
    kit_srcs = [kd / f"{mod}.sv"] + pkgs + [bfile, (out / "rtl" / "bind_cells.sv").resolve()] + \
        [f for f in files if f.name != "bind_cells.sv"]
    if kit_rd_rep and "ot_dp_lk" in (kit_rd_rep.get("needs_cells") or []) \
            and "module ot_dp_lk " not in (out / "rtl" / "bind_cells.sv").read_text():
        (kd / "ot_dp_lk_cell.sv").write_text(ft_hop_lockup_cell())     # kit-rtl lockup stages: the cell the bind did not emit
        kit_srcs.append(kd / "ot_dp_lk_cell.sv")
    if kit_rd_rep:      # KIT-RD-1: which relay_depth rows the bind carried and which kit-rtl staged (cycles DECLARED)
        (kd / "kit_relay_depth.json").write_text(json.dumps(kit_rd_rep, indent=1) + "\n")
    if kit_tk_rep:      # KV-PCIN-R2: which transport lines are kept (cycles_changed 0)
        (kd / "kit_transport_keep.json").write_text(json.dumps(dict(kit_tk_rep, type=tn), indent=1) + "\n")
    if kit_pl_rep:      # SLE-CTL-RTL: which pad stages moved into which look-ahead leaf (cycles_changed 0)
        (kd / "kit_pad_lookahead.json").write_text(json.dumps(kit_pl_rep, indent=1) + "\n")
    if kit_ln_rep:      # S81-LNB-1: the generated copy modules + the receipt (cycles_changed 0)
        (kd / "kit_ln_copies.sv").write_text(kit_ln_mods)
        (kd / "kit_ln_copies.json").write_text(json.dumps(kit_ln_rep, indent=1) + "\n")
        if kit_ln_mods:
            kit_srcs.append(kd / "kit_ln_copies.sv")
    rs = kit_reset_sync(tn, rs, kit_srcs)
    fl = kit_dedupe(tn, kit_srcs[:len(pkgs) + 3] + ([rs] if rs else []) + kit_srcs[len(pkgs) + 3:])
    fl, incl = kit_inline_includes(fl, kd)
    fl, inlined = kit_inline_imports(fl, kd)
    fl, deduped = kit_strip_dups(fl, kd, picks)
    fl, native_glue = kit_native_glue(tn, fl, out)
    lib_selected = kit_library_verify(tn, lib_profile, cl, picks, fl, deduped) if lib_profile else None
    sims =[str(f) for f in fl if SIM_FILE.search(f.name)]
    if sims:
        raise BindError(f"kit-rtl {tn}: simulation models in the kit filelist {sims[:5]} (no *_sim in a kit)")
    bound_reset = None
    if bound_reset_source:
        import copy
        from types import SimpleNamespace
        native_type = copy.deepcopy(t)
        native_type.setdefault("clock", {}).setdefault("landing_contract", {})["collector_tree"] = bound_reset_source["tree"]
        native_plan = SimpleNamespace(types={tn: native_type}, path=Path(a.plan))
        try:
            bound_reset = gen_phys.install_bound_native_reset(native_plan, tn, fl, source_contract=bound_reset_source)
            BRC.stage(kd, bound_reset_source, bound_reset)
        except (ValueError, gen_rtl.GenError) as exc:
            raise BindError(f"kit-rtl {tn}: native reset export: {exc}") from exc
    if src_tree:
        outside = kit_filelist_outside(fl, [Path(base), out, kd])
        if outside:
            # S81-FAILS-1118: not a design verdict (the kit tree lacks the file, or was retired): the wave classifies it FLOW
            print(f"OT_CLASS: flow kit-rtl {tn}: {len(outside)} filelist path(s) outside the kit source tree {base}"
                  + (" (tree missing)" if not Path(base).is_dir() else ""), file=sys.stderr)
            raise BindError(f"kit-rtl {tn}: {len(outside)} filelist path(s) outside the kit source tree {base} (and the bind "
                            f"out / kit dir): {outside[:5]}")
        src_moved = kit_src_moved_rows(src_moved, fl)
        if src_moved:
            ndiff = sum(1 for r in src_moved if r["same_bytes"] is False)
            print(f"kit-rtl {tn}: {len(src_moved)} bind source(s) of another source tree taken from the kit tree {base} "
                  f"({ndiff} with different bytes)", file=sys.stderr)
    (kd / "kit_rtl.f").write_text("\n".join(str(x) for x in fl) + "\n")
    tree_mix = kit_tree_mix(tn, kd)
    # simulation view of the same kit: the hard macros' behavioural models instead of their black boxes
    bbs = {str(Path(m["bb"])): m["model"] for m in macros.values() if m.get("bb") and m.get("model")}
    (kd / "kit_rtl_sim.f").write_text("\n".join(bbs.get(str(x), str(x)) for x in fl) + "\n")
    man = dict(schema="opentallas.die_plan.kit_rtl.v1", plan_type=tn, plan_module=mod, bound_type=key, bound_module=bmod,
               asbuilt_manifest=str(Path(a.asbuilt).resolve()) if a.asbuilt else None,
               variants=variants, bind_out=str(out), src_tree=str(base) if src_tree else None, instances=sorted(pinst), params=pset, taps=taps, spare_out_bits=spare, spare_ft_passthrough=spare_pass, spare_ft_landed=spare_landed, narrow_buses=narrow,
               **({"dead_inputs": dead_doc} if dead_doc else {}),
               plan_buses_unbound=missing, **(dict(unbound_input_buses=unbound_inputs) if unbound_inputs else {}),
               bound_only_pins=extra, defines=kit_defines, files=[str(x) for x in fl],
               **({"type_defines": list(t["verilog_defines"])} if t.get("verilog_defines") else {}),
               packages=[str(x) for x in pkgs], sim_files="kit_rtl_sim.f", package_inlined=inlined, include_inlined=incl, module_dedup=deduped,
               hard_macros=dict(sorted(macros.items())), unindexed_sources=dict(sorted(widened.items())), native_station_geometry=native_geometry,
               hbm_spb_native_geometry=spb_geometry,
               **({"bound_reset": dict(file="bound_reset.json", tree_sha256=bound_reset_source["tree_sha256"],
                                        source=bound_reset_source["authority"])} if bound_reset else {}),
               **({"native_glue": native_glue} if native_glue else {}),
               **({"library_profile": lib_profile, "library_profile_selected": lib_selected} if lib_profile else {}),
               tree_mix=tree_mix,
               **({"src_rebased_foreign": src_moved} if src_moved else {}),
               hard_macros_note="memory macros reached by the bound module: black box (_bb.v) in kit_rtl.f, lef + libs here; "
                                "the plan type must place them (contents[]/hard_cores[] with lef/lib/origin_um, gen_phys "
                                "type_macros); kit_rtl_sim.f carries the behavioural models")
    import bound_r8_straps as _BRS          # FLOW-PROC-A 11-21: kit-local bind sidecars (bind_out may exist on one host only)
    man["bind_sidecars"] = _BRS.stage_asbuilt_leaf(a.asbuilt, kd, _BRS.stage_kit_sidecars(
        out, kd, newer_than=bind_stream.newer_than_context(out) if stream_rep is not None else None))
    if stream_rep is not None:
        man["bind_stream"] = dict(stream_rep["stream_records"], note="BIND-STREAM-LAUNCH: kit made from a final per-type stream "
                                  "record while the die bind ran (bind_report.json / global audits not yet written)")
    if component_report is not None:
        man.update(component_proof=str(Path(a.component_proof).resolve()), component_report=component_report,
                   source_scope="LOCAL_COMPONENT", source_preparation_only=True,
                   global_bind=component_report["global_bind"])
    if source_postcheck:
        source_receipt = Path(source_postcheck).resolve()
        man["source_postcheck"] = {"path": str(source_receipt),
                                   "sha256": source_postcheck_sha,
                                   "original_bind_result": "FAIL"}
    import svc_arrival_check as SAC         # TORN-WORD-SCOPED 12-25: a trial bind's marker travels with the kit RTL (gen_phys marks the kit)
    _dnc = SAC.bind_do_not_count(out)
    if _dnc:
        man["do_not_count"] = _dnc
        print(f"bind: kit-rtl {tn}: DO_NOT_COUNT ({_dnc.get('flag')}): {len(_dnc.get('findings') or [])} finding(s)", flush=True)
    for _oc in add_open_content_mark(man, files):
        print(f"bind: kit-rtl {tn}: DO_NOT_COUNT {_oc}", flush=True)
    import pair_programme_pending           # KV-HUB-HGI 12-26: the open link image travels with the kit RTL; without a mark gen_phys marks the kit as not signable
    try:
        _ppm = pair_programme_pending.kit_mark(out, key, btxt)
    except ValueError as exc:               # COORD 12-26: never stops a kit from building
        _ppm = {}
        print(f"bind: kit-rtl {tn}: PAIR_PROGRAMME WARNING the kit cannot be signed: {exc}", flush=True)
    if _ppm:
        man["pair_programme"] = _ppm
        print(f"bind: kit-rtl {tn}: PAIR_PROGRAMME {_ppm}", flush=True)
    (kd / "kit_rtl.json").write_text(json.dumps(man, indent=1))
    # Physical provider specialization follows the declared plan in normal bind
    # mode, including unattended kit-wave source updates. Functional bind stays unchanged.
    import specialize_serdes_phy
    try:
        specialize_serdes_phy.specialize_plan(kd, t, base)
    except (ValueError, OSError, KeyError) as exc:
        raise BindError(f"kit-rtl physical PHY {tn}: {exc}") from exc
    print(json.dumps(dict(kit=str(kd), module=mod, bound=bmod, variants=len(variants), files=len(fl),
                          spare_out=sum(x["bits"] for x in spare), narrow=len(narrow), unbound=len(missing),
                          bound_only=[x["port"] for x in extra])))
    return 0


def lane_pad(L):
    """the latency table's pad on a plan lane: table cycles - (2 boundary flops + ft stations + source stations
    realised natively or by the source kit + receiver core/soft cycles + clock landing), when positive"""
    if L.get("spine") or not L.get("lane") or "cycles" not in L:
        return 0
    return max(0, int(L["cycles"]) - 2 - sum(h["stations"] for h in L.get("ft", [])) - int(L.get("internal_source_cycles", 0))
               - int(L.get("internal_kit_source_cycles", 0)) - int(L.get("internal_kit_dest_core_cycles", 0))
               - int(L.get("internal_source_ring_cycles", 0))
               - int(L.get("internal_dest_soft_cycles", 0)) - int(L.get("clock_landing_cycles", 0)))


def bound_lane_depth(lane):
    """Register stages carried by a packed lane, including fixed hardware."""
    if lane.get("spine"):
        return lane["cycles"]
    return 2 + sum(h["stations"] for h in lane["ft"]) + lane_pad(lane) + sum(
        int(lane.get(k, 0)) for k in ("internal_source_cycles", "internal_kit_source_cycles", "internal_source_ring_cycles",
                                    "internal_kit_dest_core_cycles", "internal_dest_soft_cycles",
                                    "clock_landing_cycles"))


def _reset_latency_meta(out, wavefront):
    """-> {"reset": ...} for bind_latency.json.  The wavefront reset plan is written to OUT/bind_reset.json by the
    RTL generation step; a bind that fails closed before that step (e.g. an empty as-built map) has no such file, and
    the latency report must record that instead of crashing on the error path (DIE-HBM-6b strict bind, 290 errors)."""
    if not wavefront:
        return {}
    f = Path(out) / "bind_reset.json"
    if not f.exists():
        return {"reset": {"missing": "bind_reset.json not written: RTL generation did not run (see bind errors)"}}
    return {"reset": json.loads(f.read_text())}


def _desc_json(B, d, ci_part=None):
    k = d[0]
    if k == "int":
        return ["pin", f"{B.F.cells[d[1]].path}.{d[2]}[{d[3]}]", d[4], B.G.kind[d[1]] == "glue"]
    if k == "x":
        st = B.bitcyc[(d[1], d[6], d[2], d[3], d[4])] + (d[7] if len(d) > 7 else 0)
        # a registered-pin hard end (reg_hard): its boundary stage is the macro's own pin register, inside the leaf,
        # so the transport trace (bind_verify) sees one ot_dp_st less per such end
        rh = getattr(B, "_reg_hard", None) or {}
        st -= (d[1] in rh) + (d[6] in rh)
        return ["pin", f"{B.F.cells[d[2]].path}.{d[3]}[{d[4]}]", st, B.G.kind[d[2]] == "glue"]
    if k in ("or", "and"):
        return [k, sorted(_desc_json(B, x)[1] for x in d[1] if x[0] in ("int", "x"))]
    if k == "plan":
        return ["plan", _plan_expect(B, ci_part, d[1])]
    return [k] + list(d[1:2])


def _plan_expect(B, p, a):
    """the bound driver a plan-driven leaf input must see: a plan cell / leaf of its own partition (None: a bus or a
    net -- any live driver, the plan's own chain connectivity)"""
    if a[0] == "cell":
        return f"{sv_id(p)}.u_{a[1]}.{a[2]}[{a[3]}]"
    if a[0] == "leaf":
        ci = {B.rel_of(c): c for c in B.members[p]}.get(a[1])
        return f"{B.F.cells[ci].path}.{a[2]}[{a[3]}]" if ci is not None else "?"
    return None


def _read_bind_seed(a):
    try:
        return json.loads((Path(a.out) / "provenance_bind.json").read_text())["provenance"]["plan"]
    except (OSError, ValueError, KeyError, TypeError):
        return None


def _prev_bind_plan(a):
    """REMAP-BASE-1122: the plan of OUT/provenance_bind.json (a seeded / re-used out dir), else None (plan_gate_pre then falls back to
    <plan dir>/bind_of_record/provenance_bind.json itself)"""
    try:
        import plan_gate_pre as _G
        croot, _how, cerr = _G.chain_remap_base(a.plan)
        if croot or cerr:                # REMAP-BASE-CHAIN-1216: a plan with a receipt chain: G.check applies the documented order itself
            return None                  # (flag / env, then the verified chain root) and fails closed on a broken chain
    except Exception:  # noqa: BLE001 - the checker resolves (and fails closed on) a broken chain itself
        pass
    try:
        prev = a._pre_bind_seed if hasattr(a, "_pre_bind_seed") else _read_bind_seed(a)
        # A retry can seed itself. Let PRE resolve the configured base in that case.
        if prev and Path(prev).is_file():
            old, current = Path(prev), Path(a.plan)
            if old.resolve() == current.resolve():
                return None
            # remap_base also rejects a copy at a different path as the plan itself.
            if old.stat().st_size == current.stat().st_size and old.read_bytes() == current.read_bytes():
                return None
            return prev
    except (OSError, ValueError, TypeError):
        pass
    return None


def _landremap_prev(a, G):
    """LANDREMAP-1122: findings of plan_gate_pre.check_landremap(a.plan, PREV) where PREV is the plan of OUT/provenance_bind.json
    (a seeded / re-used out dir), else of <plan dir>/bind_of_record/provenance_bind.json (a fresh out dir in a tree that carries
    its previous bind of record), when PREV still exists and differs from a.plan; [] otherwise."""
    prev = None
    croot, _chow, cerr = G.chain_remap_base(a.plan) if hasattr(G, "chain_remap_base") else (None, "", None)
    if cerr:
        return [f"FAIL REMAP-BASE-CHAIN {a.plan}: {cerr}"]
    for f in (() if croot else (Path(a.out) / "provenance_bind.json", Path(a.plan).parent / "bind_of_record" / "provenance_bind.json")):
        try:
            prev = json.loads(f.read_text())["provenance"]["plan"]
            break
        except (OSError, ValueError, KeyError, TypeError):
            continue
    prev = croot or prev
    if not prev:
        return []
    try:
        if not prev or not Path(prev).is_file() or Path(prev).resolve() == Path(a.plan).resolve() \
                or Path(prev).read_bytes() == Path(a.plan).read_bytes():
            return []
        return G.check_landremap(a.plan, prev) + (G.check_istcyc(a.plan, prev) if hasattr(G, "check_istcyc") else [])
    except (OSError, ValueError) as e:
        return [f"WARN LANDREMAP previous-bind baseline {prev} unreadable: {e}"]


def _bind_release(a):
    """BIND-RELEASE 12-25 (bind_release.py): a released plan is bound on exactly the released files -> rc"""
    import bind_release as _BR
    try:
        die = (json.loads(Path(a.plan).read_text()).get("die") or {}).get("name")
    except (OSError, ValueError, AttributeError):
        die = None                                       # a plan that can't be read has its own message
    trial, named = getattr(a, "trial", False) or _BR.is_trial(), getattr(a, "release_sha", None) or os.environ.get("OT_BIND_RELEASE_SHA")
    stop, note = _BR.file_findings(E.REPO, a.plan, a.asbuilt, die, trial, named)
    if _BR.strict(a.plan):
        for var, bad in (("OT_PLAN_GATE_PRE", "off"), ("OT_TREE_PRECHECK", "off")):
            if os.environ.get(var) == bad:
                stop.append(f"PRECHECK-NOT-RUN all of it: {var}=off is not allowed for a released plan")
    _row_stop, _row_note = _BR.collector_findings(E.REPO, a.plan, a.asbuilt, die, only_types_requested(), trial)
    stop, note = stop + _row_stop, note + _row_note
    for x in note:
        print(f"bind: LIST {x}", flush=True)
    _BR.record(a.out, a.plan, named, stop, note, trial)
    return _release_stop(a, stop)


def _release_stop(a, stop):
    for x in stop:
        print(f"bind: STOP {x}", flush=True)
    if not stop:
        return 0
    try:
        Path(a.out).mkdir(parents=True, exist_ok=True)
        (Path(a.out) / "BIND_RELEASE_REFUSED.txt").write_text("\n".join(stop) + "\n")
    except OSError:
        pass
    print(f"bind: REFUSED by the release check ({len(stop)} finding(s); OT_PLAN_GATE_PRE=warn does not lift it; bind_release.py says what the file beside the plan holds)")
    return 2


def _tree_precheck(a):
    """PRE-SCHEMA-KEYS 11-24 (S81-ALLFIX-INT 09:34, COORD 10:5x: three S81 forks died at elab on a stale schema.py / missing source
    folders, found hours in).  tree_precheck.py runs FIRST, before the elab, in seconds: plan keys vs the gate tree AND this launch rt
    schema.py, every as-built / bind.f path and *_sources/ folder in the tree, the fork vs its source's current seal.  Report only
    except PRE-INPUT-STOP-1124 (a missing input path refuses before the elab, unless OT_PLAN_GATE_PRE=warn/off):
    lines print as `bind: TREE-PRECHECK ...` and go to OUT/tree_precheck.json; the bind never stops on them.  OT_TREE_PRECHECK=off skips."""
    if os.environ.get("OT_TREE_PRECHECK", "on") == "off" or ("PYTEST_CURRENT_TEST" in os.environ and os.environ.get("OT_TREE_PRECHECK") != "on"):
        return 0
    try:
        import tree_precheck as _TP
        lines = _TP.findings(str(E.REPO), a.plan, asbuilt=a.asbuilt, out=a.out, rt=str(Path(__file__).resolve().parents[2]))
    except Exception as e:  # noqa: BLE001 - report only
        print(f"bind: TREE-PRECHECK not run: {type(e).__name__}: {str(e)[:200]}")
        import bind_release as _BR
        return _release_stop(a, [f"PRECHECK-NOT-RUN TREE-PRECHECK: {type(e).__name__}: {str(e)[:200]}"]) if _BR.strict(a.plan) else 0
    try:
        import plan_gate_pre as _G
        raw = _G._load(a.plan)
        types = raw.get("partition_types") or {}
        scope = only_types_select(types, types)
        lines += _G.check_bind_assets(raw, E.REPO, a.plan, scope)
    except (OSError, ValueError, AttributeError, TypeError, BindError):
        pass  # Existing schema and bind scope checks diagnose malformed input.
    for x in lines:
        print(f"bind: TREE-PRECHECK {x}", flush=True)
    try:                       # PRE-INPUT-STOP-1124: a missing input stops the bind before its elab (hours), unless PRE is warn / off
        import plan_gate_pre as _G
        stop = _G.input_stop(lines)
    except (ImportError, AttributeError):
        stop = None
    os.environ["OT_TREE_PRECHECK_RAN"] = "1"      # plan_gate_pre (beside the bind) then skips its TREEPRE class
    try:
        Path(a.out).mkdir(parents=True, exist_ok=True)
        (Path(a.out) / "tree_precheck.json").write_text(json.dumps({"tree": str(E.REPO), "plan": a.plan, "findings": lines}, indent=1) + "\n")
    except OSError:
        pass
    if stop and os.environ.get("OT_PLAN_GATE_PRE", "refuse") not in ("warn", "off"):
        print(f"bind: REFUSED before the elab: {stop}", flush=True)
        return 2
    import bind_release as _BR
    if _BR.strict(a.plan):                               # BIND-RELEASE 12-25: on warn too
        return _release_stop(a, _BR.incomplete(a.plan, lines + ([stop] if stop else [])))
    return 0


def _plan_gate_pre(a):
    """PLAN-GATE-PRE-1115 (COORD r213): before a die elab/bind, run tools/die_plan/plan_gate_pre.py on THIS tree (schema keys,
    as-built inputs, tool vintage; rows and station-in-core overlaps only when OT_PLAN_GATE_BASELINE names the adopted plan) and refuse on FAIL, in seconds,
    with a named reason.  OT_PLAN_GATE_PRE=off skips it, =warn prints and continues.  Result stamp out/plan_gate_pre.json lets
    `bind` after `elab` of the same plan and tools skip the repeat. An explicit OT_PLAN_GATE_SKIP=RELAYSINK skips that
    preflight class. It never changes strict bind or EMIT. Returns 0 or the exit code to refuse with."""
    mode = os.environ.get("OT_PLAN_GATE_PRE", "refuse")
    import bind_release as _BR
    strict = _BR.strict(a.plan)                          # BIND-RELEASE 12-25: a class that did not run stops, on warn too
    if mode == "off":
        return 0
    try:
        import plan_gate_pre as G
    except ImportError:
        print("bind: plan_gate_pre.py not in this tree, pre-bind closure check skipped")
        return _release_stop(a, ["PRECHECK-NOT-RUN all of it: plan_gate_pre.py is not in this tree"]) if strict else 0
    base = os.environ.get("OT_PLAN_GATE_BASELINE") or None
    outline_scope = only_types_requested()
    gscope, graw = _gate_scope(a)
    requested = set(re.split(r"[,\s]+", os.environ.get("OT_PLAN_GATE_SKIP", "").upper()))
    skip = () if base else ("ROWS", "GEOM")
    # P-POSTBIND-PROOF-DROP: the candidate's rows proofs (tree-relative, os.pathsep-separated; publish_apply post-bind exports them) reach PRE's ROWS check
    proofs = [x if os.path.isabs(x) else str(Path(E.REPO) / x) for x in os.environ.get("OT_PRE_ROWS_PROOFS", "").split(os.pathsep) if x]
    if "RELAYSINK" in requested:
        skip += ("RELAYSINK",)
        print("bind: plan_gate_pre explicit skip RELAYSINK")
    if os.environ.get("OT_PLAN_GATE_ADVISORY", "off") != "on":
        skip += ("ADVISORY",)            # PRE-REUSE-1125 (F-18): estimator lines (WARN ADV-*, never a FAIL) belong to the standalone PRE
    # GATE-SPEEDUP (OWNER 11-29): the in-bind PRE runs the blocking classes only, so it can also reuse a block-tier PRE record
    skip += tuple(c for c in getattr(getattr(G, "GP", None), "SKIP_IN_BLOCK", ()) if c not in skip)
    vscope = _viewsha_release_scope(a)
    try:
        blob = Path(a.plan).read_bytes() + (Path(a.asbuilt).read_bytes() if a.asbuilt else b"") + str(base).encode()
        if "RELAYSINK" in requested:
            blob += b"\0skip=RELAYSINK"
        for pf in proofs:
            blob += b"\0proof=" + (Path(pf).read_bytes() if Path(pf).is_file() else pf.encode())
        blob += b"\0levels=" + str(getattr(G, "gate_levels_sig", lambda: "-")()).encode()   # PREGAP 11-29: a WARN -> FAIL promotion voids old pass stamps
        if outline_scope:
            blob += b"\0outline_scope=" + ",".join(sorted(outline_scope)).encode()
        if vscope:
            blob += b"\0viewsha_scope=" + ",".join(vscope[0]).encode()
        key = hashlib.sha256(blob).hexdigest()[:16]
    except OSError:
        key = None
    stamp = Path(a.out) / "plan_gate_pre.json"
    note = None
    wkey = _pg_warn_key(a, key, G, mode) if key and mode == "warn" else None
    try:
        st = json.loads(stamp.read_text())
        if strict and st.get("complete") is not True:
            raise ValueError("the first run did not record that every class ran")
        if key and st.get("key") == key and st.get("result", "pass") == "pass" and (gscope is None or "scope" in st):
            _gate_scope_note(a, st.get("scope"))
            return 0
        if wkey and st.get("result") == "warn" and st.get("wkey") == wkey:
            # BIND-SPEED-1124 (KV elab + bind into one OUT each ran the same warn-mode PRE, ~530 s twice, because a FAIL finding
            # wrote no stamp): same plan, as-built, baseline, tools, elab netlist and settings -> print the first run's findings
            for x in st.get("lines", []):
                print(x)
            _gate_scope_note(a, st.get("scope"))
            return 0
    except (OSError, ValueError, AttributeError):
        pass
    printed = []
    rec_fails = []
    # GATE-SCOPE 12-25: the whole plan is always judged; bind_gate_scope then decides per line what stops a bind of some types.
    reuse = None if (strict or vscope) else _pre_record_find(a, base, G, skip, allow_scoped=False)      # a record does not say which classes ran
    if reuse:
        # PRE-REUSE-1125 (FLOW-0930 F-18): a standalone PRE of this exact plan / as-built / baseline ran: take its findings and run
        # only the classes that read this bind's own elab (ELAB_CLASSES), instead of the whole PRE again
        rpath, rec = reuse
        elab = set(getattr(G, "ELAB_CLASSES", ("FIXEDCYC", "ROWSINK", "MODULES", "TOOLSTALE", "RELAYSINK")))
        skip = tuple(sorted(set(skip) | {c for c in getattr(G, "CLASSES", ()) if c not in elab}))
        rec_fails = [x for x in rec.get("fails") or [] if not (len(x.split()) > 1 and x.split()[1].split("-")[0] in elab)]
        x = (f"PRE-REUSE record {rpath} (plan_sha256 {rec['plan_sha256'][:12]}, {rec.get('result')}, {len(rec.get('fails') or [])} FAIL, "
             f"scope {'all' if rec.get('types') is None else len(rec['types'])} types, tools {rec.get('tools')}); in-bind PRE runs only "
             f"{','.join(sorted(elab))} (OT_PLAN_GATE_PRE_REUSE=0: full PRE)")
        print(f"bind: plan_gate_pre {x}")
        printed.append(f"bind: plan_gate_pre {x}")
    try:
        # BIND-SPEED-1118: the elab output of this run (OUT/asbuilt.json) lets the row checks (ROWSINK, MODULES) run here too;
        # a tool older than the live tree is a warning in a bind (an event may pin its tools), a FAIL in bind_fast.py precheck
        import inspect as _insp
        _new = "remap" in _insp.signature(G.check).parameters      # REMAP-BASE-1122: the checker resolves the LANDREMAP / ISTCYC base itself
        _kw = dict(remap=_prev_bind_plan(a)) if _new else {}
        if vscope and "viewsha_types" in _insp.signature(G.check).parameters:
            _kw["viewsha_types"] = vscope[0]
        fs = G.check(E.REPO, a.plan, asbuilt=a.asbuilt, baseline=base, skip=skip, proofs=proofs,
                     elab_dir=_pg_elab_dir(a), ref_tools=os.environ.get("OT_BIND_REF_TOOLS", "auto"),
                     toolstale_level="WARN", abspath_level="warn", **_kw)      # ABSPATH-1122: a bind warns, G0 / compose refuse
    except (OSError, ValueError) as e:
        print(f"bind: plan_gate_pre could not read its inputs: {e}")
        if strict:
            return _release_stop(a, [f"PRECHECK-NOT-RUN all of it: {type(e).__name__}: {e}"])
        return 0 if mode == "warn" else 2
    fs, aside = rec_fails + list(fs), {}
    gaps = _BR.incomplete(a.plan, fs, os.environ.get("OT_PLAN_GATE_SKIP", ""))      # before the split: a class that did not run is a gap on any type
    if gscope is not None:
        import bind_gate_scope as GSC
        fs, aside = gscope.split(fs)
        fs += GSC.listing(aside)
        note = GSC.note(graw, hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(), gscope, aside, a.out, skip)
    if vscope:
        _viewsha_scope_note(a, fs)
    fails = [x for x in fs if x.startswith("FAIL")]
    for x in fs:
        print(f"bind: plan_gate_pre {x}")
        printed.append(f"bind: plan_gate_pre {x}")
    if gaps and strict:
        return _release_stop(a, gaps)
    if gaps:
        print(f"bind: LIST PRECHECK-INCOMPLETE {len(gaps)} finding(s), no stop without a release file: {gaps[0]}")
    if fails and mode != "warn":
        import bind_gate_scope as GSC
        for x in GSC.stop_message(fails, gscope, aside, a.plan):
            print(f"bind: {x}")
        return 2
    if not base and not _new and "LANDREMAP" not in os.environ.get("OT_PLAN_GATE_SKIP", "").upper():
        # LANDREMAP-1122: no adopted baseline named -> compare with the plan the previous bind into this OUT was made from
        lr = _landremap_prev(a, G)
        for x in lr:
            print(f"bind: plan_gate_pre {x}")
            printed.append(f"bind: plan_gate_pre {x}")
        fails +=[x for x in lr if x.startswith("FAIL")]
        if fails and mode != "warn":
            print(f"bind: REFUSED by plan_gate_pre LANDREMAP ({len(fails)} findings; run tools/die_plan/landing_remap.py as printed, "
                  f"or OT_PLAN_GATE_PRE=warn to override)")
            return 2
    if not fails and key:
        try:
            Path(a.out).mkdir(parents=True, exist_ok=True)
            stamp.write_text(json.dumps({"key": key, "result": "pass", "complete": not gaps, "scope": note}) + "\n")
        except OSError:
            pass
    elif fails and wkey:                      # BIND-SPEED-1124: warn mode went on past FAIL findings: keep them for a same-input rerun
        try:
            Path(a.out).mkdir(parents=True, exist_ok=True)
            stamp.write_text(json.dumps({"key": key, "result": "warn", "wkey": wkey, "lines": printed, "complete": not gaps, "scope": note}) + "\n")
        except OSError:
            pass
    _gate_scope_note(a, note)
    return 0


VIEWSHA_SCOPE_NOTE = "plan_gate_viewsha_scope.json"


def _viewsha_release_scope(a):
    """VIEWSHA-SCOPE (COORD 12-30, option C) -> (names, list file) when this is an unscoped bind of a released plan with a non-empty
    <stem>.bind_types.txt beside it, else None (VIEWSHA judges every type)."""
    import bind_release as _BR
    if only_types_requested() or not _BR.strict(a.plan):
        return None
    p = Path(a.plan).with_name(Path(a.plan).stem + ".bind_types.txt")
    if not p.is_file():
        return None
    names = sorted({x.strip() for x in p.read_text().splitlines() if x.strip() and not x.strip().startswith("#")})
    return (names, p) if names else None


def _viewsha_scope_note(a, lines=None):
    """OUT/plan_gate_viewsha_scope.json: the types whose views this bind judged (kit-rtl refuses every other type) and, once the gate
    ran, the out-of-scope lines.  Removed by a bind that judges every type."""
    f = Path(a.out) / VIEWSHA_SCOPE_NOTE
    sc = _viewsha_release_scope(a)
    if sc is None:
        f.unlink(missing_ok=True)
        return
    names, p = sc
    out = [] if lines is None else [x for x in lines if x.startswith("WARN VIEWSHA-OUT-OF-SCOPE ")]
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(dict(plan_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(),
                                 bind_types_sha256=hashlib.sha256(p.read_bytes()).hexdigest(), types=names,
                                 state="pending" if lines is None else "judged",
                                 out_of_scope_count=None if lines is None else len(out), out_of_scope=out), indent=1) + "\n")


def _viewsha_scope_refusal(out, tn, key=None):
    """kit-rtl: -> why type `tn` (kit `key`) may not be exported from this bind OUT, or None.  A split variant <tn>__v<k> holds tn's
    rows, so it follows tn; any other key is judged by its own name.  An unreadable note refuses."""
    key = key or tn
    if key != tn and re.fullmatch(re.escape(tn) + r"__v\d+", key):
        key = tn
    f = Path(out) / VIEWSHA_SCOPE_NOTE
    if not f.exists():
        return None
    try:
        types = json.loads(f.read_text())["types"]
        if not isinstance(types, list):
            raise ValueError("types is not a list")
    except (OSError, ValueError, KeyError, TypeError) as e:
        return f"{f} unreadable ({type(e).__name__}): VIEWSHA scope of this bind unknown"
    if key not in types:
        return f"type {key} is outside the release bind_types of this bind: its core views were not judged (VIEWSHA-OUT-OF-SCOPE, {f.name})"
    return None


def _gate_scope(a):
    """GATE-SCOPE 12-25 -> (bind_gate_scope.Scope, plan) of a bind limited by OT_BIND_ONLY_TYPES / --types, or (None, None): a full bind, or a plan
    whose neighbours cannot be worked out.  Both judge every finding."""
    if not only_types_requested():
        return None, None
    try:
        import bind_gate_scope as GSC
        raw = json.loads(Path(a.plan).read_text())
        names = raw["partition_types"]
        return GSC.Scope(raw, only_types_select({p["type"]: 1 for p in raw["partitions"]}, names)), raw
    except (ImportError, OSError, ValueError, KeyError, TypeError, IndexError, AttributeError, BindError) as e:
        print(f"bind: plan_gate_pre judges every type: neighbours of the bound types not known ({type(e).__name__}: {str(e)[:160]})")
        return None, None


def _gate_scope_note(a, doc):
    """OUT/plan_gate_scope.json: what this bind's gate left unjudged; removed by a bind that judged everything.  Not writable = the gate stops."""
    try:
        import bind_gate_scope as GSC
    except ImportError:
        return
    GSC.write_note(a.out, doc)


def _pre_record_find(a, base, G, skip=(), env=None, *, allow_scoped=True):
    """PRE-REUSE-1125 (FLOW-0930 F-18): -> (path, record) of a plan_gate_pre PRE record this bind may reuse, or None.  Candidates:
    $OT_PLAN_GATE_PRE_RECORD (comma list of record / --json files), then the record store (G.record_store()/<plan sha 16>, newest
    first).  Reused only when its plan, as-built and baseline sha256 equal this bind's, it skipped no class the bind would run
    (ADVISORY aside), it is not UNCHECKED, and its scope (if any) covers every OT_BIND_ONLY_TYPES / --types name of this bind
    (a full bind needs an unscoped record). A caller judging whole-plan classes can reject scoped records explicitly.
    $OT_PLAN_GATE_PRE_REUSE=0 turns reuse off."""
    env = os.environ if env is None else env
    if env.get("OT_PLAN_GATE_PRE_REUSE", "1") == "0":
        return None

    def sha(p):
        if not p:
            return None
        try:
            return hashlib.sha256(Path(p).read_bytes()).hexdigest()
        except OSError:
            return "unreadable"
    psha = sha(a.plan)
    if not psha or psha == "unreadable":
        return None
    want = {"plan_sha256": psha, "asbuilt_sha256": sha(getattr(a, "asbuilt", None)), "baseline_sha256": sha(base)}
    cands = [Path(x) for x in env.get("OT_PLAN_GATE_PRE_RECORD", "").split(",") if x.strip()]
    store = getattr(G, "record_store", None)
    if store:
        try:
            d = Path(store()) / psha[:16]
            cands += sorted(d.glob("*.json"), key=lambda q: q.stat().st_mtime, reverse=True) if d.is_dir() else []
        except OSError:
            pass
    req = only_types_requested()
    mine = {s.upper() for s in skip} | {"ADVISORY"}
    matches = []
    for c in cands:
        try:
            rec = json.loads(Path(c).read_text())
        except (OSError, ValueError):
            continue
        rec = rec.get("pre_record", rec) if isinstance(rec, dict) else None
        if not isinstance(rec, dict) or rec.get("record") != "PRE-RECORD-1125":
            continue
        if any(rec.get(k) != v for k, v in want.items()):
            continue
        if hasattr(G, "record_complete") and not G.record_complete(rec):
            continue                                     # PRE-STOP-PASS 12-25: stopped at a missing input, or no list of the classes that ran
        if hasattr(G, "gate_levels_sig") and rec.get("levels") != G.gate_levels_sig():
            continue                                     # PREGAP 11-29: made under other class levels (a WARN -> FAIL promotion)
        if not set(rec.get("skip") or ()) <= mine or any(x.split()[1].endswith("-UNCHECKED") for x in rec.get("fails") or [] if len(x.split()) > 1):
            continue
        if rec.get("types") is not None and (not allow_scoped or req is None or not req <= set(rec["types"])):
            continue
        matches.append((Path(c), rec))
    # R26 C5: of several records of exactly these inputs the one with the most failures stands, never simply the newest
    return max(matches, key=lambda m: len(m[1].get("fails") or [])) if matches else None


def _pg_warn_key(a, key, G, mode):
    """BIND-SPEED-1124: what a warn-mode PRE result depends on beyond the plan / as-built / baseline key: plan_gate_pre.py and
    bind.py bytes, the LANDREMAP base (OUT/provenance_bind.json plan), the elab netlist it reads (OUT/asbuilt.json size + mtime,
    and whether row checks run) and every OT_PLAN_GATE* / OT_PRE* / OT_BIND_REF_TOOLS setting.  -> digest, or None (PRE runs)."""
    try:
        h = hashlib.sha256(key.encode())
        for f in (getattr(G, "__file__", None), __file__):
            h.update(Path(f).read_bytes() if f else b"-")
        ab = Path(a.out) / "asbuilt.json"
        h.update(repr((_prev_bind_plan(a), mode, _pg_elab_dir(a) is None,
                       (ab.stat().st_size, ab.stat().st_mtime_ns) if ab.is_file() else None)).encode())
        h.update(json.dumps(sorted((k, v) for k, v in os.environ.items()
                                   if k.startswith(("OT_PLAN_GATE", "OT_PRE", "OT_BIND_REF_TOOLS")))).encode())
        return h.hexdigest()[:24]
    except (OSError, TypeError):
        return None


_PG_CHILD = {}
_PG_ELAB_DONE = [False]   # PRE-ORDER-1123: True once THIS process finished its own elab (a forked gate child inherits it)


def _pg_elab_dir(a):
    """PRE-ELAB-RACE-1122 / PRE-ORDER-1123 (TAP-GRID-R5 / KV-PLAN-R6 D29: 337-345 RELAYSINK "is no leaf of the elaborated die" on types the
    rows never touch; standalone PRE on the same plan 0 findings; COORD 11-23: order PRE in the chain, not by env).  The row checks
    (RELAYSINK, ROWSINK, MODULES) read OUT/asbuilt.json.  The gate now starts only after that file is final: `elab` / `all` start it when
    their own elab returned, `bind` (reads, never writes, the elab) starts it at once.  A gate run in an elab / all call before its elab
    finished (none in main()) gets None: the row checks are skipped rather than read a half-written or previous-run elab."""
    if getattr(a, "cmd", None) in ("elab", "all") and not _PG_ELAB_DONE[0]:
        return None
    return a.out


def _gate_scope_pending(a):
    """before the gate starts beside the bind: a kit made while it runs must not look fully judged"""
    if getattr(a, "out", None) and getattr(a, "plan", None):
        _viewsha_scope_note(a)
    if os.environ.get("OT_PLAN_GATE_PRE") == "off" or not getattr(a, "out", None):
        return
    import bind_gate_scope as GSC
    scope, raw = _gate_scope(a)
    _gate_scope_note(a, None if scope is None else GSC.note(raw, hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(), scope, {}, a.out, state="pending"))


def _pg_run(a):
    """start the gate beside what follows (PLAN-GATE-BESIDE-1122), or run it now (OT_PLAN_GATE_PRE_SERIAL=1 / off / fork failed) -> rc"""
    if "PYTEST_CURRENT_TEST" in os.environ:   # tests call main() on toy plans
        return 0
    import svc_arrival_check as SAC
    SAC.note_gate_mode(a.out, a.plan, a.cmd, os.environ.get("OT_PLAN_GATE_PRE", "refuse"))        # before the gate starts: a kit may be made beside the bind
    _gate_scope_pending(a)
    if os.environ.get("OT_PLAN_GATE_PRE_SERIAL") == "1" or os.environ.get("OT_PLAN_GATE_PRE") == "off" or not _plan_gate_pre_start(a):
        return _plan_gate_pre(a)
    return 0


def _plan_gate_pre_start(a):
    """PLAN-GATE-BESIDE-1122 (FABLE-FLOW-0600 G1, COORD: the pre-gate ran before the bind, a serial wait on every bind chain): the gate runs in a
    forked child BESIDE the elab / bind, its lines go to OUT/plan_gate_pre.log, and main() joins it before it returns; a refusing gate turns the
    bind's rc into the gate's (2) and writes OUT/PLAN_GATE_PRE_REFUSED.txt next to the outputs.  OT_PLAN_GATE_PRE_SERIAL=1 = the old order.
    -> True when the child started."""
    try:
        Path(a.out).mkdir(parents=True, exist_ok=True)
        log = Path(a.out) / "plan_gate_pre.log"
        # The parent can replace provenance_bind.json before the child runs.
        # Snapshot even an absent seed so a late reader cannot select this bind.
        seed = _read_bind_seed(a)
        sys.stdout.flush()
        sys.stderr.flush()
        pid = os.fork()
    except OSError as e:
        print(f"bind: plan_gate_pre could not run beside the bind ({e}); running it first")
        return False
    if pid == 0:                                         # child: the gate only, then exit without the parent's cleanups
        rc = 2
        try:
            f = open(log, "w")
            os.dup2(f.fileno(), 1)
            os.dup2(f.fileno(), 2)
            sys.stdout = sys.stderr = f                  # a wrapped stdout (pytest capture, a pipe wrapper) writes to the log too
            a._pre_bind_seed = seed
            rc = _plan_gate_pre(a)
        except BaseException as e:                       # noqa: BLE001 -- any crash is a gate that could not judge
            try:
                print(f"bind: plan_gate_pre crashed: {type(e).__name__}: {e}", flush=True)
            except BaseException:                        # noqa: BLE001
                pass
            import bind_release
            rc = 0 if os.environ.get("OT_PLAN_GATE_PRE") == "warn" and not bind_release.strict(a.plan) else 2
        finally:
            try:
                sys.stdout.flush()
            except BaseException:                        # noqa: BLE001 -- the child never returns into the parent's code
                pass
            os._exit(int(rc or 0) & 0xFF)
    _PG_CHILD.update(pid=pid, out=a.out, log=str(log))
    print(f"bind: plan_gate_pre running beside the bind (pid {pid}, log {log})")
    return True


def _plan_gate_pre_join(rc):
    pid = _PG_CHILD.pop("pid", None)
    if not pid:
        return rc
    try:
        _, status = os.waitpid(pid, 0)
        grc = os.waitstatus_to_exitcode(status)
    except ChildProcessError:
        grc = 2
    try:
        for ln in Path(_PG_CHILD["log"]).read_text(errors="replace").splitlines():
            print(ln)
    except OSError:
        pass
    if grc:
        print(f"bind: plan_gate_pre (beside the bind) refused rc {grc}; the outputs in {_PG_CHILD['out']} are NOT a valid bind")
        try:
            (Path(_PG_CHILD["out"]) / "PLAN_GATE_PRE_REFUSED.txt").write_text(f"plan_gate_pre rc {grc}; see plan_gate_pre.log\n")
        except OSError:
            pass
        return grc if not rc else rc
    try:
        (Path(_PG_CHILD["out"]) / "PLAN_GATE_PRE_REFUSED.txt").unlink()   # a pass clears an old refusal of this OUT
    except OSError:
        pass
    return rc


def _descendants(pid):
    """the live processes below pid, from /proc (the gate child's own pool workers)"""
    out = []
    try:
        kids = [int(x) for t in Path(f"/proc/{pid}/task").iterdir() for x in (t / "children").read_text().split()]
    except (OSError, ValueError):
        return out
    for k in kids:
        out += [k] + _descendants(k)
    return out


def _plan_gate_pre_stop():
    """BIND-EARLY-STOP 12-25 (SVC-RTL: "no asbuilt.json" in the first minute, seen up to 3 h later in three binds): the bind has stopped with an error, so there are no
    outputs for the gate to judge.  A gate that has finished is reported as usual; one that still runs is ended with its workers instead of being waited for"""
    import signal
    import time
    sys.stdout.flush()
    sys.stderr.flush()
    pid = _PG_CHILD.get("pid")
    if not pid:
        return
    try:
        if os.waitid(os.P_PID, pid, os.WEXITED | os.WNOHANG | os.WNOWAIT) is not None:
            _plan_gate_pre_join(1)
            return
    except ChildProcessError:
        _PG_CHILD.pop("pid", None)
        return
    _PG_CHILD.pop("pid", None)
    def started(p):
        """start time of a live process: a pid that was used again is not ours"""
        try:
            f = Path(f"/proc/{p}/stat").read_text().rsplit(")", 1)[1].split()
        except (OSError, IndexError):
            return None
        return None if f[0] in "ZX" else f[19]

    def send(sig):
        for p, t in procs.items():
            if started(p) == t:
                try:
                    os.kill(p, sig)
                except OSError:
                    pass
    procs = {p: t for p in [pid] + _descendants(pid) if (t := started(p)) is not None}
    send(signal.SIGTERM)
    end = time.time() + 5
    while time.time() < end and any(started(p) == t for p, t in procs.items()):
        time.sleep(0.05)
    send(signal.SIGKILL)                                 # SIGTERM can be blocked or ignored from the caller on (nohup-like wrappers, unshare --kill-child)
    os.waitpid(pid, 0)
    print(f"bind: plan_gate_pre was still running and is ended, the bind stopped first (log so far: {_PG_CHILD.get('log')})", flush=True)


def main(argv=None):
    try:
        return _plan_gate_pre_join(_main(argv))
    except BaseException as e:
        if isinstance(e, SystemExit) and e.code in (0, None):
            _plan_gate_pre_join(1)
        else:
            print(f"bind: STOPPED {type(e).__name__}: {e}", flush=True)
            _plan_gate_pre_stop()
        raise


def _main(argv=None):
    _PG_ELAB_DONE[0] = False
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    k = sub.add_parser("kit-rtl", help="G3 kit RTL: bound partition module inside the plan wrapper + filelist")
    k.add_argument("plan")
    k.add_argument("--out", required=True, help="the bind output directory")
    k.add_argument("--type", required=True, help="the plan partition type; NOT gated by ft_leg_gate (only bind/all via --types are)")
    k.add_argument("--variant", help="a bound type variant (T__vN) when the type split")
    k.add_argument("--kit", help="output directory (default OUT/kit_rtl/TYPE)")
    k.add_argument("--instance", help="the bound instance whose parameters the kit takes (types whose instances differ)")
    k.add_argument("--asbuilt")
    k.add_argument("--svc-lane-abi", default=os.environ.get("OT_SVC_LANE_ABI"),
                   help="approved ordered S81 SVC lane ABI for independently reused kit inputs")
    local_proof = k.add_mutually_exclusive_group()
    local_proof.add_argument("--component-proof", help="verified read-only LOCAL source report; never a global bind PASS")
    local_proof.add_argument("--source-postcheck", help="verified correction of the sole late source-root error of a retained scoped native bind")
    k.add_argument("--src-tree", help="the kit's own source tree (src_rel2 copy): every kit source resolves against it, not the "
                                      "plan's baked asbuilt.base; the filelist must lie inside it (env OT_KIT_SRC_TREE)")
    k.add_argument("--library-profile", help="explicit hash-pinned candidate library (kit_library_profile.v1): replaces "
                                             "captured sources in the kit closure; the captured bind stays unchanged")
    c = sub.add_parser("component-proof", help="read-only local source/port/reset checks; preserve global bind failure")
    c.add_argument("plan", help="original full reference context recorded by the native producer")
    c.add_argument("--out", required=True, help="original bind output (read-only)")
    c.add_argument("--type", required=True)
    c.add_argument("--instance", required=True)
    c.add_argument("--prepared-plan", required=True)
    c.add_argument("--bind-context")
    c.add_argument("--asbuilt")
    c.add_argument("--receipt", required=True, help="new local report outside the original bind directory")
    for n in ("elab", "bind", "verify", "all", "portbind", "r8-prepass"):
        s = sub.add_parser(n)
        s.add_argument("plan")
        s.add_argument("--out", required=True)
        s.add_argument("--r8-out", help="r8-prepass: where to write the derived land_r8 table (default OUT/r8_derived.json)")
        s.add_argument("--mem", type=int, default=32)
        s.add_argument("--strict", action="store_true")
        s.add_argument("--r8-keep-going", action="store_true",
                       help="strict bind: do not stop after the head on R8_STALE / R8_UNCOVERED / R8_TABLE (R8-FAIL-FAST)")
        s.add_argument("--all-gaps", action="store_true",
                       help="report every EMIT plan/source gap (core reset leaf, parent ID, glue) in one run instead of "
                            "stopping at the first; no new checks; the bound top is not emitted while gaps remain")
        s.add_argument("--asbuilt", help="as-built binding section in its own file (overrides the plan's `asbuilt`)")
        s.add_argument("--parent-plan-sha256", help="T11: sha256 of the base plan this view was bound from; stamped into bind_report.json as parent_plan_sha256")
        s.add_argument("--expect-parent-sha256", help="T11: the parent the view must have (>= 12 hex); a different or unknown parent stops the bind (rc 2) with a bind_report.json error")
        s.add_argument("--types", help="ft_leg_gate target: these types fail the bind on an ft leg > OT_FT_LEG_MAX_UM (405 um); kit-rtl --type is intentionally not gated. "
                                       "PROBE-ONLY-1123: emit only these bound types (comma list, fnmatch; = env OT_BIND_ONLY_TYPES); "
                                       "no bound top, OUT/BIND_PROBE_ONLY.json marks the OUT a probe")
        s.add_argument("--allow-src-root", action="append", default=[], metavar="PATH",
                       help="strict bind: also allow bind.f paths under PATH (a legitimate external source root; "
                            "recorded in bind_report strict_src; plan key asbuilt.external_roots is the durable form)")
        s.add_argument("--allow-external-paths", action="store_true",
                       help="diagnostic only: do not fail on absolute / out-of-repository paths in an in-repo manifest")
        if n == "bind":
            s.add_argument("--allow-torn-words", metavar="FILE",
                           help="s81: do not stop the bind on the torn svc words / misaligned svc nodes named in FILE (svc_arrival_check.torn_word_list: "
                                "one exact word per line; any other one still stops); recorded in "
                                "bind_report svc_arrival.override + bind_svc_arrival.json (env OT_ALLOW_TORN_WORDS=FILE)")
            s.add_argument("--release-sha", metavar="SHA256",
                           help="sha256 of the plan's release file as named at the release (env OT_BIND_RELEASE_SHA); see bind_release.py")
            s.add_argument("--trial", action="store_true",
                           help="a DO_NOT_COUNT bind (env OT_BIND_TRIAL=1), marked in OUT and in its kits: stale landing pads do not stop it "
                                "(DO_NOT_COUNT_STALE_PADS.json); s81: nor does a torn word of its own slices in a scoped svc bind (DO_NOT_COUNT_TORN_WORDS.json)")
            s.add_argument("--omit-sink-sidecar", action="store_true",
                           help="strict scoped placement only: omit whole-die bind_sinks.json; "
                                "omit this flag for verify, type_split or transport consumers")
    a = ap.parse_args(argv)
    if getattr(a, "omit_sink_sidecar", False):
        if not a.strict or not a.types or not a.types.strip(" ,\t\n"):
            ap.error("--omit-sink-sidecar requires bind --strict --types")
        if os.environ.get("OT_DIE_SIGNOFF_RECORD"):
            ap.error("--omit-sink-sidecar cannot be used with OT_DIE_SIGNOFF_RECORD")
        out = Path(a.out)
        sinks = out / "bind_sinks.json"
        if sinks.exists() or sinks.is_symlink() or any((out / "rtl").glob("*_bound_top.sv")):
            ap.error("--omit-sink-sidecar requires an OUT without a previous sink sidecar or die top")
    # KW-FIX-45 11-12 (COORD): a plan's sibling files (cores, cells, census, die_io.json, macro_pins, sink_bins, r8) resolve
    # relative to the plan folder; links into other lanes' trees made binds depend on foreign files.  OT_BIND_PLAN_PACKAGE:
    # require = refuse, warn (default) = one warning line, off.  Package a plan with tools/die_plan/plan_package.py.
    if getattr(a, "plan", None) and a.cmd in ("elab", "bind", "verify", "all", "portbind", "kit-rtl", "r8-prepass"):
        try:
            import plan_package as _PP
            _ok, _msg = _PP.gate(a.plan)
        except (OSError, ValueError, ImportError):
            _ok, _msg = True, ""
        if _msg:
            print(f"bind: PLAN-PACKAGE {'WARNING' if _ok else 'ERROR'} {_msg}")
        if not _ok:
            return 2
    if getattr(a, "types", None):
        os.environ["OT_BIND_ONLY_TYPES"] = a.types
    if a.cmd in ("elab", "bind", "all") and getattr(a, "plan", None):
        if "PYTEST_CURRENT_TEST" not in os.environ or os.environ.get("OT_TEST_BIND_RELEASE") == "1":
            _rc = _bind_release(a)
            if _rc:
                return _rc
        _rc = _tree_precheck(a)    # PRE-SCHEMA-KEYS 11-24: SCHEMA-KEYS / TREE-SOURCES / TREE-FRESH before the elab
        if _rc:
            return _rc
    _AB_OVERRIDE["path"] = a.asbuilt
    try:                                   # P-FALSE-GREEN-1126: the plan file every bind JSON of this run names
        _pp = Path(a.plan).resolve()
        _GATE_PLAN.update(sha256=hashlib.sha256(_pp.read_bytes()).hexdigest(), plan=str(_pp))
    except (AttributeError, OSError, TypeError):
        pass
    if getattr(a, "parent_plan_sha256", None):
        _GATE_PLAN["parent"] = a.parent_plan_sha256.strip().lower()
    _pe = parent_stamp_check(getattr(a, "parent_plan_sha256", None), getattr(a, "expect_parent_sha256", None))
    if _pe:
        print(f"bind: ERROR {_pe}", flush=True)
        if getattr(a, "out", None):
            Path(a.out).mkdir(parents=True, exist_ok=True)
            _fresh_write_text(Path(a.out) / "bind_report.json", json.dumps(_stamp_plan(dict(errors=[_pe], n_errors=1, crossings=None, crossing_bits=None)), indent=1) + "\n")
        return 2
    _AB_OVERRIDE["allow_external_paths"] = bool(getattr(a, "allow_external_paths", False))
    if a.cmd in ("bind", "all") and getattr(a, "out", None):
        # BIND-REPORT-STALE-1123 (COORD, KV K3e): the previous run's report goes aside (OUT/bind_report.json.prev) at run start,
        # so a bind that ends before writing its own report leaves none, never an old one a driver reads as this run's result
        import bind_report_fresh
        bind_report_fresh.set_aside(a.out)
    if a.cmd == "bind":            # PRE-ORDER-1123: elab / all start the gate after their own elab (below)
        rc = _pg_run(a)
        if rc:
            return rc
    try:
        if a.cmd == "component-proof":
            import bind_component
            receipt = Path(a.receipt).resolve()
            if receipt.exists() or receipt.is_relative_to(Path(a.out).resolve()):
                raise BindError("component-proof needs a new report outside the read-only original bind")
            try:
                result = bind_component.inspect(a.plan, a.out, a.type, a.instance,
                                                prepared_plan=a.prepared_plan, context_plan=a.bind_context,
                                                asbuilt=a.asbuilt)
            except (ValueError, KeyError, OSError) as exc:
                raise BindError(str(exc)) from exc
            receipt.parent.mkdir(parents=True, exist_ok=True)
            receipt.write_text(json.dumps(result, indent=2)+"\n")
            print(json.dumps(dict(scope=result["scope"], verdict=result["verdict"],
                                  global_bind=result["global_bind"], selected_errors=result["selected_errors"])))
            return 0 if result["verdict"] == "PASS" else 2
        if a.cmd == "kit-rtl":
            return cmd_kit_rtl(a)
        if a.cmd == "elab":
            r = cmd_elab(a)
            if r:
                return r
            _PG_ELAB_DONE[0] = True
            return _pg_run(a)
        if a.cmd == "bind":
            return cmd_bind(a)
        if a.cmd == "r8-prepass":
            return cmd_r8_prepass(a)
        if a.cmd == "portbind":
            return cmd_portbind(a)
        if a.cmd == "verify":
            import bind_verify
            return bind_verify.cmd_verify(a)
        if a.cmd == "all":
            import bind_verify
            r = cmd_elab(a)
            if not r:
                _PG_ELAB_DONE[0] = True
                r = _pg_run(a)       # PRE-ORDER-1123: beside the bind, on this run's finished elab
            r = r or cmd_bind(a)
            if not r and only_types_requested():
                print("bind: PROBE-ONLY: verify skipped (no bound top)")
                return r
            return r or bind_verify.cmd_verify(a)
    except (BindError, E.ElabError) as e:
        print(f"bind: ERROR {e}", flush=True)
        _plan_gate_pre_stop()
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
