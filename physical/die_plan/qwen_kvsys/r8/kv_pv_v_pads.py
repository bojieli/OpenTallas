#!/usr/bin/env python3
"""DIE-KV-16 10-28: KV PV V-word landing pads (V-D-H rule) as an R8 extra table, plus the check.

    kv_pv_v_pads.py pads  BIND_DIR R8_LANDING.json OUT.json     # table from a bind made WITHOUT this table
    kv_pv_v_pads.py pads  BIND_DIR - OUT.json --from-bind       # same, rows from the bind (C-PVV-PADS-NATIVE: native-composite binds)
    kv_pv_v_pads.py check BIND_DIR [--json OUT]                 # PASS iff every bank meets the rule (exit 0)

Why (RTL, not a new gate): ot_qwen_tp8_pv_wide_ctl_tbf_p checks the 8 vport headers (in_valid/in_t) at one age pa and issues
"the command word for the arrival at pa+1" to every column bank (cmd reg + column pin reg); the bank
(ot_qwen_tp8_pv_slice_t) registers pv2 and bc on one edge and takes V on c_r.take.  So, per bank b fed by vport p, the
V word must reach b exactly (as-built) cycles after p's header reached the ctl plus the bank's command depth:
    VDH(b) = dV(b) - dcmd(b) - dH(p) = 0,   dX = landed - as-built of that crossing member
(V = vport_p.out_v_* -> b.pv2, cmd = pvw ctl.cmd -> b.bc, H = vport_p.out_t -> pvw ctl.in_t).  The vport launch (DQ/W/RT
boot schedule) moves V and H together, so no boot value can absorb a VDH != 0; only landing depths can.  This is the
KV-P6-PV correction d218a2b989 ("V-D-H shift must be 0"), which the DIE-KV-14d column table (cmd/flag only) dropped.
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
    rs, rk, rp = (re.compile(x) if x else None for x in (source, sink, port))
    out = []
    for gi, mi, g, m in B.M:
        if rs and not rs.search(m["source"]):
            continue
        x = legacy(dict(source=m["source"], sink=g["sink"], port=m["sink_port"], sink_part=g.get("sink_part"),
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


def rule(B, e_min_pad=0):
    """per-member target landed depth from the bind (no pads applied by this table yet).  e_min_pad: the smallest
    landing pad (landed target - bound) a pe2 member may end with; a source below it is lifted as a whole."""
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
        vdh = (m["landed"] - m["asb"]) - cmd[m["sink"]] - dh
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
    Both kinds can have an additional core-input pipe, specified per pin or per bit."""
    from types import SimpleNamespace

    names = RC._load(B.dir / "bind_names.json")
    sinks = RC._load(B.dir / "bind_sinks.json")
    if names is None or sinks is None:
        return B, dict(complete=False, reason="bind_names.json and bind_sinks.json (plain, .zst or .gz) required for receiver coverage")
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
        landed += pipes.get(pin, pipes.get(name, 0))
        i = int(bit[:-1])
        grouped[leaf, port, source, part, src_part, lane, asbuilt, landed].append(i)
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
    for (leaf, port, source, part, src_part, lane, asbuilt, landed), bits in grouped.items():
        ranges = []
        for i in sorted(bits):
            if ranges and ranges[-1][1] == i - 1:
                ranges[-1][1] = i
            else:
                ranges.append([i, i])
        g = dict(sink=leaf, sink_part=part, src_part=src_part)
        m = dict(sink_port=port, source=source, asbuilt_stages=asbuilt, bound_stages=landed,
                 landed_stages=landed, lane=lane, sink_bits=ranges)
        view.M.append((len(view.M), 0, g, m))
    # 32 stripes per side, eight banks per stripe, both 128-bit V halves per bank.
    expected = {f"pvw_{side}__u_s{stripe}_b{bank}" for side in range(2) for stripe in range(32) for bank in range(8)}
    word = set(range(256))
    complete = seen.keys() == expected and all(bits == word for bits in seen.values())
    return view, dict(complete=complete, v_bits=sum(map(len, seen.values())),
                      intra_v_ports=len(intra_v), intra_v_bits=sum(map(len, intra_v.values())))


def check(B):
    view, coverage = receiver_view(B)
    rows = rule(view)
    bad = [r for r in rows if r["vdh"] != 0]
    by = collections.Counter((r["kind"], r["vdh"]) for r in bad)
    banks = {r["sink"] for r in rows}
    s = dict(banks=len(banks), members=len(rows), v_members=sum(r["kind"] == "V" for r in rows),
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


def pads(bind_dir, r8, e_min_pad=0, allow_empty=False):
    """r8 None (--from-bind): the rows come from bind_rows()."""
    B = RC.Bound(bind_dir)
    rows = rule(B, e_min_pad)
    if not rows:     # EMPTY-GUARD-1125: no bank members (legacy pvw_* or, mapped by legacy(), native_composite_pv_*) -> banks 0
        raise SystemExit(f"{bind_dir}: no pvw_<c>__u_s<k>_b<b> bank members in this bind (banks 0): refusing to write an empty pad table "
                         "(or use `kv_pv_v_pads.py regen TREE R8_MAIN OUT_COL OUT_V`, i.e. pvx_regen.py)")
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
    sh = collections.Counter()
    for k, v in shared.items():
        sh[k[0]] += v
    if not out and not allow_empty:
        raise SystemExit(f"{bind_dir}: {len(rows)} bank member(s) already meet the rule, the pad table would have 0 members: refusing "
                         "to install an empty table (--allow-empty if a table with no pads is really intended)")
    return dict(schema="opentallas.die_plan.r8_extra.v1", die="qwen_kvsys", kind="kv_pv_v_landing",
                source_bind=str(bind_dir),
                source_r8_sha256=hashlib.sha256(json.dumps(r8, sort_keys=True).encode()).hexdigest(),
                note="DIE-KV-16 PV V-word landing: every bank V-D-H = 0 (V vs its command vs its vport header, as-built "
                     "relative timing); astk pe2 one offset per source.  Generator r8/kv_pv_v_pads.py; check mode reruns it.",
                members=out,
                summary=dict(members=len(out), max_pad=max((x["pv_v_pad"] for x in out), default=0),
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
    c = sp.add_parser("check"); c.add_argument("bind_dir"); c.add_argument("--json")
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "regen":          # PVX-PORT-1125: the composed-bind regen of the tables of record lives in pvx_regen.py
        sys.path.insert(0, str(Path(__file__).resolve().parent))      # python3 -I does not put the script dir on the path
        import pvx_regen
        return pvx_regen.main(argv[1:])
    a = ap.parse_args(argv)
    if a.cmd == "pads":
        if a.from_bind != (a.r8 == "-"):
            ap.error("pads: give R8 as - exactly when --from-bind")
        t = pads(a.bind_dir, None if a.from_bind else json.load(open(a.r8)), a.e_min_pad, a.allow_empty)
        Path(a.out).write_text(json.dumps(t, indent=1) + "\n")
        print(json.dumps(t["summary"]))
        return 0
    s, hist = check(RC.Bound(a.bind_dir))
    print("V_D_H", json.dumps(s)); print("  bad hist", json.dumps(hist)[:2000])
    if a.json:
        Path(a.json).write_text(json.dumps(dict(summary=s, bad_hist=hist), indent=1) + "\n")
    return 0 if s["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
