#!/usr/bin/env python3
"""kit_scan.py -- PRECHECK-1119 early kit scans (FABLE-CLOSURE-STRATEGY 11-19): run on a gen host over its kit runs,
each scan once per kit, as soon as the stage it reads exists.  An estimator: it posts, never stops a kit.

  kit_scan.py --kit KIT_DIR [--post]                    one kit (KIT_DIR/work/config.mk)
  kit_scan.py --roots /srv/opentallas-scratch2/claude/ot-jobs [--post] [--max-age-h 12]   one pass over new kits

FOLD    after synthesis (1_2_yosys.v): declared register bits vs netlist flops per class (fold_scan.py).
PLACED  after placement (3_place.odb, in the ORFS container, placed_hops_or.py): every register -> register leg
        whose pin-to-pin Manhattan distance exceeds reach (405 um full-cycle, 200 um half-cycle), grouped by register class pair; the
        in-tap skew from placement geometry is computed but NOT posted (it does not predict the CTS number:
        R2 <= 0.07 on 413 taps, skew_calib.py 11-19).
CTS     after CTS (4_1_cts.log OT_TAP_INSERTION skew_ps, taps >= 100 sinks): the measured in-tap skew, worst tap and the
        taps >= 100 ps.  CBC bands: < 60 ps 58 of 111 kits closed, >= 100 ps 0 of 23.
State: ~/.local/state/precheck-kit-scan/<kit>.<scan>.json (a scan that wrote its state is not repeated).
"""
import argparse
import collections
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "die_plan"))
import cbc_rules as CBC  # noqa: E402
from long_leg_census import HALF_UM  # noqa: E402
sys.path.pop(0)
sys.path.insert(0, str(HERE))
import fold_scan as FS  # noqa: E402

MIN_TAP_SINKS = 32      # a tap with fewer sinks is a core / edge tap: its spread is not a tree skew
OT_HEAVY = "/srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot-heavy"
STATE = Path(os.path.expanduser("~/.local/state/precheck-kit-scan"))
IMAGE = os.environ.get("OT_ORFS_IMAGE", "openroad/orfs:asap7lock")
CLS = re.compile(r"\[\d+\]")
TAPLINE = re.compile(r"OT_TAP_INSERTION tap=(\S+) sinks=(\d+) ins_ps=([-\d.]+) skew_ps=([-\d.]+)")


def reg_class(name):
    s = re.sub(r"\\?\[\d+\\?\]", "", name.lstrip("\\"))
    s = re.sub(r"\$_\w+_$", "", s)
    s = re.sub(r"^u_bound\.", "", s)
    s = re.sub(r"src_[0-9a-f]{8,}", "src_H", s)
    s = re.sub(r"_\d+_", "_N_", s)
    s = re.sub(r"\d+$", "N", s)
    return s[-70:]


def kit_type(kit):
    m = re.match(r"^(.+?)-(route|place|cts|grt|kit|sign|signoff|flow|full)-", Path(kit).name)
    return m.group(1) if m else Path(kit).name


def stage_file(kit, name):
    c = sorted(Path(kit, "work/run/results").glob(f"*/*/base/{name}"))
    return c[0] if c else None


def taps_of(kit):
    try:
        b = json.loads(Path(kit, "work/budget.json").read_text())
    except (OSError, ValueError):
        return [], None
    ck = b.get("clock") or {}
    taps = ck.get("taps_snapped") or ck.get("taps") or []
    return [(t["name"], float(t["xy"][0]), float(t["xy"][1])) for t in taps if t.get("xy")], ck.get("tap_max_sinks")


def assign_taps(taps, regs, cap, radius):
    """{tap: [distances]} nearest tap, then the clock_taps.tcl cap pass: the farthest sinks of an over-cap tap move to the
    nearest tap with room within radius"""
    member = collections.defaultdict(list)
    for x, y in regs:
        best = min(taps, key=lambda t: abs(t[1] - x) + abs(t[2] - y))
        member[best[0]].append((abs(best[1] - x) + abs(best[2] - y), x, y))
    pos = {t[0]: (t[1], t[2]) for t in taps}
    for n in sorted(member, key=lambda k: -len(member[k])):
        if len(member[n]) <= cap:
            continue
        member[n].sort()
        keep, extra = member[n][:cap], member[n][cap:]
        member[n] = keep
        for _d, x, y in extra:
            cands = sorted((abs(pos[t][0] - x) + abs(pos[t][1] - y), t) for t in pos if t != n and len(member[t]) < cap)
            if cands and cands[0][0] <= radius + abs(pos[n][0] - x) + abs(pos[n][1] - y):
                d, t = cands[0]
                member[t].append((d, x, y))
            else:
                member[n].append((abs(pos[n][0] - x) + abs(pos[n][1] - y), x, y))
    return {n: sorted(d for d, _x, _y in v) for n, v in member.items()}


def skew_estimate(dists, ps_per_um=CBC.TAP_SKEW_PS_PER_UM):
    if len(dists) < 4:
        return 0.0
    lo = dists[int(0.02 * (len(dists) - 1))]
    hi = dists[int(0.98 * (len(dists) - 1))]
    return round(ps_per_um * (hi - lo), 1)


MAX_ATTEMPTS = 3
LAST_ERR = [""]


def docker_ok():
    return os.access("/var/run/docker.sock", os.W_OK)


def run_placed(kit, odb, out_json, mem_gb=14):
    o = out_json.parent
    cmd = ["docker", "run", "--rm", "--name", f"phscan-{os.getpid()}", "--cpus=1", f"--memory={mem_gb}g", f"--memory-swap={mem_gb}g",
           "-e", "OT_ODB=/k/" + odb.name, "-e", "OT_OUT=/o/" + out_json.name, "-e", f"OT_REACH_UM={CBC.REACH_UM_PER_HOP}",
           "-v", f"{odb.parent}:/k:ro", "-v", f"{o}:/o", "-v", f"{HERE.parent}:/s:ro", IMAGE, "bash", "-lc",
           "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -python -exit /s/precheck/placed_hops_or.py > /o/%s.log 2>&1; "
           "rc=$?; chown %d:%d /o/%s /o/%s.log 2>/dev/null; exit $rc" % (out_json.stem, os.getuid(), os.getgid(), out_json.name, out_json.stem)]
    if not docker_ok():                  # 11-19: the systemd --user manager predates the docker group: every timer scan
        import shlex                     # failed with 'permission denied ... docker.sock' (rc 1); sg docker adds it
        cmd = ["sg", "docker", "-c", shlex.join(cmd)]
    if os.path.exists(OT_HEAVY):         # host memory admission (owner r709 rails): queue like any heavy job
        cmd = [OT_HEAVY, "--mem", str(mem_gb), "--tag", f"phscan-{kit_type(kit)}", "--max-wait", "3600", "--"] + cmd
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10800)
    LAST_ERR[0] = "" if r.returncode == 0 else ((r.stderr or "") + (r.stdout or ""))[-400:]
    return r.returncode


SCAN_VERSION = 3
LEG_RULE = "pin-centroid-half-cycle-core-detour-1121"   # summaries of another rule are re-summarised from the stored raw scan


def summarise_placed(kit, ph, reach=CBC.REACH_UM_PER_HOP):
    """legs over reach by class (cbc_rules.classify_leg: core / channel / logic; strap/tie legs excluded); a core leg is
    measured at its detour length around the hard cores (cbc_rules.detour_um, COORD 11-21), not its straight length"""
    legs, by_class = [], collections.Counter()
    half_cycle_count = 0
    for r in ph.get("legs", []):
        half_cycle = len(r) > 7 and r[7]
        limit = min(reach, HALF_UM) if half_cycle else reach
        c = CBC.classify_leg(r[2], r[3], r[5], r[6], ph.get("macros") or [])
        if c == "core":             # COORD 11-21: a core-crossing leg counts at its detour length around the cores
            m = CBC.reach_leg_um(r, ph.get("macros") or [], reach=limit)
            if not m:
                continue
            by_class[c] += 1
            legs.append([round(m[1], 1)] + list(r[1:7]) + [c])
            continue
        if r[0] <= limit:
            continue
        by_class[c] += 1
        if c == "strap":
            continue
        if half_cycle:
            half_cycle_count += 1
            legs.append(r[:7] + ["half_cycle"])
        elif c != "channel" or r[0] > CBC.REACH_BUFFERED_UM:
            legs.append(r[:7] + [c])
    pairs = collections.defaultdict(lambda: [0, 0.0, None])
    for st, acc, a, b, pin, la, lb, c in legs:
        k = (c, reg_class(a), reg_class(b))
        p = pairs[k]
        p[0] += 1
        if st > p[1]:
            p[1], p[2] = st, (a, b, la, lb)
    top = sorted(pairs.items(), key=lambda kv: -kv[1][0])
    taps, cap = taps_of(kit)
    skew = {}
    if taps and ph.get("regs"):
        mem = assign_taps(taps, [tuple(r) for r in ph["regs"]], int(min(cap or CBC.TAP_MAX_SINKS, CBC.TAP_MAX_SINKS)), CBC.TAP_RADIUS_UM)
        skew = {n: (skew_estimate(d), len(d)) for n, d in mem.items() if len(d) >= MIN_TAP_SINKS}
    worst = max((v[0] for v in skew.values()), default=None)
    return dict(scan_version=ph.get("scan_version"), leg_rule=LEG_RULE, legs_over=len(legs), half_cycle_legs=half_cycle_count, by_class=dict(by_class), pairs=[[a, b, n, round(w, 1), ex, c] for (c, a, b), (n, w, ex) in top[:40]],
                skew_worst_ps=worst, taps_over_pass=sorted([n for n, v in skew.items() if v[0] >= CBC.TAP_SKEW_PASS_PS]),
                taps_over_fail=sorted([n for n, v in skew.items() if v[0] >= CBC.TAP_SKEW_FAIL_PS]),
                skew=skew, n_regs=ph.get("n_regs"))


def post(text):
    subprocess.run(["timeout", "600", "ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", "-n", "-o", "ControlPath=none", "intel2",
                    "bash ~/coord/bin/post.sh PRECHECK-1119 '" + text.replace("'", "'\"'\"'") + "'"], capture_output=True, text=True)


def kit_die(kit):
    try:
        return json.loads(Path(kit, "work/budget.json").read_text()).get("die") or "?"
    except (OSError, ValueError):
        return "?"


def scan_kit(kit, do_post=False, mem_gb=14):
    kit = Path(kit)
    STATE.mkdir(parents=True, exist_ok=True)
    tn = kit_type(kit)
    msgs = []
    sf = STATE / f"{kit.name}.fold.json"
    if not sf.exists() and stage_file(kit, "1_2_yosys.v"):
        r = FS.scan(kit / "work")
        sf.write_text(json.dumps(r, indent=1))
        if r.get("folds"):
            msgs.append(f"FOLD {r['lost']} register bits merged by synthesis: " + "; ".join(f"{c} {b} -> {n}" for c, b, n in r["folds"][:4]))
    sp = STATE / f"{kit.name}.placed.json"
    odb = stage_file(kit, "3_place.odb")
    prev = json.loads(sp.read_text()) if sp.exists() else None
    stale = prev is not None and prev.get("scan_version") != SCAN_VERSION
    retry = prev is not None and prev.get("status") != "OK" and int(prev.get("attempts", 1)) < MAX_ATTEMPTS
    raw0 = STATE / f"{kit.name}.placed_raw.json"
    if prev and not stale and prev.get("status") == "OK" and prev.get("leg_rule") != LEG_RULE and raw0.exists():
        try:                             # same scan, the counted-leg rule changed: no new docker run
            ph = json.loads(raw0.read_text())
            if ph.get("scan_version") != SCAN_VERSION:
                raise ValueError("cached scan has an older geometry method")
            s = summarise_placed(kit, ph)
            s.update(rc=0, status="OK", attempts=prev.get("attempts", 1))
            sp.write_text(json.dumps(s, indent=1))
            prev = s
        except (OSError, ValueError):
            pass
    if odb and (prev is None or stale or retry):
        raw = STATE / f"{kit.name}.placed_raw.json"
        rc = run_placed(kit, odb, raw, mem_gb)
        attempts = 1 if stale else int((prev or {}).get("attempts", 0)) + 1
        ph = json.loads(raw.read_text()) if rc == 0 and raw.exists() else {}
        if ph.get("scan_version") == SCAN_VERSION:
            s = summarise_placed(kit, ph)
            s.update(rc=0, status="OK", attempts=attempts)
            sp.write_text(json.dumps(s, indent=1))
            if s["legs_over"]:
                bc = s["by_class"]
                msgs.append(f"PLACED {s['legs_over']} legs over reach (full cycle {CBC.REACH_UM_PER_HOP:.0f} um, channel {CBC.REACH_BUFFERED_UM:.0f} um, half cycle {HALF_UM:.0f} um); over the reach by class: core {bc.get('core', 0)} (not counted), "
                            f"channel {bc.get('channel', 0)}, logic {bc.get('logic', 0)}, strap/tie {bc.get('strap', 0)} (not counted): "
                            + "; ".join(f"[{c}] {a} -> {b} x{n} (max {w} um)" for a, b, n, w, _ex, c in s["pairs"][:4]))
        else:
            err = "no current-version placed scan output" if rc == 0 else ""
            log = raw.parent / f"{raw.stem}.log"
            if log.exists():
                err = log.read_text(errors="replace")[-300:]
            sp.write_text(json.dumps(dict(scan_version=SCAN_VERSION, rc=rc, status="FAILED", attempts=attempts, err=(LAST_ERR[0] or err)[-400:]), indent=1))
            msgs.append(f"PLACED scan FAILED (rc {rc}, attempt {attempts}/{MAX_ATTEMPTS}): {(LAST_ERR[0] or err)[-160:]}")
            # the placement-geometry skew estimate is NOT posted: fitted 11-19 on 14 kits / 413 taps against the measured
            # OT_TAP_INSERTION skew_ps, R2 <= 0.07 and 2-3 of 14 kits in the right 60 / 100 ps band (leaf median 121 ps vs
            # col 37-52 ps at the same distance spread).  The measured CTS number (scan "cts" below) is posted instead.
    sc = STATE / f"{kit.name}.cts.json"
    cts = sorted(Path(kit, "work/run/logs").glob("*/*/base/4_1_cts.log"))
    if not sc.exists() and cts:
        taps = {}
        for m in TAPLINE.finditer(cts[0].read_text(errors="replace")):
            taps[m.group(1)] = (int(m.group(2)), float(m.group(4)))
        big = {t: v for t, v in taps.items() if v[0] >= 100}
        if big:
            worst = max(big.items(), key=lambda kv: kv[1][1])
            over = sorted(t for t, v in big.items() if v[1] >= CBC.TAP_SKEW_FAIL_PS)
            sc.write_text(json.dumps(dict(worst_tap=worst[0], worst_ps=worst[1][1], taps=len(big), over_fail=over,
                                          over_pass=sorted(t for t, v in big.items() if v[1] >= CBC.TAP_SKEW_PASS_PS)), indent=1))
            if worst[1][1] >= CBC.TAP_SKEW_PASS_PS:
                msgs.append(f"CTS IN-TAP SKEW worst {worst[0]} {worst[1][1]:.0f} ps; {len(over)} of {len(big)} taps >= "
                            f"{CBC.TAP_SKEW_FAIL_PS:.0f} ps (< 60 ps: 58 of 111 kits closed; >= 100 ps: 0 of 23)")
    s7 = STATE / f"{kit.name}.r7.json"
    if not s7.exists() and cts:
        r7 = r7_scan(kit, cts[0])
        if r7["stb"] != "pending" and r7["guard"] != "pending":
            s7.write_text(json.dumps(r7, indent=1))
        bad = [k for k in ("stb", "guard") if r7[k] in ("OFF", "MISSING")]
        if bad:
            msgs.append("R7 CBC kit rule not live: " + "; ".join(f"{k} {r7[k]} ({r7[k + '_why']})" for k in bad))
    if msgs:
        print(f"KIT-SCAN {tn} ({kit.name}): " + " | ".join(msgs))
    if sf.exists() or sp.exists() or sc.exists():
        f = json.loads(sf.read_text()) if sf.exists() else {}
        p = json.loads(sp.read_text()) if sp.exists() else {}
        c = json.loads(sc.read_text()) if sc.exists() else {}
        return [dict(die=kit_die(kit), type=tn, kit=kit.name, fold=f.get("lost", 0), legs=p.get("legs_over"),
                     placed_status=p.get("status") or ("OK" if p.get("rc") == 0 else ("FAILED" if p else None)),
                     by_class=p.get("by_class") or {},
                     worst_pair=(p.get("pairs") or [[None, None, 0, 0]])[0][:4], skew=c.get("worst_ps"),
                     skew60=len(c.get("over_pass") or []), skew100=len(c.get("over_fail") or []))] if msgs else []
    return []


GUARD_OFF = re.compile(r"OT_PREGRT_FF_HOLD cross-tap guard not applied \(([^)]*)\)")
GUARD_ON = re.compile(r"OT_PREGRT_FF_HOLD pass xt\b")


def r7_scan(kit, cts_log):
    """CBC rule 7 (CBC-ALL-0200): is the kit-side clock rule LIVE in this kit?  stb = CTS subtree balance before the tap
    pad (main 7109ee911e: 'OT_STB done' in 4_1_cts.log; OT_CTS_STB=0 or tools older -> OFF / MISSING); guard = the
    pre-GRT cross-tap hold guard (main 7755352068: 'pass xt' in pregrt_ff_hold.log; 'cross-tap guard not applied' -> OFF).
    -> {stb, stb_why, guard, guard_why}; 'pending' while the stage has not run."""
    kit = Path(kit)
    out = {}
    txt = Path(cts_log).read_text(errors="replace")
    cfg = (kit / "work" / "config.mk")
    cfg_t = cfg.read_text(errors="replace") if cfg.exists() else ""
    if "OT_STB done" in txt:
        out.update(stb="ON", stb_why="OT_STB done in 4_1_cts.log")
    elif re.search(r"OT_CTS_STB\s*\??=\s*0\b", cfg_t):
        out.update(stb="OFF", stb_why="OT_CTS_STB=0 in config.mk")
    elif "OT_TAP_INSERTION" in txt or "cts_post" in txt:
        out.update(stb="MISSING", stb_why="CTS ran without subtree_balance (kit tools older than 7109ee911e)")
    else:
        out.update(stb="pending", stb_why="CTS not finished")
    logs = [q for q in (kit / "work" / "pregrt_ff_hold.log", kit / "pregrt_ff_hold.log") if q.exists()]
    g = logs[0].read_text(errors="replace") if logs else ""
    m = GUARD_OFF.search(g)
    if GUARD_ON.search(g):
        out.update(guard="ON", guard_why="pass xt in pregrt_ff_hold.log")
    elif m:
        out.update(guard="OFF", guard_why=m.group(1)[:80] + ("; kit tools older than 7755352068" if "no tap window" in m.group(1) else ""))
    elif g:
        out.update(guard="n/a", guard_why="no cross-tap pass line (no tap windows / single tap)")
    else:
        out.update(guard="pending", guard_why="pre-GRT hold not run")
    return out


PENDING = STATE / "pending.jsonl"
LAST = STATE / "last_post"


def hourly_digest(rows, now=None):
    """one short line per die from the rows scanned since the last post"""
    by = collections.defaultdict(list)
    for r in rows:
        by[r["die"]].append(r)
    out = []
    for die, rs in sorted(by.items()):
        fold = [r for r in rs if r.get("fold")]
        ok = [r for r in rs if r.get("placed_status") == "OK"]
        failed = [r for r in rs if r.get("placed_status") == "FAILED"]
        legs = [r for r in ok if r.get("legs")]
        sk = [r for r in rs if (r.get("skew100") or 0) > 0]
        w = max(legs, key=lambda r: r["legs"], default=None)
        out.append(f"{die}: {len(rs)} kits; FOLD {len(fold)}" + (f" ({', '.join(sorted({r['type'] for r in fold})[:3])})" if fold else "")
                   + f"; placed scans OK {len(ok)}, FAILED {len(failed)}"
                   + f"; legs>405 in {len(legs)} of {len(ok)}" + (f" (worst {w['type']} {w['legs']}: {w['worst_pair'][0]} -> {w['worst_pair'][1]} "
                                                     f"{w['worst_pair'][3]} um)" if w else "")
                   + f"; tap skew>=100 ps in {len(sk)}")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--kit", default="")
    ap.add_argument("--roots", default="")
    ap.add_argument("--max-age-h", type=float, default=12)
    ap.add_argument("--post", action="store_true")
    ap.add_argument("--mem-gb", type=int, default=14)
    a = ap.parse_args(argv)
    kits = [a.kit] if a.kit else []
    now = time.time()
    for root in [r for r in a.roots.split(",") if r]:
        for d in sorted(Path(root).glob("*/work/config.mk")):
            k = d.parent.parent
            if now - k.stat().st_mtime <= a.max_age_h * 3600:
                kits.append(str(k))
    STATE.mkdir(parents=True, exist_ok=True)
    with open(PENDING, "a") as fh:
        for k in kits:
            try:
                for r in scan_kit(k, a.post, a.mem_gb):
                    fh.write(json.dumps(r) + "\n")
            except Exception as e:  # noqa: BLE001 -- an estimator never stops the pass
                print(f"KIT-SCAN {k}: {type(e).__name__}: {e}")
    # COORD 11-19: stay light -- one short post per hour (per die line), from what was scanned since the last one
    last = float(LAST.read_text()) if LAST.exists() else 0.0
    if a.post and time.time() - last >= 3600 and PENDING.exists() and PENDING.stat().st_size:
        import socket
        rows = [json.loads(x) for x in PENDING.read_text().splitlines() if x.strip()]
        post(f"KIT-SCAN hourly [PRECHECK-1119 -> COORD, die owners] {socket.gethostname()}: " + " || ".join(hourly_digest(rows))
             + f". Estimator; detail {STATE}.")
        LAST.write_text(str(time.time()))
        PENDING.write_text("")
    return 0


if __name__ == "__main__":
    sys.exit(main())
