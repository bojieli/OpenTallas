#!/usr/bin/env python3
"""QC-SEAMS 12-05: clock.hold_demand source "die_sta" from a measured ILM die STA (die_sta.py run + die_sta_bits.py),
for abutted partition -> partition seam bits whose receiver kit pads on its own input (set_input_delay -min).

For a bit whose parent FF hold slack is below --need, the receiver kit's input min delay is set to what the parent
actually delivers, in the kit's own reference:
    in_min' = port_arr_min - V - die_arrival(receiver) - margin          demand D = base - in_min'
(when that is <= 0 the plan input min already covers the arrival and the parent still fails because the capture flop sits
on a later tap than the receiver's vclk mean: D = margin - parent slack)
port_arr_min: earliest data arrival at the receiver port in the parent (die clock source latency 0 + sender insertion +
data); V: the FF virtual-clock latency the receiver's record was timed with (--vclk TYPE=PS: its pin-flop mean);
base: the in_min the plan gives that port today.  With the same netlist the kit slack at in_min' equals the parent
slack, so kit hold repair to >= 0 closes the parent bit; a rebuilt receiver moves its own insertion, so the parent STA
is re-run on the new views (this is a repair input, never a verdict).
NOT placed here (listed): bits captured by a landing / monitor ring (forwarded clock; ring_hold knobs), seams without a
V, and bits whose post-pad setup would fall below --setup-floor.
usage: hold_demand_ilm.py PLAN --top top.v --bits bits_FF.tsv... --setup-bits bits_TT.tsv... --vclk-json V.json --out DIR"""
import argparse
import collections
import hashlib
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_sta_bits as B  # noqa: E402

PIN = re.compile(r"^([^/]+)/([^\[\]]+)(?:\[(\d+)\])?$")
RING = re.compile(r"(^|/|\.)u_cland_")


def instances(top):
    return {m[2]: m[1] for m in re.finditer(r"^\s*(\S+) (\S+) \(\s*$", Path(top).read_text(), re.M)}


def rows(bits, setup, types, vclk, base, need=0.0, margin=10.0, hb_ps=10.0, setup_floor=-42.0, die_arrival=None,
         landed=None):
    """-> (demand rows for hold_demand_die_sta.harden, Counter of skipped bits, [setup-limited rows])"""
    sup = {}
    for r in setup:
        s = B.num(r["slack_max"])
        if s is not None:
            sup[r["dst_pin"]] = min(s, sup.get(r["dst_pin"], s))
    worst = {}
    for r in bits:
        h = B.num(r["slack_min"])
        if h is not None and (r["dst_pin"] not in worst or h < B.num(worst[r["dst_pin"]]["slack_min"])):
            worst[r["dst_pin"]] = r
    out, skip, tight = [], collections.Counter(), []
    for pin, r in sorted(worst.items()):
        h = B.num(r["slack_min"])
        if h >= need:
            continue
        m, s = PIN.match(pin), PIN.match(r["src_pin"])
        if not m or not s:
            raise ValueError(f"unreadable seam pin {pin} / {r['src_pin']}")
        di, bus, bit = m[1], m[2], -1 if m[3] is None else int(m[3])
        if RING.search(r["cap_reg"]) or bus.startswith(("cland_", "fclk_")) or (landed and landed(types[di], bus)):
            skip["ring / forwarded-clock capture"] += 1
            continue
        dt, st = types[di], types[s[1]]
        arr = B.num(r["port_arr_min"])
        if dt not in vclk or arr is None:
            skip[f"no receiver vclk / arrival: {dt}"] += 1
            continue
        in_new = arr - vclk[dt] - (die_arrival or {}).get(di, 0.0) - margin
        D = base(dt, bus) - in_new
        if D <= 0:
            # the plan input min is already earlier than the parent arrival, yet the parent fails: the capture flop sits
            # later than the receiver's vclk mean (its own tap tree), a port-only kit waiver.  Demand = the parent deficit.
            skip["note: capture flop later than the kit vclk mean (demand = parent deficit + margin)"] += 1
            D = margin - h
        row = dict(pid=r["seam"], bit=bit, src_part=s[1], src_type=st, src_bus=s[2], dst_part=di, dst_type=dt,
                   dst_bus=bus, ff_hold_ps=h, demand_ps=round(D, 3), k=int(math.ceil(D / hb_ps - 1e-9)),
                   setup_tt_ps=sup.get(pin))
        if row["setup_tt_ps"] is None or row["setup_tt_ps"] - (margin - h) < setup_floor:
            tight.append(row)
            skip["setup room after the pad below the floor (or TT unmeasured)"] += 1
            continue
        out.append(row)
    return out, skip, tight


SCALAR = ("arst_n", "start_i")


def scalar_rows(ports, types, margin=2.0, hb_ps=10.0):
    """reset / start wavefront seams (one flop per seam, ports arst_n / start_i) taken straight from a group receipt
    (io_hold_parent receipt.json 'ports': port 'src->dst/bus', hold_ff_ps = worst FF hold of the group).  Demand = the
    deficit + margin (the receiver pads its single input by -slack + margin).  -> rows like rows()"""
    out = []
    for x in ports:
        bus = x["port"].rsplit("/", 1)[1]
        h = x.get("hold_ff_ps")
        if bus not in SCALAR or h is None or h >= 0:
            continue
        src, dst = x["src"], x["dst"]
        D = margin - h
        out.append(dict(pid=x["port"], bit=-1, src_part=src, src_type=types[src], src_bus=bus, dst_part=dst,
                        dst_type=types[dst], dst_bus=bus, ff_hold_ps=h, demand_ps=round(D, 3), k=int(math.ceil(D / hb_ps - 1e-9)),
                        setup_tt_ps=None))
    return out


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("--top", required=True)
    ap.add_argument("--top-all", help="top netlist naming every instance of the receipt (default --top)")
    ap.add_argument("--bits", nargs="+", required=True); ap.add_argument("--setup-bits", nargs="+", required=True)
    ap.add_argument("--vclk-json", required=True, help="{type: FF vclk latency ps of the viewed record}")
    ap.add_argument("--margin", type=float, default=10.0)
    ap.add_argument("--scalar-receipt", help="group receipt.json of a real-clock parent run: its negative arst_n / start_i groups "
                    "are added (demand = deficit + --scalar-margin)")
    ap.add_argument("--scalar-margin", type=float, default=2.0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    import gen_phys as G
    import gen_rtl
    import hold_demand_die_sta as H
    import schema as S
    P = S.Plan(S.load(a.plan), a.plan)
    amin = {}

    def base(tn, bus):
        if tn not in amin:
            amin[tn] = G.input_hold_min(P, tn)
        k = gen_rtl.sv_id(bus)
        return amin[tn][k]["in_min_ps"] if k in amin[tn] else G.hold_in_min_ps(P, tn)
    import landing_contract as LC

    def landed(tn, bus):      # a bus its receiver writes into a forwarded-clock ring: never a vclk demand
        return gen_rtl.sv_id(bus) in {x.split("[")[0] for _c, sel in LC.ring_input_ports(P, tn) for x in sel}
    got, skip, tight = rows(list(B.read(a.bits)), list(B.read(a.setup_bits)), instances(a.top),
                            json.loads(Path(a.vclk_json).read_text()), base, margin=a.margin, landed=landed)
    if a.scalar_receipt:
        types = instances(a.top_all or a.top)
        got += scalar_rows(json.loads(Path(a.scalar_receipt).read_text())["ports"], types, a.scalar_margin)
    dem, ninst = H.harden(got, set())
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    gate = dict(bits={str(Path(p)): sha(p) for p in a.bits + a.setup_bits}, top=sha(a.top), vclk=sha(a.vclk_json),
                **(dict(scalar_receipt=sha(a.scalar_receipt), scalar_margin=a.scalar_margin) if a.scalar_receipt else {}))
    (out / "gate.json").write_text(json.dumps(gate, indent=1) + "\n")
    rec = dict(schema=H.SCHEMA, status="UNCHECKED: repair input from ILM die STA; re-run die STA on the rebuilt views",
               provenance=dict(gate_json_sha256=sha(out / "gate.json"), tool="tools/die_plan/hold_demand_ilm.py",
                               tool_sha256=sha(__file__), plan_sha256=sha(a.plan)),
               totals=dict(bits_with_demand=len(got), skipped=skip,
                           template_bits=sum(len(b) for t in dem["inputs"].values() for b in t.values()),
                           receiver_types=len(dem["inputs"]), max_demand_ps=max((r["demand_ps"] for r in got), default=0)),
               instances=ninst, inputs=dem["inputs"], outputs=dem["outputs"], unplaced=dem["unplaced"])
    body = json.dumps(rec, indent=0) + "\n"
    (out / "hold_demand_die_sta.json").write_text(body)
    frag = dict(clock=dict(hold_demand=dict(source="die_sta", file="hold_demand_die_sta.json",
                sha256=hashlib.sha256(body.encode()).hexdigest(), gate_json_sha256=rec["provenance"]["gate_json_sha256"],
                tool_sha256=rec["provenance"]["tool_sha256"])))
    (out / "plan_hold_demand_fragment.json").write_text(json.dumps(frag, indent=1) + "\n")
    (out / "setup_limited.json").write_text(json.dumps(tight, indent=0) + "\n")
    print(json.dumps(rec["totals"], indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
