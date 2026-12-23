#!/usr/bin/env python3
"""Die-level STA for top-down die plans (G4): abstract mode on partition ILMs, flat mode on stitched netlists.

    die_sta.py ilm   --netlist P/6_final.v --spef P/6_final.spef --out DIR/<type> [--libs ...]   # one abstract
    die_sta.py run   --top die_top.v --parts PARTS --out DIR [--mode ilm|flat|etm] [--corner TT|FF|SS ...]
    die_sta.py compare A/die_sta.json B/die_sta.json [--tol 2]                                  # seam agreement
    die_sta.py replica --netlist P/6_final.v --spef P/6_final.spef --n N --out DIR             # capacity vehicle

PARTS holds one directory per partition MODULE or type (``<dir>/6_final.v`` + ``6_final.spef``, as run_die.sh
expects), found through the module name written in each netlist.  The die top is a structural netlist that
instantiates the partitions and joins them with zero-length abutment wires (gen.py assembly die_top_struct.v, or the
pair die_top.v).  Seams are discovered from the die top: every internal die net that joins an output of one
partition to an input of another; they are reported per (destination instance, destination bus).

Modes
-----
* ``flat`` (signoff): every partition's routed netlist + its own SPEF (read_spef -path <instance>), stitched under
  the die top.  Exact, memory heavy (see the capacity note in README).
* ``ilm`` (continuous die check, default): every partition replaced by its interface logic model, extracted here from
  the routed netlist: the fan-out cone of every non-clock input to the first register, the fan-in cone of every
  output back to the launching registers, the clock network to those registers, and every other cell on a kept net
  as a side load (that input pin only), so each kept net keeps its exact routed RC and pin load.  The ILM SPEF is the
  partition SPEF filtered to the kept nets.  Boundary paths are timed with the same cells and parasitics as flat, so
  seam slacks agree with flat to numerical noise at every corner; internal reg-to-reg paths are dropped.  The ILM is
  corner independent (one abstract per partition type).
* ``etm``: OpenSTA write_timing_model (.lib) per partition type and corner.  OpenSTA be771a0 writes clock->output
  arcs from the MAX arrival only (MakeTimingModel::min_max_ is fixed to max), so ETM hold at a seam is optimistic by
  the clk->q max/min spread; etm is kept for setup cross-checks only and is never a hold verdict.

Constraints (AGENTS.md): one clock on the die clk port, period from --period-ps (default 833.000 ps (owner clock contract)),
propagated through each partition's own routed tree, setup uncertainty 0 ps (OWNER 12.24c; was 60) / hold 25 ps, CPPR on.  Gate (owner,
BRIEFING decision 5, 2026-10-24): setup at TT >= 0, hold at FF >= 0, and the RELATED launch/capture register pair
skew with CPPR credit <= 80 ps at TT and FF (seam pairs and intra-partition pairs) (``--corner TT --corner FF``, the
default); the max-min face-flop spread is INFO only; SS may be run for information and never gates.  Die spine:
``ideal`` (taps fed at the plan's common latency: the die top's zero-length clk wires), ``branch`` (spine_branch.json
of gen.py assembly: source latency offset_ps on every tap pin), ``tree`` (``--spine-tree DIR``: the die clock tree
netlist DIR/ctree.v + DIR/ctree.spef of die_clock.py instantiated as u_dieclk, so CPPR sees the real common path), or
the routed die SPEF (``--die-spef``) for channel seams.  Die IO ports of the window are unconstrained (not seams).

Parasitics: OpenSTA keys a parasitic network on the top net while ``read_spef -path`` leaves a partition's port
nets on the partition-internal net, so every net crossing a partition port lost its RC (see SPEF stitch below).  Each
partition SPEF is therefore read without its port nets and every port-crossing top net is read from one stitched
die-level SPEF (OUT/stitch/stitch.spef); ``--no-stitch`` restores the old reads.

Related pairs: for every seam bit the launch registers (fan-in startpoints of the source pin) x the capture registers
(fan-out endpoints of the destination pin), all combinations (usually 1 x 1).  Signed skew = capture - launch clock
arrival at the register CK pins (rise; hold side late capture - early launch, + hurts hold; setup side early capture -
late launch, - hurts setup); the CPPR credit (``check_crpr`` of the launch->capture path) is searched for the
``--crpr-pairs`` worst pairs (each group's worst hold-side and setup-side pair).  Intra-partition (flat mode): the
``--intra-pairs`` worst internal setup and hold paths of every partition instance, skew = capture - launch arrival
-/+ CPPR.  ILM drops internal paths (intra not timed there); a stand-in partition has no internal pairs.

The result is DIR/die_sta.json: per corner, per seam group: worst setup (max) / hold (min) slack, path and violating
endpoint counts, TNS, launch/capture clock arrival, the worst start/end points, the related pair skew (pairskew:
n, max / min with and without CPPR, worst pairs, p99 |skew|, pairs over 80) and the corner summary pair_skew; the
intra-partition pairs (intra); plus run time and peak RSS.  verdict: setup_<c>, hold_<c>, pairskew_<c> (worst |skew|
with CPPR), pairskew_<c>_over / _pairs, ffspread_<c>_info, status.
"""
import argparse
import gzip
import hashlib
import tempfile
import json
import os
import re
import resource
import shutil
import subprocess
import sys
import time
from collections import defaultdict, deque
from pathlib import Path

UNC_SETUP_PS = 0.0   # OWNER 12.24c: nominal setup (was 60; die_ci POLICY floor moved with it)
UNC_HOLD_PS = 25.0
PERIOD_PS = 833.000
SIGNOFF = {"TT": "max", "FF": "min"}          # AGENTS.md (owner 2026-10-24): setup at TT, hold at FF; never SS
SKEW_PS = 80.0                                 # related launch/capture pair skew with CPPR credit (owner, gate)
SPREAD_PS = 80.0                               # face-flop (pin-flop) clock arrival spread: INFO only since 10-24
ORFS_LIBS = ("asap7sc7p5t_AO_RVT_{c}_nldm_211120.lib.gz", "asap7sc7p5t_INVBUF_RVT_{c}_nldm_220122.lib.gz",
             "asap7sc7p5t_OA_RVT_{c}_nldm_211120.lib.gz", "asap7sc7p5t_SIMPLE_RVT_{c}_nldm_211120.lib.gz",
             "asap7sc7p5t_SEQ_RVT_{c}_nldm_220123.lib", "asap7sc7p5t_DFFHQNH2V2X_RVT_{c}_nldm_FAKE.lib",
             "asap7sc7p5t_DFFHQNV2X_RVT_{c}_nldm_FAKE.lib")
LIB_DIRS = ("/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM", "~/.cache/opentallas/asap7_nldm")
ORFS_IMAGE = os.environ.get("OT_ORFS_IMAGE", "openroad/orfs:asap7lock")
CLOCK_PORT_RE = r"^clk(_t\d+)?$"

# Boundary-hold contract of a budget stand-in (CLOCK-RESET/hold 2026-10-25).  Every signed partition passes hold_ff
# under the signoff.py standard overlay: set_input_delay -min -insertion_tol (40 ps) and set_output_delay -min 0 vs
# its IO virtual clock (latency = budgeted / FF pin-flop-mean insertion L).  So a real receiver pads port -> D until
# data arriving at L - tol still holds (d_in >= I_cap - L + t_hold + tol + unc/2) and a real sender guarantees
# I_launch + clk->q + Q -> port >= L + unc/2.  Summed over a seam: hold slack >= (T_launch + L_tx) - (T_capture + L_rx)
# + tol + top wire, i.e. the die tree only has to keep the related tap pair skew inside the tolerance.  A bare
# stand-in (port -> D = 0, no padding) instead reads clk->q - t_hold - 25 ~ -3 ps on EVERY seam regardless of the
# tree: an STA-model artefact.  The stand-in carries the receiver's guaranteed minimum as one OT_BHOLD_<ps> cell
# (constant delay = tol) between each input port bit and its face flop.  Credit is conservative: the sender's
# +unc/2 and the receiver's t_hold + unc/2 terms are not credited (model slack <= contract slack by unc - (clk->q -
# t_hold) ~ 3-15 ps at FF).
BHOLD_RE = re.compile(r"\bOT_BHOLD_(\d+)p(\d)\b")
BHOLD_SLEW_PS = 10.0


def _docker_words():
    """docker command words: $SIGNOFF_DOCKER or plain `docker`; never sudo.  Not reachable: a clear error naming ot-run (NO-SUDO 12-09)"""
    import shlex as _sh
    w = _sh.split(os.environ.get("SIGNOFF_DOCKER") or "docker")
    if subprocess.run(w + ["info"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
        raise SystemExit("docker is not reachable for this user: run this under ot-run (the job shim gives docker; no sudo)")
    return w

def bhold_cell(ps):
    """cell name of a boundary-hold contract delay of `ps` (0.1-ps resolution): 40 -> OT_BHOLD_40p0."""
    return f"OT_BHOLD_{float(ps):.1f}".replace(".", "p")


def bhold_lib(cells):
    """liberty text of the OT_BHOLD_<ps> contract cells (constant A -> Y delay, corner independent: the contract is a
    timing number, not a circuit).  cells = iterable of cell names."""
    out = ["library (ot_boundary_hold) {", '  delay_model : table_lookup;', '  time_unit : "1ps";',
           '  voltage_unit : "1V";', '  current_unit : "1mA";', '  pulling_resistance_unit : "1kohm";',
           "  capacitive_load_unit (1, ff);", "  nom_process : 1;", "  nom_voltage : 0.7;", "  nom_temperature : 25;",
           "  input_threshold_pct_rise : 50;", "  input_threshold_pct_fall : 50;",
           "  output_threshold_pct_rise : 50;", "  output_threshold_pct_fall : 50;",
           "  slew_lower_threshold_pct_rise : 10;", "  slew_upper_threshold_pct_rise : 90;",
           "  slew_lower_threshold_pct_fall : 10;", "  slew_upper_threshold_pct_fall : 90;"]
    for c in sorted(set(cells)):
        m = BHOLD_RE.fullmatch(c)
        if not m:
            raise ValueError(f"not a boundary-hold contract cell: {c}")
        d = f"{m.group(1)}.{m.group(2)}"
        arcs = "".join(f"        {k} (scalar) {{ values (\"{v}\"); }}\n" for k, v in
                       (("cell_rise", d), ("cell_fall", d), ("rise_transition", f"{BHOLD_SLEW_PS:g}"),
                        ("fall_transition", f"{BHOLD_SLEW_PS:g}")))
        out += [f"  cell ({c}) {{", "    area : 0;", "    pin (A) { direction : input; capacitance : 0.5; }",
                "    pin (Y) {", "      direction : output;", '      function : "A";', "      max_capacitance : 1000;",
                "      timing () {", '        related_pin : "A";', "        timing_sense : positive_unate;",
                arcs.rstrip("\n"), "      }", "    }", "  }"]
    return "\n".join(out + ["}"]) + "\n"


# Clock-latency contract of a budget stand-in (CLOCK-RESET/dieproto 2026-10-25).  A real partition's clock tap port
# drives its kit CTS root buffer (one input pin, ~die_clock.TAP_LOAD_FF), and the kit tree behind it delivers the
# pin registers at the bound insertion (gen_phys.insertion_binding: TT / FF pin-register mean, = the kit IO vclk
# latency).  A stand-in that hangs its face flops directly on the tap port instead loads the die tree with hundreds
# to thousands of DFF.CLK pins per tap (the head DIE-PROTO no-PHY run: pair skew 213.65 / 177.04 ps on a tree that is
# 5 ps balanced against the modelled 3 fF tap load) and drops the kit insertion.  The contract cell OT_CLAT_<tt>_<ff>
# sits between each tap port and the flops it clocks: input cap CLAT_CIN_FF, constant A -> Y delay = the bound
# insertion of the corner (per-corner liberty), load independent -- the model of the kit tree, not a circuit.
CLAT_RE = re.compile(r"\bOT_CLAT_(\d+)p(\d)_(\d+)p(\d)\b")
CLAT_CIN_FF = 3.0                       # == die_clock.TAP_LOAD_FF (the die tree is balanced against this load)
CLAT_SLEW_PS = 20.0                     # kit leaf clock slew at the pin registers


def clat_cell(tt_ps, ff_ps):
    """cell name of a clock-latency contract (TT, FF insertion, 0.1-ps resolution): (250, 202.5) -> OT_CLAT_250p0_202p5."""
    return (f"OT_CLAT_{float(tt_ps):.1f}_{float(ff_ps):.1f}").replace(".", "p")


def clat_lib(cells, corner):
    """liberty text of OT_CLAT_<tt>_<ff> cells for one corner (TT -> tt, FF -> ff; any other corner fails closed:
    the contract binds TT setup / FF hold only)."""
    if corner not in ("TT", "FF"):
        raise ValueError(f"clock-latency contract has no {corner} value (TT / FF only)")
    vals = {}
    for c in sorted(set(cells)):
        m = CLAT_RE.fullmatch(c)
        if not m:
            raise ValueError(f"not a clock-latency contract cell: {c}")
        vals[c] = f"{m.group(1)}.{m.group(2)}" if corner == "TT" else f"{m.group(3)}.{m.group(4)}"
    return _const_lib("ot_clock_contract", vals, CLAT_CIN_FF, CLAT_SLEW_PS)


def clat_cells_used(paths):
    """OT_CLAT_* cell names instantiated by any of the netlists."""
    used = set()
    for p in paths:
        with _open(p) as f:
            for line in f:
                if "OT_CLAT_" in line:
                    used.update(m.group(0) for m in CLAT_RE.finditer(line))
    return used


def _const_lib(lib, vals, cin, slew):
    """liberty of constant-delay A -> Y cells {name: delay text (ps)} with input cap cin (fF), output slew (ps)."""
    out = [f"library ({lib}) {{", '  delay_model : table_lookup;', '  time_unit : "1ps";',
           '  voltage_unit : "1V";', '  current_unit : "1mA";', '  pulling_resistance_unit : "1kohm";',
           "  capacitive_load_unit (1, ff);", "  nom_process : 1;", "  nom_voltage : 0.7;", "  nom_temperature : 25;",
           "  input_threshold_pct_rise : 50;", "  input_threshold_pct_fall : 50;",
           "  output_threshold_pct_rise : 50;", "  output_threshold_pct_fall : 50;",
           "  slew_lower_threshold_pct_rise : 10;", "  slew_upper_threshold_pct_rise : 90;",
           "  slew_lower_threshold_pct_fall : 10;", "  slew_upper_threshold_pct_fall : 90;"]
    for c, d in sorted(vals.items()):
        arcs = "".join(f"        {k} (scalar) {{ values (\"{v}\"); }}\n" for k, v in
                       (("cell_rise", d), ("cell_fall", d), ("rise_transition", f"{slew:g}"),
                        ("fall_transition", f"{slew:g}")))
        out += [f"  cell ({c}) {{", "    area : 0;", f"    pin (A) {{ direction : input; capacitance : {cin:g}; }}",
                "    pin (Y) {", "      direction : output;", '      function : "A";', "      max_capacitance : 100000;",
                "      timing () {", '        related_pin : "A";', "        timing_sense : positive_unate;",
                arcs.rstrip("\n"), "      }", "    }", "  }"]
    return "\n".join(out + ["}"]) + "\n"


def bhold_cells_used(paths):
    """OT_BHOLD_* cell names instantiated by any of the netlists."""
    used = set()
    for p in paths:
        with _open(p) as f:
            for line in f:
                if "OT_BHOLD_" in line:
                    used.update(m.group(0) for m in BHOLD_RE.finditer(line))
    return used


# ----------------------------------------------------------------------------------------------------------- libraries
def lib_dir(arg=None):
    """ASAP7 NLDM directory: --libdir, the ORFS image path, or the per-user cache (filled from the ORFS image)."""
    for d in ([arg] if arg else []) + [os.path.expanduser(x) for x in LIB_DIRS]:
        if d and Path(d, ORFS_LIBS[0].format(c="TT")).is_file():
            return Path(d)
    if arg:
        raise SystemExit(f"die_sta: no ASAP7 NLDM libs in {arg}")
    cache = Path(os.path.expanduser(LIB_DIRS[1]))
    cache.mkdir(parents=True, exist_ok=True)
    dk = _docker_words()
    subprocess.run(dk + ["run", "--rm", "-v", f"{cache}:/o", ORFS_IMAGE, "bash", "-c",
                         f"cp /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/*RVT* /o/ && "
                         f"cp /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/*_LVT_* /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/*_SLVT_* /o/ && "
                         f"chown -R {os.getuid()}:{os.getgid()} /o"], check=True)
    return cache


def multivt_libs(corner, d, env=None):
    """TOOL-MULTIVT 11-29: OT_MULTIVT=lvt|lvt+slvt (tools/die_plan/multivt.py) -> the LVT / SLVT AO/INVBUF/OA/SIMPLE/SEQ libraries of
    CORNER, so a die STA over types built with fast-VT cells resolves their _L / _SL masters.  Unset -> [] (RVT-only list unchanged)."""
    env = os.environ if env is None else env
    if not (env.get("OT_MULTIVT") or "").strip():
        return []                      # RVT kits: no import needed (multivt.py is staged with die_sta.py all the same)
    import multivt
    return [str(Path(d) / Path(f).name) for vt in multivt.vts_from_env(env) for f in multivt.lib_files(vt, corner, None)]


def corner_libs(corner, libdir=None, extra=()):
    d = lib_dir(libdir)
    out = [str(d / f.format(c=corner)) for f in ORFS_LIBS] + multivt_libs(corner, d)
    # NOMCAP-1118 (OWNER r708, default ON, OT_NOMCAP=0 = stock): INVBUF + SEQ from the nominal clock-pin-cap copies
    if os.environ.get("OT_NOMCAP", "1").strip().lower() not in ("0", "off", "no", "false"):
        nd = Path(__file__).resolve().parent / "nomcap_libs"
        if not (nd / "MANIFEST.json").is_file():
            raise SystemExit(f"die_sta: OT_NOMCAP on (r708) but {nd}/MANIFEST.json is missing")
        out = [str(nd / (Path(x).name + ("" if x.endswith(".gz") else ".gz")))
               if re.match(r"asap7sc7p5t_(INVBUF|SEQ)_S?[RL]VT_", Path(x).name) else x for x in out]
    out += [x.format(c=corner, corner=corner, cl=corner.lower()) for x in extra]
    missing = [x for x in out if not Path(x).is_file()]
    if missing:
        raise SystemExit(f"die_sta: missing liberty {missing}")
    return out


def _open(p):
    return gzip.open(p, "rt", errors="replace") if str(p).endswith(".gz") else open(p, errors="replace")


def _blocks(text, kind):
    """yield (name, body) of every `kind (name) {...}` group in text (brace matched)."""
    pat = re.compile(r"\b" + kind + r"\s*\(\s*\"?([^\")]*)\"?\s*\)\s*\{")
    i = 0
    while True:
        m = pat.search(text, i)
        if not m:
            return
        depth, j = 1, m.end()
        while depth and j < len(text):
            c = text[j]
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            j += 1
        yield m.group(1).strip(), text[m.end():j - 1]
        i = j


def read_liberty_cells(paths):
    """{cell: {"pins": {pin: "input"|"output"|"inout"}, "clock": {pins}, "seq": bool}} from liberty files.
    seq = the cell holds state (ff / latch / statetable / integrated clock gate) or has setup/clock->q arcs (macros);
    timing through a seq cell starts / ends at it.  Bus pins are listed under their base name."""
    cells = {}
    for p in paths:
        with _open(p) as f:
            text = f.read()
        for cname, body in _blocks(text, "cell"):
            pins, clk = {}, set()
            for kind in ("pin", "bus"):
                for pn, pb in _blocks(body, kind):
                    m = re.search(r"\bdirection\s*:\s*\"?(\w+)", pb)
                    for name in pn.split(","):
                        name = name.strip()
                        if kind == "pin" and name in pins:
                            continue
                        pins[name] = m.group(1) if m else "input"
                        if re.search(r"\bclock\s*:\s*\"?true", pb) or re.search(r"\bclock_gate_clock_pin\s*:\s*\"?true", pb):
                            clk.add(name)
            seq = bool(re.search(r"\b(ff|latch|ff_bank|latch_bank|statetable)\s*\(", body)
                       or "clock_gating_integrated_cell" in body
                       or re.search(r"timing_type\s*:\s*\"?(setup_|hold_|rising_edge|falling_edge)", body))
            cells[cname] = dict(pins=pins, clock=clk, seq=seq)
    return cells


# ------------------------------------------------------------------------------------------------------------- verilog
_TOK = re.compile(r"\\\S+|[A-Za-z_][A-Za-z0-9_$]*|\d+'[sS]?[bBhHdDoO][0-9a-fA-FxXzZ_?]+|\d+|//[^\n]*|/\*.*?\*/|\S",
                  re.S)


def vnorm(name):
    """canonical net / instance name: escaped identifier without the backslash, SPEF escapes removed."""
    if name.startswith("\\"):
        name = name[1:]
    return name.replace("\\", "")


class Netlist:
    """a flat structural Verilog module as OpenROAD write_verilog writes it (one module, cell instances, assigns)."""

    def __init__(self, name):
        self.name = name
        self.ports = []                 # [(dir, name, msb, lsb)] (msb None = scalar), header order
        self.wires = []                 # [(name, msb, lsb)]
        self.insts = []                 # [[cell, inst, [(pin, [net tokens])]]]
        self.assigns = []               # [(lhs token, rhs token)]

    def expand_buses(self):
        """whole-bus references ('w' for a declared [m:l] wire / port) -> their bits, msb first."""
        rng = {n: (m, l) for _, n, m, l in self.ports if m is not None}
        rng.update({n: (m, l) for n, m, l in self.wires if m is not None})
        if not rng:
            return

        def ex(bits):
            out = []
            for b in bits:
                if b in rng:
                    m, l = rng[b]
                    st = -1 if m >= l else 1
                    out += [f"{b}[{k}]" for k in range(m, l + st, st)]
                else:
                    out.append(b)
            return out
        for row in self.insts:
            row[2] = [(p, ex(bits)) for p, bits in row[2]]
        self.assigns = [(x, y) for l, r in self.assigns for x, y in zip(ex([l]), ex([r]))]

    def port_bits(self):
        for d, n, msb, lsb in self.ports:
            if msb is None:
                yield d, n, n
            else:
                step = -1 if msb >= lsb else 1
                for b in range(msb, lsb + step, step):
                    yield d, n, f"{n}[{b}]"


def _expr(toks, i):
    """parse a net expression at toks[i] -> ([bit tokens], next i).  Bit tokens: 'name', 'name[3]', '\\esc', const."""
    t = toks[i]
    if t == "{":
        out, i = [], i + 1
        while toks[i] != "}":
            if toks[i] == ",":
                i += 1
                continue
            o, i = _expr(toks, i)
            out += o
        return out, i + 1
    if t == ")":
        return [], i
    if i + 1 < len(toks) and toks[i + 1] == "[":
        j = toks.index("]", i)
        sel = "".join(toks[i + 2:j])
        if ":" in sel:
            a, b = (int(x) for x in sel.split(":"))
            step = -1 if a >= b else 1
            return [f"{vnorm(t)}[{k}]" for k in range(a, b + step, step)], j + 1
        return [f"{vnorm(t)}[{sel}]"], j + 1
    if "'" in t:
        return [t], i + 1
    return [vnorm(t)], i + 1


def read_verilog(path, want=None):
    """{module: Netlist} of a structural Verilog file (OpenROAD write_verilog / gen_rtl die top)."""
    with _open(path) as f:
        text = f.read()
    toks = [t for t in _TOK.findall(text) if not t.startswith("//") and not t.startswith("/*")]
    mods, i, n = {}, 0, len(toks)
    while i < n:
        if toks[i] != "module":
            i += 1
            continue
        nl = Netlist(vnorm(toks[i + 1]))
        i += 2
        if toks[i] == "#":                              # parameter list: skip
            depth, i = 0, i + 1
            while True:
                depth += toks[i] == "("
                depth -= toks[i] == ")"
                i += 1
                if depth == 0:
                    break
        ansi = {}
        if toks[i] == "(":                              # header
            j, cur = i + 1, None
            while toks[j] != ")":
                t = toks[j]
                if t in ("input", "output", "inout"):
                    cur = [t, None, None]
                    j += 1
                    continue
                if t in ("wire", "reg", "logic", "signed", ","):
                    j += 1
                    continue
                if t == "[" and cur:
                    k = toks.index("]", j)
                    a, b = "".join(toks[j + 1:k]).split(":")
                    cur[1], cur[2] = int(a), int(b)
                    j = k + 1
                    continue
                name = vnorm(t)
                if cur:
                    ansi[name] = (cur[0], cur[1], cur[2])
                nl.ports.append((None, name, None, None))
                j += 1
            i = j + 2
        nl.ports = [(ansi[p][0], p, ansi[p][1], ansi[p][2]) if p in ansi else (None, p, None, None)
                    for _, p, _, _ in nl.ports]
        pidx = {p[1]: k for k, p in enumerate(nl.ports)}
        while toks[i] != "endmodule":
            t = toks[i]
            if t in ("input", "output", "inout", "wire", "reg", "logic", "tri"):
                d, msb, lsb, j = t, None, None, i + 1
                while toks[j] in ("wire", "reg", "logic", "signed"):
                    j += 1
                if toks[j] == "[":
                    k = toks.index("]", j)
                    a, b = "".join(toks[j + 1:k]).split(":")
                    msb, lsb, j = int(a), int(b), k + 1
                while toks[j] != ";":
                    if toks[j] != ",":
                        nm = vnorm(toks[j])
                        if d in ("input", "output", "inout"):
                            if nm in pidx:
                                nl.ports[pidx[nm]] = (d, nm, msb, lsb)
                            else:
                                pidx[nm] = len(nl.ports)
                                nl.ports.append((d, nm, msb, lsb))
                        else:
                            nl.wires.append((nm, msb, lsb))
                    j += 1
                i = j + 1
            elif t == "assign":
                lhs, j = _expr(toks, i + 1)
                rhs, j = _expr(toks, j + 1)
                nl.assigns += list(zip(lhs, rhs))
                i = j + 1
            elif t in ("supply0", "supply1", "parameter", "localparam", "genvar"):
                i = toks.index(";", i) + 1
            else:                                       # instance: CELL [#(...)] inst ( .P(expr), ... );
                cell, j = vnorm(t), i + 1
                if toks[j] == "#":
                    depth, j = 0, j + 1
                    while True:
                        depth += toks[j] == "("
                        depth -= toks[j] == ")"
                        j += 1
                        if depth == 0:
                            break
                inst = vnorm(toks[j])
                j += 2                                  # past '('
                conns = []
                while toks[j] != ")":
                    if toks[j] == ",":
                        j += 1
                        continue
                    if toks[j] != ".":
                        raise SystemExit(f"die_sta: {path}: positional connection on {inst} not supported")
                    pin = vnorm(toks[j + 1])
                    bits, j = _expr(toks, j + 3)
                    conns.append((pin, bits))
                    j += 1                              # past ')'
                nl.insts.append([cell, inst, conns])
                i = j + 2                               # past ');'
        nl.expand_buses()
        if nl.name in mods:
            raise ValueError(f"die_sta: duplicate module {nl.name}")
        mods[nl.name] = nl
        i += 1
        if want and want in mods:
            break
    return mods


def _vid(name):
    """Verilog identifier for a canonical name (escaped when needed)."""
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_$]*", name) or re.fullmatch(r"[A-Za-z_][A-Za-z0-9_$]*\[\d+\]", name):
        return name
    return "\\" + name + " "


def _vid_identifier(name):
    """A whole instance identifier: brackets are literal, never a bus select."""
    return name if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_$]*", name) else chr(92) + name + " "


# ----------------------------------------------------------------------------------------------------------------- ILM
def extract_ilm(nl, cells, clock_ports=None):
    """reduce a flat netlist to its interface logic model (see module doc).  -> (Netlist, kept nets, stats)."""
    clock_ports = clock_ports or set()
    in_bits = {b for d, _, b in nl.port_bits() if d == "input"}
    out_bits = {b for d, _, b in nl.port_bits() if d == "output"}
    ck_bits = {b for d, n, b in nl.port_bits() if d == "input" and (n in clock_ports or b in clock_ports)}
    unknown = set()
    # pin table: per instance index, [(pin, bit net, dir, is_clock)]
    drv, loads, pins = {}, defaultdict(list), []
    for k, (cell, inst, conns) in enumerate(nl.insts):
        c = cells.get(cell)
        if c is None:
            unknown.add(cell)
        row = []
        for pin, bits in conns:
            if c:
                d = c["pins"].get(pin, c["pins"].get(re.sub(r"\[\d+\]$", "", pin), "input"))
                isck = pin in c["clock"]
            else:
                d = "output" if re.match(r"^(Q|QN|Z|Y|O|DO|DOUT|.*_o(\[\d+\])?)$", pin) else "input"
                isck = bool(re.match(r"(?i)^(clk|ck|clock)", pin))
            for b in bits:
                if "'" in b:
                    continue
                row.append((pin, b, d, isck))
                if d == "output":
                    drv[b] = (k, pin)
                else:
                    loads[b].append((k, pin, isck))
        pins.append(row)
    for a, (lhs, rhs) in enumerate(nl.assigns):          # assign = a zero-delay buffer (pseudo instance -1-a)
        if "'" not in rhs:
            loads[rhs].append((-1 - a, "A", False))
        drv[lhs] = (-1 - a, "Y")
    seq = [bool(cells.get(c, {"seq": True})["seq"]) for c, _, _ in nl.insts]

    def is_seq(k):
        return k >= 0 and seq[k]

    def inputs_of(k):
        if k < 0:
            r = nl.assigns[-1 - k][1]
            return [] if "'" in r else [(r, False)]
        return [(b, ck) for _, b, d, ck in pins[k] if d != "output"]

    def outputs_of(k):
        if k < 0:
            return [nl.assigns[-1 - k][0]]
        return [b for _, b, d, _ in pins[k] if d == "output"]

    keep = set()                                   # instances on interface paths (all their driven pins kept)
    ck_walk = deque()
    # fan-out of every non-clock input to the first register
    q = deque(b for b in in_bits if b not in ck_bits)
    seen = set(q)
    while q:
        b = q.popleft()
        for k, pin, isck in loads.get(b, ()):
            if k in keep:
                continue
            keep.add(k)
            if is_seq(k):
                ck_walk.append(k)
                continue
            for o in outputs_of(k):
                if o not in seen:
                    seen.add(o)
                    q.append(o)
    # fan-in of every output back to the launching registers
    q = deque(out_bits)
    seen = set(q)
    while q:
        b = q.popleft()
        d = drv.get(b)
        if d is None:
            continue
        k = d[0]
        keep.add(k)
        if is_seq(k):
            ck_walk.append(k)
            continue
        for i, _ in inputs_of(k):                  # full fan-in (also of comb cells the input cone already kept)
            if i not in seen:
                seen.add(i)
                q.append(i)
    # clock network of every kept register (through buffers / inverters / clock gates' clock pins)
    q = deque(ck_walk)
    done = set()
    while q:
        k = q.popleft()
        if k in done:
            continue
        done.add(k)
        if is_seq(k):
            ins = [b for b, ck in inputs_of(k) if ck]
        else:
            ins = [b for b, _ in inputs_of(k)]
        for b in ins:
            d = drv.get(b)
            if d is not None:
                keep.add(d[0])
                q.append(d[0])
    # kept nets: driven by a kept instance or an input port
    kept_nets = set(in_bits)
    for k in keep:
        kept_nets.update(outputs_of(k))
    side = defaultdict(set)                         # side-load instance -> pins kept
    for b in kept_nets:
        for k, pin, _ in loads.get(b, ()):
            if k not in keep:
                side[k].add((pin, b))
    # build the reduced netlist
    out = Netlist(nl.name)
    out.ports = list(nl.ports)
    for k in sorted(keep | set(side)):
        if k < 0:
            lhs, rhs = nl.assigns[-1 - k]
            if k in keep and ("'" in rhs or rhs in kept_nets):
                out.assigns.append((lhs, rhs))
            continue
        cell, inst, conns = nl.insts[k]
        nc = []
        if k in keep:
            for pin, bits in conns:
                nb = [b if ("'" in b or b in kept_nets) else None for b in bits]
                if any(x is None for x in nb):
                    if len(nb) == 1:
                        continue                        # side input from removed logic: left open
                    nb = [x or "1'b0" for x in nb]      # (bus pin of a kept macro: open bits tied off)
                nc.append((pin, nb))
        else:
            sp = {p for p, _ in side[k]}
            for pin, bits in conns:
                if pin in sp and len(bits) == 1:
                    nc.append((pin, bits))
        out.insts.append([cell, inst, nc])
    port_bits = in_bits | out_bits | {b for _, _, b in nl.port_bits()}
    used = set()
    for _, _, conns in out.insts:
        for _, bits in conns:
            used.update(b for b in bits if "'" not in b)
    for lhs, rhs in out.assigns:
        used.update(x for x in (lhs, rhs) if "'" not in x)
    wires = {re.sub(r"\[\d+\]$", "", b) if _is_bus_wire(nl, b) else b for b in used if b not in port_bits}
    stats = dict(cells=len(nl.insts), ilm_cells=sum(1 for k in keep if k >= 0), side_loads=len(side),
                 nets_kept=len(kept_nets), unknown_cells=sorted(unknown))
    return out, kept_nets, wires, stats


def _is_bus_wire(nl, b):
    if not hasattr(nl, "_buswires"):
        nl._buswires = {n: (msb, lsb) for n, msb, lsb in nl.wires if msb is not None}
    m = re.fullmatch(r"(.+)\[(\d+)\]", b)
    return bool(m and m.group(1) in nl._buswires)


def write_ilm_verilog(nl, red, wires, path):
    bw = {n: (msb, lsb) for n, msb, lsb in nl.wires if msb is not None}
    L = [f"// GENERATED by tools/die_plan/die_sta.py ilm: interface logic model of {nl.name}. Do not edit.",
         f"module {_vid(nl.name)} (" + ",\n    ".join(_vid(p[1]) for p in red.ports) + ");"]
    for d, n, msb, lsb in red.ports:
        L.append(f"  {d} {'' if msb is None else f'[{msb}:{lsb}] '}{_vid(n)};")
    # 'x[3]' is a bit of bus x only when x is a declared bus; otherwise it is the escaped scalar \\x[3] (OpenROAD
    # writes such nets, e.g. yosys latch d-nets) and must stay escaped, or the ILM netlist does not parse.
    buses = set(bw) | {n for _, n, msb, _ in red.ports if msb is not None}

    def vref(b):
        m = re.fullmatch(r"(.+)\[\d+\]", b)
        if m and m.group(1) not in buses:
            return "\\" + b + " "
        return _vid(b)
    for w in sorted(wires):
        m = re.fullmatch(r"(.+)\[\d+\]", w)
        if w not in bw and m and m.group(1) in buses:
            continue                                   # a bit of a declared bus needs no declaration of its own
        L.append(f"  wire [{bw[w][0]}:{bw[w][1]}] {_vid(w)};" if w in bw else f"  wire {vref(w)};")

    def ex(b):
        return b if "'" in b else vref(b)
    for lhs, rhs in red.assigns:
        L.append(f"  assign {ex(lhs)} = {ex(rhs)};")
    for cell, inst, conns in red.insts:
        cs = []
        for p, bits in conns:
            if not bits:
                cs.append(f".{_vid(p).strip()}()")
                continue
            cs.append(f".{_vid(p).strip()}({ex(bits[0]) if len(bits) == 1 else '{' + ', '.join(ex(x) for x in bits) + '}'})")
        L.append(f"  {_vid(cell)} {_vid_identifier(inst)} ({', '.join(cs)});")
    L.append("endmodule\n")
    Path(path).write_text("\n".join(L))


# ---------------------------------------------------------------------------------------------------------------- SPEF
# A corrected write_verilog view can retain a port spelling on a DIFFERENT
# physical net in the ODB / SPEF. Only handle the explicit scalar buffer
# split. A textual replacement would rename the real *P as well.
_INTERNAL = "ot_unique_internal_"


def _alias_check(ok, why):
    if not ok:
        raise ValueError("die_sta: internal SPEF alias: " + why)


def _buffer_aliases(nl):
    aliases = {}
    for net, msb, _ in nl.wires:
        if not net.startswith(_INTERNAL):
            continue
        port = net[len(_INTERNAL):]
        _alias_check(msb is None and re.fullmatch(r"[A-Za-z_]\w*", port) and net not in aliases,
                     f"not a unique scalar wire: {net}")
        _alias_check([p for p in nl.ports if p[1] in (net, port)] == [("output", port, None, None)],
                     f"expected a unique output {port}")
        drivers = [rhs for lhs, rhs in nl.assigns if lhs == port]
        _alias_check(len(drivers) == 1, f"ambiguous output assign: {port}")
        driver = drivers[0]
        _alias_check(driver not in (port, net) and [w for w in nl.wires if w[0] == driver] == [(driver, None, None)]
                     and not any(p[1] == driver for p in nl.ports), f"expected a separate driver wire: {port}")
        _alias_check([(a, b) for a, b in nl.assigns if {a, b} & {port, net, driver}] == [(port, driver)],
                     f"additional assigns: {port}")
        aliases[net] = (port, driver)
    if not aliases:
        return {}
    nets = {n for net, pair in aliases.items() for n in (net, *pair)}
    _alias_check(len(nets) == 3 * len(aliases), "overlapping aliases")
    ends = defaultdict(list)
    counts = defaultdict(int)
    for cell, inst, pins in nl.insts:
        counts[inst] += 1
        for pin, bits in pins:
            for bit in bits:
                if bit in nets:
                    _alias_check(len(bits) == 1 and pin in ("A", "Y") and re.fullmatch(r"BUF\w*", cell)
                                 and sum(p == pin for p, _ in pins) == 1, f"unsupported buffer pin {inst}/{pin}")
                    ends[bit].append((inst, pin, "I" if pin == "A" else "O", cell))
    expected = {}
    for net, (port, driver) in aliases.items():
        inner, outer = ends[net], ends[driver]
        _alias_check(sorted(x[1] for x in inner) == ["A", "Y"] and [x[1] for x in outer] == ["Y"]
                     and not ends[port], f"ambiguous Verilog endpoints at {port}")
        insts = {x[0] for x in inner + outer}
        _alias_check(len(insts) == 3 and all(counts[i] == 1 and i not in nets for i in insts),
                     f"ambiguous instance at {port}")
        expected[net] = (port, driver, inner, outer)
    return expected


def _normalize_alias_map(nl, src, dst):
    """Validate the original OpenRCX *CONN sets and change only the private name map.
    Numeric references (including cross-net capacitances) retain their original IDs.
    """
    aliases = _buffer_aliases(nl)
    if not aliases:
        return {}
    names, pins, outputs = {}, {}, set()
    for net, (port, driver, inner, outer) in aliases.items():
        outputs.add(port)
        for name in (net, port, driver):
            names[name] = net if name == port else name
        for inst, pin, direction, cell in inner + outer:
            names[inst] = inst
            pins[inst, pin] = net if (inst, pin, direction, cell) in inner else driver

    ids, declared, seen, lookup = set(), set(), set(), {}
    nets = set(names) - {i for i, _ in pins}
    expected, got, ports = {}, [], []
    for net, (port, driver, inner, outer) in aliases.items():
        expected[net] = sorted(inner)
        expected[driver] = sorted(outer + [(port, "", "O", "")])
    section, cur, design = "header", None, None
    in_conn = have_conn = False
    rc = None
    net_ids = set()

    def mapped(ref):
        if not (ref.startswith("*") and ref[1:].isascii() and ref[1:].isdecimal()
                and ref[1] != "0" and int(ref[1:]) in ids):
            raise ValueError(f"die_sta: internal SPEF alias: invalid mapped reference {ref}")
        return lookup.get(ref, "")

    def check_node(tok, coupling):
        base, sep, pin = tok.partition(":")
        if base.startswith("*"):
            name = mapped(base)
            if not name:
                _alias_check(coupling or not cur, f"unrelated RC endpoint {tok}")
                return None
            if name in nets:
                _alias_check(sep and pin.isascii() and pin.isdecimal(), f"invalid node {tok}")
                owner = name
            else:
                owner = pins.get((name, pin))
        else:
            name = vnorm(base)
            if name not in names:
                _alias_check(coupling or not cur, f"unrelated RC endpoint {tok}")
                return None
            _alias_check(base in outputs and not sep, f"literal alias node {tok}")
            owner = aliases[_INTERNAL + base][1]
        _alias_check(coupling or (owner == cur if owner else not cur), f"wrong RC endpoint {tok}")
        return owner

    with _open(src) as inp, open(dst, "x") as out:
        for line in inp:
            fields = line.split()
            if not fields:
                out.write(line)
                continue
            key = fields[0]
            if key == "*DESIGN":
                _alias_check(design is None and fields[1:] == [f'"{nl.name}"'], "wrong or duplicate design")
                design = nl.name
            elif key == "*NAME_MAP":
                _alias_check(section == "header" and design, "missing design or duplicate map")
                section = "map"
            elif key == "*PORTS":
                _alias_check(section == "map", "missing map or duplicate ports")
                section = "ports"
            elif key == "*D_NET":
                _alias_check(section == "nets" and cur is None or section == "ports", "incomplete D_NET")
                _alias_check(len(fields) == 3 and vnorm(fields[1]) not in nets, "ambiguous literal D_NET")
                section = "nets"
                cur = mapped(fields[1])
                _alias_check(fields[1] not in net_ids, "duplicate D_NET")
                net_ids.add(fields[1])
                rc = None
                _alias_check(cur not in seen and cur not in (names.keys() - nets), f"ambiguous D_NET {cur}")
                got = []
                in_conn = have_conn = False
            elif key == "*CONN":
                _alias_check(cur is not None and not have_conn, "invalid *CONN")
                in_conn = have_conn = True
            elif key in ("*CAP", "*RES", "*INDUC"):
                _alias_check(cur is not None and have_conn, "missing *CONN")
                rc = key
                in_conn = False
            elif section == "map":
                _alias_check(len(fields) == 2 and key.startswith("*") and key[1:].isascii()
                             and key[1:].isdecimal() and key[1] != "0",
                             "malformed name-map entry")
                ident = int(key[1:])
                _alias_check(ident not in ids, f"duplicate map ID {key}")
                ids.add(ident)
                word = vnorm(fields[1])
                if word in names:
                    _alias_check(fields[1] == word, "noncanonical name")
                    _alias_check(names[word] not in declared, f"ambiguous map name {word}")
                    declared.add(names[word])
                    lookup[key] = names[word]
                    if word in outputs:
                        line = line.replace(fields[1], names[word], 1)
            elif section == "ports":
                _alias_check(key not in lookup, "mapped port uses a reserved ID")
                if vnorm(key) in nets:
                    _alias_check(key in outputs and fields[1:2] == ["O"], f"wrong port {key}")
                    ports.append(key)
            elif key == "*END":
                _alias_check(cur is not None, "stray *END")
                if cur:
                    _alias_check(sorted(got) == expected[cur], f"endpoint mismatch {cur}: {got}")
                    seen.add(cur)
                cur = rc = None
            elif key in ("*I", "*P"):
                _alias_check(cur is not None and in_conn and len(fields) >= 3, "connection outside *CONN")
                if key == "*P":
                    port = fields[1]
                    if cur or vnorm(port) in nets or port in lookup:
                        _alias_check(port in outputs and cur == aliases[_INTERNAL + port][1],
                                     f"unexpected port {port}")
                        got.append((port, "", fields[2], ""))
                else:
                    inst, _, pin = fields[1].partition(":")
                    inst = mapped(inst)
                    if cur or (inst, pin) in pins or inst in nets:
                        _alias_check(pins.get((inst, pin)) == cur and len(fields) == 5 and fields[3] == "*D",
                                     f"unexpected endpoint {inst}/{pin}")
                        got.append((inst, pin, fields[2], fields[4]))
            elif rc:
                _alias_check(key.isdecimal() and (len(fields) == 4 or rc == "*CAP" and len(fields) == 3),
                             "malformed RC record")
                coupling = rc == "*CAP" and len(fields) == 4
                owners = [check_node(tok, coupling) for tok in fields[1:-1]]
                _alias_check(not cur or cur in owners, "unrelated coupling")
            elif section == "nets":
                _alias_check(False, f"unsupported connection record {key}")
            out.write(line)
    _alias_check(cur is None and seen == set(expected) and sorted(ports) == sorted(outputs),
                 "missing net, output port or *END")
    return {net: dict(port=p, driver=d, internal_pins=i, driver_pins=o)
            for net, (p, d, i, o) in aliases.items()}


def _alias_hash(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def _alias_module(netlist):
    with _open(netlist) as f:
        if not any(_INTERNAL in line for line in f):
            return None
    mods = read_verilog(netlist)
    _alias_check(len(mods) == 1, "expected one child module")
    return next(iter(mods.values()))


def part_spef(netlist, spef, out, nl=None):
    """Return an original path or private child RC copy, with its alias receipt."""
    if not spef:
        return None, None
    nl = nl or _alias_module(netlist)
    if nl is None or not _buffer_aliases(nl):
        return str(spef), None
    directory = Path(tempfile.mkdtemp(prefix="internal_alias_", dir=out))
    dst = directory / "child.spef"
    try:
        aliases = _normalize_alias_map(nl, spef, dst)
        return str(dst), dict(aliases=aliases, netlist_sha256=_alias_hash(netlist),
                              spef_sha256=_alias_hash(spef), mapped_sha256=_alias_hash(dst))
    except BaseException:
        shutil.rmtree(directory)
        raise


def _check_alias_cache(netlist, spef, ad, st):
    """A filtered ILM may have already lost the renamed net. Never repair it in place."""
    receipt = st.get("internal_alias")
    nl = _alias_module(netlist) if spef else None
    if not receipt and (nl is None or not _buffer_aliases(nl)):
        return
    _alias_check(receipt and spef and nl and
                 json.dumps(receipt.get("aliases"), sort_keys=True) == json.dumps({
                     n: dict(port=p, driver=d, internal_pins=i, driver_pins=o)
                     for n, (p, d, i, o) in _buffer_aliases(nl).items()}, sort_keys=True) and
                 all(receipt.get(key) == _alias_hash(path) for key, path in (
                     ("netlist_sha256", netlist), ("spef_sha256", spef),
                     ("ilm_netlist_sha256", ad / "6_final.v"), ("ilm_spef_sha256", ad / "6_final.spef"))),
                 f"stale alias data in {ad}, regenerate with --rebuild")


def filter_spef(src, dst, kept_nets):
    """copy SPEF src -> dst keeping only the *D_NET blocks of kept nets (canonical names) and the name-map entries
    they reference.  -> (nets kept, nets total)."""
    kept_norm = {vnorm(n) for n in kept_nets}
    head, nmap, ports, blocks = [], {}, [], []
    state = "head"
    cur, keep_cur, total = None, False, 0
    with _open(src) as f:
        for line in f:
            if state == "head":
                if line.startswith("*NAME_MAP"):
                    state = "map"
                    continue
                if line.startswith("*PORTS"):
                    state = "ports"
                    ports.append(line)
                    continue
                if line.startswith("*D_NET"):
                    state = "nets"
                else:
                    head.append(line)
                    continue
            if state == "map":
                if line.startswith("*PORTS"):
                    state = "ports"
                    ports.append(line)
                    continue
                if line.startswith("*D_NET"):
                    state = "nets"
                else:
                    s = line.split(None, 1)
                    if len(s) == 2 and s[0].startswith("*"):
                        nmap[s[0]] = s[1].rstrip("\n")
                    continue
            if state == "ports":
                if line.startswith("*D_NET"):
                    state = "nets"
                else:
                    ports.append(line)
                    continue
            if line.startswith("*D_NET"):
                total += 1
                tok = line.split()[1]
                name = nmap.get(tok, tok)
                keep_cur = vnorm(name) in kept_norm
                cur = [line] if keep_cur else None
                if keep_cur:
                    blocks.append(cur)
                continue
            if keep_cur:
                cur.append(line)
    refs = set()
    rx = re.compile(r"\*\d+")
    for b in blocks:
        for line in b:
            refs.update(rx.findall(line))
    for line in ports:
        refs.update(rx.findall(line))
    with open(dst, "w") as o:
        o.writelines(head)
        if refs & set(nmap):
            o.write("*NAME_MAP\n")
        for k, v in nmap.items():
            if k in refs:
                o.write(f"{k} {v}\n")
        o.write("\n")
        o.writelines(ports)
        o.write("\n")
        for b in blocks:
            o.writelines(b)
    return len(blocks), total


# --------------------------------------------------------------------------------------------------------- SPEF stitch
# OpenSTA (2.6.0 and the fleet be771a0) keys a net's parasitic network on the net it reaches from the driver pin through
# the hierarchy (the top net), while `read_spef -path <inst>` stores a partition's PORT nets on the partition-internal
# net.  Every net that crosses a partition port (clock tap nets, both halves of every seam) therefore lost its routed
# RC in the die run (proved on the stitch test case: tap-wire delay 16.7 ps -> 0, seam slack 140.3 -> 190.5 ps).
# The stitch: the partition SPEFs are read WITHOUT their port nets (core SPEF), and every top net that joins partition
# ports is written as ONE die-level network in stitch.spef (partition port-net segments with node names prefixed by
# the instance path, the partition *P nodes become junction nodes, plus the die-level segment of --die-spef), read
# with plain read_spef after the partitions.
_SPEF_UNIT = {"C": {"PF": 1.0, "FF": 1e-3, "NF": 1e3, "UF": 1e6}, "R": {"OHM": 1.0, "KOHM": 1e3, "MOHM": 1e6}}
_ESC_RE = re.compile(r"([^A-Za-z0-9_\\])")


def spef_esc(name):
    """SPEF identifier of a canonical (unescaped) name: every non-word character backslash-escaped, except a trailing
    bus subscript [k] (a bus bit, as the die top's bus wires and ports are)."""
    m = re.fullmatch(r"(.*?)(\[\d+\])?", name)
    return _ESC_RE.sub(r"\\\1", m.group(1)) + (m.group(2) or "")


class SpefNet:
    __slots__ = ("name", "ports", "pins", "caps", "res", "raw")

    def __init__(self, name):
        self.name, self.ports, self.pins, self.caps, self.res, self.raw = name, [], [], [], [], None


def _parse_dnet(lines, nmap, cs, rs):
    """*D_NET block lines -> SpefNet (raw tokens with name-map refs resolved, values in PF / OHM)."""
    def r(t):
        if t.startswith("*"):
            b, _, p = t.partition(":")
            return nmap.get(b, b) + (":" + p if p else "")
        return t
    net = SpefNet(r(lines[0].split()[1]))
    sec = None
    for line in lines[1:]:
        f = line.split()
        if not f:
            continue
        if f[0] in ("*CONN", "*CAP", "*RES", "*INDUC", "*END"):
            sec = f[0]
            continue
        if sec == "*CONN":
            if f[0] == "*P":
                net.ports.append((r(f[1]), f[2]))
            elif f[0] == "*I":
                net.pins.append((r(f[1]), f[2]))
        elif sec == "*CAP":
            if len(f) == 3:
                net.caps.append((r(f[1]), None, float(f[2]) * cs))
            elif len(f) >= 4:
                net.caps.append((r(f[1]), r(f[2]), float(f[3]) * cs))
        elif sec == "*RES" and len(f) >= 4:
            net.res.append((r(f[1]), r(f[2]), float(f[3]) * rs))
    return net


def spef_split(src, core_dst=None):
    """one pass over a SPEF: every *D_NET with a *P connection (a port net) is parsed (raw lines kept) and returned,
    every other net is copied to core_dst (with the header and the name map; *PORTS dropped).
    -> ({canonical port bit: SpefNet}, stats)."""
    nmap, cs, rs = {}, 1.0, 1.0
    state, cur, out_nets, n_core = "head", None, [], 0
    o = open(core_dst, "w") if core_dst else None

    def flush(block):
        nonlocal n_core
        if not block:
            return
        if any(ln.startswith("*P ") for ln in block):
            net = _parse_dnet(block, nmap, cs, rs)
            net.raw = block
            out_nets.append(net)
            return
        n_core += 1
        if o:
            o.writelines(block)
    try:
        with _open(src) as f:
            for line in f:
                if state in ("head", "map", "ports") and not line.startswith("*D_NET"):
                    if line.startswith("*NAME_MAP"):
                        state = "map"                    # written with its first entry (an empty map is a syntax error)
                        continue
                    elif line.startswith("*PORTS"):
                        state = "ports"
                        continue
                    elif state == "map":
                        s = line.split(None, 1)
                        if len(s) == 2 and s[0].startswith("*"):
                            if not nmap and o:
                                o.write("*NAME_MAP\n")
                            nmap[s[0]] = s[1].strip()
                    elif state == "head":
                        m = re.match(r"\*([CR])_UNIT\s+(\S+)\s+(\S+)", line)
                        if m:
                            v = float(m.group(2)) * _SPEF_UNIT[m.group(1)][m.group(3).upper()]
                            cs, rs = (v, rs) if m.group(1) == "C" else (cs, v)
                    if state == "ports":
                        continue
                    if o:
                        o.write(line)
                    continue
                if line.startswith("*D_NET"):
                    state = "nets"
                    flush(cur)
                    cur = [line]
                elif cur is not None:
                    cur.append(line)
            flush(cur)
    finally:
        if o:
            o.close()
    by_port = {}
    for net in out_nets:
        for p, _ in net.ports:
            by_port[vnorm(p)] = net
    return by_port, dict(core_nets=n_core, port_nets=len(out_nets), c_scale=cs, r_scale=rs)


def top_conns(top_nl, pdirs):
    """{top net bit: [(instance, port bit, direction)]} of every partition-instance pin (bit level, Verilog LSB
    alignment on width mismatch)."""
    on = defaultdict(list)
    for cell, inst, conns in top_nl.insts:
        dirs = pdirs.get(cell, {})
        for pin, bits in conns:
            base = re.sub(r"\[\d+\]$", "", pin)
            d, msb, lsb = dirs.get(base, ("input", None, None))
            if msb is not None and pin == base:
                st = -1 if msb >= lsb else 1
                pbits = [f"{base}[{k}]" for k in range(msb, lsb + st, st)]
            else:
                pbits = [pin]
            k = min(len(pbits), len(bits))
            for pb, b in zip(pbits[len(pbits) - k:], bits[len(bits) - k:]):
                if "'" not in b:
                    on[b].append((inst, pb, d))
    return on


def _flat_pin_tokens(module, netlist, port_nets):
    """Escape literal slashes inside verified flat leaf instance names only.

    The child SPEF can spell a flat Verilog escaped identifier with bare
    slashes. In a top-level SPEF those slashes become hierarchy separators.
    Retain the source spelling of every other escape and of the pin suffix.
    """
    if not netlist:
        return {}
    candidates = {}
    for net in {id(v): v for v in port_nets.values()}.values():
        for token, _ in net.pins:
            name, sep, pin = token.rpartition(":")
            if sep and pin and re.search(r"(?<!\\)/", name):
                candidates[token] = (name, pin)
    if not candidates:
        return {}
    mods = read_verilog(netlist)
    if set(mods) != {module}:  # no inference through potentially nested module definitions
        return {}
    insts = mods[module].insts
    names = {inst for _, inst, _ in insts}
    flat = {(inst, pin) for _, inst, conns in insts if "/" in inst for pin, _ in conns}
    fixed = {}
    for token, (name, pin) in candidates.items():
        inst = vnorm(name)
        if (inst, vnorm(pin)) not in flat or any(inst[:i] in names for i, c in enumerate(inst) if c == "/"):
            continue
        fixed[token] = re.sub(r"(?<!\\)/", r"\\/", name) + ":" + pin
    return fixed


def _connected_rc(source, sinks, caps, res):
    """Positive extracted RC with a conducting path to each specified terminal."""
    import math
    if not sinks or not caps or not all(math.isfinite(v) and v >= 0 for v in caps.values()):
        return False
    graph = defaultdict(set)
    for a, b, r in res:
        if not math.isfinite(r) or r <= 0:
            return False
        graph[a].add(b)
        graph[b].add(a)
    seen = set()
    todo = [source]
    while todo:
        node = todo.pop()
        if node not in seen:
            seen.add(node)
            todo.extend(graph[node] - seen)
    return source not in sinks and sinks <= seen and any(caps.get(k, 0) > 0 for k in seen)


def _port_rc(port_nets, inst, pin):
    net = port_nets.get(inst, {}).get(pin)
    if not net:
        return False
    caps = defaultdict(float)
    nodes = {p for p, _ in net.ports + net.pins}
    _emit(net, lambda p: p if p in nodes or p.rpartition(':')[0] == net.name else None, caps, [])
    return any(vnorm(p) == pin and _connected_rc(p, {k for k, _ in net.pins}, caps, net.res)
               for p, _ in net.ports)


def _witness_paths(seams, junction, caps, res, port_nets):
    """Check die RC before adding the partition halves. An ideal hub cannot certify a pin."""
    for seam in seams:
        src = (seam['src'], seam['src_pin'])
        dst = (seam['dst'], seam['dst_pin'])
        if (junction.get(src) and junction.get(dst) and _port_rc(port_nets, *src)
                and _port_rc(port_nets, *dst) and _connected_rc(junction[src], {junction[dst]}, caps, res)):
            yield seam


def _verify_terminals(module, verilog, port_rc, core):
    """Match SPEF terminals to flat Verilog. Also trace every ctree stage from root."""
    nl = read_verilog(verilog)[module]
    tree = module == CTREE_MODULE
    aliases = dict(nl.assigns)

    def canonical(n):
        seen = set()
        while n in aliases:
            if n in seen:
                raise SystemExit(f'{module}: cyclic assignment at {n}')
            seen.add(n)
            n = aliases[n]
        return n

    ports = {canonical(pin) for pin in port_rc}
    terminals, children = defaultdict(list), defaultdict(list)
    for _, inst, conns in nl.insts:
        for pin, bits in conns:
            for bit in bits:
                n = canonical(bit)
                if tree or n in ports:
                    terminals[n].append(f'{inst}:{pin}')
        if tree:
            pins = dict(conns)
            if set(pins) != {'A', 'Y'} or any(len(bits) != 1 for bits in pins.values()):
                raise SystemExit(f'{module}/{inst}: expected scalar A to Y clock stage')
            children[canonical(pins['A'][0])].append(canonical(pins['Y'][0]))

    def compare(n, net):
        pins = sorted(vnorm(p) for p, _ in net.pins)
        if not pins or pins != sorted(terminals.get(n, ())):
            raise SystemExit(f'{module}/{n}: SPEF terminals differ from netlist')

    for pin, net in port_rc.items():
        compare(canonical(pin), net)
    if tree:
        seen, stack = set(), ['root']
        while stack:
            n = stack.pop()
            if n in seen:
                raise SystemExit(f'{module}/{n}: repeated clock driver')
            seen.add(n)
            stack.extend(children.get(n, ()))
        internal = seen - ports
        if seen != set(terminals) or not ports <= seen or internal != _die_split(core):
            raise SystemExit(f'{module}: missing or disconnected clock nets')
        segments, _ = _die_split(core, want=internal)
        for n, net in segments.items():
            compare(n, net)
            drivers = [p for p, direction in net.pins if direction == 'O']
            loads = {p for p, direction in net.pins if direction == 'I'}
            caps, resistors = defaultdict(float), []
            nodes = loads.union(drivers)
            _emit(net, lambda p: p if p in nodes or p.rpartition(':')[0] == net.name else None, caps, resistors)
            if len(drivers) != 1 or len(loads) + 1 != len(net.pins) or not _connected_rc(drivers[0], loads, caps, resistors):
                raise SystemExit(f'{module}/{n}: disconnected internal clock RC')
    return hashlib.sha256(json.dumps(sorted((n, sorted(v)) for n, v in terminals.items())).encode()).hexdigest()


def _require_tap_rc(inst_mod, pdirs, net_of, port_nets, station=False):
    """Require both halves of every HEAD turn and tile clock tap, including the ctree root."""
    if not _port_rc(port_nets, CTREE_INST, 'root'):
        raise SystemExit('missing extracted ctree root')
    required = {}
    if station:
        from io_hold_qualification import head_st_masters
        required = {i: 'ot_s81'+m for i, m in head_st_masters().items()}
        if any(inst_mod.get(i) != m for i, m in required.items()):
            raise SystemExit('missing station turn instance or module')
    measured = {}
    for inst, module in inst_mod.items():
        if inst not in required and module not in {'ot_s81hd_tile_p', 'ot_s81hd_turn_a', 'ot_s81hd_turn_b'}:
            continue
        taps = {p for p, (d, _, _) in pdirs[module].items() if d == 'input' and re.fullmatch(r'clk(_[ct][0-9]+)?', p)}
        if 'clk' not in taps:
            raise SystemExit(f'{inst} has no root clock port')
        for pin in taps:
            tree = CTREE_INST, f't_{inst}__{pin}'
            if (not _port_rc(port_nets, *tree) or not _port_rc(port_nets, inst, pin)
                    or not net_of.get(tree) or net_of[tree] != net_of.get((inst, pin))):
                raise SystemExit(f'missing extracted clock tap for {inst}/{pin}')
        if inst in required:
            measured[inst] = sorted(taps)
    return measured


def write_stitch(top_nl, pdirs, inst_spef, out_dir, die_spef=None, leaf_insts=(), module_netlists=None, witness_seams=None, station=False):
    """die-level stitch SPEF.  inst_spef: {instance: partition SPEF} (the per-module SPEF of every instance read with
    -path); each module's SPEF is split once into OUT/<module>.core.spef (read with -path instead of the original) and
    its port nets.  leaf_insts: instances whose pins are leaf pins (ETM cells): attached at the junction as *I.
    die_spef: routed die SPEF; its nets on stitched top nets are merged (partition pins in it become the junctions)
    and the rest goes to OUT/die.core.spef.  -> (stitch path, {instance: core SPEF}, die core SPEF | None, stats)."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    inst_mod = {inst: cell for cell, inst, _ in top_nl.insts}
    on = top_conns(top_nl, pdirs)
    top_ports = {b: d for d, _, b in top_nl.port_bits()}
    # top nets per (instance, port bit)
    net_of = {(i, pb): n for n, ends in on.items() for i, pb, _ in ends}
    mods = defaultdict(list)
    for inst, sp in inst_spef.items():
        mods[(inst_mod[inst], str(sp))].append(inst)
    port_nets, core_of, stats = {}, {}, dict(modules={}, nets=0, skipped_multi_top=[], merged_die_nets=0)
    rewritten = {}
    for (m, sp), insts in sorted(mods.items()):
        # a port net with ports on several top nets (partition feedthrough) or none (open / tied port) stays in the
        # core SPEF (old behaviour: no stitch)
        core = out_dir / f"{re.sub(r'[^A-Za-z0-9_.-]', '_', m)}.core.spef"
        pn, st = spef_split(sp, core)
        if witness_seams is not None and CTREE_INST in inst_mod:
            st['terminals_sha256'] = _verify_terminals(m, module_netlists[m], pn, core)
        keep = {}
        for net in {id(x): x for x in pn.values()}.values():
            for inst in insts:
                tops = {net_of.get((inst, vnorm(p))) for p, _ in net.ports}
                if None in tops or len(tops) != 1:
                    keep[id(net)] = net
                    if len(tops - {None}) > 1:
                        stats["skipped_multi_top"].append(f"{inst}/{vnorm(net.name)}")
        if keep:
            with open(core, "a") as o:
                for net in keep.values():
                    o.writelines(net.raw)
            pn = {p: x for p, x in pn.items() if id(x) not in keep}
        rewritten[m] = _flat_pin_tokens(m, (module_netlists or {}).get(m), pn)
        st["port_nets_kept_in_core"] = len(keep)
        stats["modules"][m] = st
        for inst in insts:
            port_nets[inst] = pn
            if st["core_nets"] + len(keep):          # (a SPEF without nets is a syntax error)
                core_of[inst] = str(core)
    die_nets, die_core = {}, None
    if die_spef:
        stitched_top = {n for n, ends in on.items() if any(i in port_nets for i, _, _ in ends)}
        want = _die_split(die_spef) & stitched_top
        die_core = out_dir / "die.core.spef"
        die_nets, n_core = _die_split(die_spef, die_core, want)
        stats["merged_die_nets"] = len(die_nets)
        if not n_core:
            die_core = None                          # every die net was merged into the stitch
    leaf = set(leaf_insts)
    L = ["*SPEF \"ieee 1481-1999\"", "*DESIGN \"%s\"" % top_nl.name, "*DATE \"die_sta stitch\"",
         "*VENDOR \"OpenTallas\"", "*PROGRAM \"die_sta.py\"", "*VERSION \"1\"",
         "*DESIGN_FLOW \"NAME_SCOPE LOCAL\" \"PIN_CAP NONE\"", "*DIVIDER /", "*DELIMITER :", "*BUS_DELIMITER []",
         "*T_UNIT 1 NS", "*C_UNIT 1 PF", "*R_UNIT 1 OHM", "*L_UNIT 1 HENRY", ""]
    head, L, used_ports = L, [], []
    if witness_seams is not None and CTREE_INST in inst_mod:
        measured = _require_tap_rc(inst_mod, pdirs, net_of, port_nets, station)
        if station:
            stats['station_taps'] = measured
    audit, witnessed = defaultdict(list), []
    for seam in witness_seams or ():
        audit[seam["net"]].append(seam)
    for n in sorted(on):
        ends = on[n]
        segs = []
        for inst, pb, d in ends:
            net = port_nets.get(inst, {}).get(pb)
            if net is not None:
                segs.append((inst, net))
        segs = list({(i, id(x)): (i, x) for i, x in segs}.values())
        if not segs:
            continue
        N = spef_esc(n)
        idx = [1]

        def new_node():
            idx[0] += 1
            return f"{N}:{idx[0]}"
        dseg = die_nets.get(n)
        if n in top_ports:
            hub = N                                  # the die port node itself
        else:
            hub = f"{N}:1"
        junction = {}
        for inst, pb, d in ends:
            junction[(inst, pb)] = hub if dseg is None else None
        conn, caps, res = [], defaultdict(float), []
        if n in top_ports:
            conn.append(f"*P {N} {'I' if top_ports[n] == 'input' else 'O' if top_ports[n] == 'output' else 'B'}")
        if dseg is not None:
            ploc = {t for t, _ in dseg.ports}
            pinloc = {}
            for t, dr in dseg.pins:
                i, _, p = vnorm(t).rpartition(":")
                if i in inst_mod and (i in port_nets or i in leaf):
                    pinloc[t] = ("J", (i, p))
                else:
                    pinloc[t] = ("P", t)
                    conn.append(f"*I {t} {dr}")
            inmap = {}

            def dnode(t):
                if t in ploc:
                    return N
                if t in pinloc:
                    k, v = pinloc[t]
                    if k == "P":
                        return t
                    if junction.get(v) is None:
                        junction[v] = new_node()
                    return junction[v]
                b, _, x = t.rpartition(":")
                if b == dseg.name and x:
                    if t not in inmap:
                        inmap[t] = new_node()
                    return inmap[t]
                return None
            _emit(dseg, dnode, caps, res)
            if n in audit:
                witnessed.extend(_witness_paths(audit[n], junction, caps, res, port_nets))
        for (inst, pb), j in list(junction.items()):
            if j is None:                            # partition pin not in the die segment: own (floating) junction
                junction[(inst, pb)] = new_node()
        for inst, pb, d in ends:
            if inst in leaf:                         # leaf cell pin (ETM): 1 mohm to its junction
                pin = f"{spef_esc(inst)}:{spef_esc(pb)}"
                conn.append(f"*I {pin} {'O' if d == 'output' else 'I'}")
                res.append((junction[(inst, pb)], pin, 1e-3))
        for inst, net in segs:
            pre = spef_esc(inst) + "/"
            ploc = {t: (inst, vnorm(t)) for t, _ in net.ports}
            mapping = rewritten[inst_mod[inst]]
            pins = {t: pre + mapping.get(t, t) for t, _ in net.pins}
            conn += [f"*I {pins[t]} {dr}" for t, dr in net.pins]
            inmap = {}

            def node(t, net=net, ploc=ploc, pins=pins, pre=pre, inmap=inmap):
                if t in ploc:
                    return junction.get(ploc[t]) or junction.setdefault(ploc[t], new_node())
                if t in pins:
                    return pins[t]
                b, _, x = t.rpartition(":")
                if b == net.name and x:
                    if t not in inmap:
                        inmap[t] = new_node()
                    return inmap[t]
                return None
            _emit(net, node, caps, res)
        stats["nets"] += 1
        if n in top_ports:
            used_ports.append(n)
        tot = sum(caps.values())
        L.append(f"*D_NET {N} {tot:.6g}")
        L.append("*CONN")
        L += conn
        L.append("*CAP")
        L += [f"{k + 1} {nd} {v:.6g}" for k, (nd, v) in enumerate(caps.items())]
        L.append("*RES")
        L += [f"{k + 1} {a} {b} {v:.6g}" for k, (a, b, v) in enumerate(res)]
        L += ["*END", ""]
    if used_ports:
        head += ["*PORTS"] + [f"{spef_esc(n)} {'I' if top_ports[n] == 'input' else 'O' if top_ports[n] == 'output' else 'B'}"
                              for n in used_ports] + [""]
    path = out_dir / "stitch.spef"
    path.write_text("\n".join(head + L) + "\n")
    if not stats["nets"]:
        path = None                                  # nothing crosses a port with parasitics: no stitch read
    if witness_seams is not None:
        stats['stitched_pin_sha256'] = {k: seam_pin_digest(bits) for k, bits in seam_groups(witnessed)}
    return path, core_of, (str(die_core) if die_core else None), stats


def _emit(net, node, caps, res):
    """map one segment's CAP / RES onto stitched node names; coupling caps are grounded on the local node (OpenSTA's
    read_spef default: coupling reduced to ground with factor 1, as for the partition's own nets)."""
    for a, b, v in net.caps:
        na = node(a)
        nb = node(b) if b is not None else None
        tgt = na if na is not None else nb
        if tgt is not None:
            caps[tgt] += v
    for a, b, v in net.res:
        na, nb = node(a), node(b)
        if na is None or nb is None:
            raise SystemExit(f"die_sta stitch: {net.name}: resistor to a foreign node {a} {b}")
        res.append((na, nb, v))


def _die_split(src, core_dst=None, want=None):
    """routed die SPEF.  want None: -> set of its net names (canonical).  Else: -> ({top net: SpefNet} of the nets in
    want, nets copied to core_dst); every other net is copied to core_dst."""
    nmap, cs, rs, state, cur, got, names, n_core = {}, 1.0, 1.0, "head", None, {}, set(), 0
    o = open(core_dst, "w") if core_dst and want is not None else None

    def flush(block):
        nonlocal n_core
        if not block:
            return
        tok = block[0].split()[1]
        nm = vnorm(nmap.get(tok, tok))
        if want is None:
            names.add(nm)
        elif nm in want:
            got[nm] = _parse_dnet(block, nmap, cs, rs)
        elif o:
            n_core += 1
            o.writelines(block)
    try:
        with _open(src) as f:
            for line in f:
                if state != "nets" and not line.startswith("*D_NET"):
                    if line.startswith("*NAME_MAP"):
                        state = "map"
                    elif state == "map" and line.startswith("*"):
                        s = line.split(None, 1)
                        if len(s) == 2 and re.fullmatch(r"\*\d+", s[0]):
                            nmap[s[0]] = s[1].strip()
                    m = re.match(r"\*([CR])_UNIT\s+(\S+)\s+(\S+)", line)
                    if m:
                        v = float(m.group(2)) * _SPEF_UNIT[m.group(1)][m.group(3).upper()]
                        cs, rs = (v, rs) if m.group(1) == "C" else (cs, v)
                    if o:
                        o.write(line)
                    continue
                if line.startswith("*D_NET"):
                    state = "nets"
                    flush(cur)
                    cur = [line]
                elif cur is not None:
                    cur.append(line)
            flush(cur)
    finally:
        if o:
            o.close()
    return names if want is None else (got, n_core)


# --------------------------------------------------------------------------------------------------------- ilm command
def sdc_clock_ports(sdc):
    """ports of the kit SDC's real clocks (create_clock with ports; virtual clocks have none)."""
    if not sdc or not Path(sdc).is_file():
        return None
    text = Path(sdc).read_text(errors="replace").replace("\\\n", " ")
    out = set()
    # A clock declaration is evidence only when its entire target is literal.
    # Generated SDC uses either a single get_ports or a list of such selections.
    name = r"[A-Za-z_][A-Za-z0-9_./]*(?:\[\d+\])?"
    literal = re.compile(rf"\[\s*get_ports\s+(?:-quiet\s+)?(?:\{{\s*({name}(?:\s+{name})*)\s*\}}|({name}))\s*\]")
    clock_name = r'(?:[\w./-]+|\{[\w./-]+\}|"[\w./-]+")'
    period = r"(?:[\d.eE+-]+|\$[A-Za-z_]\w*|\$\{[A-Za-z_]\w*\})"
    options = re.compile(rf"create_clock(?:\s+(?:-name\s+{clock_name}|-period\s+{period}"
                         r"|-waveform\s+\{[\d.eE+\s-]+\}|-add))*\s+")
    for line in text.splitlines():
        for command in line.split(";"):
            command = command.strip()
            if command.startswith("#"):
                break
            prefix = options.match(command)
            if not prefix:
                continue
            target = command[prefix.end():]
            many = re.fullmatch(r"\[list\s+(.+)\]", target)
            if many:
                target = many.group(1).strip()
            names = set()
            while target:
                m = literal.match(target)
                if not m:
                    break
                names.update((m.group(1) or m.group(2)).split())
                if m.end() == len(target):
                    out.update(names)
                    break
                if not many or not target[m.end()].isspace():
                    break
                target = target[m.end():].lstrip()
    return out or None


def make_ilm(netlist, spef, out, libs, sdc=None, clock_re=CLOCK_PORT_RE):
    t0 = time.time()
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    cells = read_liberty_cells(libs)
    mods = read_verilog(netlist)
    if len(mods) != 1:
        raise SystemExit(f"die_sta ilm: {netlist}: expected one flat module, found {sorted(mods)}")
    nl = next(iter(mods.values()))
    used = {c for c, _, _ in nl.insts}
    hier = used & set(mods)
    if hier:
        raise SystemExit(f"die_sta ilm: hierarchical netlist ({sorted(hier)[:3]}): flatten first")
    cps = sdc_clock_ports(sdc) or {n for d, n, *_ in nl.ports if d == "input" and re.match(clock_re, n)}
    red, kept, wires, st = extract_ilm(nl, cells, cps)
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        mapped, alias = part_spef(netlist, spef, tmp, nl=nl)
        write_ilm_verilog(nl, red, wires, out / "6_final.v")
        nk, nt = filter_spef(mapped, out / "6_final.spef", kept) if mapped else (0, 0)
    if alias:
        alias.update(ilm_netlist_sha256=_alias_hash(out / "6_final.v"),
                     ilm_spef_sha256=_alias_hash(out / "6_final.spef"))
        st["internal_alias"] = alias
    st.update(module=nl.name, clock_ports=sorted(cps), spef_nets=nt, spef_nets_kept=nk, netlist=str(netlist),
              spef=str(spef), seconds=round(time.time() - t0, 1))
    (out / "ilm.json").write_text(json.dumps(st, indent=1) + "\n")
    return st


# --------------------------------------------------------------------------------------------------------- die top/seams
def module_of(netlist):
    with _open(netlist) as f:
        for line in f:
            m = re.match(r"\s*module\s+(\\\S+|[A-Za-z_][A-Za-z0-9_$]*)", line)
            if m:
                return vnorm(m.group(1))
    return None


def find_parts(parts_dir):
    """{module: dir} for every PARTS/<x>/6_final.v."""
    out = {}
    for v in sorted(Path(parts_dir).glob("*/6_final.v")):
        m = module_of(v)
        if m:
            out[m] = v.parent
    return out


def _header_statements(lines):
    """Stream semicolon-delimited declarations without interpreting punctuation inside escaped identifiers."""
    token = re.compile(r"\\\S+|//.*|/\*|;|[^\\;/]+|.")
    comment = False
    fields = []
    for line in lines:
        pos = 0
        while pos < len(line):
            if comment:
                end = line.find("*/", pos)
                if end < 0:
                    break
                comment, pos = False, end + 2
                continue
            m = token.match(line, pos)
            pos = m.end()
            s = m.group()
            if s.startswith("//"):
                fields.append(" ")
                break
            if s == "/*":
                fields.append(" ")
                comment = True
            elif s == ";":
                yield "".join(fields).strip()
                fields.clear()
            else:
                fields.append(s)


def port_dirs(netlist):
    """{port: (direction, msb, lsb)} from the first structural module."""
    out = {}
    decl = re.compile(r"(input|output|inout)\s+(?:(?:wire|reg|logic|signed)\s+)*"
                      r"(?:\[\s*(\d+)\s*:\s*(\d+)\s*\]\s*)?(.*)", re.S)
    with _open(netlist) as f:
        for stmt in _header_statements(f):
            m = decl.fullmatch(stmt)
            if m:
                msb, lsb = (int(x) if x is not None else None for x in m.group(2, 3))
                for n in re.findall(r"\\\S+|[^,\s]+", m.group(4)):
                    out[vnorm(n)] = (m.group(1), msb, lsb)
            # OpenROAD exports can interleave internal wires with I/O declarations.
            elif re.match(r"endmodule\b", stmt) or (out and re.match(r"[A-Za-z_\\]\S*\s+\S+\s*\(", stmt)):
                break
    return out


def die_seams(top_nl, part_dirs_by_module):
    """[{net, src, src_pin, dst, dst_pin, dst_bus}] of the die top's internal nets that join an output of one
    partition to an input of another (bit level)."""
    pdir = {m: port_dirs(d / "6_final.v") for m, d in part_dirs_by_module.items()}
    top_ports = {b for _, _, b in top_nl.port_bits()}
    on = defaultdict(list)
    for cell, inst, conns in top_nl.insts:
        dirs = pdir.get(cell, {})
        for pin, bits in conns:
            base = re.sub(r"\[\d+\]$", "", pin)
            d, msb, lsb = dirs.get(base, ("input", None, None))
            if msb is not None and pin == base:
                st = -1 if msb >= lsb else 1
                pbits = [f"{base}[{k}]" for k in range(msb, lsb + st, st)]
            else:
                pbits = [pin]
            # Verilog width mismatch: bits connect from the LSB, the rest of the port stays open
            k = min(len(pbits), len(bits))
            for pb, b in zip(pbits[len(pbits) - k:], bits[len(bits) - k:]):
                if "'" not in b:
                    on[b].append((inst, pb, base, d))
    seams = []
    for net, ends in sorted(on.items()):
        if net in top_ports:
            continue
        for s in (e for e in ends if e[3] == "output"):
            for e in ends:
                if e[3] == "input" and e[0] != s[0]:
                    seams.append(dict(net=net, src=s[0], src_pin=s[1], dst=e[0], dst_pin=e[1],
                                      dst_bus=e[2]))
    return seams



def seam_groups(seams):
    """Keep multiplicity so duplicate wiring cannot disappear before matching the plan."""
    groups = defaultdict(list)
    for s in seams:
        key = f"{s['src']}->{s['dst']}/{s['dst_bus']}"
        groups[key].append((f"{s['dst']}/{s['dst_pin']}", f"{s['src']}/{s['src_pin']}"))
    return sorted((name, sorted(pairs)) for name, pairs in groups.items())


def seam_pin_digest(bits):
    """Bind a group to every receiver/driver pin pair consumed by its STA loop.

    A scalar port can also be exported as a single-bit vector. Sort the
    normalized pairs, retaining multiplicity and the full instance names.
    """
    def pin(name):
        return name if name.endswith(']') else name + '[0]'
    pairs = sorted((pin(dst), pin(src)) for dst, src in bits)
    return hashlib.sha256(json.dumps(pairs, separators=(',', ':')).encode()).hexdigest()


def classify_clock_transfers(seams, parts, inst_mods, cells):
    """Separate proven clock wiring from register-D timing groups, never by port spelling.

    A receiver must name the pin as a real clock in its SDC or extracted ILM
    receipt. The source output must trace through real library BUF/INV/HB cells
    to an explicitly declared source clock input. Unproved candidates stay data
    seams, preserving the normal missing-path failure. Propagation is unchanged;
    each classified transfer is checked again in the linked STA clock network.
    """
    cache = {}

    def module(m):
        if m in cache:
            return cache[m]
        d = Path(parts[m]); nl = next(iter(read_verilog(d / "6_final.v").values()))
        declared = sdc_clock_ports(d / "6_final.sdc")
        origin = "6_final.sdc"
        if not declared and (d / "ilm.json").is_file():
            receipt = json.loads((d / "ilm.json").read_text())
            declared = set(receipt.get("clock_ports") or [])
            origin = "ilm.json:clock_ports"
        declared = set(declared or [])
        aliases = dict(nl.assigns)

        def root(n):
            seen = set()
            while n in aliases and n not in seen:
                seen.add(n); n = aliases[n]
            return n
        clocks = {b for direction, base, b in nl.port_bits()
                  if direction == "input" and (base in declared or b in declared)}
        roots = {root(b): b for b in clocks}
        drivers = defaultdict(list)
        loads = defaultdict(list)
        for cell, inst, conns in nl.insts:
            info = cells.get(cell)
            if not info:
                continue
            for pin, bits in conns:
                if info["pins"].get(re.sub(r"\[\d+\]$", "", pin)) == "output":
                    for b in bits:
                        drivers[root(b)].append((cell, inst, dict(conns)))
                elif info["pins"].get(re.sub(r"\[\d+\]$", "", pin)) == "input":
                    for b in bits:
                        loads[root(b)].append(f"{inst}/{pin}")

        def trace(n):
            chain = []; seen = set(); n = root(n); leaf = None
            while n not in roots:
                if n in seen or len(drivers.get(n, [])) != 1:
                    return None
                seen.add(n); cell, inst, co = drivers[n][0]; info = cells[cell]
                ins = [name for name, direction in info["pins"].items() if direction == "input"]
                outs = [name for name, direction in info["pins"].items() if direction == "output"]
                if (info["seq"] or not cell.startswith(("BUF", "INV", "CKINV", "HB"))
                        or len(ins) != 1 or len(outs) != 1 or len(co.get(ins[0], [])) != 1):
                    return None
                if leaf is None:
                    leaf = f"{inst}/{outs[0]}"
                chain.append(inst); n = root(co[ins[0]][0])
            leaf = leaf or next(iter(loads.get(n, [])), None)
            if leaf is None:
                return None
            return dict(source_clock_input=roots[n], source_buffer_chain=chain,
                        source_leaf_pin=leaf, source_clock_declaration=origin)
        clock_leaves = {b: loads.get(root(b), []) for b in clocks}
        cache[m] = clocks, trace, origin, clock_leaves
        return cache[m]

    data, transfers = [], []
    for seam in seams:
        clocks, _, origin, leaves = module(inst_mods[seam["dst"]])
        if seam["dst_pin"] not in clocks or not leaves.get(seam["dst_pin"]):
            data.append(seam); continue
        _, trace, _, _ = module(inst_mods[seam["src"]])
        witness = trace(seam["src_pin"])
        if witness is None:
            data.append(seam); continue
        transfers.append(dict(seam, kind="clock_transfer", receiver_clock_declaration=origin,
                              receiver_leaf_pin=leaves[seam["dst_pin"]][0], **witness))
    return data, transfers


def clock_transfer_tcl(transfers, report, witness=False):
    """Linked-network witness plus pulse/min-period reports; no clocks or exceptions are changed."""
    if not transfers:
        return []
    rows = []
    from io_hold_qualification import plan_digest
    for x in transfers:
        name = f"{x['src']}->{x['dst']}/{x['dst_pin']}"
        rows.append("{" + " ".join("{" + y + "}" for y in
                     (name, f"{x['src']}/{x.get('source_leaf_pin', x['src_pin'])}",
                      f"{x['dst']}/{x.get('receiver_leaf_pin', x['dst_pin'])}", plan_digest(x) if witness else "")) + "}")
    return ["set ot_clock_transfers {" + " ".join(rows) + "}", r'''
proc ot_transfer_clocks {pin} {
  set out {}
  catch {foreach c [get_property $pin clocks] {lappend out [get_full_name $c]}}
  if {[llength $out]} {return [lsort -unique $out]}
  # Hierarchical boundary pins may have no clock-property entry. Use the
  # actual buffer pin's propagated-clock tags, not a data-arrival surrogate.
  catch {
    foreach v [$pin vertices] {
      if {$v eq "NULL"} continue
      foreach which {min max} {
        set it [$v path_iterator rise $which]
        while {[$it has_next]} {
          set pa [$it next]; set tag [$pa tag]
          if {[string first "(clock prop)" $tag] >= 0} {lappend out [lindex $tag 3]}
        }
        $it finish
      }
    }
  }
  return [lsort -unique $out]
}
foreach row $ot_clock_transfers {
  lassign $row name src dst identity
  set sp [get_pins -quiet $src]; set dp [get_pins -quiet $dst]
  set status FAIL; set sc {}; set dc {}; set common {}
  if {[llength $sp] == 1 && [llength $dp] == 1} {
    set sc [ot_transfer_clocks [lindex $sp 0]]
    set dc [ot_transfer_clocks [lindex $dp 0]]
    foreach c $sc {if {[lsearch -exact $dc $c] >= 0} {lappend common $c}}
    if {[llength $common]} {set status PASS}
  }
  set line "CLOCK_TRANSFER $name $status source_clocks [llength $sc] receiver_clocks [llength $dc] common [llength $common]"
  if {$identity ne ""} {append line " transfer_sha256 $identity"}
  puts $fh $line
}
''', f"report_check_types -min_pulse_width -min_period -violators -digits 3 > {report}",
            f"puts $fh \"CLOCK_PULSE_REPORT {report}\""]


def clock_endpoint_catalog_tcl():
    """Actual linked sequential masters, using native OpenSTA APIs (no ODB dependency)."""
    return r'''set ot_ec_masters {}; set ot_ec_errors 0
foreach ot_ec_pin [all_registers -clock_pins] {
  if {[catch {
    set ot_ec_cells [get_cells -of_objects [list $ot_ec_pin]]
    if {[llength $ot_ec_cells] != 1} {error "clock pin has no unique owner"}
    set ot_ec_master [get_property [lindex $ot_ec_cells 0] ref_name]
    if {$ot_ec_master eq ""} {error "clock endpoint has no Liberty master"}
    dict set ot_ec_masters $ot_ec_master 1
  }]} {incr ot_ec_errors}
}
dict for {ot_ec_master unused} $ot_ec_masters {
  puts $fh "CLOCK_ENDPOINT_MASTER_HEX [binary encode hex [encoding convertto utf-8 $ot_ec_master]]"
}
puts $fh "CLOCK_ENDPOINT_CATALOG complete 1 errors $ot_ec_errors"
flush $fh'''


def evaluate_clock_endpoint_coverage(libs, corner_result, expected_sha256):
    """Keep native pair metrics separate from evidence of expanded child endpoints."""
    from signoff import clock_model_coverage
    catalog = corner_result.get("clock_endpoint_catalog") or {}
    if not catalog.get("complete") or catalog.get("errors", 1):
        return dict(schema="opentallas.clock_endpoint_coverage.v1", status="UNAVAILABLE", verdict="NOT RUN",
                    raw_pair_basis="visible_clock_pins", expanded_child_flop_pairs="NOT RUN",
                    reason="actual linked clock endpoint master catalog is incomplete")
    return clock_model_coverage(libs, catalog["masters"], expected_sha256)


# ETM-MARGIN 12-23: the partition ETM libs of the etm mode are written by corners.tcl (kit views) and by etm_tcl below; on a multi-clock
# unit (QC sle_su_l0 cl086d85ba) corners.tcl's clock-to-output is up to +3.4 ps above a single-corner write_timing_model, cause open:
# optimistic for hold.  A fixed margin on the FF hold check of the etm mode until it is explained (PR #868 writes the same 5 ps in the lib header).
ETM_HOLD_MARGIN_PS = 5.0


# --------------------------------------------------------------------------------------------------------------- STA tcl
def sta_tcl(top_path, top_name, inst_mods, mod_files, corner, libs, out_txt, mode, period_ps, groups, spine=None,
            die_spef=None, etm_libs=None, seam_paths=100000, reduce=False, spine_model="ports", stitch=None,
            extra_verilog=(), crpr_pairs=200, intra_pairs=0, clock_transfers=(), entry_phase=(), witness_pairs=False, strap_case=()):
    """OpenSTA script of one die run.  stitch: dict(core={instance: core SPEF}, spef=stitch SPEF, die_core=die SPEF
    without the stitched nets | None) from write_stitch; when given, the partition (and die-clock-tree) SPEFs are
    read as their core SPEFs with -path and the stitch SPEF (all port-crossing nets) after them.  crpr_pairs: CPPR
    credit searched for the worst-|skew| related seam pairs; intra_pairs: worst-K internal setup / hold paths per
    partition instance for the intra-partition related-pair skew (0 = off)."""
    hold_margin = ETM_HOLD_MARGIN_PS if (mode == "etm" and str(corner).upper() == "FF") else 0.0
    L = [f"# GENERATED by tools/die_plan/die_sta.py: die STA mode {mode} corner {corner}.",
         "set t0 [clock milliseconds]",
         # 1212: ASAP7 'timing group from output port'; 1655: SPEF port node of a bit tied to a die IO port (window
         # boundary, not a seam) -- seam port nodes connect; both flood the log at die scale
         "catch {suppress_msg 1212 1655}"]
    L += [f"read_liberty {x}" for x in libs]
    if mode == "etm":
        L += [f"read_liberty {x}" for x in etm_libs]
    else:
        L += [f"read_verilog {mod_files[m]['v']}" for m in sorted(set(inst_mods.values()))]
    L += [f"read_verilog {x}" for x in extra_verilog]
    L += [f"read_verilog {top_path}", f"link_design {top_name}", "puts \"OT_LINKED [expr {[clock milliseconds]-$t0}]\""]
    rd = f"read_spef{' -reduce' if reduce else ''}"
    if stitch:
        L += [f"{rd} -path {inst} {sp}" for inst, sp in sorted(stitch["core"].items())]
        if stitch.get("die_core"):
            L.append(f"read_spef {stitch['die_core']}")
        if stitch.get("spef"):
            L.append(f"{rd} {stitch['spef']}")
    else:
        if mode != "etm":
            for inst, m in sorted(inst_mods.items()):
                if mod_files[m].get("spef"):
                    L.append(f"{rd} -path {inst} {mod_files[m]['spef']}")
        if die_spef:
            L.append(f"read_spef {die_spef}")
    L.append("puts \"OT_PARASITICS [expr {[clock milliseconds]-$t0}]\"")
    if not (spine and spine_model == "ports"):
        L.append(f"create_clock -name clk -period {period_ps:.4f} [get_ports clk]")
    L.append("proc ot_leaf {p dir} { set q [get_pins -quiet $p]; if {$q eq \"\"} { return {} }; "
             "if {![get_property $q is_hierarchical]} { return [list $q] }; set n [get_nets -quiet $p]; "
             "if {$n eq \"\"} { return {} }; set out {}; foreach x [get_pins -of_objects $n] { "
             "if {[get_property $x is_hierarchical]} { continue }; if {[get_property $x direction] eq $dir} { lappend out $x } }; "
             "return $out }")
    if spine and spine_model == "gclk":
        # small windows (CP2 pair): a generated clock per tap pin with source latency = offset (CPPR per tap clock)
        for inst, taps in sorted(spine.items()):
            for port, off in sorted(taps.items()):
                ck = f"ck_{inst}_{port}"
                L.append(f"create_generated_clock -name {ck} -source [get_ports clk] -divide_by 1 [get_pins {inst}/{port}]")
                L.append(f"set_clock_latency -source {off:.4f} [get_clocks {ck}]")
    elif spine:
        # die scale: ONE clock on clk + one die port per tap (spine_top: every tap pin driven by its own port), source
        # latency = offset per port (thousands of generated clocks make the search quadratic in clocks)
        ports = [(f"ck_{inst}_{port}", off) for inst, taps in sorted(spine.items()) for port, off in sorted(taps.items())]
        L.append("create_clock -name clk -period %.4f [get_ports {clk %s}]" % (period_ps, " ".join(p for p, _ in ports)))
        L += [f"set_clock_latency -source {off:.4f} -clock clk [get_ports {p}]" for p, off in ports]
    L += ["set_propagated_clock [all_clocks]", "set sta_crpr_enabled 1",
          f"set ot_lim {SKEW_PS}; set ot_crpr_k {int(crpr_pairs)}; set ot_intra_k {int(intra_pairs)}",
          "set ot_parts {" + " ".join(sorted(inst_mods)) + "}",
          f"set_clock_uncertainty {UNC_SETUP_PS:.4f} -setup [all_clocks]",
          f"set_clock_uncertainty {UNC_HOLD_PS + hold_margin:.4f} -hold [all_clocks]",
          f"set fh [open {out_txt} w]",
          f"puts $fh \"mode {mode} corner {corner}\"",
          f"puts $fh \"etm_hold_margin_ps {hold_margin:.4f} (on top of hold uncertainty {UNC_HOLD_PS:.4f})\"",
          *(__import__("pin_entry_phase").sta_tcl_lines(entry_phase) if entry_phase else ()),
          *strap_case,
          f"proc ot_ck {{pin}} {{ if {{[catch {{set a [get_property $pin arrival_max_rise]}}] || $a eq \"\"}} {{ return NA }}; "
          "return [format %.2f $a] }",
          "proc ot_ckpin {pin} { set i [file dirname $pin]; foreach c {CLK CK clk} { set q [get_pins -quiet $i/$c]; "
          "if {$q ne \"\"} { return $q } }; return \"\" }",
          "proc ot_arr {pin} { set q [ot_ckpin $pin]; if {$q eq \"\"} { return NA }; return [ot_ck $q] }",
          # early (min) rise clock arrival at a register clock pin
          "proc ot_ckmin {pin} { if {[catch {set a [get_property $pin arrival_min_rise]}] || $a eq \"\"} { return NA }; "
          "return [format %.2f $a] }",
          # find_timing_paths: -group_path_count (be771a0) or -group_count (OpenSTA 2.6)
          "proc ot_ftp {dly k args} { if {[catch {set r [find_timing_paths -path_delay $dly -group_path_count $k "
          "-endpoint_path_count 1 {*}$args]}]} { set r [find_timing_paths -path_delay $dly -group_count $k -endpoint_count 1 {*}$args] }; "
          "return $r }",
          # CPPR credit of a path end (ps, magnitude): check_crpr (OpenSTA 2.6) or the report's 'clock reconvergence
          # pessimism' line (be771a0 has no check_crpr method)
          # Never report an unsupported seam probe as measured zero. Keep the historical intra fallback.
          "proc ot_crpr {pe {fallback 0.0}} { "
          "if {![catch {set c [expr {abs([$pe check_crpr]) * 1e12}]}] && $c < Inf} { return $c }; "
          "if {[catch {sta::redirect_string_begin}]} { return $fallback }; "
          "set failed [catch {sta::report_path_end $pe}]; "
          "if {[catch {set t [sta::redirect_string_end]}] || $failed} { return $fallback }; "
          "if {[regexp {(?:^|\\s)(-?[0-9]+[.]?[0-9]*)\\s+-?[0-9.]+\\s+clock reconvergence pessimism} $t -> c]} "
          "{ return [expr {abs($c)}] }; return $fallback }",
          "proc ot_p99 {v} { set n [llength $v]; if {!$n} { return 0.0 }; set s [lsort -real $v]; "
          "return [lindex $s [expr {max(0, int(ceil(0.99 * $n)) - 1)}]] }"]
    L.append(clock_endpoint_catalog_tcl())
    # seams per BIT: worst slack through the seam = min slack_max / slack_min over the leaf load pins of the seam net
    # inside the destination (only paths through the seam reach them); one timing update, O(1) per pin.  Face-flop
    # spread: clock arrival (rise, T/2 folded) at the registers on both ends of every seam bit (registered boundary).
    tab = Path(out_txt).with_name(Path(out_txt).stem + "_seams.tcl")
    with open(tab, "w") as f:
        f.write("set OT_SEAMS {\n")
        for gname, bits in groups:
            f.write("{" + gname + " {" + " ".join("{" + d + " " + sp + "}" for d, sp in bits) + "} " + seam_pin_digest(bits) + "}\n")
        f.write("}\n")
    L += [f"source {tab}",

          "array set ffarr {}",
          # registers of a seam bit: [list pin late-arrival early-arrival] (late = max rise, early = min rise at CK).
          # no find_timing_paths here: a -through query re-runs the search (~1 s each at die scale)
          "proc ot_reg {q} { set c [ot_ckpin $q]; if {$c eq \"\"} { return {} }; set a [ot_ck $c]; if {$a eq \"NA\"} { return {} }; "
          "set b [ot_ckmin $c]; if {$b eq \"NA\"} { set b $a }; return [list $q $a $b] }",
          "proc ot_ffarr {lv fan} { set out {}; foreach q $lv { set r [ot_reg [get_full_name $q]]; if {[llength $r]} { lappend out $r } }; "
          "if {[llength $out] || ![llength $lv]} { return $out }; "
          "if {$fan eq \"out\"} { set fl [get_fanout -from $lv -endpoints_only -flat] } else { set fl [get_fanin -to $lv -startpoints_only -flat] }; "
          "foreach q $fl { set r [ot_reg [get_full_name $q]]; if {[llength $r]} { lappend out $r } }; return $out }",
          # full timing update BEFORE any pin arrival query (an arrival query first segfaults OpenSTA be771a0)
          "set ot_w [sta::worst_slack_cmd max]; set ot_w [sta::worst_slack_cmd min]",
          "set ot_cand {}",
          "foreach g $OT_SEAMS { lassign $g gname bits pin_digest",
          '  puts $fh "SEAM_PINS $gname $pin_digest"',
          "  foreach dly {max min} { set n($dly) 0; set nneg($dly) 0; set tns($dly) 0.0; set w($dly) \"\"; set wb($dly) {} }",
          *(["  set paired_bits 0; set timed_bits 0"] if witness_pairs else []),
          "  set pn 0; set pmax \"\"; set pmin \"\"; set pmaxp {}; set pminp {}; set pabs {}; set p80 0",
          "  foreach b $bits { lassign $b d s; set lv [ot_leaf $d input]; set lo [ot_leaf $s output]",
          "    set cap [ot_ffarr $lv out]; set lau [ot_ffarr $lo in]",
          *(["    if {[llength $cap] && [llength $lau]} { incr paired_bits }"] if witness_pairs else []),
          "    foreach x [concat $cap $lau] { lassign $x nm a; lappend ffarr([lindex [split $nm /] 0]) $a }",
          # related pairs: every launch register x every capture register of the bit (usually 1 x 1).  Signed skew =
          # capture - launch: hold side late capture - early launch (+ hurts hold), setup side early capture - late
          # launch (- hurts setup); |skew| of a pair = max(hold side, -setup side)
          "    foreach l $lau { lassign $l ln llate learly; foreach c $cap { lassign $c cn clate cearly",
          "      set sh [expr {$clate - $learly}]; set ss [expr {$cearly - $llate}]; set ab [expr {max($sh, -$ss)}]",
          "      incr pn; lappend pabs $ab; if {$ab > $ot_lim} { incr p80 }",
          "      if {$pmax eq \"\" || $sh > $pmax} { set pmax $sh; set pmaxp [list $ln $cn] }",
          "      if {$pmin eq \"\" || $ss < $pmin} { set pmin $ss; set pminp [list $ln $cn] } } }",
          "    foreach dly {max min} { set best \"\"; foreach q $lv { set x [get_property $q slack_$dly]; "
          "if {$x eq \"\" || [string match *INF* $x]} { continue }; if {$best eq \"\" || $x < $best} { set best $x } }; "
          "if {$best eq \"\"} { continue }; " +
          ('if {$dly eq "' + ('max' if corner == 'TT' else 'min') +
           '" && [llength $cap] && [llength $lau] && abs($best) < Inf} { incr timed_bits }; '
           if witness_pairs else '') +
          "incr n($dly); if {$best < 0} { incr nneg($dly); set tns($dly) [expr {$tns($dly) + $best}] }; "
          "if {$w($dly) eq \"\" || $best < $w($dly)} { set w($dly) $best; set wb($dly) [list $lau $cap $s $d] } } }",
          "  foreach dly {max min} { if {$n($dly) == 0} { puts $fh \"SEAM $gname $dly NO_PATH bits [llength $bits]\"; continue }",
          "    lassign $wb($dly) lau cap s d; set sp $s; set la NA; set ep $d; set ca NA",
          "    if {[llength $lau]} { lassign [lindex $lau 0] sp la }; if {[llength $cap]} { lassign [lindex $cap 0] ep ca }",
          "    puts $fh [format \"SEAM %s %s paths %d worst %.3f neg %d tns %.3f launch %s capture %s from %s to %s bits %d\" "
          "$gname $dly $n($dly) $w($dly) $nneg($dly) $tns($dly) $la $ca $sp $ep [llength $bits]] }",
          *(['  puts $fh "PAIRED_BITS $gname $paired_bits $timed_bits"'] if witness_pairs else []),
          "  if {$pn} { puts $fh [format \"PAIRSKEW %s n %d max %.2f maxl %s maxc %s min %.2f minl %s minc %s p99 %.2f over %d\" "
          "$gname $pn $pmax {*}$pmaxp $pmin {*}$pminp [ot_p99 $pabs] $p80]",
          "    lappend ot_cand [list $pmax hold $gname {*}$pmaxp] [list [expr {-$pmin}] setup $gname {*}$pminp] } }",
          "foreach i [lsort [array names ffarr]] { set v [lsort -unique -real $ffarr($i)]; set mn [tcl::mathfunc::min {*}$v]; "
          "set mx [tcl::mathfunc::max {*}$v]; puts $fh [format \"FFSPREAD %s n %d min %.2f max %.2f spread %.2f\" "
          "$i [llength $ffarr($i)] $mn $mx [expr {$mx - $mn}]] }",
          # CPPR credit of the worst related seam pairs (one launch-CK -> capture-pin search each, worst |skew| first);
          # CPPR is signed by check (negative on hold paths): the credit is its magnitude
          "set k 0; foreach c [lsort -real -decreasing -index 0 $ot_cand] { " +
          ("if {[incr k] > $ot_crpr_k && ![regexp -- {->(turn[EW][0-5][ab]|[ns]st1(0)?|nst3_turn)/} [lindex $c 2]]} { continue }"
           if witness_pairs else "if {[incr k] > $ot_crpr_k} { break }"),
          "  lassign $c ab kind gname ln cn; set lc [ot_ckpin $ln]; set dly [expr {$kind eq \"hold\" ? \"min\" : \"max\"}]",
          "  if {$lc eq \"\" || [catch {set pes [ot_ftp $dly 1 -from $lc -to [get_pins $cn]]}] || ![llength $pes]} { puts $fh \"CRPR $gname $kind NA\"; continue }",
          ('  set pe [lindex $pes 0]; set credit [ot_crpr $pe NA]; puts $fh "CRPR $gname $kind $credit"; '
           'set sp [get_full_name [get_property $pe startpoint]]; set ep [get_full_name [get_property $pe endpoint]]; '
           'set sl [get_property $pe slack]; set cc [ot_ckpin $cn]; '
           'if {$kind eq "hold"} { set la [ot_ckmin $lc]; set ca [ot_ck $cc] } '
           'else { set la [ot_ck $lc]; set ca [ot_ckmin $cc] }; '
           'puts $fh "PAIR_PATH $gname $kind [get_full_name $lc] $cn $sp $ep $la $ca $sl $credit" }'
           if witness_pairs else
           '  set credit [ot_crpr [lindex $pes 0] NA]; '
           'if {$credit ne "NA"} { set credit [format %.3f $credit] }; '
           'puts $fh "CRPR $gname $kind $credit" }'),
          # intra-partition related pairs: worst-K internal setup / hold paths of every partition instance; skew =
          # capture CK arrival - launch CK arrival + CPPR (setup) / - CPPR (hold); register-to-register paths only
          "if {$ot_intra_k > 0} { foreach inst $ot_parts { set cells [get_cells -quiet $inst/*]; if {![llength $cells]} { continue }",
          "  foreach dly {max min} { set v {}; set wv \"\"; set wp {}",
          "    if {[catch {set pes [ot_ftp $dly $ot_intra_k -from $cells -to $cells]}]} { set pes {} }",
          # read every path end BEFORE any pin arrival query (an arrival query invalidates the path ends)
          "    set rows {}; foreach pe $pes { lappend rows [list [get_full_name [get_property $pe startpoint]] "
          "[get_full_name [get_property $pe endpoint]] [ot_crpr $pe]] }",
          "    foreach row $rows { lassign $row sp ep cr",
          "      set lc [ot_ckpin $sp]; set cc [ot_ckpin $ep]; if {$lc eq \"\" || $cc eq \"\"} { continue }",
          "      if {$dly eq \"max\"} { set x [expr {[ot_ckmin $cc] - [ot_ck $lc] + $cr}]; set ax [expr {-$x}] } else { set x [expr {[ot_ck $cc] - [ot_ckmin $lc] - $cr}]; set ax $x }",
          "      lappend v [expr {abs($x)}]; if {$wv eq \"\" || $ax > $wv} { set wv $ax; set wp [list $x $sp $ep $cr] } }",
          "    if {![llength $v]} { puts $fh \"INTRA $inst $dly n 0\"; continue }",
          "    set o 0; foreach x $v { if {$x > $ot_lim} { incr o } }",
          "    puts $fh [format \"INTRA %s %s n %d worst %.2f from %s to %s crpr %.3f p99 %.2f over %d\" $inst $dly [llength $v] "
          "[lindex $wp 0] [lindex $wp 1] [lindex $wp 2] [lindex $wp 3] [ot_p99 $v] $o] } } }",
          "puts \"OT_SEAMS [expr {[clock milliseconds]-$t0}]\"",
          "puts $fh \"WNS [sta::worst_slack_cmd max] WHS [sta::worst_slack_cmd min]\"",
          "puts $fh \"SECONDS [expr {([clock milliseconds]-$t0)/1000.0}]\"",
          "close $fh"]
    L[-1:-1] = clock_transfer_tcl(clock_transfers, str(out_txt) + ".clock_pulse.rpt", witness_pairs)
    return "\n".join(L) + "\n"


def parse_sta(txt):
    res = dict(seams={})
    for line in Path(txt).read_text().splitlines():
        f = line.split()
        if not f:
            continue
        if f[0] == "CLOCK_ENDPOINT_MASTER_HEX":
            catalog = res.setdefault("clock_endpoint_catalog", dict(masters=[], complete=False, errors=0))
            try:
                catalog["masters"].append(bytes.fromhex(f[1]).decode("utf-8"))
            except (ValueError, UnicodeDecodeError, IndexError):
                catalog["errors"] += 1
        elif f[0] == "CLOCK_ENDPOINT_CATALOG":
            catalog = res.setdefault("clock_endpoint_catalog", dict(masters=[], complete=False, errors=0))
            try:
                fields = dict(zip(f[1::2], f[2::2]))
                catalog["complete"] = fields["complete"] == "1"
                catalog["errors"] += int(fields["errors"])
            except (KeyError, ValueError):
                catalog["complete"] = False
                catalog["errors"] += 1
        elif f[0] == "CLOCK_TRANSFER":
            res.setdefault("clock_transfers", {})[f[1]] = dict(status=f[2], **dict(zip(f[3::2], f[4::2])))
        elif f[0] == "CLOCK_PULSE_REPORT":
            res["clock_pulse_report"] = f[1]
        elif f[0] == "SEAM_PINS":
            digests = res.setdefault("seam_pin_sha256", {})
            if len(f) >= 2:
                digests[f[1]] = f[2] if len(f) == 3 and f[1] not in digests else None
        elif f[0] == "SEAM":
            g, dly = f[1], f[2]
            if f[3] == "NO_PATH":
                res["seams"].setdefault(g, {})[dly] = None
                continue
            d = dict(zip(f[3::2], f[4::2]))
            res["seams"].setdefault(g, {})[dly] = dict(
                paths=int(d["paths"]), worst=float(d["worst"]), neg=int(d["neg"]), tns=float(d["tns"]),
                launch=d["launch"], capture=d["capture"], start=d["from"], end=d["to"])
            if "bits" in d:                       # bits the group times; paths < bits = an arc without a timing path
                res["seams"][g][dly]["bits"] = int(d["bits"])
        elif f[0] == "FFSPREAD":
            d = dict(zip(f[2::2], f[3::2]))
            res.setdefault("ffspread", {})[f[1]] = dict(n=int(d["n"]), min=float(d["min"]), max=float(d["max"]),
                                                       spread=float(d["spread"]))
        elif f[0] == "PAIRED_BITS":
            res.setdefault("paired_bits", {})[f[1]] = int(f[2])
            if len(f) == 4:
                res.setdefault("timed_bits", {})[f[1]] = int(f[3])
        elif f[0] == "PAIR_PATH" and len(f) == 11:
            g = res.setdefault("pairskew", {}).get(f[1])
            if g is not None and 'NA' not in f[7:]:
                key = f[2] + '_path'
                g[key] = None if key in g else dict(launch=f[3], capture=f[4], start=f[5], end=f[6],
                                                     launch_ps=float(f[7]), capture_ps=float(f[8]),
                                                     slack_ps=float(f[9]), credit_ps=float(f[10]))
        elif f[0] == "PAIRSKEW":
            d = dict(zip(f[2::2], f[3::2]))
            res.setdefault("pairskew", {})[f[1]] = dict(
                n=int(d["n"]), max=float(d["max"]), max_pair=[d["maxl"], d["maxc"]], min=float(d["min"]),
                min_pair=[d["minl"], d["minc"]], p99=float(d["p99"]), over=int(d["over"]), crpr_hold=None,
                crpr_setup=None)
        elif f[0] == "CRPR":
            g = res.setdefault("pairskew", {}).get(f[1])
            if g is not None and f[3] != "NA":
                g["crpr_" + f[2]] = float(f[3])
        elif f[0] == "INTRA":
            d = dict(zip(f[3::2], f[4::2]))
            r = dict(n=int(d["n"]))
            if r["n"]:
                r.update(worst=float(d["worst"]), start=d["from"], end=d["to"], crpr=float(d["crpr"]),
                         p99=float(d["p99"]), over=int(d["over"]))
            res.setdefault("intra", {}).setdefault(f[1], {})[f[2]] = r
        elif f[0] == "WNS":
            res["wns_ps"], res["whs_ps"] = round(float(f[1]) * 1e12, 3), round(float(f[3]) * 1e12, 3)
        elif f[0] == "SECONDS":
            res["sta_seconds"] = float(f[1])
    for g in (res.get("pairskew") or {}).values():          # CPPR credit (searched for the worst pairs only)
        g["max_cppr"] = round(g["max"] - (g["crpr_hold"] or 0.0), 3)
        g["min_cppr"] = round(g["min"] + (g["crpr_setup"] or 0.0), 3)
    res["pair_skew"] = pair_skew_summary(res)
    return res


def pair_skew_summary(r):
    """corner summary of the related-pair skew (owner gate, BRIEFING decision 5): seam pairs (every seam bit's launch x
    capture registers) and intra-partition pairs (worst-K internal setup / hold paths per instance).  worst_abs uses
    the CPPR-credited worst pair of every group; 'over' counts pairs with |skew| > SKEW_PS before credit (CPPR >= 0, so
    that count is conservative)."""
    ps = r.get("pairskew") or {}
    out = dict(seam_pairs=sum(g["n"] for g in ps.values()), seam_groups=len(ps))
    if ps:
        gmax = max(ps.items(), key=lambda kv: kv[1]["max_cppr"])
        gmin = min(ps.items(), key=lambda kv: kv[1]["min_cppr"])
        out.update(seam_worst_max=gmax[1]["max_cppr"], seam_worst_max_group=gmax[0], seam_worst_max_pair=gmax[1]["max_pair"],
                   seam_worst_min=gmin[1]["min_cppr"], seam_worst_min_group=gmin[0], seam_worst_min_pair=gmin[1]["min_pair"],
                   seam_p99_max_group=max(g["p99"] for g in ps.values()),
                   seam_over=sum(g["over"] for g in ps.values()))
        out["seam_worst_abs"] = round(max(out["seam_worst_max"], -out["seam_worst_min"]), 3)
    intra = r.get("intra")
    if intra is not None:
        rows = [(i, d, x) for i, dd in intra.items() for d, x in dd.items() if x.get("n")]
        out["intra_pairs"] = sum(x["n"] for _, _, x in rows)
        out["intra_instances"] = len(intra)
        if rows:
            i, d, x = max(rows, key=lambda t: abs(t[2]["worst"]))
            out.update(intra_worst_abs=round(abs(x["worst"]), 3), intra_worst=x["worst"], intra_worst_instance=i,
                       intra_worst_check="setup" if d == "max" else "hold", intra_worst_pair=[x["start"], x["end"]],
                       intra_p99_max=max(t[2]["p99"] for t in rows), intra_over=sum(t[2]["over"] for t in rows))
    out["worst_abs"] = max(out.get("seam_worst_abs", 0.0), out.get("intra_worst_abs", 0.0))
    return out


def _sta_bin():
    b = shutil.which("sta") or os.path.expanduser("~/.local/opentallas-tools/bin/sta")
    if not Path(b).is_file():
        raise SystemExit("die_sta: OpenSTA `sta` not found (PATH=$HOME/.local/opentallas-tools/bin:$PATH)")
    return b


THREADS = 1


def run_sta(tcl, log):
    """run OpenSTA on tcl; -> (exit code, seconds, peak RSS GB)."""
    t0 = time.time()
    with open(log, "w") as lf:
        p = subprocess.Popen([_sta_bin(), "-no_splash", "-threads", str(THREADS), "-exit", str(tcl)], stdout=lf, stderr=subprocess.STDOUT)
        _, status, ru = os.wait4(p.pid, 0)
    return os.waitstatus_to_exitcode(status), round(time.time() - t0, 1), round(ru.ru_maxrss / 1048576.0, 2)


# ----------------------------------------------------------------------------------------------------------------- ETM
def etm_tcl(netlist, spef, module, libs, clock_ports, corner, period_ps, out_lib):
    L = [f"# GENERATED by tools/die_plan/die_sta.py etm: {module} corner {corner}"]
    L += [f"read_liberty {x}" for x in libs]
    L += [f"read_verilog {netlist}", f"link_design {module}"]
    if spef:
        L.append(f"read_spef {spef}")
    for p in sorted(clock_ports):           # one clock per tap port: each arc stays related to its own tap pin
        L.append(f"create_clock -name ck_{re.sub(r'[^A-Za-z0-9_]', '_', p)} -period {period_ps:.4f} [get_ports {{{p}}}]")
    L += ["set_propagated_clock [all_clocks]",
          f"write_timing_model -library_name {module}_{corner} -cell_name {module} {out_lib}"]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------------------------------------------------------- run
def spine_top(top, path):
    """copy of the die top where every partition pin tied to the die clk port gets its own top port ck_<inst>_<pin>
    (the per-tap source latency of --spine-model ports)."""
    import copy
    red = copy.deepcopy(top)
    new = []
    for row in red.insts:
        conns = []
        for pin, bits in row[2]:
            if bits == ["clk"]:
                p = f"ck_{row[1]}_{pin}"
                new.append(("input", p, None, None))
                bits = [p]
            conns.append((pin, bits))
        row[2] = conns
    red.ports = list(red.ports) + new
    port_names = {p[1] for p in red.ports}
    wires = {n for n, _, _ in top.wires if n not in port_names}
    write_ilm_verilog(top, red, wires, path)
    return Path(path).resolve()


def load_spine(path, insts):
    """spine_branch.json (gen.py assembly) -> {instance: {tap port: source latency ps}}."""
    if not path:
        return None
    br = json.loads(Path(path).read_text())
    out = {}
    for n, r in br["parts"].items():
        inst = re.sub(r"[^A-Za-z0-9_]", "_", n)
        if inst in insts:
            out[inst] = {port: float(v["offset_ps"]) for port, v in r["taps"].items()}
    return out


CTREE_MODULE = "die_ctree"
CTREE_INST = "u_dieclk"


def ctree_top(top, ctree_v, path):
    """copy of the die top with the die clock tree (DIR/ctree.v, module die_ctree: input root, one output
    t_<inst>__<port> per partition clock tap) instantiated as u_dieclk: die clk -> u_dieclk/root, every partition pin
    tied to the die clk -> its own wire from u_dieclk/t_<inst>__<port>.  -> (path, unused ctree outputs)."""
    import copy
    mods = read_verilog(ctree_v)
    ct = mods.get(CTREE_MODULE)
    if ct is None:
        raise SystemExit(f"die_sta: {ctree_v}: no module {CTREE_MODULE} (found {sorted(mods)})")
    outs = {b for d, _, b in ct.port_bits() if d == "output"}
    if "root" not in {b for d, _, b in ct.port_bits() if d == "input"}:
        raise SystemExit(f"die_sta: {ctree_v}: {CTREE_MODULE} has no input root")
    red = copy.deepcopy(top)
    port_names = {p[1] for p in red.ports}
    wires = {n for n, _, _ in top.wires if n not in port_names}
    taps, missing = [], []
    for row in red.insts:
        conns = []
        for pin, bits in row[2]:
            if bits == ["clk"]:
                tag = f"{re.sub(r'[^A-Za-z0-9_]', '_', row[1])}__{re.sub(r'[^A-Za-z0-9_]', '_', pin)}"
                if f"t_{tag}" not in outs:
                    missing.append(f"{row[1]}/{pin}")
                w = f"ctn_{tag}"
                wires.add(w)
                taps.append((f"t_{tag}", w))
                bits = [w]
            conns.append((pin, bits))
        row[2] = conns
    if missing:
        raise SystemExit(f"die_sta: --spine-tree {ctree_v}: {len(missing)} partition clock taps without a "
                         f"{CTREE_MODULE} output t_<inst>__<port>: {missing[:20]}")
    red.insts.append([CTREE_MODULE, CTREE_INST, [("root", ["clk"])] + [(t, [w]) for t, w in sorted(taps)]])
    write_ilm_verilog(top, red, wires, path)
    return Path(path).resolve(), sorted(outs - {t for t, _ in taps})


def _station_plan(path, top, inst_mods):
    from io_hold_qualification import plan_digest, HEAD_ST_PLANS
    raw = json.loads(Path(path).read_text())
    digest = plan_digest(raw)
    if digest not in HEAD_ST_PLANS or top != 's81_head_top':
        raise SystemExit('station turn witness requires a supported HEAD plan and top')
    modules = {p['name']: raw['partition_types'][p['type']]['module'] for p in raw['partitions']}
    if inst_mods != modules:
        raise SystemExit('linked instance map differs from station turn plan')
    return digest


def cmd_run(a):
    witness = getattr(a, 'witness_seam_rc', False)
    plan = getattr(a, 'witness_seam_plan', None)
    if plan and not witness:
        raise SystemExit('--witness-seam-plan requires --witness-seam-rc')
    if witness and (not a.die_spef or a.no_stitch or not a.spine_tree
                    or not (Path(a.spine_tree) / 'ctree.spef').is_file() or a.mode not in ('flat', 'ilm')):
        raise SystemExit('--witness-seam-rc requires stitched flat/ilm, --die-spef and extracted --spine-tree')
    strap_case = ()
    if getattr(a, "strap_case", None):         # the tie check runs once, before any output directory or ETM run exists
        import strap_case_sta
        try:
            strap_case = strap_case_sta.load_lines(a.strap_case[0], a.strap_case[1])
        except (strap_case_sta.StrapCaseRed, strap_case_sta.StrapCaseInput) as e:
            print(f"die_sta: --strap-case: {e}", file=sys.stderr)
            raise SystemExit(2)
    out = Path(a.out)
    if witness and out.is_dir() and any(out.iterdir()):
        raise SystemExit('--witness-seam-rc requires a fresh output directory')
    out.mkdir(parents=True, exist_ok=True)
    tops = read_verilog(a.top)
    top = tops[a.top_module] if a.top_module else next(iter(tops.values()))
    parts = find_parts(a.parts)
    inst_mods = {inst: cell for cell, inst, _ in top.insts if cell in parts}
    missing = sorted({cell for cell, inst, _ in top.insts if cell not in parts})
    if missing:
        raise SystemExit(f"die_sta: die top instantiates modules without a PARTS dir: {missing}")
    station_sha = _station_plan(plan, top.name, inst_mods) if plan else None
    all_seams = die_seams(top, {m: parts[m] for m in set(inst_mods.values())})
    cells = read_liberty_cells(corner_libs("TT", a.libdir, a.lib))
    seams, clock_transfers = classify_clock_transfers(all_seams, parts, inst_mods, cells)
    (out / "clock_transfers.json").write_text(json.dumps(clock_transfers, indent=1) + "\n")
    groups = seam_groups(seams)
    (out / "seams.json").write_text(json.dumps(dict(top=top.name, seams=seams, clock_transfers=clock_transfers), indent=0) + "\n")
    # boundary-hold contract cells of budget stand-ins: write their liberty next to the run (fails closed: a stand-in
    # that instantiates the cell can never link to a black box)
    bh = bhold_cells_used(sorted(str(parts[m] / "6_final.v") for m in set(inst_mods.values())))
    bh_lib, bh_info = [], None
    if bh:
        p = out / "ot_boundary_hold.lib"
        p.write_text(bhold_lib(bh))
        bh_lib = [str(p.resolve())]
        bh_info = dict(cells=sorted(bh), lib=str(p.resolve()), note=(
            "stand-in input bits carry the signed-kit receiver padding guarantee (signoff.py hold_ff overlay: "
            "input min -insertion_tol, output min 0); sender unc/2 and receiver t_hold+unc/2 not credited"))
    # clock-latency contract cells of budget stand-ins: one liberty per corner (TT / FF value of the bound insertion)
    cl = clat_cells_used(sorted(str(parts[m] / "6_final.v") for m in set(inst_mods.values())))
    cl_lib, cl_info = {}, None
    if cl:
        for c in sorted(set(a.corner) | {"TT"}):
            p = out / f"ot_clock_contract_{c}.lib"
            try:
                p.write_text(clat_lib(cl, c))
            except ValueError as e:
                raise SystemExit(f"die_sta: {e}")
            cl_lib[c] = [str(p.resolve())]
        cl_info = dict(cells=sorted(cl), libs={c: v[0] for c, v in cl_lib.items()}, tap_load_ff=CLAT_CIN_FF, note=(
            "stand-in clock taps drive one kit-root load and reach their flops after the bound TT / FF pin-register "
            "insertion (kit CTS tree modelled by its contract)"))
    mod_files, abstracts, alias_views = {}, {}, {}
    for m in sorted(set(inst_mods.values())):
        d = parts[m]
        sp = d / "6_final.spef"
        if a.mode == "flat":
            child, alias = part_spef(d / "6_final.v", sp if sp.is_file() else None, out)
            mod_files[m] = dict(v=str(d / "6_final.v"), spef=child)
            if alias:
                alias_views[m] = alias
        elif a.mode == "ilm":
            ad = out / "ilm" / m
            if not (ad / "ilm.json").is_file() or a.rebuild:
                st = make_ilm(d / "6_final.v", sp if sp.is_file() else None, ad, corner_libs("TT", a.libdir, a.lib) + bh_lib + cl_lib.get("TT", []),
                              sdc=d / "6_final.sdc")
            else:
                st = json.loads((ad / "ilm.json").read_text())
                _check_alias_cache(d / "6_final.v", sp if sp.is_file() else None, ad, st)
            abstracts[m] = st
            mod_files[m] = dict(v=str(ad / "6_final.v"), spef=str(ad / "6_final.spef") if sp.is_file() else None)
    if a.spine_tree and a.spine_branch:
        raise SystemExit("die_sta: --spine-tree and --spine-branch are exclusive")
    res = dict(top=top.name, mode=a.mode, reduce=a.reduce, period_ps=a.period_ps, unc_setup_ps=UNC_SETUP_PS, unc_hold_ps=UNC_HOLD_PS,
               skew_limit_ps=SKEW_PS,
               spine="tree" if a.spine_tree else "branch" if a.spine_branch else ("routed" if a.die_spef else "ideal"),
               instances=inst_mods, parts={m: str(parts[m]) for m in mod_files or parts}, abstracts=abstracts, corners={},
               seam_groups=len(groups), seam_bits=len(seams))
    res["clock_transfers"] = clock_transfers
    if alias_views:
        res["internal_alias"] = alias_views
    res["netlist_alias"] = part_netlist_alias(parts, set(inst_mods.values()))
    # Parent IO-HOLD qualification never treats a budget stand-in as a real view.
    from io_hold_qualification import view_snapshot
    res['view_evidence'] = {m: view_snapshot(parts[m]) for m in set(inst_mods.values())}
    if bh_info:
        res["boundary_hold_contract"] = bh_info
    if cl_info:
        res["clock_latency_contract"] = cl_info
    top_path = Path(a.top).resolve()
    extra_v, pdirs = [], {m: port_dirs(parts[m] / "6_final.v") for m in set(inst_mods.values())}
    inst_spef = {i: mod_files[m]["spef"] for i, m in inst_mods.items() if mod_files.get(m, {}).get("spef")}
    if a.spine_branch and a.spine_model == "ports":
        top_path = spine_top(top, out / "die_top_spine.v")
    elif a.spine_tree:
        td = Path(a.spine_tree)
        top_path, unused = ctree_top(top, td / "ctree.v", out / "die_top_ctree.v")
        extra_v.append(str((td / "ctree.v").resolve()))
        pdirs[CTREE_MODULE] = port_dirs(td / "ctree.v")
        if (td / "ctree.spef").is_file():
            inst_spef[CTREE_INST] = str((td / "ctree.spef").resolve())
        res["spine_tree"] = dict(dir=str(td.resolve()), unused_outputs=unused, spef=CTREE_INST in inst_spef)
    stitch = None
    if not a.no_stitch and inst_spef:
        stop = next(iter(read_verilog(top_path).values()))
        leaf = set(inst_mods) if a.mode == "etm" else set()
        sp, core, die_core, st = write_stitch(stop, pdirs, inst_spef, out / "stitch", a.die_spef, leaf_insts=leaf,
                                             witness_seams=all_seams if plan else seams if witness else None,
                                             station=bool(plan),
                                             module_netlists={**{m: d["v"] for m, d in mod_files.items()},
                                                              **({CTREE_MODULE: td / 'ctree.v'} if witness else {})})
        stitch = dict(core=core, spef=str(sp.resolve()) if sp else None, die_core=die_core)
        res["stitch"] = st
        if witness:
            from io_hold_qualification import digest, plan_digest
            witnesses = {m: v['terminals_sha256'] for m, v in st['modules'].items()}
            res["seam_rc_sources"] = dict(top_v=digest(a.top), die_spef=digest(a.die_spef),
                                          tree_rc_sha256=witnesses[CTREE_MODULE],
                                          terminals_sha256=plan_digest(witnesses),
                                          tree_spef=digest(td / 'ctree.spef'), tree_v=digest(td / 'ctree.v'))
            if plan:
                res['seam_rc_sources'].update(plan_sha256=station_sha, station_taps=st['station_taps'])
    else:
        res["stitch"] = "off"
    for corner in a.corner:
        # '{c}' in --spine-branch: one spine file per corner (die_trial.py writes spine_<corner>.json)
        spine = load_spine(a.spine_branch.replace("{c}", corner) if a.spine_branch else None, set(inst_mods))
        libs = corner_libs(corner, a.libdir, a.lib) + bh_lib + cl_lib.get(corner, [])
        etm_libs = None
        if a.mode == "etm":
            etm_libs = []
            for m in sorted(set(inst_mods.values())):
                d = parts[m]
                lib = out / "etm" / f"{m}_{corner}.lib"
                lib.parent.mkdir(parents=True, exist_ok=True)
                sp = d / "6_final.spef"
                cps = sdc_clock_ports(d / "6_final.sdc") or {n for n, dd in port_dirs(d / "6_final.v").items()
                                                             if dd[0] == "input" and re.match(CLOCK_PORT_RE, n)}
                tcl = out / "etm" / f"{m}_{corner}.tcl"
                tcl.write_text(etm_tcl(d / "6_final.v", sp if sp.is_file() else None, m, libs, cps, corner,
                                       a.period_ps, lib))
                rc, sec, rss = run_sta(tcl, tcl.with_suffix(".log"))
                if rc or not lib.is_file():
                    raise SystemExit(f"die_sta etm: {m} {corner} failed (rc {rc}), see {tcl.with_suffix('.log')}")
                etm_libs.append(str(lib))
        # Pin the exact files that this corner session will consume. The shared
        # evaluator rejects a changed/missing library after the run.
        import hashlib
        consumed_libs = libs + (etm_libs or [])
        consumed_hashes = {str(Path(lib)): hashlib.sha256(Path(lib).read_bytes()).hexdigest()
                           for lib in consumed_libs}
        txt = out / f"sta_{a.mode}_{corner}.txt"
        tcl = out / f"sta_{a.mode}_{corner}.tcl"
        tcl.write_text(sta_tcl(top_path, top.name, inst_mods, mod_files, corner, libs, txt, a.mode,
                               a.period_ps, groups, spine, a.die_spef, etm_libs, reduce=a.reduce,
                               spine_model=a.spine_model, stitch=stitch, extra_verilog=extra_v,
                               crpr_pairs=a.crpr_pairs, intra_pairs=a.intra_pairs if a.mode == "flat" else 0,
                               clock_transfers=clock_transfers, witness_pairs=witness,
                               entry_phase=json.loads(Path(a.entry_phase).read_text())["rows"] if a.entry_phase else (),
                               strap_case=strap_case))
        if a.no_stitch and a.spine_tree and CTREE_INST in inst_spef:
            t = tcl.read_text().replace("puts \"OT_PARASITICS", f"read_spef -path {CTREE_INST} {inst_spef[CTREE_INST]}\nputs \"OT_PARASITICS", 1)
            tcl.write_text(t)
        rc, sec, rss = run_sta(tcl, tcl.with_suffix(".log"))
        if strap_case and rc:                  # e.g. exit 3 = OT_STRAP_CASE_MISS: the STA stopped; its (empty) result file must not survive
            txt.unlink(missing_ok=True)
            raise SystemExit(f"die_sta: STA failed (rc {rc}) with --strap-case: see {tcl.with_suffix('.log')}")
        r = parse_sta(txt) if txt.is_file() else dict(seams={})
        if a.mode != "flat":
            r["intra_note"] = "intra-partition pairs not timed in mode " + a.mode + " (kit signoff; flat mode measures them)"
        r.update(exit=rc, seconds=sec, peak_rss_gb=rss, gates={"TT": "setup + pair skew", "FF": "hold + pair skew"}.get(
            corner, "info only (not a signoff corner)"))
        if a.mode == "etm" and corner in ("FF",):
            r["note"] = "ETM hold is optimistic (OpenSTA be771a0 clk->out arcs from max arrival); not a hold verdict"
        r["clock_endpoint_coverage"] = evaluate_clock_endpoint_coverage(consumed_libs, r, consumed_hashes)
        res["corners"][corner] = r
    res["verdict"] = verdict(res)
    (out / "die_sta.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(dict(verdict=res["verdict"], corners={c: dict(seconds=r["seconds"], rss_gb=r["peak_rss_gb"],
                                                                    exit=r["exit"]) for c, r in res["corners"].items()}),
                     indent=1))
    return res


def part_netlist_alias(parts, mods):
    """re-read every part netlist: an assign/alias cycle (SPEPRD3 11-16: 566 padded outputs aliased back onto
    themselves through their delay buffers) makes the stitched STA meaningless -> verdict FAIL"""
    if str(Path(__file__).resolve().parent) not in sys.path:     # python3 -I drops the script dir (also io_hold_qualification)
        sys.path.insert(0, str(Path(__file__).resolve().parent))
    import netlist_alias_check as NAC
    out = {}
    for m in sorted(mods):
        v = Path(parts[m]) / "6_final.v"
        if not v.is_file():
            out[m] = dict(verdict="FAIL", problems=1, first=[dict(kind="missing_netlist", net=str(v))])
            continue
        probs, st = NAC.check(v.read_text(errors="replace"))
        if not st["modules"]:
            probs = probs + [dict(kind="no_module", net=None)]
        out[m] = dict(verdict="FAIL" if probs else "PASS", problems=len(probs), first=probs[:3], **st)
    return out


def missing_seam_arcs(res):
    """Seams the gate corners did not time: per corner that ran (TT setup, FF hold), every seam group whose path is
    null (NO_PATH, e.g. an aliased or disconnected link), a group with fewer timed bits than it has bits, and seam groups
    absent from the report altogether (STA stopped early).  Any entry makes the verdict FAIL (fail closed)."""
    out = {}
    for c, delay in (("TT", "max"), ("FF", "min")):
        r = res["corners"].get(c)
        if r is None or r.get("exit") != 0:
            out[c] = []
            continue
        seams = r.get("seams") or {}
        miss = []
        for name, seam in sorted(seams.items()):
            p = (seam or {}).get(delay)
            if not p:
                miss.append(name)
            elif p.get("bits") is not None and p.get("paths", 0) < p["bits"]:
                miss.append(f"{name} ({p['bits'] - p.get('paths', 0)}/{p['bits']} bits untimed)")
        expect = res.get("seam_groups")
        if isinstance(expect, int) and len(seams) < expect:
            miss.append(f"<{expect - len(seams)} of {expect} seam groups not reported>")
        if not seams and not miss:
            miss.append("<0 seam groups measured>")        # zero objects measured is never a PASS
        out[c] = miss
    return out


def verdict(res):
    """PASS only if TT setup and FF hold ran, every seam slack there is >= 0 and the related launch/capture pair skew
    (seam + intra-partition pairs, CPPR credited) is <= SKEW_PS at TT and FF (BRIEFING decision 5, owner 10-24).
    Marked composed-child ETMs require expanded endpoint coverage; visible clock pins alone cannot admit G4.
    The face-flop (pin-flop) max-min spread is reported as ffspread_<corner>_info and never gates.  SS is info only."""
    v = {}
    for corner, r in res["corners"].items():
        for dly in ("max", "min"):
            w = [s[dly]["worst"] for s in r["seams"].values() if s.get(dly)]
            if w:
                key = ("setup" if dly == "max" else "hold") + f"_{corner}"
                v[key] = round(min(w), 3)
                v[key + "_neg_endpoints"] = sum(s[dly]["neg"] for s in r["seams"].values() if s.get(dly))
        ps = r.get("pair_skew") or pair_skew_summary(r)
        if ps.get("seam_pairs") or ps.get("intra_pairs"):
            v[f"pairskew_{corner}"] = ps["worst_abs"]
            v[f"pairskew_{corner}_over"] = ps.get("seam_over", 0) + ps.get("intra_over", 0)
            v[f"pairskew_{corner}_pairs"] = ps.get("seam_pairs", 0) + ps.get("intra_pairs", 0)
        sp = r.get("ffspread") or {}
        if sp:
            v[f"ffspread_{corner}_info"] = round(max(x["spread"] for x in sp.values()), 2)
    v["raw_pair_basis"] = "visible_clock_pins"
    v["clock_endpoint_coverage"] = {c: res["corners"].get(c, {}).get("clock_endpoint_coverage", {}).get("status", "UNAVAILABLE")
                                    for c in ("TT", "FF")}
    ran = {c for c, r in res["corners"].items() if r.get("exit") == 0}
    missing_seam_paths = missing_seam_arcs(res)
    clock_names = {f"{x['src']}->{x['dst']}/{x['dst_pin']}" for x in res.get("clock_transfers", [])}
    bad_clock_transfers = {c: sorted(n for n in clock_names
                                    if res["corners"].get(c, {}).get("clock_transfers", {}).get(n, {}).get("status") != "PASS")
                           for c in ("TT", "FF")}
    if any(bad_clock_transfers.values()):
        v["unproved_clock_transfers"] = bad_clock_transfers
    bad_netlists = sorted(m for m, x in (res.get("netlist_alias") or {}).items() if x.get("verdict") != "PASS")
    if bad_netlists:
        v["netlist_alias_fail"] = bad_netlists
    if any(missing_seam_paths.values()):
        v["missing_seam_paths"] = missing_seam_paths
    if res["mode"] == "etm":
        v["status"] = "INFO (etm: setup cross-check only)"
    elif any(res["corners"].get(c, {}).get("clock_endpoint_coverage", {}).get("verdict") != "PASS"
             for c in ("TT", "FF")):
        v["status"] = "NOT RUN (expanded clock endpoint coverage incomplete)"
        v["expanded_child_flop_pairs"] = "NOT RUN"
    elif bad_netlists:
        v["status"] = "FAIL"
        v["fail_reason"] = "part netlist alias cycle: " + ", ".join(
            f"{m} {res['netlist_alias'][m]['problems']}" for m in bad_netlists)
    elif any(bad_clock_transfers.values()):
        v["status"] = "FAIL (clock transfer is not propagated on a common clock)"
    elif any(missing_seam_paths.values()):
        # fail closed: a seam group (or a bit of one) without a TT setup / FF hold path is an untimed link, never PASS
        v["status"] = "FAIL"
        v["fail_reason"] = "seam timing path coverage incomplete: " + ", ".join(
            f"{c} {len(x)}" for c, x in missing_seam_paths.items() if x) + " seam(s) without a timed arc"
    elif not {"TT", "FF"} <= ran:
        v["status"] = "NOT RUN (signoff needs TT setup + FF hold)"
    else:
        # OWNER 12.25: the gate is pair SLACK (TT setup >= 0, FF hold >= HOLD_MIN_PS = 0 ps, OWNER 11-02); related-pair skew is a target (WARN)
        import pair_slack_gate as PSG
        ok = v.get("setup_TT", -1) >= 0 and v.get("hold_FF", -1) >= PSG.HOLD_MIN_PS
        v["warnings"] = [f"pairskew_{c} {v[f'pairskew_{c}']} ps > target {PSG.SKEW_TARGET_PS:g} ps (WARN only)"
                         for c in ("TT", "FF") if v.get(f"pairskew_{c}", 0) > PSG.SKEW_TARGET_PS]
        v["status"] = "PASS" if ok else "FAIL"
    v["gate"] = (f"OWNER 12.25: setup_TT >= 0, hold_FF >= 0 ps (OWNER 11-02); related pair skew (CPPR) is a TARGET (WARN only, "
                 f"pairskew_*_over counts pairs > {SKEW_PS:g} ps as INFO); expanded endpoint coverage for marked child "
                 "ETMs; ffspread_*_info is INFO")
    return v


def cmd_compare(a):
    A, B = (json.loads(Path(x).read_text()) for x in (a.a, a.b))
    rows, worst = [], 0.0
    for corner in sorted(set(A["corners"]) & set(B["corners"])):
        sa, sb = A["corners"][corner]["seams"], B["corners"][corner]["seams"]
        for g in sorted(set(sa) | set(sb)):
            for dly in ("max", "min"):
                x, y = (sa.get(g) or {}).get(dly), (sb.get(g) or {}).get(dly)
                if x is None and y is None:
                    continue
                if x is None or y is None:
                    rows.append(dict(corner=corner, seam=g, check=dly, a=x and x["worst"], b=y and y["worst"],
                                     delta=None))
                    worst = float("inf")
                    continue
                d = y["worst"] - x["worst"]
                worst = max(worst, abs(d))
                rows.append(dict(corner=corner, seam=g, check=dly, a=x["worst"], b=y["worst"], delta=round(d, 3),
                                 paths_a=x["paths"], paths_b=y["paths"]))
        fa, fb = A["corners"][corner].get("ffspread") or {}, B["corners"][corner].get("ffspread") or {}
        for i in sorted(set(fa) & set(fb)):
            d = fb[i]["spread"] - fa[i]["spread"]
            worst = max(worst, abs(d))
            rows.append(dict(corner=corner, seam=i, check="ffspread", a=fa[i]["spread"], b=fb[i]["spread"],
                             delta=round(d, 3)))
        pa, pb = A["corners"][corner].get("pairskew") or {}, B["corners"][corner].get("pairskew") or {}
        for g in sorted(set(pa) & set(pb)):
            for k in ("max", "min"):
                x, y = pa[g].get(k + "_cppr", pa[g][k]), pb[g].get(k + "_cppr", pb[g][k])
                d = y - x
                worst = max(worst, abs(d))
                rows.append(dict(corner=corner, seam=g, check=f"pairskew_{k}", a=x, b=y, delta=round(d, 3)))
    res = dict(a=a.a, b=a.b, mode_a=A["mode"], mode_b=B["mode"], max_abs_delta_ps=worst, tol_ps=a.tol,
               status="AGREE" if worst <= a.tol else "DISAGREE", rows=rows)
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    for r in rows:
        print(f"{r['corner']} {r['check']} {r['seam']}: {r['a']} vs {r['b']} delta {r['delta']}")
    print(f"max |delta| {worst} ps (tol {a.tol}) -> {res['status']}")
    return res


# ------------------------------------------------------------------------------------------------------------- replica
def cmd_replica(a):
    """synthetic flat-capacity vehicle: N copies of one routed partition chained output->input (ft buses joined in
    name order) under a generated top, each with its own read_spef -path.  Times setup on the stitched netlist."""
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    m = module_of(a.netlist)
    dirs = {}
    with _open(a.netlist) as f:
        for line in f:
            mm = re.match(r"\s*(input|output)\s+(?:\[(\d+):(\d+)\]\s*)?(\S+);", line)
            if mm:
                w = int(mm.group(2)) - int(mm.group(3)) + 1 if mm.group(2) else 1
                dirs[vnorm(mm.group(4))] = (mm.group(1), w)
            elif re.match(r"\s*wire\b", line) and dirs:
                break
    ins = [(p, w) for p, (d, w) in dirs.items() if d == "input"]
    outs = [(p, w) for p, (d, w) in dirs.items() if d == "output"]
    clocks = [p for p, _ in ins if re.match(CLOCK_PORT_RE, p) or p == "arst_n"]
    data_in = [(p, w) for p, w in ins if p not in clocks]
    # pair outputs of copy i with same-width inputs of copy i+1 (first fit)
    pairs, free = [], list(data_in)
    for p, w in outs:
        for k, (q, v) in enumerate(free):
            if v == w:
                pairs.append((p, q, w))
                free.pop(k)
                break
    L = [f"// GENERATED by die_sta.py replica: {a.n} x {m}", "module replica_top (clk, rst_n);",
         " input clk;", " input rst_n;"]
    for i in range(a.n):
        for p, q, w in pairs:
            L.append(f" wire [{w - 1}:0] w{i}_{p};")
    for i in range(a.n):
        c = [f".{p}(clk)" for p in clocks if p != "arst_n"] + ([".arst_n(rst_n)"] if "arst_n" in clocks else [])
        for p, q, w in pairs:
            c.append(f".{p}(w{i}_{p})")
            if i > 0:
                c.append(f".{q}(w{i - 1}_{p})")
        L.append(f" {m} u{i} ({', '.join(c)});")
    L.append("endmodule")
    (out / "replica_top.v").write_text("\n".join(L) + "\n")
    libs = corner_libs(a.corner, a.libdir, a.lib)
    T = ["catch {suppress_msg 1212 1655}"] + [f"read_liberty {x}" for x in libs] + ["set t0 [clock milliseconds]", f"read_verilog {Path(a.netlist).resolve()}",
                                               f"read_verilog {out.resolve()}/replica_top.v", "link_design replica_top",
                                               "puts \"OT_T link [expr {[clock milliseconds]-$t0}]\""]
    if a.spef:
        T += [f"read_spef{' -reduce' if a.reduce else ''} -path u{i} {Path(a.spef).resolve()}" for i in range(a.n)]
    T += ["puts \"OT_T spef [expr {[clock milliseconds]-$t0}]\"",
          f"create_clock -name clk -period {a.period_ps:.4f} [get_ports clk]", "set_propagated_clock [all_clocks]",
          f"set_clock_uncertainty {UNC_SETUP_PS} -setup [all_clocks]",
          f"set_clock_uncertainty {UNC_HOLD_PS} -hold [all_clocks]",
          "report_wns", "puts \"OT_T wns [expr {[clock milliseconds]-$t0}]\"",
          "report_worst_slack -min", "puts \"OT_T whs [expr {[clock milliseconds]-$t0}]\"",
          f"report_checks -path_delay max -through [get_pins u{a.n // 2}/{pairs[0][1]}[0]]" if pairs and a.n > 1 else "",
          "puts \"OT_T seam [expr {[clock milliseconds]-$t0}]\"",
          "puts \"OT_INSTANCES [llength [get_cells -hierarchical *]]\""]
    tcl = out / f"replica_{a.n}.tcl"
    tcl.write_text("\n".join(T) + "\n")
    rc, sec, rss = run_sta(tcl, tcl.with_suffix(".log"))
    log = tcl.with_suffix(".log").read_text(errors="replace")
    marks = {k: int(v) / 1000.0 for k, v in re.findall(r"OT_T (\w+) (\d+)", log)}
    ninst = re.search(r"OT_INSTANCES (\d+)", log)
    res = dict(module=m, n=a.n, reduce=a.reduce, exit=rc, seconds=sec, peak_rss_gb=rss, marks_s=marks,
               instances=int(ninst.group(1)) if ninst else None, corner=a.corner, host=os.uname().nodename,
               netlist=str(a.netlist), spef=str(a.spef), seam_pairs=len(pairs))
    (out / f"replica_{a.n}.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))
    return res


# ------------------------------------------------------------------------------------------------------------- extract
EXTRACT_TCL = """# GENERATED by tools/die_plan/die_sta.py extract: routed netlist + SPEF of a routed ODB (ORFS final RCX rules)
set PL /OpenROAD-flow-scripts/flow/platforms/asap7
read_db /in/ODB
define_process_corner -ext_model_index 0 X
extract_parasitics -ext_model_file $PL/rcx_patterns.rules
write_spef /out/6_final.spef
write_verilog /out/6_final.v
puts OT_RCX_DONE
"""


def cmd_extract(a):
    """PARTS/<name>/6_final.v|.spef(|.sdc) from a kit's routed ODB (run_kit.sh route stops at 5_route.odb), in the
    pinned ORFS image (same RCX rules as ORFS final_report)."""
    odb = Path(a.odb).resolve()
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    (out / "extract.tcl").write_text(EXTRACT_TCL.replace("ODB", odb.name))
    sdc = sorted(odb.parent.glob("5_*.sdc")) + sorted(odb.parent.glob("6_final.sdc")) + sorted(odb.parent.glob("4_cts.sdc"))
    if sdc:
        shutil.copyfile(sdc[-1] if "6_final" in sdc[-1].name else sdc[0], out / "6_final.sdc")
    dk = _docker_words()
    cmd = dk + ["run", "--rm", f"--memory={a.mem}g", f"--memory-swap={a.mem}g", "-v", f"{odb.parent}:/in:ro",
                "-v", f"{out}:/out", a.image, "bash", "-lc",
                "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit /out/extract.tcl > /out/rcx.log 2>&1; "
                f"rc=$?; chown -R {os.getuid()}:{os.getgid()} /out; exit $rc"]
    rc = subprocess.run(cmd).returncode
    ok = rc == 0 and "OT_RCX_DONE" in (out / "rcx.log").read_text(errors="replace")
    (out / "SOURCE.txt").write_text(f"odb {odb}\nimage {a.image}\n")
    print(f"extract {odb} -> {out}: {'OK' if ok else 'FAIL'}")
    return 0 if ok else 1


# ----------------------------------------------------------------------------------------------------------------- top
def write_top(plan, out, views=None):
    """structural die top of a plan (the netlist gen.py assembly writes as die_top_struct.v): partitions joined by the
    zero-length abutment wires w_<port>, clk / rst_n fanned to every partition's (connected) taps.  views/<type>/
    ot_clock_taps.json (from the kits) drops the taps a kit found without sinks."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import schema as S
    import gen_rtl
    import gen_phys
    raw = json.loads(Path(plan).read_text())
    P = S.Plan(raw)
    dropped = gen_phys.dropped_taps(P, views) if views else {}
    v = gen_rtl.die_top(P, gen_rtl.bus_epochs(P), dropped)
    plain = "\n".join(re.sub(r"^endmodule\s*:.*$", "endmodule", ln) for ln in v.splitlines() if not ln.startswith("`"))
    Path(out).write_text(plain + "\n")
    return out


# ---------------------------------------------------------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("ilm", help="interface logic model of one routed partition")
    g.add_argument("--netlist", required=True)
    g.add_argument("--spef")
    g.add_argument("--sdc")
    g.add_argument("--out", required=True)
    g.add_argument("--libdir")
    g.add_argument("--lib", action="append", default=[], help="extra liberty (macros); {c} = corner")
    r = sub.add_parser("run", help="die STA (ilm | flat | etm)")
    r.add_argument("--top", required=True, help="die top structural netlist")
    r.add_argument("--top-module")
    r.add_argument("--parts", required=True, help="dir of <x>/6_final.v|.spef per partition")
    r.add_argument("--out", required=True)
    r.add_argument("--mode", choices=("ilm", "flat", "etm"), default="ilm")
    r.add_argument("--corner", action="append", choices=("SS", "FF", "TT"))
    r.add_argument("--period-ps", type=float, default=PERIOD_PS)
    r.add_argument("--spine-branch", help="spine_branch.json (gen.py assembly): branch clock model; '{c}' = corner (die_trial spine_{c}.json)")
    r.add_argument("--spine-model", choices=("ports", "gclk"), default="ports",
                   help="branch offsets as source latency on one die port per tap (default, die scale) or one generated "
                        "clock per tap (pairs)")
    r.add_argument("--die-spef", help="routed die SPEF (spine + channel seams)")
    r.add_argument("--spine-tree", help="DIR with ctree.v (module die_ctree: root -> t_<inst>__<port>) + ctree.spef "
                                         "(die_clock.py): real die clock tree as instance u_dieclk (CPPR sees the common path)")
    r.add_argument('--witness-seam-plan', help='Bind a W12f, W13s or W14a HEAD station turn witness to this plan and include clock RC')
    r.add_argument("--witness-seam-rc", action="store_true",
                   help="record stitched die RC, paired bits and measured CPPR (include all HEAD turn pairs)")
    r.add_argument("--no-stitch", action="store_true", help="old parasitics: partition SPEFs only (port nets lose RC)")
    r.add_argument("--crpr-pairs", type=int, default=200, help="CPPR search for the N worst related seam pairs")
    r.add_argument("--strap-case", nargs=2, metavar=("VALUES", "TIES"),
                   help="set_case_analysis on every strap_* pin (strap_tie --values file + strap_tie plan ties.json); refused "
                        "unless strap_case_tie_check is green: a constant without its tie row never reaches the STA")
    r.add_argument("--entry-phase", help="pin_entry_phase rows JSON (pin_entry_phase.py rows --plan): declared reset/"
                   "START entry capture edge per instance (setup multiplier + masked unselected capture)")
    r.add_argument("--intra-pairs", type=int, default=200, help="flat mode: worst-K internal setup / hold paths per "
                                                                   "partition instance for intra-partition pair skew (0 = off)")
    r.add_argument("--libdir")
    r.add_argument("--lib", action="append", default=[])
    r.add_argument("--rebuild", action="store_true", help="re-extract ILMs that exist in OUT/ilm")
    r.add_argument("--reduce", action="store_true", help="read_spef -reduce (pi-Elmore at read; capacity lever)")
    c = sub.add_parser("compare", help="seam slack agreement of two die_sta.json")
    c.add_argument("a")
    c.add_argument("b")
    c.add_argument("--tol", type=float, default=2.0)
    c.add_argument("--out")
    p = sub.add_parser("replica", help="flat capacity vehicle: N stitched copies of one routed partition")
    p.add_argument("--netlist", required=True)
    p.add_argument("--spef", help="omit: netlist-only cost (no parasitics)")
    p.add_argument("--n", type=int, required=True)
    p.add_argument("--reduce", action="store_true", help="read_spef -reduce (pi-Elmore at read: less memory)")
    p.add_argument("--out", required=True)
    p.add_argument("--corner", default="TT")
    p.add_argument("--period-ps", type=float, default=PERIOD_PS)
    p.add_argument("--libdir")
    p.add_argument("--lib", action="append", default=[])
    t = sub.add_parser("top", help="structural die top netlist of a plan")
    t.add_argument("--plan", required=True)
    t.add_argument("--out", required=True)
    t.add_argument("--views", help="dir of <type>/ot_clock_taps.json (kit results): drops sinkless taps")
    e = sub.add_parser("extract", help="6_final.v + .spef of a routed kit ODB (docker ORFS RCX)")
    e.add_argument("--odb", required=True)
    e.add_argument("--out", required=True)
    e.add_argument("--mem", type=int, default=32)
    e.add_argument("--image", default=ORFS_IMAGE)
    for x in (g, r, p):
        x.add_argument("--threads", type=int, default=1, help="OpenSTA -threads")
    a = ap.parse_args(argv)
    global THREADS
    THREADS = getattr(a, "threads", 1)
    if a.cmd == "ilm":
        st = make_ilm(a.netlist, a.spef, a.out, corner_libs("TT", a.libdir, a.lib), sdc=a.sdc)
        print(json.dumps(st, indent=1))
    elif a.cmd == "run":
        a.corner = a.corner or ["TT", "FF"]
        res = cmd_run(a)
        return 0 if all(r["exit"] == 0 for r in res["corners"].values()) else 1
    elif a.cmd == "extract":
        return cmd_extract(a)
    elif a.cmd == "top":
        print(write_top(a.plan, a.out, a.views))
    elif a.cmd == "compare":
        return 0 if cmd_compare(a)["status"] == "AGREE" else 1
    elif a.cmd == "replica":
        return cmd_replica(a)["exit"]
    return 0


if __name__ == "__main__":
    sys.exit(main())
