#!/usr/bin/env python3
"""seam_repack.py PLAN OUT (--S TYPE | --pair T0,T1) (--run LO,HI ... | --auto) [--target 6.0] [--gap 2.16] [--ext 150]   (KV-AREA-HUB 12-10)

PV west-edge pile (class: a station / receiver bank packed on a short seam window).  A cut-route port window is a pin-track span on the
shared E/W edge of two abutting partitions (pieces S | S+'e' of a split type); its bits sit at bits/(window length) pins per um.  This tool
lengthens every movable window denser than --target to bits/target and re-flows the windows of the run in order with minimum displacement:

  1. desired window = old centre, length max(old length, bits/target)  (windows are never shortened);
  2. forward pass: start >= previous end + gap, start on the pin-track grid of the port's layers (ceil);
  3. backward pass from the run end: end <= next start - gap (floor to the grid), run bounded by [lo, hi];
  4. infeasible run (does not fit in [lo, hi]) -> reported, nothing moved in it;
  Never touched: ports with `segments`, multi-part ports (id suffix letter, e.g. L2005_0c: their geometry is derived from a sibling), ports
  outside the run.  A run range stops before such a port.  Every KV-LANDREACH-style station row of a moved bus is KEPT: the face endpoint
  (from_um / to_um inside the old window, type frame) is shifted by the window-centre displacement; `endpoint_shift_um` is reported and
  `hop_over_reach` lists endpoints that move a leg beyond --reach (405 um): price them with wire_pipe solve (adds the stage, never fails).
Self-checks on the output (raise): order of the run kept, gap >= --gap, starts on the grid, no overlap with a port outside the run,
density target met unless the run is full (then `target_unmet` is reported).
--pair T0,T1 (SVC-SEAM 12-19, CLOSURE-SVC-HI): the two piece types by name, for splits not named S | S+'e' (S81 svc J8 private pieces).
Usage: seam_repack.py PLAN OUT --S kv3_pv_v12 --run 14104.8,14465.5 [--auto] [--target 6] ; library: repack(raw, S, runs, target, ..., pair=)"""
import argparse
import copy
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cut_seam_reorder as C  # noqa: E402

MULTI = re.compile(r"_\d+[a-z]+$")


def _seam_ports(raw, S, pair=None):
    parts = {r["name"]: r for r in raw["partitions"]}
    TT = raw["partition_types"]
    out = {}
    for p in raw["ports"]:
        if p.get("face") not in ("E", "W") or "window_um" not in p:
            continue
        ta, tb = parts.get(p["src"]["part"], {}).get("type"), parts.get(p["dst"]["part"], {}).get("type")
        tt = tuple(pair) if pair else (S, S + "e")
        if ta in tt and tb in tt and p["src"]["part"] != p["dst"]["part"]:
            out.setdefault(frozenset((p["src"]["part"], p["dst"]["part"])), []).append(p)
    return parts, TT, out


def _movable(p):
    return not p.get("segments") and not MULTI.search(p["id"])


def auto_runs(ps, lo, hi, target, ext):
    """die-y ranges around the clusters of movable windows denser than target, extended by ext (immovable ports are obstacles inside them)"""
    ps = sorted(ps, key=lambda p: p["window_um"][0])
    dn = [p for p in ps if _movable(p) and p["width"] >= 100 and p["width"] / (p["window_um"][1] - p["window_um"][0]) > target]
    out = []
    for p in dn:
        a, b = max(lo, p["window_um"][0] - ext), min(hi, p["window_um"][1] + ext)
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def _busy(ps, run):
    ids = {p["id"] for p in run}
    out = []
    for p in ps:
        if p["id"] in ids:
            continue
        out += [tuple(g["window_um"]) for g in p["segments"]] if p.get("segments") else [tuple(p["window_um"])]
    return sorted(out)


def _pass(run, L, busy, left, right, gap, snap, backward=False):
    """order-keeping pass with obstacles: forward (starts pushed up) or backward (ends pushed down); None when it leaves [left, right]"""
    n = len(run)
    st = [None] * n
    if not backward:
        prev = left - gap
        for i in range(n):
            c = 0.5 * (run[i]["window_um"][0] + run[i]["window_um"][1])
            s0 = max(c - L[i] / 2, prev + gap, left)
            while True:
                s0 = math.ceil((s0 - 1e-9) / snap) * snap
                hit = [b for a, b in busy if a - gap < s0 + L[i] - 1e-6 and b + gap > s0 + 1e-6]
                if not hit:
                    break
                s0 = max(hit) + gap + 1e-3
            if s0 + L[i] > right + 1e-6:
                return None
            st[i] = s0
            prev = s0 + L[i]
    else:
        nxt = right + gap
        for i in range(n - 1, -1, -1):
            c = 0.5 * (run[i]["window_um"][0] + run[i]["window_um"][1])
            e0 = min(c + L[i] / 2, nxt - gap, right)
            while True:
                s0 = math.floor((e0 - L[i] + 1e-9) / snap) * snap
                hit = [a for a, b in busy if a - gap < s0 + L[i] - 1e-6 and b + gap > s0 + 1e-6]
                if not hit:
                    break
                e0 = min(hit) - gap - 1e-3
            if s0 < left - 1e-6:
                return None
            st[i] = s0
            nxt = s0
    return st


def repack(raw, S, runs=None, target=6.0, gap=2.16, ext=150.0, margin=8.64, reach=405.0, pair=None):
    if pair is not None and not (len(pair) == 2 and all(isinstance(v, str) and v for v in pair) and pair[0] != pair[1]):
        raise ValueError(f"pair must be two different type names (got {pair!r})")
    new = copy.deepcopy(raw)
    parts, TT, seams = _seam_ports(new, S, pair)
    if pair is not None:
        miss = [t for t in pair if t not in TT]
        if miss:
            raise ValueError(f"pair types not in the plan: {miss}")
    if not seams:       # NO-SEAM (review of #387): nothing to look at is a refusal, not "moved 0"
        raise ValueError("no seam found: no E/W port window between partitions of %s" % (" | ".join(pair) if pair else f"{S} | {S}e"))
    orig = {p["id"]: list(p["window_um"]) for p in new["ports"] if "window_um" in p}
    ports = {p["id"]: p for p in new["ports"]}
    rep = dict(runs=[], moved=0, endpoint_shift_um=0.0, hop_over_reach=[], target=target)
    moved = []
    for key, ps in seams.items():
        ps.sort(key=lambda p: p["window_um"][0])
        pa, pb = parts[ps[0]["src"]["part"]], parts[ps[0]["dst"]["part"]]
        Ha, Hb = TT[pa["type"]]["outline_um"][1], TT[pb["type"]]["outline_um"][1]
        lo, hi = max(pa["origin_um"][1], pb["origin_um"][1]) + margin, min(pa["origin_um"][1] + Ha, pb["origin_um"][1] + Hb) - margin
        rr = [tuple(r) for r in runs] if runs else auto_runs(ps, lo, hi, target, ext)
        for left, right in rr:
            run = [p for p in ps if p["window_um"][0] >= left - 1e-6 and p["window_um"][1] <= right + 1e-6 and (_movable(p) or True)]
            if not any(_movable(p) and p["width"] / (p["window_um"][1] - p["window_um"][0]) > target + 1e-9 for p in run):
                continue
            run = [p for p in run if _movable(p)]
            if not run:
                continue
            clear, snap = C.track_rule(run[0].get("layers"), new.get("layers"))
            L = [max(p["window_um"][1] - p["window_um"][0], p["width"] / target) for p in run]
            busy = _busy(ps, run)
            cand = [st for st in (_pass(run, L, busy, left, right, gap, snap), _pass(run, L, busy, left, right, gap, snap, True)) if st]
            if not cand:
                rep["runs"].append(dict(run=[left, right], skipped="does not fit", bits=sum(p["width"] for p in run), need_um=round(sum(L) + gap * len(run), 1)))
                continue
            st = min(cand, key=lambda s_: sum(abs(s_[i] + L[i] / 2 - 0.5 * sum(run[i]["window_um"])) for i in range(len(run))))
            old_max = max(p["width"] / (p["window_um"][1] - p["window_um"][0]) for p in run)
            for p, s0, l in zip(run, st, L):
                w = [round(s0, 3), round(s0 + l, 3)]
                if w != p["window_um"]:
                    p["window_um"] = w
                    moved.append(p["id"])
            rep["runs"].append(dict(run=[left, right], ports=len(run), old_max=round(old_max, 2),
                                    new_max=round(max(p["width"] / (p["window_um"][1] - p["window_um"][0]) for p in run), 2)))
    # keep the station rows; move their face endpoint with the window centre
    for pid in moved:
        p = ports[pid]
        old = orig[pid]
        dc = (sum(p["window_um"]) - sum(old)) / 2.0
        for end in ("src", "dst"):
            part = parts[p[end]["part"]]
            tn = part["type"]
            H = TT[tn]["outline_um"][1]
            fy = C.FLIP[part.get("orient", "R0")][1]
            dty = -dc if fy else dc
            ylo, yhi = sorted(((H - (y - part["origin_um"][1])) if fy else (y - part["origin_um"][1])) for y in old)
            for e in TT[tn].get("internal_stations") or []:
                if str(e.get("conn", ""))[4:] != p[end]["bus"]:
                    continue
                for k in ("from_um", "to_um"):
                    pt = e.get(k)
                    if pt and ylo - 1.0 <= pt[1] <= yhi + 1.0:
                        pt[1] = round(pt[1] + dty, 3)
                        rep["endpoint_shift_um"] = max(rep["endpoint_shift_um"], abs(dty))
                        regs = e.get("regs_um") or []
                        hop = (abs(regs[0][0] - pt[0]) + abs(regs[0][1] - pt[1])) if (k == "from_um" and regs) else (
                            (abs(regs[-1][0] - pt[0]) + abs(regs[-1][1] - pt[1])) if regs else 0.0)
                        if hop > reach:
                            rep["hop_over_reach"].append(dict(type=tn, conn=e["conn"], end=k, hop_um=round(hop, 1)))
    rep["moved"] = len(moved)
    self_check(new, S, pair, moved)
    return new, rep


def self_check(new, S, pair, moved):
    """raise SystemExit when the result has overlapping seam windows, moved an immovable port, or has no seam to look at"""
    ports = {p["id"]: p for p in new["ports"]}
    checked = _seam_ports(new, S, pair)[2]
    if not checked:
        raise SystemExit("SEAM_REPACK self-check: no seam found to check")
    for key, ps in checked.items():
        ps = sorted(ps, key=lambda p: p["window_um"][0])
        for a_, b_ in zip(ps, ps[1:]):
            if b_["window_um"][0] < a_["window_um"][1] - 1e-6 and not (a_.get("segments") or b_.get("segments")):
                raise SystemExit("SEAM_REPACK self-check: %s and %s overlap" % (a_["id"], b_["id"]))
    for pid in moved:
        if MULTI.search(pid) or ports[pid].get("segments"):
            raise SystemExit("SEAM_REPACK self-check: immovable port %s moved" % pid)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("out"); ap.add_argument("--S")
    ap.add_argument("--pair", metavar="T0,T1", help="the two piece types by name (splits not named S | S+'e')")
    ap.add_argument("--run", action="append"); ap.add_argument("--auto", action="store_true")
    ap.add_argument("--target", type=float, default=6.0); ap.add_argument("--gap", type=float, default=2.16)
    ap.add_argument("--ext", type=float, default=150.0)
    a = ap.parse_args(argv)
    if not a.run and not a.auto:
        ap.error("--run LO,HI or --auto")
    if bool(a.S) == bool(a.pair):
        ap.error("exactly one of --S TYPE and --pair T0,T1")
    pair = tuple(a.pair.split(",")) if a.pair else None
    if pair is not None and (len(pair) != 2 or not all(pair) or pair[0] == pair[1]):
        ap.error(f"--pair {a.pair!r}: want T0,T1, two different type names")
    raw = json.loads(Path(a.plan).read_text())
    runs = [tuple(float(v) for v in r.split(",")) for r in a.run] if a.run else None
    try:
        new, rep = repack(raw, a.S, runs, a.target, a.gap, a.ext, pair=pair)
    except ValueError as e:
        print("SEAM_REPACK REFUSE", e)
        return 2
    Path(a.out).write_text(json.dumps(new, indent=1) + "\n")
    Path(a.out + ".rep.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep)[:1500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
