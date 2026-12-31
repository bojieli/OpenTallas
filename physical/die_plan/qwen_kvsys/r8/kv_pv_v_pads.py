#!/usr/bin/env python3
"""DIE-KV-16 10-28: KV PV V-word landing pads (V-D-H rule) as an R8 extra table, plus the check.

    kv_pv_v_pads.py pads  BIND_DIR R8_LANDING.json OUT.json     # table from a bind made WITHOUT this table
    kv_pv_v_pads.py pads  BIND_DIR - OUT.json --from-bind       # same, rows from the bind (C-PVV-PADS-NATIVE: native-composite binds)
    kv_pv_v_pads.py check BIND_DIR [--json OUT]                 # PASS iff every bank meets the rule (exit 0)

Why (RTL, not a new gate): ot_qwen_tp8_pv_wide_ctl_tbf_p checks the 8 vport headers (in_valid/in_t) at one age pa and issues
"the command word for the arrival at pa+1" to every column bank (cmd reg + column pin reg); the bank
(ot_qwen_tp8_pv_slice_t) registers pv2 and bc on one edge and takes V on c_r.take.  So, per bank b fed by vport p, the
V word must reach b exactly (as-built) cycles after p's header reached the ctl plus the bank's command depth:
    VDH(b) = dV(b) - dcmd(b) - dH(p) = extra(b),   dX = landed - as-built of that crossing member
(V = vport_p.out_v_* -> b.pv2, cmd = pvw ctl.cmd -> b.bc, H = vport_p.out_t -> pvw ctl.in_t).  The vport launch (DQ/W/RT
boot schedule) moves V and H together, so no boot value can absorb a VDH != 0; only landing depths can.  This is the
KV-P6-PV correction d218a2b989 ("V-D-H shift must be 0"), which the DIE-KV-14d column table (cmd/flag only) dropped.
PV-V-RULE-2 12-25 (KV-PV, simulated with the real cells for all four groups): the as-built netlist is not the source RTL.  kv_lane_stations.py put relay
stages (<cell>_x<n>) into the command strip of three of the four bank groups and none into the V words, so "as-built relative timing" repeats that error.
The reference is the source RTL:  VDH(b) = extra(b), extra = inserted stages on the bank's command path, counted in the as-built netlist (strip_extra):
south west 2, south east 1, north west 1, north east 0.  Commands and pe2 stay as they are.
A V word whose vport sits in the bank's own partition crosses no lane, so no R8 row can pad it: pads writes INNER: rows for those words (bind.py _apply_inner).
Every table carries pv_rule (version, date, extra stages) and plan_binding; bind.py refuses a V table of an older rule (pad_table_check.py).
The DIE-KV-15 v_offset_check (one d per vport source, d = dV - dcmd) is necessary, not sufficient: it lets every bank of a
vport sit one constant off its command, and it treats out_v_lo / out_v_hi (one row register, one edge) as two sources.
ASTK response -> pe2: the astk owner launch is free in the PV schedule (KV-P6-PV model: external source), so the rule is
one e = dpe2 - dcmd per astk source (pads lift every bank to the source's max e).
Pads only ADD stages on the V / pe2 member (sink-partition entry; bind.py shares one ot_dp_dly per (in-lane bit, pad)
inside a partition, so the 8 banks of a column and the columns of one pv partition that need the same pad share it).
Fails closed: a member that would need a negative pad (V later than its command) or an R8 row that is not this bind's.
pads --e-min-pad M (FABLE-FIX-KV-PV class D 11-19; 0 = the table above): every pe2 member ends with a landing pad of at
least M stages (R8 pad + this table): the whole astk source is lifted by one more constant (its e stays ONE value per
source, which is the rule; the launch is free), so the registered pe2 fan-out inside a pv partition has its stages."""
import argparse
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "tools/die_plan"))
import regen_constants as RC  # noqa: E402

V_SRC = r"^vport_\w+\.out_v_(lo|hi)$"
E_SRC = r"^astk_\w+_owner_\d+__u_owner\.response_data$"
BANK = r"^pvw_\d__u_s\d+_b\d+$"


RULE_VERSION = 2
RULE_DATE = "2026-12-25"
KIND = "kv_pv_v_landing"
RING_MAX = 130                             # KV-PV 12-25: one delay ring takes 4 to 130 cycles; a longer pad needs two
CELL = re.compile(r"^\s*\w+ (?:#\(.*?\) )?(\S+) \((\..*)\);\s*$")
PIN = re.compile(r"\.(\w+)\(((?:[^()]|\([^()]*\))*)\)")
TERM = re.compile(r"(\d+)'[bdh][0-9a-fxz]+|([A-Za-z_][\w$]*)\s*\[(\d+)(?::(\d+))?\]")
INSERTED = re.compile(r"(?:_[xy]\d+(?:_c\d+|_p\d+_\d+)?)+$")
STRIP = re.compile(r"^(pvw_\d)__u_CL(\d)_\d+_r\d+$")


NATIVE = re.compile(r"^native_composite_pv_([NS])_(\d+)e?_pvg(\d+)_p(\d+)$")
NPORT = re.compile(r"^s(\d+)__(\w+)$")


def legacy(m):
    """C-PVV-PADS-NATIVE 11-29: a native-composite pv sink (native_composite_pv_<N|S>_<k>[e]_pvg<G>_p<P>, port s<I>__<X>) ->
    the legacy bank member the R8 tables key on (pvw_<1|0>__u_s<k+8G>_b<2P+I>, port <X>).  Other members unchanged."""
    g, p = NATIVE.match(m["sink"]), NPORT.match(m["port"])
    if not (g and p):
        return m
    row, k, grp, pair = g.group(1), int(g.group(2)), int(g.group(3)), int(g.group(4))
    return dict(m, sink=f"pvw_{1 if row == 'N' else 0}__u_s{k + 8 * grp}_b{2 * pair + int(p.group(1))}", port=p.group(2))


def members(B, source=None, sink=None, port=None):
    """B.members on legacy names, plus each member's sink_bits: native-composite sinks are mapped by legacy() before the
    sink / port match.  (A native bind merges the bit ranges of one bank port that share a bound depth into ONE member; the
    R8 tables keep one row per range, so pads() matches by range.)"""
    if not hasattr(B, "M"):                  # pvx_regen.View: already under legacy names
        return B.members(source, sink, port)
    rs, rk, rp = (re.compile(x) if x else None for x in (source, sink, port))
    out = []
    for gi, mi, g, m in B.M:
        if rs and not rs.search(m["source"]):
            continue
        x = legacy(dict(raw=(g["sink"], m["sink_port"]), pipe=m.get("pipe", 0), source=m["source"], sink=g["sink"], port=m["sink_port"], sink_part=g.get("sink_part"),
                        src_part=g.get("src_part"), asb=m["asbuilt_stages"], bound=m["bound_stages"],
                        landed=m.get("landed_stages", m["bound_stages"]), lane=m.get("lane"),
                        sink_bits=[list(r) for r in m.get("sink_bits", [[0, 0]])],
                        bits=sum(b - a + 1 for a, b in m.get("sink_bits", [[0, 0]]))))
        if (rk and not rk.search(x["sink"])) or (rp and not rp.search(x["port"])):
            continue
        B.used_m.add((gi, mi))
        out.append(x)
    return out


def _within(rng, ranges):
    a, b = sorted(rng)
    return next((i for i, (lo, hi) in enumerate(sorted(r) for r in ranges) if lo <= a and b <= hi), None)


def _bits(sb):
    return sum(abs(b - a) + 1 for a, b in sb)


def netlist_of(bind_dir):
    """text of the die netlist this bind was elaborated from: the file asbuilt_sources.json names, by content"""
    rec = RC._load(Path(bind_dir) / "asbuilt_sources.json")
    if not rec or not rec.get("sha256"):
        raise SystemExit(f"{bind_dir}: no asbuilt_sources.json with checksums: the die netlist of this bind is not known (--netlist FILE)")
    for f, sha in rec["sha256"].items():
        p = Path(f) if Path(f).is_absolute() else Path(rec.get("base") or ".") / f
        if p.suffix != ".v" or not p.is_file():
            continue
        data = p.read_bytes()
        if b" pvw_0__u_s0_b0 (" in data:
            if hashlib.sha256(data).hexdigest() != sha:
                raise SystemExit(f"{p}: not the netlist this bind was elaborated from (sha256 differs from asbuilt_sources.json)")
            return data.decode()
    raise SystemExit(f"{bind_dir}: none of the elaborated sources that still exist holds the PV banks (--netlist FILE)")


def read_netlist(f):
    import gzip
    return (gzip.open(f, "rt") if str(f).endswith(".gz") else open(f)).read()


def expand(expr):
    """bits of a port expression, least significant first: (net, index), None for a constant.  A relay word packs V, pe2 and command bits of several nets"""
    out, end = [], 0
    for m in TERM.finditer(expr):
        if expr[end:m.start()].strip(" {},"):
            break
        end = m.end()
        if m[1]:
            out.append([None] * int(m[1]))
        else:
            hi, lo = int(m[3]), int(m[4] or m[3])
            out.append([(m[2], i) for i in range(lo, hi + 1)])
    if expr[end:].strip(" {},"):
        raise SystemExit(f"port expression not understood: {expr[:120]}")
    return [x for part in reversed(out) for x in part]


def strip_extra(text):
    """-> ({bank: inserted stages on its command path}, {strip group: stages}).  Inserted = <strip cell>_x<n> / _y<n> of kv_lane_stations.py, which the source RTL
    does not have.  Fails when a bank has no command path, no strip group, or command bits with different counts"""
    cells, drv, banks = {}, {}, {}
    for line in text.splitlines():
        m = CELL.match(line)
        if not m or not m[1].startswith("pvw_"):
            continue
        pins = dict(PIN.findall(m[2]))
        if re.match(BANK, m[1]):
            banks[m[1]] = expand(pins.get("bc", ""))
        elif "a" in pins and "b" in pins:
            cells[m[1]] = expand(pins["a"])
            for i, x in enumerate(expand(pins["b"])):
                if x:
                    drv[x] = (m[1], i)
    extra, groups = {}, {}
    for b, bits in banks.items():
        got = set()
        for x in bits:
            grp, k, seen = None, 0, set()
            while x in drv:
                c, i = drv[x]
                if c in seen:
                    raise SystemExit(f"{c}: loop in the command strip")
                seen.add(c)
                g = STRIP.match(c)
                grp = f"{g[1]}.CL{g[2]}" if g else grp
                k += bool(INSERTED.search(c)) and INSERTED.sub("", c) in cells
                x = cells[c][i]
            got.add((grp, k))
        if len(got) != 1 or next(iter(got))[0] is None:
            raise SystemExit(f"{b}.bc: command paths {sorted(got, key=str)} (one strip group and one count expected)")
        (grp, k), = got
        if groups.setdefault(grp, k) != k:
            raise SystemExit(f"{grp}: banks with {groups[grp]} and {k} inserted stages")
        extra[b] = k
    if not extra:
        raise SystemExit("no pvw_<c>__u_s<k>_b<b> banks in the die netlist (banks 0)")
    return extra, dict(sorted(groups.items()))


def rule(B, extra, e_min_pad=0):
    """per-member target landed depth from the bind (no pads applied by this table yet).  extra: {bank: inserted stages on its command path} (strip_extra).
    e_min_pad: the smallest landing pad (landed target - bound) a pe2 member may end with; a source below it is lifted as a whole."""
    cmd = {}
    for m in members(B, source=r"^pvw_\d__u_ctl\.cmd$", sink=BANK, port=r"^bc$"):
        d = m["landed"] - m["asb"]
        if cmd.setdefault(m["sink"], d) != d:
            raise SystemExit(f"{m['sink']}.bc: two command depths")
    hdr = collections.defaultdict(set)
    for m in members(B, source=r"^vport_\w+\.out_(t|valid)$", sink=r"^pvw_\d__u_ctl$", port=r"^in_(t|valid)$"):
        hdr[m["source"].rsplit(".", 1)[0]].add(m["landed"] - m["asb"])
    for vp, s in hdr.items():
        if len(s) != 1:
            raise SystemExit(f"{vp}: header out_t/out_valid land at different depths {sorted(s)}")
    rows = []
    for m in members(B, source=V_SRC, sink=BANK, port=r"^pv2$"):
        vp = m["source"].rsplit(".", 1)[0]
        if m["sink"] not in cmd or vp not in hdr:
            raise SystemExit(f"{m['sink']}.pv2 <- {m['source']}: no command or header member")
        (dh,) = hdr[vp]
        if m["sink"] not in extra:
            raise SystemExit(f"{m['sink']}: not in the die netlist, inserted command stages unknown")
        vdh = (m["landed"] - m["asb"]) - cmd[m["sink"]] - dh - extra[m["sink"]]
        rows.append(dict(m, kind="V", vdh=vdh, target=m["landed"] - vdh))
    es = members(B, source=E_SRC, sink=BANK, port=r"^pe2$")
    emax = collections.defaultdict(lambda: -10 ** 9)
    for m in es:
        emax[m["source"]] = max(emax[m["source"]], (m["landed"] - m["asb"]) - cmd[m["sink"]])
    lift = collections.defaultdict(int)
    if e_min_pad:
        for m in es:
            e = (m["landed"] - m["asb"]) - cmd[m["sink"]]
            lift[m["source"]] = max(lift[m["source"]], int(e_min_pad) - (m["landed"] + emax[m["source"]] - e - m["bound"]))
    for m in es:
        e = (m["landed"] - m["asb"]) - cmd[m["sink"]]
        rows.append(dict(m, kind="E", vdh=e - emax[m["source"]],
                         target=m["landed"] + emax[m["source"]] - e + lift[m["source"]]))
    return rows


def _receiver_member(leaf, port):
    if NATIVE.fullmatch(leaf):
        match = NPORT.fullmatch(port)
        return match and match[2] in {"pv2", "pe2", "bc"}
    if re.fullmatch(BANK, leaf):
        return port in {"pv2", "pe2", "bc"}
    return re.fullmatch(r"pvw_\d__u_ctl", leaf) and port in {"in_t", "in_valid"}


def receiver_view(B):
    """Build a check-only member view from *all* bank sink bits. R8 pad generation still addresses crossing rows.
    An unchanged intra hop keeps its as-built flops. Changed intra hops have an explicit bus_groups.internal row.
    Both kinds can have an additional core-input pipe, specified per pin or per bit.

    bind_core_input_pipe.json holds two kinds of declared cycles.  A station relay_depth row (bind.py station_relay_cycles) is
    ALREADY in the bus_groups.json depth; a core-input pipe (lockup, core_link_pipe, intra station) is not.  bind_sinks.json
    keeps the lane depth without either, so (bus_groups depth - bind_sinks depth) is the part of a pin's declared pipe that
    the row already counts, and every receiver depth is bind_sinks + pipe, each cycle once."""
    from types import SimpleNamespace

    names = RC._load(B.dir / "bind_names.json")
    sinks = RC._load(B.dir / "bind_sinks.json")
    if names is None or sinks is None:
        return B, dict(complete=False, reason="bind_names.json and bind_sinks.json required for receiver coverage")
    partitions = {leaf: pin.split(".", 1)[0] for pin, leaf in names.items()}
    pipes = RC._load(B.dir / "bind_core_input_pipe.json") or {}
    indexed = {}

    def index(leaf, m):
        port = m["sink_port"]
        if _receiver_member(leaf, port):
            for lo, hi in m["sink_bits"]:
                for i in range(lo, hi + 1):
                    pin = f"{leaf}.{port}[{i}]"
                    if pin in indexed:
                        raise SystemExit(f"{pin}: repeated bound member")
                    indexed[pin] = m

    for _, _, group, member in B.M:
        index(group["sink"], member)
    for member in B.bg_meta.get("internal", []):
        index(member["sink"], member)

    seen = collections.defaultdict(set)
    grouped = collections.defaultdict(list)
    intra_v = collections.defaultdict(set)
    piped = collections.Counter()
    for pin, desc in sinks.items():
        if not pin.startswith(("native_composite_pv_", "pvw_")):
            continue
        name, bit = pin.rsplit("[", 1)
        leaf, port = name.rsplit(".", 1)
        if not _receiver_member(leaf, port):
            continue
        if desc[0] != "pin":
            raise SystemExit(f"{pin}: expected a receiver driver, got {desc[0]}")
        source = desc[1].rsplit("[", 1)[0]
        src_part = partitions.get(source.rsplit(".", 1)[0])
        part = partitions.get(leaf)
        if not part or not src_part:
            raise SystemExit(f"{pin} <- {source}: missing partition identity")
        row = indexed.pop(pin, None)
        if row is None:
            if src_part != part:
                raise SystemExit(f"{pin} <- {source}: missing crossing member")
            asbuilt = landed = desc[2]
            lane = None
        else:
            if row["source"] != source:
                raise SystemExit(f"{pin}: crossing/internal row source differs from bind_sinks")
            asbuilt = row["asbuilt_stages"]
            landed = row.get("landed_stages", row.get("bound_stages"))
            if part == src_part and landed != desc[2]:
                raise SystemExit(f"{pin}: internal landed depth differs from bind_sinks")
            lane = row.get("lane")
        pipe = pipes.get(pin, pipes.get(name, 0))
        counted = landed - desc[2]           # declared cycles the bus_groups depth already holds (station relay rows)
        if not 0 <= counted <= pipe:         # fail closed: the two records differ by something that is not a declared pipe
            raise SystemExit(f"{pin}: bus_groups depth {landed}, bind_sinks depth {desc[2]}, declared pipe {pipe}: the difference is not a declared pipe")
        piped["in_bus_groups"] += bool(counted)
        piped["added_here"] += bool(pipe - counted)
        i = int(bit[:-1])
        grouped[leaf, port, source, part, src_part, lane, asbuilt, desc[2] + pipe, pipe].append(i)
        if port == "pv2" or port.endswith("__pv2"):
            if not re.fullmatch(V_SRC, source):
                raise SystemExit(f"{pin}: unexpected PV V-word source {source}")
            bank = legacy(dict(sink=leaf, port=port))["sink"]
            seen[bank].add(i)
            if part == src_part:
                intra_v[bank, source].add(i)
    if indexed:
        raise SystemExit(f"{next(iter(indexed))}: member absent from sink inventory")

    view = SimpleNamespace(M=[], used_m=set())
    for (leaf, port, source, part, src_part, lane, asbuilt, landed, pipe), bits in grouped.items():
        ranges = []
        for i in sorted(bits):
            if ranges and ranges[-1][1] == i - 1:
                ranges[-1][1] = i
            else:
                ranges.append([i, i])
        g = dict(sink=leaf, sink_part=part, src_part=src_part)
        m = dict(sink_port=port, source=source, asbuilt_stages=asbuilt, bound_stages=landed,
                 landed_stages=landed, lane=lane, sink_bits=ranges, pipe=pipe)
        view.M.append((len(view.M), 0, g, m))
    # 32 stripes per side, eight banks per stripe, both 128-bit V halves per bank.
    expected = {f"pvw_{side}__u_s{stripe}_b{bank}" for side in range(2) for stripe in range(32) for bank in range(8)}
    word = set(range(256))
    complete = seen.keys() == expected and all(bits == word for bits in seen.values())
    # a partition that holds a vport and banks takes some V words without a lane; none found = this view cannot see them
    with_banks = {partitions.get(leaf) for leaf in partitions if NATIVE.match(leaf) or re.match(BANK, leaf)}
    vport_parts = {p for leaf, p in partitions.items() if re.fullmatch(r"vport_\w+", leaf)} & with_banks
    own_parts = {partitions[src.rsplit(".", 1)[0]] for _, src in intra_v}
    return view, dict(complete=complete and vport_parts <= own_parts, own_vport_missing=sorted(vport_parts - own_parts), own_vport_parts=sorted(own_parts), v_bits=sum(map(len, seen.values())),
                      intra_v_ports=len(intra_v), intra_v_bits=sum(map(len, intra_v.values())),
                      pipe_bits_in_bus_groups=piped["in_bus_groups"], pipe_bits_added=piped["added_here"])


def check(B, extra=None):
    if extra is None:
        extra = strip_extra(netlist_of(B.dir))[0]
    view, coverage = receiver_view(B)
    rows = rule(view, extra)
    bad = [r for r in rows if r["vdh"] != 0]
    by = collections.Counter((r["kind"], r["vdh"]) for r in bad)
    banks = {r["sink"] for r in rows}
    try:
        plan_sha = plan_of(B.dir)
    except SystemExit:
        plan_sha = None
    s = dict(rule_version=RULE_VERSION, plan_sha256=plan_sha, banks=len(banks), members=len(rows), v_members=sum(r["kind"] == "V" for r in rows),
             e_members=sum(r["kind"] == "E" for r in rows), bad=len(bad),
             worst_v=min((r["vdh"] for r in bad if r["kind"] == "V"), default=0),
             worst_e=min((r["vdh"] for r in bad if r["kind"] == "E"), default=0),
             coverage=coverage, verdict="PASS" if not bad and len(banks) == 512 and coverage["complete"] else "FAIL")
    return s, dict(sorted(((f"{k}:{v}", n) for (k, v), n in by.items())))


def bind_rows(rows):
    """C-PVV-PADS-NATIVE: the R8 rows of the rule members, from the bind itself (no main or extra R8 table carries pvw
    pv2 / pe2 rows on A5t9+ dies; pvx_regen took them from the old pv_v table).  One row per contiguous sink-bit range,
    pad = landed - bound (the total landing pad), id as the bind's R8 member id."""
    out = []
    for m in rows:
        for a, b in sorted(sorted(r) for r in m["sink_bits"]):
            out.append(dict(id=f"{m['sink']}.{m['port']}[{a}:{b}]<-{m['source']}@{m['asb']}", sink=m["sink"], sink_part=m["sink_part"],
                            src_part=m["src_part"], sink_port=m["port"], sink_bits=[[a, b]], source=m["source"], asbuilt=m["asb"],
                            bound=m["bound"], pad=m["landed"] - m["bound"], landed=m["landed"], lane=m["lane"]))
    return out


def inner_rows(seen):
    """INNER: rows for the V words of a bank's own partition (no lane, no R8 row): landed = all kept stages between vport and bank"""
    out = {}
    for m in seen:
        if m["kind"] != "V" or m["sink_part"] != m["src_part"]:
            continue
        (sink, port), leaf = m["raw"], m["source"].rsplit(".", 1)[0]
        landed = m["target"] - m["pipe"]                 # the declared core input pipe comes on top (bind_core_input_pipe.json)
        if landed < 0:
            raise SystemExit(f"{sink}.{port} <- {m['source']}: needs {landed} stages inside {m['sink_part']} (V after its command)")
        k = f"INNER:{m['sink_part']}:{sink}.{port}<-{leaf}@{m['asb']}"
        x = out.setdefault(k, dict(id=k, sink=sink, sink_part=m["sink_part"], sink_port=port, source=leaf, asbuilt=m["asb"], landed=landed, bits=0))
        if x["landed"] != landed:
            raise SystemExit(f"{k}: this edge would need {x['landed']} and {landed} stages (bind.py resizes one edge as a whole)")
        x["bits"] += m["bits"]
    return [out[k] for k in sorted(out)]


def plan_of(bind_dir):
    sha = (RC._load(Path(bind_dir) / "bind_report.json") or {}).get("plan_sha256") or \
        ((RC._load(Path(bind_dir) / "provenance_bind.json") or {}).get("provenance") or {}).get("plan_sha256")
    if not re.fullmatch(r"[0-9a-f]{64}", str(sha)):
        raise SystemExit(f"{bind_dir}: no plan sha256 in bind_report.json / provenance_bind.json: a table must name its plan (--plan FILE)")
    return sha


def head(plan_sha, groups, netlist):
    """what every V table says about itself; netlist_sha256 = sha256 of the uncompressed die netlist the stages were counted in"""
    return dict(plan_binding=dict(plan_sha256=plan_sha),
                pv_rule=dict(version=RULE_VERSION, date=RULE_DATE, extra_stages=groups, netlist_sha256=hashlib.sha256(netlist.encode()).hexdigest()))


def pads(bind_dir, r8, e_min_pad=0, allow_empty=False, netlist=None, plan_sha=None, partial=False):
    """r8 None (--from-bind): the rows come from bind_rows().  netlist: text of the die netlist, plan_sha: sha256 of the plan (default: as the bind recorded them);
    partial: accept a bind without all 512 banks (synthetic tests; bind.py refuses such a table)"""
    B = RC.Bound(bind_dir)
    if not members(B, source=V_SRC, sink=BANK, port=r"^pv2$"):     # EMPTY-GUARD-1125: no bank members (legacy pvw_* or, mapped by legacy(), native_composite_pv_*) -> banks 0
        raise SystemExit(f"{bind_dir}: no pvw_<c>__u_s<k>_b<b> bank members in this bind (banks 0): refusing to write an empty pad table "
                         "(or use `kv_pv_v_pads.py regen TREE R8_MAIN OUT_COL OUT_V`, i.e. pvx_regen.py)")
    plan_sha = plan_sha or plan_of(bind_dir)
    netlist = netlist_of(bind_dir) if netlist is None else netlist
    extra, groups = strip_extra(netlist)
    rows = rule(B, extra, e_min_pad)
    view, coverage = receiver_view(B)
    if view is B:
        raise SystemExit(f"{bind_dir}: {coverage['reason']}: V words of a bank's own partition cannot be seen, no table written")
    if coverage["own_vport_missing"]:
        raise SystemExit(f"{bind_dir}: {coverage['own_vport_missing']} hold a vport and banks, but no V word of their own was found")
    if not coverage["complete"] and not partial:
        raise SystemExit(f"{bind_dir}: V words of all 512 banks expected, {coverage['v_bits']} of 131072 bits found: no table written")
    seen = rule(view, extra)
    # the lane rows below are priced without declared core input pipes; where one shifts a lane word the table would be wrong by it
    per_bit = lambda rr: {(m["sink"], i): m["vdh"] for m in rr if m["kind"] == "V" for a, b in m["sink_bits"] for i in range(min(a, b), max(a, b) + 1)}      # noqa: E731
    lanes, real = per_bit(rows), per_bit(seen)
    for (sink, i), v in lanes.items():
        if real.get((sink, i)) != v:
            raise SystemExit(f"{sink}.pv2[{i}]: V-D-H {v} by its lane, {real.get((sink, i))} with the declared core input pipes: not supported")
    inner = inner_rows(seen)
    if r8 is None:
        r8 = dict(members=bind_rows(rows))
    by_key = collections.defaultdict(list)
    for x in r8["members"]:
        by_key[(x["sink"], x["sink_port"], x["source"])].append(x)
    out, flops, shared = [], collections.Counter(), {}
    for m in rows:
        add = m["target"] - m["landed"]
        if add < 0:
            raise SystemExit(f"{m['sink']}.{m['port']} <- {m['source']}: needs {add} stages (V after its command)")
        # one R8 row per bit range of the member (a legacy bind: the one row of the same width; a native bind: every row
        # whose sink_bits lie inside the member's merged ranges); together they must cover the member's bits exactly
        cands = []
        for x in by_key.get((m["sink"], m["port"], m["source"]), []):
            if x["lane"] != m["lane"] or len(x["sink_bits"]) != 1:
                continue
            i = _within(x["sink_bits"][0], m["sink_bits"])
            if i is not None:
                cands.append((i, x["sink_bits"][0][0], x))
        if not cands or sum(_bits(x["sink_bits"]) for _, _, x in cands) != m["bits"]:
            raise SystemExit(f"{m['sink']}.{m['port']}{m['sink_bits']} <- {m['source']}: R8 rows cover "
                             f"{sum(_bits(x['sink_bits']) for _, _, x in cands)} of {m['bits']} bits (exact cover expected)")
        for _, _, x in sorted(cands, key=lambda c: c[:2]):
            if x["landed"] != m["landed"] or x["bound"] != m["bound"] or x["asbuilt"] != m["asb"]:
                raise SystemExit(f"{x['id']}: R8 table (asb {x['asbuilt']} bound {x['bound']} landed {x['landed']}) is not the "
                                 f"bind's (asb {m['asb']} bound {m['bound']} landed {m['landed']}): stale R8 table")
            if add:
                out.append(dict(x, pad=x["pad"] + add, landed=m["target"], pv_v_pad=add))
        if add:
            flops[m["kind"]] += add * m["bits"]
            shared[(m["kind"], m["sink_part"], m["source"], m["lane"], add)] = shared.get(
                (m["kind"], m["sink_part"], m["source"], m["lane"], add), 0) + add * m["bits"]
    long = [dict(id=x["id"], pad=p) for x, p in [(x, x["pad"]) for x in out if x["sink_port"] == "pv2"] + [(x, x["landed"] - x["asbuilt"]) for x in inner] if p > RING_MAX]
    sh = collections.Counter()
    for k, v in shared.items():
        sh[k[0]] += v
    if not out and not any(x["landed"] != x["asbuilt"] for x in inner) and not allow_empty:
        raise SystemExit(f"{bind_dir}: {len(rows)} bank member(s) already meet the rule, the pad table would have 0 members: refusing "
                         "to install an empty table (--allow-empty if a table with no pads is really intended)")
    return dict(schema="opentallas.die_plan.r8_extra.v1", die="qwen_kvsys", kind=KIND, **head(plan_sha, groups, netlist),
                own_vport=dict(parts=coverage["own_vport_parts"], rows=len(inner)), coverage=dict(complete=coverage["complete"], v_bits=coverage["v_bits"]), source_bind=str(bind_dir),
                source_r8_sha256=hashlib.sha256(json.dumps(r8, sort_keys=True).encode()).hexdigest(),
                note="DIE-KV-16 PV V-word landing: every bank V-D-H = the stages inserted into its command strip (V vs its command vs "
                     "its vport header, reference = source RTL); astk pe2 one offset per source.  Generator r8/kv_pv_v_pads.py; check mode reruns it.",
                members=out + inner,
                summary=dict(members=len(out), banks=len({m["sink"] for m in seen}), v_words=sum(m["kind"] == "V" for m in seen), own_vport_rows=len(inner), over_one_ring=long, max_pad=max((x["pv_v_pad"] for x in out), default=0),
                             pad_flops_per_member=dict(flops), pad_flops_per_member_total=sum(flops.values()),
                             pad_flops_shared_est=dict(sh), pad_flops_shared_est_total=sum(sh.values())))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("regen", help="composed binds (native_composite_pv_*): pvx_regen.py TREE R8_MAIN OUT_COL OUT_V [opts] (pass its args after 'regen')")
    p = sp.add_parser("pads"); p.add_argument("bind_dir"); p.add_argument("r8", help="R8 table with the pvw rows, or - with --from-bind")
    p.add_argument("out")
    p.add_argument("--from-bind", action="store_true", help="take the rows from the bind (native-composite dies: no table has them)")
    p.add_argument("--allow-empty", action="store_true", help="accept a table with 0 members (default: exit non-zero, EMPTY-GUARD-1125)")
    p.add_argument("--e-min-pad", type=int, default=0, help="smallest landing pad of any pe2 member (stages; default 0)")
    p.add_argument("--plan", help="plan file the table is for (default: the plan the bind recorded)")
    c = sp.add_parser("check"); c.add_argument("bind_dir"); c.add_argument("--json")
    for q in (p, c):
        q.add_argument("--netlist", help="die netlist .v / .v.gz (default: the file asbuilt_sources.json names)")
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "regen":          # PVX-PORT-1125: the composed-bind regen of the tables of record lives in pvx_regen.py
        sys.path.insert(0, str(Path(__file__).resolve().parent))      # python3 -I does not put the script dir on the path
        import pvx_regen
        return pvx_regen.main(argv[1:])
    a = ap.parse_args(argv)
    text = read_netlist(a.netlist) if a.netlist else None
    if a.cmd == "pads":
        if a.from_bind != (a.r8 == "-"):
            ap.error("pads: give R8 as - exactly when --from-bind")
        t = pads(a.bind_dir, None if a.from_bind else json.load(open(a.r8)), a.e_min_pad, a.allow_empty, text,
                 hashlib.sha256(Path(a.plan).read_bytes()).hexdigest() if a.plan else None)
        Path(a.out).write_text(json.dumps(t, indent=1) + "\n")
        print(json.dumps(t["summary"]))
        for x in t["summary"]["over_one_ring"]:
            print(f"WARNING {x['id']}: pad {x['pad']} is longer than one ring ({RING_MAX} cycles), two are needed")
        return 0
    s, hist = check(RC.Bound(a.bind_dir), strip_extra(text)[0] if text else None)
    print("V_D_H", json.dumps(s)); print("  bad hist", json.dumps(hist)[:2000])
    if a.json:
        Path(a.json).write_text(json.dumps(dict(rule=dict(version=RULE_VERSION, date=RULE_DATE), plan_sha256=s["plan_sha256"], summary=s, bad_hist=hist), indent=1) + "\n")
    return 0 if s["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
