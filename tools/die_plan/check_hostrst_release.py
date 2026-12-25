#!/usr/bin/env python3
"""check_hostrst_release.py PLAN [--asbuilt AB.json] [--bind-rtl DIR] [--t-die-settle 4] [--t-hbm-go 160] [--report R.json]

KV-AREA-RST: does every destination of a staged host reset leave reset BEFORE the first traffic it can see?
Cycles are counted from the sequencer's release edge of that signal (ot_qwen_sys_rst_seq).
  release(dest)       = staged flops of the leg (reset.spine_relays) + the sink synchroniser (asbuilt reset_spines sink_stages)
  first traffic(dest) = die_rst_n: sys_ready comes T_SETTLE cycles after die_rst_n (+1 role pin flop both edges cancel);
                        hbm_rst_n: boot_go comes T_HBM_GO cycles after hbm_rst_n;
                        plus the LOWER BOUND of the registered path hub_Wi -> destination, ceil(Manhattan / 405 um).
The path bound is the only credit taken: host link round trips and lane latencies are not assumed.  margin = first - release;
a negative margin is a FAIL.  The report names the smallest T_SETTLE / T_HBM_GO that makes every margin >= --guard."""
import argparse
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_hostrst_stages as R  # noqa: E402
import spine_relays as SR  # noqa: E402


STEP_GATE = "u_control__service_ready"          # the controller accepts no step
PEER_GATE = "u_ctrl__local_service_ready"       # this die does not advertise ready to the die that starts steps
RANK_GATE = "u_peer_codec__service_ready"       # nor to the coordinator (warm_ready = &service_ready of the 8 ranks)

SETTLED_GATE = "u_ctrl__settled"             # option b: the die sends no pending ACK before it has settled

def parent_gates(text):
    """{core port: settle cycles} of the kvhw_settle cells of a generated hub_Wi parent that are cleared by die_rst_n and
    whose output drives that port"""
    out = {}
    for n, rst, q in re.findall(r"kvhw_settle #\(\.N\((\d+)\)\) \S+ \(\.clk\([^)]*\), \.arst_n\(([^)]*)\), \.d\([^)]*\), \.q\((\w+)\)\);", text):
        if "die_rst_n" in rst:
            for port in re.findall(r"\.(\w+)\(%s\)" % q, text):
                if port != "q":
                    out[port] = int(n)
    return out


def sink_stages(ab, tn, signal):
    pin = "host.hbm_rst_n" if signal == "hbm" else "host.die_rst_n"
    for x in (ab or {}).get("reset_spines", []):
        if re.fullmatch(x["pin"], pin):
            for row in x.get("sink_stages") or []:
                base = tn.split("__i")[0]
                if any(re.fullmatch(z, tn) or re.fullmatch(z, base) for z in row["types"]):
                    return row["sync_stages"]
            return int(x.get("sync_stages", 2))
    return 2


def check(raw, ab, settle=4, hbm_go=160, guard=8):
    d = SR.decl(raw)
    if not d:
        raise ValueError("plan has no reset.spine_relays")
    legs, src = R.spine_pins(raw)
    types = {p["name"]: p["type"] for p in raw["partitions"]}
    rows = []
    seen = set()
    for sig, part, _pin, xy in legs:
        if part not in d[sig]["leaves"]:
            raise ValueError(f"{part}: spine sink without a staged leaf")
        seen.add((sig, part))
        flops, n, at = d[sig]["flops"], 0, d[sig]["leaves"][part][1]
        while at is not None:
            n, at = n + 1, flops[at][1]
        sync = sink_stages(ab, types[part], sig)
        hops = math.ceil(R.man(src[sig][2], xy) / R.REACH)
        release = n + sync
        first = (hbm_go if sig == "hbm" else settle) + hops
        rows.append(dict(signal=sig, part=part, family=re.match(r"[a-z]+", part)[0], stages=n, sync=sync, release=release,
                         path_lb=hops, first_traffic=first, margin=first - release))
    need = {}
    for sig in d:
        r = [x for x in rows if x["signal"] == sig]
        need["T_HBM_GO" if sig == "hbm" else "T_SETTLE"] = max(x["release"] - x["path_lb"] for x in r) + guard
    return rows, need


def lane_arrivals(rtl_dir):
    """{(signal, part): cumulative lane cycles from hub_Wi} of the host resets delivered on DATA LANES (bound RTL comments)"""
    edge = {}
    pat = re.compile(r"//.*?lane \w+, (\d+) cycles: (\w+) (?:fwd i_host_)?(die|hbm)_rst_n\[\d+\] -> (\w+)")
    for f in Path(rtl_dir).glob("*.sv"):
        for line in f.read_text(errors="ignore").splitlines():
            if "input" in line and "_rst_n" in line:
                m = pat.search(line)
                if m:
                    cyc, s, sig, dst = m.groups()
                    edge[sig, dst] = (s, int(cyc))
    out = {}
    for (sig, dst) in edge:
        total, at, seen = 0, dst, set()
        while at != "hub_Wi" and (sig, at) in edge and at not in seen:
            seen.add(at)
            s, c = edge[sig, at]
            total, at = total + c, s
        if at == "hub_Wi":
            out[sig, dst] = total
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan"), ap.add_argument("--asbuilt"), ap.add_argument("--bind-rtl"), ap.add_argument("--report")
    ap.add_argument("--t-die-settle", type=int, default=4), ap.add_argument("--t-hbm-go", type=int, default=160)
    ap.add_argument("--guard", type=int, default=8)
    ap.add_argument("--parent-sv", help="generated hub_Wi parent: T_SETTLE is taken from its settle gate and the peer gate is checked")
    a = ap.parse_args(argv)
    gates = parent_gates(Path(a.parent_sv).read_text()) if a.parent_sv else None
    if gates is not None:
        a.t_die_settle = max(4, gates.get(STEP_GATE, 0))
    raw = json.loads(Path(a.plan).read_text())
    ab = json.loads(Path(a.asbuilt).read_text()) if a.asbuilt else None
    rows, need = check(raw, ab, a.t_die_settle, a.t_hbm_go, a.guard)
    fam = defaultdict(list)
    for r in rows:
        fam[r["signal"], r["family"]].append(r)
    bad = 0
    for (sig, f), L in sorted(fam.items()):
        w = min(L, key=lambda r: r["margin"])
        neg = sum(r["margin"] < 0 for r in L)
        bad += neg
        print(f"{'FAIL' if neg else 'PASS'} RELEASE-BEFORE-TRAFFIC {sig} {f}: {len(L)} dests, release {min(r['release'] for r in L)}.."
              f"{max(r['release'] for r in L)}, first traffic >= {min(r['first_traffic'] for r in L)}..{max(r['first_traffic'] for r in L)}, "
              f"margin {w['margin']}..{max(r['margin'] for r in L)} (worst {w['part']}), negative {neg}")
    lanes = lane_arrivals(a.bind_rtl) if a.bind_rtl else {}
    for sig in ("die", "hbm"):
        L = {p: c for (s, p), c in lanes.items() if s == sig}
        if L:
            print(f"INFO lane-delivered {sig}_rst_n: {len(L)} partitions, arrival {min(L.values())}..{max(L.values())} cycles "
                  f"({min(L, key=L.get)} .. {max(L, key=L.get)})")
    print("NEED", json.dumps(need), "have", json.dumps(dict(T_SETTLE=a.t_die_settle, T_HBM_GO=a.t_hbm_go)))
    if gates is not None:
        todo = [("STEP-GATE", STEP_GATE), ("PEER-GATE", PEER_GATE), ("RANK-GATE", RANK_GATE)]
        # a core built with the `settled` input (parent connects it) must have it from a die_rst_n settle gate too
        if re.search(r"\.%s\(" % SETTLED_GATE, Path(a.parent_sv).read_text()):
            todo.append(("SETTLED-GATE", SETTLED_GATE))
        else:
            print(f"INFO {SETTLED_GATE} not connected: core without the input (pending-ACK path not gated)")
        for name, port in todo:
            n = gates.get(port, 0)
            ok = n >= need["T_SETTLE"]
            bad += not ok
            print(f"{'PASS' if ok else 'FAIL'} {name} {port}: settle {n} cycles, need {need['T_SETTLE']}" + ("" if n else " (NOT GATED)"))
    if a.report:
        Path(a.report).write_text(json.dumps(dict(rows=rows, need=need, negative=bad,
                                                   lanes={f"{s}:{p}": c for (s, p), c in sorted(lanes.items())}), indent=1) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
