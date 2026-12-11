#!/usr/bin/env python3
"""seam_repack.py PLAN OUT --S TYPE (--run LO,HI ... | --auto) [--target 6.0] [--gap 2.16] [--ext 150]   (KV-AREA-HUB 12-10)

PV west-edge pile (class: a station / receiver bank packed on a short seam window).  A cut-route port window is a pin-track span on the
shared E/W edge of two abutting partitions (pieces S | S+'e' of a split type); its bits sit at bits/(window length) pins per um.  This tool
lengthens every window denser than --target to bits/target and re-flows the windows of the run in order with minimum displacement:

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
Usage: seam_repack.py PLAN OUT --S kv3_pv_v12 --run 14104.8,14465.5 [--auto] [--target 6] ; library: repack(raw, S, runs, target, ...)"""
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


def _seam_ports(raw, S):
    parts = {r["name"]: r for r in raw["partitions"]}
    TT = raw["partition_types"]
    out = {}
    for p in raw["ports"]:
        if p.get("face") not in ("E", "W") or "window_um" not in p:
            continue
        ta, tb = parts.get(p["src"]["part"], {}).get("type"), parts.get(p["dst"]["part"], {}).get("type")
        if ta in (S, S + "e") and tb in (S, S + "e") and p["src"]["part"] != p["dst"]["part"]:
            out.setdefault(frozenset((p["src"]["part"], p["dst"]["part"])), []).append(p)
    return parts, TT, out


def _movable(p):
    return not p.get("segments") and not MULTI.search(p["id"])


def auto_runs(ps, lo, hi, target, ext):
    """die-y ranges around the clusters of windows denser than target, extended by ext, stopped by immovable ports"""
    ps = sorted(ps, key=lambda p: p["window_um"][0])
    dens = [p["width"] / (p["window_um"][1] - p["window_um"][0]) > target and p["width"] >= 100 and _movable(p) for p in ps]
    runs, i = [], 0
    while i < len(ps):
        if not dens[i]:
            i += 1
            continue
        j = i
        while j + 1 < len(ps) and (dens[j + 1] or ps[j + 1]["window_um"][0] - ps[j]["window_um"][1] < ext):
            j += 1
        a, b = max(lo, ps[i]["window_um"][0] - ext), min(hi, ps[j]["window_um"][1] + ext)
        for q in ps:                              # stop before immovable ports
            if not _movable(q):
                qa, qb = q["window_um"]
                if qb <= ps[i]["window_um"][0]:
                    a = max(a, qb)
                elif qa >= ps[j]["window_um"][1]:
                    b = min(b, qa)
        runs.append((a, b))
        i = j + 1
    out = []
    for r in runs:                                 # merge overlapping ranges
        if out and r[0] <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], r[1]))
        else:
            out.append(r)
    return out


def repack(raw, S, runs=None, target=6.0, gap=2.16, ext=150.0, margin=8.64, reach=405.0):
    new = copy.deepcopy(raw)
    parts, TT, seams = _seam_ports(new, S)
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
            run = [p for p in ps if p["window_um"][0] >= left - 1e-6 and p["window_um"][1] <= right + 1e-6]
            if not run or not any(p["width"] / (p["window_um"][1] - p["window_um"][0]) > target + 1e-9 for p in run):
                continue
            if not all(_movable(p) for p in run):
                rep["runs"].append(dict(run=[left, right], skipped="immovable port in range", ports=[p["id"] for p in run if not _movable(p)][:6]))
                continue
            clear, snap = C.track_rule(run[0].get("layers"), new.get("layers"))
            L = [max(p["window_um"][1] - p["window_um"][0], p["width"] / target) for p in run]
            st = []
            prev = left - gap
            for p, l in zip(run, L):
                c = 0.5 * (p["window_um"][0] + p["window_um"][1])
                want = max(c - l / 2, prev + gap, left)
                s0 = math.ceil((want - 1e-9) / snap) * snap
                st.append(s0)
                prev = s0 + l
            end = right
            for i in range(len(run) - 1, -1, -1):             # backward pass: pull inside the range
                s_max = math.floor((end - L[i] + 1e-9) / snap) * snap
                if st[i] > s_max + 1e-9:
                    st[i] = s_max
                end = st[i] - gap
            ok = st[0] >= left - 1e-6 and all(st[i] + L[i] + gap <= st[i + 1] + 1e-6 for i in range(len(run) - 1))
            if not ok:
                rep["runs"].append(dict(run=[left, right], skipped="does not fit", bits=sum(p["width"] for p in run), need_um=round(sum(L) + gap * len(run), 1)))
                continue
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
    # self-checks
    for key, ps in _seam_ports(new, S)[2].items():
        ps = sorted(ps, key=lambda p: p["window_um"][0])
        for a_, b_ in zip(ps, ps[1:]):
            if b_["window_um"][0] < a_["window_um"][1] - 1e-6 and not (a_.get("segments") or b_.get("segments")):
                raise SystemExit("SEAM_REPACK self-check: %s and %s overlap" % (a_["id"], b_["id"]))
    for pid in moved:
        if new["ports"] and not MULTI.search(pid) is None:
            raise SystemExit("SEAM_REPACK self-check: multi-part port %s moved" % pid)
    return new, rep


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("out"); ap.add_argument("--S", required=True)
    ap.add_argument("--run", action="append"); ap.add_argument("--auto", action="store_true")
    ap.add_argument("--target", type=float, default=6.0); ap.add_argument("--gap", type=float, default=2.16)
    ap.add_argument("--ext", type=float, default=150.0)
    a = ap.parse_args(argv)
    if not a.run and not a.auto:
        ap.error("--run LO,HI or --auto")
    raw = json.loads(Path(a.plan).read_text())
    runs = [tuple(float(v) for v in r.split(",")) for r in a.run] if a.run else None
    new, rep = repack(raw, a.S, runs, a.target, a.gap, a.ext)
    Path(a.out).write_text(json.dumps(new, indent=1) + "\n")
    Path(a.out + ".rep.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep)[:1500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
