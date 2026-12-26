#!/usr/bin/env python3
"""failfast_rules.py -- progress-based stop rules for a kit's route stages (lane FAILFAST-1, 2026-11-11).

Why: a successful type build takes ~10 h; the 24-49 h tail is a congested build looping (GRT "extra iterations to remove
congestion" 3-15 rounds, GRT-0273 "Disabled NDR"; DRT at pass 27; hold repair that hits the buffer cap and then routes anyway).
The 2-h hung-job watchdog never fires on them because the log keeps growing.  Each rule below stops on PROGRESS, not on
silence.  Pure functions here; `judge` (CLI) is what grt183_make.sh polls every OT_GRT_STALL_POLL seconds inside the kit.
Stdlib only, no repo imports: the file is copied into every kit as /work/failfast_rules.py (core_flow.stage_grt183) and
sent verbatim to a host by tools/autopilot/failfast_scan.py (read-only dry run on live jobs).

Rules (config key, default; env wins over `export KEY = value` in the kit's config.mk; OT_FAILFAST=0 turns all off):
  (a) [GRT overflow / no-progress rule DELETED 11-14, OWNER: delete the conservative limits; GRT is not stopped for overflow or elapsed wall time;
      grt183_make.sh's optional OT_GRT_POST_MAX_S threshold is advisory logging only.]
  (d) NOCONVERGE        OT_FF_NOCONV=1  OT_FF_NOCONV_RESTARTS=2  OT_FF_NOCONV_MIN_GAIN_PCT=20     (MEM-RECLAIM-2200, OWNER 11-20 flat-congestion case)
      GRT restarts its 30-iteration congestion loop (rounds); 28 jobs sat 3-9 rounds, 12-60 h, at flat overflow.  Stop when 2 consecutive
      restarts each lowered the round-best overflow (congestion-N.rpt totals) by less than 20 %.  Measured, not a time or level limit;
      an open round is never judged.  Class line OT_GRT_NOCONVERGE, wave class PLAN design:grt_flat_overflow (no retry).
  (b) DRT_NO_PROGRESS   OT_FF_DRT=1  OT_FF_DRT_ITER=20  OT_FF_DRT_MAX_VIOL=10000  OT_FF_DRT_MIN_DROP_PCT=5  OT_FF_DRT_WINDOW=3
      From completed iteration OT_FF_DRT_ITER: stop when the violation count is above OT_FF_DRT_MAX_VIOL and over the last
      OT_FF_DRT_WINDOW iterations it fell by less than OT_FF_DRT_MIN_DROP_PCT % per iteration (compound: v_last >
      v_before * (1 - pct/100) ** window).
  (c) HOLD_STRUCTURAL   OT_FF_HOLD=1  OT_FF_HOLD_CAPS=0 (COORD 11-11: cap clause OFF by default; N > 0 = stop at N cap hits)
      An OT_HOLD_STALL NEEDS_RTL line, or (only when OT_FF_HOLD_CAPS > 0) hold repair that reports the buffer cap (RSZ-0060)
      OT_FF_HOLD_CAPS times in this run's CTS + GRT logs: the run ends as hold-structural instead of continuing to route.  A kit with
      'export OT_HOLD_STRUCTURAL_ADVISORY = 1' is exempt (owner: advisory kits keep going).
Classes (the first token of the stop line, read by tools/autopilot/autopilot.py):
  OT_DRT_NO_PROGRESS stage=route ...
  OT_HOLD_STRUCTURAL stage=cts|grt failfast ...
"""
import collections
import glob
import json
import os
import re
import sys
import time

DEFAULTS = {
    "OT_FAILFAST": 1,
    "OT_FF_DRT": 1, "OT_FF_DRT_ITER": 20, "OT_FF_DRT_MAX_VIOL": 10000, "OT_FF_DRT_MIN_DROP_PCT": 5, "OT_FF_DRT_WINDOW": 3,
    # FLOW-FIX-2045 (LONG-RUN-0300: KV kv3_io_cor 38 h in detail_route, iteration 51, violations bobbing around 250, no cap): (b2) DRT_STALL, below the 10000-violation floor of (b)
    "OT_FF_DRT_STALL": 1, "OT_FF_DRT_STALL_ITER": 40, "OT_FF_DRT_STALL_WINDOW": 12, "OT_FF_DRT_STALL_MIN_DROP_PCT": 1,
    # PLATEAU-ECO 12-05: a flat route at or under this many violations is NOT stopped (a stop has no 5_2_route.odb: col_h9_r0_p5 pvf731e6ec lost a 2-violation
    # route); the host watchdog ends it early with the database (tools/autopilot/drt_end_early.py) and the ECO-route follows.  0 = stop as before.
    "OT_FF_DRT_KEEP_LOW": 20,
    "OT_FF_HOLD": 1, "OT_FF_HOLD_CAPS": 0,
    # MEM-RECLAIM-2200 (OWNER 11-20, flat-congestion case of the unsignable-job rule): (d) NOCONVERGE, see below
    "OT_FF_NOCONV": 1, "OT_FF_NOCONV_RESTARTS": 2, "OT_FF_NOCONV_MIN_GAIN_PCT": 20,
    # FLOW-FIX-0100 (FABLE-FLOW-2350 f): per-round wall budget (seconds, 0 = off; with 10 iterations a round is ~3 h on S81 leaf / KV hgi at 17-19 min each)
    # and the repair_timing no-progress stop (a pass = OT_FF_RT_ROWS table rows; OT_FF_RT_PASSES consecutive passes with < OT_FF_RT_MIN_GAIN_PCT WNS and TNS gain)
    "OT_GRT_ROUND_WALL_S": 14400,
    # FLOW-GRT-RESID (FABLE-CLOSURE-STRATEGY 11-21): at the GRT round limit a small, concentrated overflow (<= OT_GRT_RESID_MAX, 0 = off, in at most
    # OT_GRT_RESID_BINS 43-um bins by the top-bin share rule) finishes with -allow_congestion and detailed route clears it; a flat DRT of such a kit stops
    # after OT_FF_DRT_RESID_WINDOW iterations (from iteration OT_FF_DRT_RESID_ITER) instead of the 40 / 12 of the general DRT_STALL
    "OT_GRT_RESID_MAX": 500, "OT_GRT_RESID_BINS": 3, "OT_FF_DRT_RESID_ITER": 10, "OT_FF_DRT_RESID_WINDOW": 6,
    # OVERFLOW-STOP (OWNER 12-06 "global route continues despite huge overflow - this should be stopped immediately and start another iteration
    # round"): (e) abort during GRT when the overflow at extra iteration >= OT_GRT_ABORT_ITER is above OT_GRT_ABORT_ITER_OVF, or is still at or
    # above OT_GRT_ABORT_FINAL_OVF and fell less than OT_GRT_ABORT_FALL_PCT over OT_GRT_ABORT_FALL_SPAN iterations; (f) a final GRT overflow
    # >= OT_GRT_ABORT_FINAL_OVF never goes to repair or detailed route, with or without -allow_congestion.  OT_GRT_ABORT = 0 turns all off;
    # a single threshold = 0 turns that test off.  Independent of OT_FAILFAST.
    "OT_GRT_ABORT": 1, "OT_GRT_ABORT_ITER": 10, "OT_GRT_ABORT_ITER_OVF": 20000, "OT_GRT_ABORT_FINAL_OVF": 1000,
    "OT_GRT_ABORT_FALL_SPAN": 5, "OT_GRT_ABORT_FALL_PCT": 20,
    # GRT-FLOW-FIX 12-16 (R80 P2): an iteration stop that would fire AT THE LAST extra iteration (n/N, n = N) waits for GRT to write its final table (GRT-0096 /
    # GRT-9131, the uncapped layer overflow) and is then judged by the final-overflow rule on that total; the wait ends (the iteration stop fires as before)
    # when the log has been silent for OT_GRT_ABORT_LAST_WAIT seconds without the table.  0 = the old immediate stop.
    "OT_GRT_ABORT_LAST_WAIT": 900,
    "OT_FF_RT": 1, "OT_FF_RT_ROWS": 100, "OT_FF_RT_PASSES": 2, "OT_FF_RT_MIN_GAIN_PCT": 5,
}

ITER_RE = re.compile(r"\[INFO GRT-0102\] Start extra iteration (\d+)/(\d+)")
NDR_RE = re.compile(r"\[WARNING GRT-0273\] Disabled NDR")
DRT_START_RE = re.compile(r"\[INFO DRT-0195\] Start (\d+)\w* (?:(stubborn tiles) )?(?:optimization )?iteration")
DRT_VIOL_RE = re.compile(r"\[INFO DRT-0199\]\s+Number of violations = (\d+)")
CAP_RE = re.compile(r"buffer cap .*reached \(RSZ-0060\)|OT_HOLD_STOP cap of \d+ buffers reached|OT_HOLD_GUARD_GRT chunk \d+: .*cap")
STALL_RE = re.compile(r"OT_HOLD_STALL NEEDS_RTL[^\n]*")
CONG_RE = re.compile(r"congestion:(\d+)")
LAYER_RE = re.compile(r"\bon Layer (\S+)")
FINAL_RE = re.compile(r"^(M\d+|V\d+|Total)\s+\d+\s+\d+\s+[\d.]+%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)\s*$")


# S1-RESID-CEILING 12-16: keys the KIT'S OWN config.mk settles, above anything the process environment carries.  Every kit runner passes
# `-e OT_GRT_RESID_MAX="${OT_GRT_RESID_MAX:-${S1:+999}}"` as a generic stage-1 DEFAULT, and the environment used to beat config.mk, so that
# default silently overrode a lane's deliberate per-kit value -- UPWARD.  Measured on the F5 pv4cfde03b config (OT_GRT_ABORT_FINAL_OVF 4000,
# OT_GRT_RESID_MAX 2000): config alone gave 2000, config plus a driver `-e OT_GRT_RESID_MAX=5000` gave 3999.  A lane that sets nothing in
# config.mk is unaffected: QC-PLACE cl622 arm A passed 1999 through the environment with config.mk untouched on purpose, and still does.
CONFIG_WINS = ("OT_GRT_RESID_MAX",)

M11_RESID_BINS = 12     # P10 12-18: the standing ruling's N <= 12 for stack13 M10 / M11 kits (concentration advisory-widened; the total stays hard)


def exception_stack_kit(config_text):
    """True for a stack13 kit (last TECH_LEF is stack13.lef) whose last MAX_ROUTING_LAYER is M10 or M11"""
    t = config_text or ""
    tech = re.findall(r"(?m)^[ \t]*(?:override[ \t]+)?(?:export[ \t]+)?TECH_LEF[ \t]*[:?]?=[ \t]*(\S+)", t)
    lay = re.findall(r"(?m)^[ \t]*(?:override[ \t]+)?(?:export[ \t]+)?MAX_ROUTING_LAYER[ \t]*[:?]?=[ \t]*M(\d+)\b", t)
    return bool(tech and tech[-1].rsplit("/", 1)[-1] == "stack13.lef" and lay and int(lay[-1]) in (10, 11))


def config_values(env=None, config_text=""):
    """DEFAULTS overridden by `export KEY = value` lines of the kit config.mk, then by the environment (except CONFIG_WINS keys, where an
    explicit config.mk line is final and the environment is only a fallback)"""
    env = os.environ if env is None else env
    out = dict(DEFAULTS)
    explicit = set()
    for k in out:
        # a same-line make comment (`export K = 8  # why`) is part of the line, not of the value (P10 12-18: COORD's own
        # `export OT_GRT_RESID_BINS = 8  # COORD 12-18 ...` lines did not match and were silently ignored)
        ms = re.findall(r"(?m)^export %s[ \t]*=[ \t]*(-?\d+)[ \t]*(?:#.*)?$" % re.escape(k), config_text or "")
        v = ms[-1] if ms else None
        if (v is None or k not in CONFIG_WINS) and k in env and re.fullmatch(r"-?\d+", str(env[k]).strip()):
            v = env[k].strip()
        if v is not None:
            out[k] = int(v)
            explicit.add(k)
    # P10 12-18 standing ruling (S81-OVFSTOP-10): a stack13 M10 / M11 kit with a total <= OT_GRT_RESID_MAX (<= 999) is judged on the smallest
    # N <= 12 whose top-N bins hold >= 60 %, i.e. OT_GRT_RESID_BINS = 12 unless the kit or the environment sets it
    if "OT_GRT_RESID_BINS" not in explicit and exception_stack_kit(config_text):
        out["OT_GRT_RESID_BINS"] = M11_RESID_BINS
    # OVERFLOW-STOP: no residual allowance reaches the limit that never routes
    if out["OT_GRT_ABORT"] and out["OT_GRT_ABORT_FINAL_OVF"] > 0:
        out["OT_GRT_RESID_MAX"] = min(out["OT_GRT_RESID_MAX"], out["OT_GRT_ABORT_FINAL_OVF"] - 1)
    return out


def advisory(config_text):
    return bool(re.search(r"(?m)^export OT_HOLD_STRUCTURAL_ADVISORY[ \t]*=[ \t]*1[ \t]*$", config_text or ""))


# ------------------------------------------------------------------------------------------------ log scan (one pass)
def scan_lines(lines):
    """-> dict: iters [(i, n)] of GRT-0102 lines, ndr count, drt [(label, violations)] of completed DRT iterations,
    caps (hold buffer-cap hits), stall (first OT_HOLD_STALL line), final {layer: (H, V, total)} of the last GRT-0096 table"""
    r = {"iters": [], "ndr": 0, "drt": [], "caps": 0, "stall": None, "final": {}}
    open_drt = None
    in_final = False
    for ln in lines:
        if "GRT-0102" in ln:
            m = ITER_RE.search(ln)
            if m:
                r["iters"].append((int(m[1]), int(m[2])))
        elif "GRT-0273" in ln:
            if NDR_RE.search(ln):
                r["ndr"] += 1
        elif "DRT-0195" in ln:
            m = DRT_START_RE.search(ln)
            open_drt = (("S" if m[2] else "") + m[1]) if m else None
        elif "DRT-0199" in ln:
            m = DRT_VIOL_RE.search(ln)
            if m and open_drt is not None:
                r["drt"].append((open_drt, int(m[1])))
                open_drt = None
        elif "RSZ-0060" in ln or "OT_HOLD_STOP cap" in ln or "OT_HOLD_GUARD_GRT chunk" in ln:
            if CAP_RE.search(ln):
                r["caps"] += 1
        elif "OT_HOLD_STALL" in ln:
            m = STALL_RE.search(ln)
            if m and r["stall"] is None:
                r["stall"] = m[0][:300]
        elif "GRT-0096" in ln:
            in_final = True
            r["final"] = {}
        elif in_final:
            m = FINAL_RE.match(ln.strip())
            if m:
                r["final"][m[1]] = (int(m[2]), int(m[3]), int(m[4]))
                if m[1] == "Total":
                    in_final = False
    return r


def iteration_state(iters):
    """[(i, n)] GRT-0102 lines -> (cum, cur, round_len, rounds): total iterations started, index in the current round, length of
    the previous round (its last index), completed rounds.  A new round starts when the index does not increase (OpenROAD
    restarts at 1/N after every GRT-0273 NDR relaxation; DISK-1111: rounds are 15-30 iterations long)."""
    cum, cur, prev_len, rounds = 0, 0, 0, 0
    for i, _n in iters:
        if cur and i <= cur:
            prev_len, rounds = cur, rounds + 1
        cur = i
        cum += 1
    return cum, cur, prev_len, rounds


# ------------------------------------------------------------------------------------------------ (a) GRT
def parse_report(text):
    """congestion-<N>.rpt text -> {total, H, V, layers {name: overflow}}"""
    tot, hv, layers = 0, collections.Counter(), collections.Counter()
    kind = None
    cur = 0
    for ln in text.splitlines():
        if ln.startswith("violation type:"):
            kind = "H" if "Horizontal" in ln else "V" if "Vertical" in ln else "?"
        else:
            m = CONG_RE.search(ln)
            if m:
                cur = int(m[1])
                tot += cur
                hv[kind] += cur
                continue
            m = LAYER_RE.search(ln)
            if m and m[1] != "-":
                layers[m[1]] += cur
                cur = 0
    return {"total": tot, "H": hv["H"], "V": hv["V"], "layers": dict(layers)}


def report_cum(n, cum_now, cur, prev_len, round_len=30):
    """cumulative iteration at which a report of iteration index n was written, seen when the log is at (cum_now, cur)"""
    if cur >= n:
        return cum_now - (cur - n)
    return cum_now - cur - ((prev_len or round_len) - n)


# ------------------------------------------------------------------------------------------------ (b) DRT
def drt_stall(series, c, resid=False):
    """(b2) FLOW-FIX-2045: from completed iteration OT_FF_DRT_STALL_ITER (40), stop when the best violation count of the last OT_FF_DRT_STALL_WINDOW (12) iterations is not lower than the best before
    them by OT_FF_DRT_STALL_MIN_DROP_PCT (1 %): the route is bobbing, not converging, whatever the count.  A count of 0 ends the stage by itself.  -> None or the stop record"""
    if not c["OT_FF_DRT"] or not c.get("OT_FF_DRT_STALL"):
        return None
    it, w, n = c["OT_FF_DRT_STALL_ITER"], c["OT_FF_DRT_STALL_WINDOW"], len(series)
    if resid:      # FLOW-GRT-RESID: a kit that finished GRT with a residual stops on a short flat window
        it, w = c["OT_FF_DRT_RESID_ITER"], c["OT_FF_DRT_RESID_WINDOW"]
    if n < max(it, w + 1):
        return None
    best_before = min(v for _l, v in series[:-w])
    best_win = min(v for _l, v in series[-w:])
    pct = c["OT_FF_DRT_STALL_MIN_DROP_PCT"]
    if best_before <= 0 or best_win <= best_before * (1 - pct / 100.0):
        return None
    return {"rule": "DRT_STALL", "iteration": n, "violations": series[-1][1], "best": best_before, "window": w, "min_drop_pct": pct,
            "tail": [v for _l, v in series[-w:]], "resid": bool(resid)}


def drt_decide(series, c, resid=False):
    """series [(label, violations)] of completed iterations -> None or the stop record (resid: the GRT finished with the FLOW-GRT-RESID residual)"""
    if not c["OT_FF_DRT"]:
        return None
    d = _drt_floor(series, c)
    if d:
        return d
    d = drt_stall(series, c, resid)
    return None if d and d["violations"] <= c.get("OT_FF_DRT_KEEP_LOW", 0) else d


def _drt_floor(series, c):
    w = c["OT_FF_DRT_WINDOW"]
    if len(series) < max(c["OT_FF_DRT_ITER"], w + 1):
        return None
    last, before = series[-1][1], series[-1 - w][1]
    if last <= c["OT_FF_DRT_MAX_VIOL"] or before <= 0:
        return None
    if last <= before * (1 - c["OT_FF_DRT_MIN_DROP_PCT"] / 100.0) ** w:
        return None
    return {"rule": "DRT_NO_PROGRESS", "iteration": len(series), "violations": last, "before": before, "window": w,
            "fall_pct": round(100.0 * (before - last) / before, 1), "max": c["OT_FF_DRT_MAX_VIOL"],
            "min_drop_pct": c["OT_FF_DRT_MIN_DROP_PCT"], "tail": [v for _l, v in series[-(w + 1):]]}


def drt_line(d, stamp=True):
    if d.get("rule") == "DRT_STALL":
        return ("OT_DRT_NO_PROGRESS stage=route class=DRT_STALL: iteration %d has %d violations and none of the last %d iterations beat the earlier best %d by %g%%: %s; stopping the stage (%s)%s"
                % (d["iteration"], d["violations"], d["window"], d["best"], d["min_drop_pct"], " ".join(str(v) for v in d["tail"]),
                   "FLOW-GRT-RESID: GRT finished with a residual and detailed route stayed flat" if d.get("resid") else "FLOW-FIX-2045",
                   time.strftime(" %Y-%m-%d %H:%M:%S", time.gmtime()) if stamp else ""))
    return ("OT_DRT_NO_PROGRESS stage=route class=DRT_NO_PROGRESS: iteration %d has %d violations > %d and the last %d iterations fell "
            "%.1f%% in all (< %g%% per iteration): %s; stopping the stage (FAILFAST-1)%s"
            % (d["iteration"], d["violations"], d["max"], d["window"], d["fall_pct"], d["min_drop_pct"],
               " -> ".join(str(v) for v in d["tail"]), time.strftime(" %Y-%m-%d %H:%M:%S", time.gmtime()) if stamp else ""))


# ------------------------------------------------------------------------------------------------ (d) GRT restarts without gain
def congestion_rounds(hist):
    """[[idx, mtime, total], ...] (the congestion-<idx>.rpt snapshots this run has written, any order) -> [best total of each round, oldest first].
    A new round starts when the report index does not increase in time order (OpenROAD restarts at extra iteration 1/N; the report files are
    overwritten by index, so only the history kept by judge() shows the earlier rounds)."""
    out, prev = [], None
    for idx, _mt, tot in sorted(hist, key=lambda h: (h[1], h[0])):
        if prev is None or idx <= prev:
            out.append(tot)
        else:
            out[-1] = min(out[-1], tot)
        prev = idx
    return out


def noconverge_decide(hist, c):
    """(d) MEM-RECLAIM-2200 (OWNER 11-20: cancel a job measured unable to route; flat congestion across restarts is measured, not a time limit).
    The restart loop of GRT ('extra iteration' rounds) stops after OT_FF_NOCONV_RESTARTS (2) consecutive restarts that each lowered the best
    overflow of the round by less than OT_FF_NOCONV_MIN_GAIN_PCT (20 %) against the round before.  Needs RESTARTS + 1 completed rounds (the
    open last round is not judged), so a round that is still falling is never cut.  -> None or the stop record"""
    if not c["OT_FF_NOCONV"]:
        return None
    k, pct = c["OT_FF_NOCONV_RESTARTS"], c["OT_FF_NOCONV_MIN_GAIN_PCT"]
    rounds = congestion_rounds(hist)[:-1]            # completed rounds only
    if len(rounds) < k + 1 or rounds[-1] <= 0:
        return None
    tail = rounds[-(k + 1):]
    if all(tail[i] > tail[i - 1] * (1 - pct / 100.0) for i in range(1, len(tail))):
        return {"rule": "NOCONVERGE", "restarts": k, "min_gain_pct": pct, "rounds": len(rounds), "tail": tail}
    return None


def _round_spans(hist):
    """congestion snapshots -> [[best total, first mtime, last mtime], ...] per round, oldest first (same round split as congestion_rounds)"""
    out, prev = [], None
    for idx, mt, tot in sorted(hist, key=lambda h: (h[1], h[0])):
        if prev is None or idx <= prev:
            out.append([tot, mt, mt])
        else:
            out[-1][0] = min(out[-1][0], tot)
            out[-1][2] = mt
        prev = idx
    return out


def round_wall_decide(hist, now, c):
    """FLOW-FIX-0100 (FABLE-FLOW-2350 f): per-round wall budget as NOCONVERGE evidence.  The open round started when the previous round's last
    snapshot was written; when it has run OT_GRT_ROUND_WALL_S (0 = off) and its best overflow so far is not OT_FF_NOCONV_MIN_GAIN_PCT below the
    previous completed round, the round is flat evidence and the stage stops.  A round that is falling fast is never cut.  -> None or the stop record"""
    wall = c.get("OT_GRT_ROUND_WALL_S", 0)
    if not c["OT_FF_NOCONV"] or wall <= 0:
        return None
    sp = _round_spans(hist)
    if len(sp) < 2 or sp[-2][0] <= 0:
        return None
    prev, cur = sp[-2], sp[-1]
    age = now - prev[2]
    pct = c["OT_FF_NOCONV_MIN_GAIN_PCT"]
    if age >= wall and cur[0] > prev[0] * (1 - pct / 100.0):
        return {"rule": "NOCONVERGE", "kind": "round_wall", "wall_s": wall, "age_s": int(age), "min_gain_pct": pct, "tail": [prev[0], cur[0]]}
    return None


RT_HEAD_RE = re.compile(r"^\s*Iter\s*\|\s*Removed\s*\|")
RT_ROW_RE = re.compile(r"^\s*(\d+)\*?\s*\|(?:[^|]*\|){6}\s*(-?[\d.]+)\s*\|\s*(-?[\d.]+)\s*\|\s*(-?[\d.]+)\s*\|\s*(\d+)\s*\|")


def rt_rows(lines):
    """repair_timing setup table rows of the LAST table in a log -> [(wns, tns, viol)]  (columns Iter|Removed|Resized|Inserted|Cloned|Pin|Area|WNS|StTNS|EnTNS|Viol|Worst)"""
    rows = []
    for ln in lines:
        if RT_HEAD_RE.match(ln):
            rows = []
            continue
        m = RT_ROW_RE.match(ln)
        if m:
            rows.append((float(m[2]), float(m[3]), int(m[5])))
    return rows


def _gain_pct(old, new):
    """improvement of a slack-like value (higher = better) in percent of |old|; 0 when old is already >= 0"""
    if old >= 0:
        return 0.0
    return 100.0 * (new - old) / abs(old)


def rt_decide(rows, c):
    """FLOW-FIX-0100 (FABLE-FLOW-2350 f): repair_timing no-progress stop.  Rows are cut into passes of OT_FF_RT_ROWS rows; a pass gains when its best WNS or
    best TNS is >= OT_FF_RT_MIN_GAIN_PCT better than the best before it.  OT_FF_RT_PASSES (2) consecutive passes without a gain after the first
    (baseline) pass stop the stage.  A met endpoint (WNS and TNS >= 0) never stops.  -> None or the stop record"""
    if not c["OT_FF_RT"]:
        return None
    n, k, pct = max(1, c["OT_FF_RT_ROWS"]), c["OT_FF_RT_PASSES"], c["OT_FF_RT_MIN_GAIN_PCT"]
    blocks = [rows[i:i + n] for i in range(0, len(rows) - len(rows) % n, n)]
    if len(blocks) < k + 1:
        return None
    bw, bt = max(r[0] for r in blocks[0]), max(r[1] for r in blocks[0])
    flat, last = 0, None
    for b in blocks[1:]:
        w, t = max(r[0] for r in b), max(r[1] for r in b)
        gw, gt = _gain_pct(bw, w), _gain_pct(bt, t)
        flat = 0 if (gw >= pct or gt >= pct) else flat + 1
        last = {"wns": w, "tns": t, "viol": min(r[2] for r in b)}
        bw, bt = max(bw, w), max(bt, t)
    if flat >= k and (bw < 0 or bt < 0):
        return {"rule": "NOCONVERGE", "kind": "repair_timing", "passes": k, "rows_per_pass": n, "min_gain_pct": pct,
                "wns": bw, "tns": bt, "viol": last["viol"] if last else None}
    return None


def noconverge_line(d, stamp=True):
    stp = time.strftime(" %Y-%m-%d %H:%M:%S", time.gmtime()) if stamp else ""
    if d.get("kind") == "round_wall":
        return ("OT_GRT_NOCONVERGE stage=grt class=GRT_NOCONVERGE: GRT round wall budget %d s exceeded (open round %d s old) with round-best overflow %s "
                "(< %g%% gain); stopping the stage (FLOW-FIX-0100, design:grt_flat_overflow)%s"
                % (d["wall_s"], d["age_s"], " -> ".join(str(v) for v in d["tail"]), d["min_gain_pct"], stp))
    if d.get("kind") == "repair_timing":
        return ("OT_GRT_NOCONVERGE stage=grt class=GRT_NOCONVERGE: repair_timing no progress, %d consecutive passes of %d rows gained less than %g%% "
                "WNS/TNS (best WNS %s TNS %s, %s violating endpoints); stopping the stage (FLOW-FIX-0100, design:grt_flat_overflow)%s"
                % (d["passes"], d["rows_per_pass"], d["min_gain_pct"], d["wns"], d["tns"], d["viol"], stp))
    return ("OT_GRT_NOCONVERGE stage=grt class=GRT_NOCONVERGE: %d consecutive GRT restarts each gained less than %g%% of the round-best overflow "
            "(best per round %s, %d completed rounds); stopping the stage (MEM-RECLAIM-2200, design:grt_flat_overflow)%s"
            % (d["restarts"], d["min_gain_pct"], " -> ".join(str(v) for v in d["tail"]), d["rounds"], stp))


def _noconv_history(rp, t0, state_path, settle_s):
    """the persisted congestion snapshots of this run plus the new settled ones -> list; written back to state_path"""
    st = {}
    if state_path:
        try:
            st = json.load(open(state_path))
        except (OSError, ValueError):
            st = {}
    seen = {(h[0], h[1]) for h in st.get("cong", [])}
    for n, mt, p in reports_now(rp, t0, settle_s):
        if (n, mt) not in seen:
            try:
                st.setdefault("cong", []).append([n, mt, parse_report(open(p, errors="replace").read())["total"]])
            except OSError:
                continue
    if state_path and st.get("cong"):
        try:
            with open(state_path + ".tmp", "w") as f:
                json.dump(st, f)
            os.replace(state_path + ".tmp", state_path)
        except OSError:
            pass
    return st.get("cong", [])


# ------------------------------------------------------------------------------------------------ FLOW-GRT-RESID
BBOX_RE = re.compile(r"bbox\s*=\s*\(\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\)\s*-\s*\(\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\)")


def report_bins(text, bin_um=43.0):
    """congestion-<N>.rpt text -> {(bx, by): overflow} per 43-um bin of the violation bbox centre"""
    out, cur = collections.Counter(), 0
    for ln in text.splitlines():
        m = CONG_RE.search(ln)
        if m:
            cur = int(m[1])
            continue
        m = BBOX_RE.search(ln)
        if m and cur:
            x, y = (float(m[1]) + float(m[3])) / 2, (float(m[2]) + float(m[4])) / 2
            out[(int(x // bin_um), int(y // bin_um))] += cur
            cur = 0
    return out


def resid_decide(text, c):
    """FLOW-GRT-RESID: the congestion report of the last round at the cap -> None or {total, bins, top_share}.  Total overflow <= OT_GRT_RESID_MAX
    (0 = off) and concentrated: the overflow lies in at most OT_GRT_RESID_BINS 43-um bins, or the top OT_GRT_RESID_BINS bins hold >= 60 % of it."""
    return resid_judge(text, c)[0]


def resid_judge(text, c):
    """resid_decide with the reason: -> (decision or None, why).  P10 12-18: a refusal names the test that failed, never only the total
    (a 968 total that failed the CONCENTRATION test was reported as 'above the residual rule').  Two tests: TOTAL (<= OT_GRT_RESID_MAX, hard)
    and CONCENTRATION (<= OT_GRT_RESID_BINS bins, or the top OT_GRT_RESID_BINS bins hold >= 60 %)."""
    mx = c.get("OT_GRT_RESID_MAX", 0)
    k = max(1, c.get("OT_GRT_RESID_BINS", 3))
    if mx <= 0:
        return None, "the residual rule is off (OT_GRT_RESID_MAX=%d)" % mx
    total = parse_report(text)["total"]
    if total <= 0:
        return None, "no overflow total in the report"
    if total > mx:
        capped = any(n >= REPORT_DIR_MARKER_CAP for n in cong_markers(text)[3].values())
        return None, ("FAILED the TOTAL test: total overflow %d%s > %d (OT_GRT_RESID_MAX, at most OT_GRT_ABORT_FINAL_OVF-1)"
                      % (total, " (capped report: a lower bound)" if capped else "", mx))
    bins = report_bins(text)
    if not bins:
        return None, "total %d passes the TOTAL test but the report has no bbox markers: the CONCENTRATION test cannot run" % total
    ranked = [v for _b, v in bins.most_common()]
    all_ = float(sum(ranked))
    top = sum(ranked[:k])
    share = top / all_
    if len(bins) > k and share < 0.6:
        return None, ("total %d <= %d passes the TOTAL test; FAILED the CONCENTRATION test: %d bins of 43 um, top-%d share %.1f%% < 60%% "
                      "(OT_GRT_RESID_BINS=%d)" % (total, mx, len(bins), k, 100 * share, k))
    need = next((n for n in range(1, len(ranked) + 1) if n >= len(ranked) or sum(ranked[:n]) / all_ >= 0.6), len(ranked))
    return {"total": total, "bins": len(bins), "top_share": round(share, 2), "max": mx, "k": k, "need": need}, ""


def resid_line(d, stamp=True):
    k = d.get("k", 3)
    extra = "; smallest N=%d" % d["need"] if k != 3 and "need" in d else ""
    return ("OT_GRT_RESID stage=grt class=GRT_RESID: round limit with total overflow %d <= %d in %d bins (top-%d share %.0f%%%s); finishing GRT with -allow_congestion, "
            "repair and detailed route continue (FLOW-GRT-RESID)%s"
            % (d["total"], d["max"], d["bins"], k, 100 * d["top_share"], extra, time.strftime(" %Y-%m-%d %H:%M:%S", time.gmtime()) if stamp else ""))


def resid_work(work, t0=0.0, env=None):
    """kit work dir -> (decision or None) from the newest congestion report this run wrote"""
    config_text = ""
    try:
        config_text = open(os.path.join(work, "config.mk"), errors="replace").read()
    except OSError:
        pass
    c = config_values(env, config_text)
    _lg, rp = _dirs(work)
    reps = reports_now(rp, t0, -10 ** 9)      # the stage has ended: no settle wait
    if not reps:
        return None
    try:
        return resid_decide(open(reps[-1][2], errors="replace").read(), c)
    except OSError:
        return None


def single_pass_gate(work, t0=0.0, env=None):
    """BLK-S81-GRTOVF 11-29 (OT_GRT_RESID_SINGLE): the first full route already ran with -allow_congestion; judge it right there instead
    of failing it and routing again (about 5 h per S81 col kit).  -> ("clean", None) no congestion in this run's GRT log, ("accept", d) the
    FLOW-GRT-RESID rule holds on the final report, ("refuse", total or None) otherwise."""
    verdict, d, _why = single_pass_verdict(work, t0, env)
    return verdict, d


def single_pass_verdict(work, t0=0.0, env=None):
    """single_pass_gate with the reason: -> (verdict, d, why); on "refuse" d is the total (or None) and why names the failing test (P10 12-18)"""
    config_text = ""
    try:
        config_text = open(os.path.join(work, "config.mk"), errors="replace").read()
    except OSError:
        pass
    c = config_values(env, config_text)
    lg, rp = _dirs(work)
    log = os.path.join(lg or "/nonexistent", "5_1_grt.tmp.log")
    with open(log, errors="replace") as f:                       # missing log: raise, the Tcl caller fails the stage
        if not any("GRT-0115]" in ln for ln in f):
            return "clean", None, ""
    final = os.path.join(rp or "/nonexistent", "congestion.rpt")
    reps = _fresh([final], t0) or [p for _n, _m, p in reports_now(rp, t0, -10 ** 9)][-1:]
    if not reps:
        return "refuse", None, "no congestion report of this run"
    text = open(reps[0], errors="replace").read()
    d, why = resid_judge(text, c)
    return ("accept", d, "") if d else ("refuse", parse_report(text)["total"], why)


def resid_marker(work):
    """True when this kit finished GRT in residual mode (grt183_make.sh wrote 5_1_grt.resid_allow.json)"""
    return bool(glob.glob(os.path.join(work, "run", "results", "asap7", "*", "base", "5_1_grt.resid_allow.json")))


# ------------------------------------------------------------------------------------------------ OVERFLOW-STOP (e) (f)
OVF_ITER_RE = re.compile(r"OT congestion iteration (\d+)/(\d+): 2D overflow (\d+)")     # patch 71 (ot5 / ot6 images)
OVF_TOTAL_RE = re.compile(r"^Total\s+\d+\s+\d+\s+[\d.]+%\s+\d+\s*/\s*\d+\s*/\s*(\d+)\s*$")   # GRT-0096 table
NET_RE = re.compile(r"net:(\S+)")
REPORT_MARKER_CAP = 20000      # FastRoute writes at most this many markers: a full report is a lower bound
# ...and it truncates PER DIRECTION, at REPORT_DIR_MARKER_CAP each, so a report may be truncated well below REPORT_MARKER_CAP combined
# (EXTRACTED 12-16, svc_hi_dsdv_svc_rs__t3 congestion-10.rpt: H 10000 records / V 3003, 13003 combined, H at the cap; its congestion-5.rpt
# is 10000 / 10000).  Testing only the combined count published shares of a truncated report as if they were shares.
REPORT_DIR_MARKER_CAP = 10000
NEXT_NAME = "NEXT_ITERATION.json"


# FLOW-CLKGRT clock-first GRT (tools/die_plan/grt_clock_first.tcl) runs the first full global_route as two routes in one log: a CLOCK-ONLY
# pass (its own congestion iterations and final table), then the signal pass.  The clock pass is short-lived and resolves its own transient
# edge overflow (KV-OVF 12-16, kv3_pc_v1__cl7f648944__r8f64f1de3: 14 single-NDR-clock edges, 2D overflow 4158 at iteration 10, NOT_FALLING
# stop; the pass itself ended with layer overflow 0 and both resumed arms reached signal final 174 / 535).  So the iteration rules (ITER_OVERFLOW,
# NOT_FALLING) never read clock-pass points; the clock pass is judged only on its own final table (FINAL_OVERFLOW).  The window is from the
# 'installed' line (printed when grt_pre.tcl sources the hook) to the clock pass's final table or the 'phase 1:' line, whichever comes first.
# Trade-off: a clock pass is not stopped early, it runs its own congestion iterations (GLOBAL_ROUTE_ARGS -congestion_iterations, 10 by
# default) and is then judged on its final table.  While that window is open the congestion-<N>.rpt fallback is not read either.  A stop on
# the clock pass's final table is located from its own report (<report>_clock_first.rpt), never from a signal-pass report.
GCF_INSTALLED = "OT_GRT_CLOCK_FIRST installed"
GCF_SIGNAL = "OT_GRT_CLOCK_FIRST phase 1:"


def ovf_scan(lines, detail=False):
    """-> (points [(iteration, overflow)] of the routing pass still running after the last table, total of the last table or None);
    detail=True adds two items: True when that last table closed the clock-only pass of clock-first GRT, True when the log ends inside
    the clock-only pass.  Clock-only pass points are never returned (they are not the signal route)."""
    pts, final, final_clock, clock = [], None, False, False
    for ln in lines:
        if "OT congestion iteration" in ln:
            m = OVF_ITER_RE.search(ln)
            if m and not clock:
                n = int(m[1])
                if pts and n <= pts[-1][0]:
                    pts = []
                pts.append((n, int(m[3])))
        elif ln.startswith("Total"):
            m = OVF_TOTAL_RE.match(ln.rstrip("\n"))
            if m:
                final, pts = int(m[1]), []      # the table ends the pass: its total is the verdict, the loop points are spent
                final_clock, clock = clock, False
        elif ln.lstrip().startswith(GCF_INSTALLED):
            clock, pts = True, []
        elif ln.lstrip().startswith(GCF_SIGNAL):
            clock, pts = False, []
    return (pts, final, final_clock, clock) if detail else (pts, final)


LAST_ITER_RE = re.compile(r"OT congestion iteration (\d+)/(\d+)")


def ovf_last_iteration(lines):
    """-> True when the last congestion iteration line of the pass still running (after the last table) is the LAST extra iteration of its loop (n >= N)"""
    last = None
    for ln in lines:
        if "OT congestion iteration" in ln:
            m = LAST_ITER_RE.search(ln)
            if m:
                last = (int(m[1]), int(m[2]))
        elif ln.startswith("Total") and OVF_TOTAL_RE.match(ln.rstrip("\n")):
            last = None
    return bool(last) and last[0] >= last[1]


def ovf_defer_last(d, lines, c, idle_s):
    """True when an iteration decision d fires at the last extra iteration and the final table is still to come: the stop waits for it (the final-overflow rule then
    decides on the uncapped total).  idle_s = seconds since the log was last written; a log silent longer than OT_GRT_ABORT_LAST_WAIT stops as before"""
    wait = c.get("OT_GRT_ABORT_LAST_WAIT", 0)
    return bool(d) and d["rule"] in ("ITER_OVERFLOW", "NOT_FALLING") and idle_s < wait and ovf_last_iteration(lines)


def ovf_iter_decide(pts, c):
    """(e) points [(iteration, overflow)] -> None or {rule, iteration, overflow, why}"""
    if not c["OT_GRT_ABORT"] or c["OT_GRT_ABORT_ITER"] <= 0 or not pts:
        return None
    n, v = pts[-1]
    if n < c["OT_GRT_ABORT_ITER"]:
        return None
    mx = c["OT_GRT_ABORT_ITER_OVF"]
    if mx > 0 and v > mx:
        return {"rule": "ITER_OVERFLOW", "iteration": n, "overflow": v,
                "why": "overflow %d at iteration %d > %d (from iteration %d)" % (v, n, mx, c["OT_GRT_ABORT_ITER"])}
    span, pct, floor = c["OT_GRT_ABORT_FALL_SPAN"], c["OT_GRT_ABORT_FALL_PCT"], c["OT_GRT_ABORT_FINAL_OVF"]
    old = [(i, o) for i, o in pts if i <= n - span]
    if span > 0 and pct > 0 and floor > 0 and v >= floor and old and v > old[-1][1] * (100 - pct) / 100.0:
        return {"rule": "NOT_FALLING", "iteration": n, "overflow": v,
                "why": "overflow %d at iteration %d against %d at iteration %d: fell less than %d%%, not heading to zero" % (v, n, old[-1][1], old[-1][0], pct)}
    return None


def ovf_final_decide(total, c):
    """(f) final GRT overflow -> None or a decision"""
    mx = c["OT_GRT_ABORT_FINAL_OVF"]
    if not c["OT_GRT_ABORT"] or mx <= 0 or total is None or total < mx:
        return None
    return {"rule": "FINAL_OVERFLOW", "iteration": None, "overflow": total,
            "why": "final global route overflow %d >= %d: no repair or detailed route (-allow_congestion does not override)" % (total, mx)}


def ovf_hotspot(text, bin_um=43.0):
    """congestion report -> None or {box_um, share_pct, nets} of the bin with the most overflow"""
    bins = report_bins(text, bin_um)
    if not bins:
        return None
    (bx, by), top = bins.most_common(1)[0]
    nets, cur = collections.Counter(), []
    for ln in text.splitlines():
        if "srcs:" in ln:
            cur = NET_RE.findall(ln)[:3]
            continue
        m = BBOX_RE.search(ln)
        if m and int((float(m[1]) + float(m[3])) / 2 // bin_um) == bx and int((float(m[2]) + float(m[4])) / 2 // bin_um) == by:
            nets.update(re.sub(r"[\d\\\[\]]+", "#", n)[:60] for n in cur)
    return {"box_um": [bx * bin_um, by * bin_um, (bx + 1) * bin_um, (by + 1) * bin_um],
            "share_pct": int(100 * top / sum(bins.values())), "nets": [n for n, _k in nets.most_common(3)]}


def _grt_reports(rp, t0):
    """this run's congestion reports of the main route (final and per-iteration), oldest first"""
    ps = glob.glob(os.path.join(rp or "/nonexistent", "congestion.rpt")) + glob.glob(os.path.join(rp or "/nonexistent", "congestion-[0-9]*.rpt"))
    return sorted(_fresh(ps, t0), key=os.path.getmtime)


def report_capped(text):
    """True when the congestion report was truncated by FastRoute: the combined count is at REPORT_MARKER_CAP or EITHER direction is at its own REPORT_DIR_MARKER_CAP
    (S81-SVC-OWNER congestion-10_pvso_entry__t2_m11.rpt: 12,071 markers, H 10,000 + V 2,071, truncated far below the combined cap)"""
    return text.count("violation type:") >= REPORT_MARKER_CAP or any(n >= REPORT_DIR_MARKER_CAP for n in cong_markers(text)[3].values())


def ovf_work(work, t0=0.0, c=None, env=None, route=False, settle_s=20, now=None):
    """kit work dir -> decision or None.  route=False: this run's GRT logs (mtime >= t0): iteration rule and final table; stock images print
    no per-iteration line, their congestion-<N>.rpt are read instead.  route=True (before detailed route): the final table of the GRT log that
    made 5_1_grt.odb, whatever its age."""
    if c is None:
        config_text = ""
        try:
            config_text = open(os.path.join(work, "config.mk"), errors="replace").read()
        except OSError:
            pass
        c = config_values(env, config_text)
    if not c["OT_GRT_ABORT"]:
        return None
    lg, rp = _dirs(work)
    if not lg:
        return None
    if route:
        logs = [p for p in (os.path.join(lg, "5_1_grt.tmp.log"), os.path.join(lg, "5_1_grt.log")) if os.path.isfile(p)]
        logs = sorted(logs, key=os.path.getmtime)[-1:]
    else:
        logs = sorted(_fresh(glob.glob(os.path.join(lg, "*grt*.log")), t0), key=os.path.getmtime)
    d, in_clock, wait_final, own = None, False, False, False
    for p in logs:
        lines = list(_read_lines(p))
        # tapbal_grt.tcl estimates RC on the pre-balance clock tree. Its
        # explicitly congestion-tolerant route never supplies the DRT guides.
        # Require both the dedicated log and command, even on a mixed log set.
        if os.path.basename(p) in ("4_2_tapbal_grt.log", "4_2_tapbal_grt.tmp.log") and any(
                line.startswith("OT_TAP_GRT_PRE global_route ") and "-allow_congestion" in line.split() for line in lines):
            continue
        pts, final, final_clock, open_clock = ovf_scan(lines, detail=True)
        in_clock = in_clock or open_clock
        # the router's own count of the signal route: the running pass has it, or its table has just closed it (a clock-only pass does not count)
        own = own or bool(pts) or (final is not None and not final_clock and any(OVF_ITER_RE.search(ln) for ln in lines if "OT congestion iteration" in ln))
        d = ovf_final_decide(final, c)
        if d and final_clock:
            d["pass"] = "clock"
            d["why"] = "clock-only pass of clock-first GRT: " + d["why"]
        if not d and not route:
            d = ovf_iter_decide(pts, c)
            try:
                idle = (time.time() if now is None else now) - os.path.getmtime(p)
            except OSError:
                idle = 1e9
            if ovf_defer_last(d, lines, c, idle):
                d, wait_final = None, True      # GRT is writing its final table: stop on that total, not on the capped iteration count
        if d:
            d["log"] = os.path.basename(p)
            d["overflow_total_source"] = "final GRT table" if d["rule"] == "FINAL_OVERFLOW" else "GRT-9130 iteration line"
            d["overflow_lower_bound"] = False
            break
    # OVF-OWN-NUMBER 12-25 (S81-SLICE core E): the report sum counts differently from the router (37,869 against 16,608 at the same iteration): it only stands in for a route
    # that prints no GRT-9130 line.
    if not d and not route and not in_clock and not wait_final and not own:      # clock-only pass running: its reports are not the signal route
        now = time.time() if now is None else now
        pts, capped = [], False
        for n, _mt, p in reports_now(rp, t0, settle_s, now):
            text = "".join(_read_lines(p))
            tot = parse_report(text)["total"]
            capped = report_capped(text)          # combined cap OR either direction at its own cap (a 12,071-marker report is H-truncated)
            if text.count("violation type:") >= REPORT_MARKER_CAP:
                tot = max(tot, c["OT_GRT_ABORT_ITER_OVF"] + 1)
            if pts and n <= pts[-1][0]:
                pts = []
            pts.append((n, tot))
        d = ovf_iter_decide(pts, c)
        if d:
            d["log"] = "congestion-%d.rpt" % d["iteration"]
            # P8 (R86): this image printed no GRT-9130 line, so `overflow` is the congestion REPORT's sum; a report at its marker cap holds a sample (20,000 markers of
            # 4,289,077 overflow on S81-SVC-OWNER row_t7): its sum is a LOWER BOUND, never the router's total
            d["overflow_total_source"] = "congestion report sum (capped: LOWER BOUND, no GRT-9130 line in this log)" if capped else "congestion report sum"
            d["overflow_lower_bound"] = capped
    if not d:
        return None
    base = os.path.basename(os.path.dirname(lg))
    d["type"] = re.sub(r"^(dp|hc)_", "", base)
    reps = _grt_reports(rp, 0.0 if route else t0)
    if d.get("pass") == "clock":      # the clock pass's own final report; never a signal-pass report
        reps = sorted(_fresh(glob.glob(os.path.join(rp or "/nonexistent", "*_clock_first.rpt")), 0.0 if route else t0), key=os.path.getmtime)
    if d["iteration"] is not None:
        exact = "congestion-%d.rpt" % d["iteration"]
        reps = [p for p in reps if os.path.basename(p) == exact]
    d["report"] = reps[-1] if reps else None
    d["hotspot"] = ovf_hotspot("".join(_read_lines(d["report"]))) if d["report"] else None
    return d


def ovf_record(work, d, c, now=None):
    """write WORK/NEXT_ITERATION.json (picked up by the autopilot / wave and the owning lane)"""
    if "cong" not in d:
        d["cong"] = cong_work(work, d)      # CONG-CLASS: the kind of congestion and its fix (the wave launches the next attempt with gen_env)
    rec = {"schema": "opentallas.next_iteration.v1", "type": d["type"], "work": work, "rule": d["rule"], "overflow": d["overflow"],
           "overflow_total_source": d.get("overflow_total_source"), "overflow_lower_bound": bool(d.get("overflow_lower_bound")),
           "cong_class": d["cong"].get("class"), "fix": d["cong"].get("fix"), "cong": d["cong"],
           "iteration": d["iteration"], "why": d["why"], "log": d.get("log"), "hotspot": d["hotspot"], "pass": d.get("pass", "signal"),
           "kept": "placed / CTS databases under run/results", "action": "widen the floorplan at the hot spot and launch the next iteration; "
           "never relaunch the same inputs", "thresholds": {k: v for k, v in c.items() if k.startswith("OT_GRT_ABORT")},
           "utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(now))}
    try:
        with open(os.path.join(work, NEXT_NAME), "w") as f:
            json.dump(rec, f, indent=1)
            f.write("\n")
    except OSError:
        pass
    return rec


def ovf_line(d, stamp=True):
    h = d.get("hotspot")
    hot = "hot=(%.0f,%.0f)-(%.0f,%.0f)um share=%d%%" % (tuple(h["box_um"]) + (h["share_pct"],)) if h else "hot=unlocated"
    cg = d.get("cong") or {}
    if cg.get("class"):
        if cg.get("total") is not None:
            hot += " cong_total=%d" % int(cg["total"])      # STALE-CLASSIFIER 12-16: readers check the class against the stop overflow
        hot += " cong_class=%s fix=%s" % (cg["class"], cg.get("fix"))
    return ("OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=%s rule=%s overflow=%d %s; %s; NEXT-ITERATION record %s (OVERFLOW-STOP)%s"
            % (d["type"], d["rule"], d["overflow"], hot, d["why"], NEXT_NAME, time.strftime(" %Y-%m-%d %H:%M:%S", time.gmtime()) if stamp else ""))


def ovf_judge(work, t0=0.0, env=None, route=False, settle_s=20, now=None):
    """-> stop line or None; writes the NEXT-ITERATION record when it stops"""
    config_text = ""
    try:
        config_text = open(os.path.join(work, "config.mk"), errors="replace").read()
    except OSError:
        pass
    c = config_values(env, config_text)
    d = ovf_work(work, t0, c, route=route, settle_s=settle_s, now=now)
    if not d:
        return None
    ovf_record(work, d, c)
    return ovf_line(d)


# ------------------------------------------------------------------------------------------------ CONG-CLASS (OWNER 12-06/07)
# "classify every congested block by type and apply the matching fix".  cong_classify() names the KIND of congestion from the kit's own
# files (final GRT layer table, congestion report, review/macros.tsv, macro LEF OBS, io.tcl, pack_check_*.json, config.mk); the class and its
# fix ride in NEXT_ITERATION.json and in the stop line (cong_class= fix=), which the wave reads to launch the next attempt with the matching
# gen env (tools/autopilot/kit_wave.py cong_fix_env).  Measured basis, 12-06 night:
#   OVER-MACRO     wires crossing hard macros that obstruct the lower layers (KV pv pair blocks M1-M5, hg heads leave M8): M9 over the block
#                  (die reservation first; OWNER "1 yes") clears it (svc t4 157035 -> 617, hg x4+M9 4, pv x3y+M9 0); widening alone stalls.
#   LOCAL-DENSITY  packed standard-cell clusters saturate M2-M4, GRT barely sees it (cl19: GRT 1294, DRT 482850): rows x2 -71 %, x and y x2
#                  -80 %, padding worse.  Fix = seat comb / row pitch, lower density.  The packed evidence (pack_check on the placed database,
#                  or detail-route violations far above the global-route overflow) says the cells are too tight, never where the overflow is,
#                  so it is combined with the report shares and not read on its own (CONG-CLASS-PACKED 12-15, cong_classify).
#   CHANNEL        overflow in a gap between macros (or macro and edge): widen that gap (ectlk_q2 +60 um routed).
#   PIN-FACE       overflow in the strip of a pin-bearing die face: spread / re-layer the face pins, lengthen the face.
#   DIE-WIDE       overflow in open area over a quarter of the die or more: grow the outline (S81 lepw x3.16 0; x2+M9 0).
#   OPEN-HOTSPOT   a concentrated spot in open area with no packed-cell evidence: GRT discriminators (spread, widen) before a build.
#   FLOW-SETTING   the route cannot pass by its own settings (DETAILED_ROUTE_END_ITERATION <= 1: 25827 shorts on HEAD East R).
#   UNLOCATED      overflow without a readable report (class by layers only when possible), or a kit whose macros are unknown (macro LEFs,
#                  no review/macros.tsv, placed ODB not readable: reason "macros unknown").
CONG_BIN_UM = 8.0
CONG_CHANNEL_MAX_UM = 120.0
CONG_FACE_UM = 30.0
CONG_FACE_PINS = 32
CONG_DIEWIDE_FRAC = 0.25
CONG_FIX = {
    "OVER-MACRO": {"fix": "m9-grant", "gen_env": {"OT_GEN_M9_GRANT": "1"}, "plan_row": "rows_kv_m9_grant.py / die.layer_budget.type_m9_grant (die PG, clock, reset M9 tracks reserved first)"},
    "LOCAL-DENSITY": {"fix": "spread-rows", "gen_env": {"OT_GPL_SPARSE_UTIL": "0"}, "config": {"PLACE_DENSITY": "0.35", "OT_FF_GRID_STRIDE": "2 (the default since main 47d23a820150)"}},
    "CHANNEL": {"fix": "widen-channel", "gen_env": {}, "plan_row": "cong_rung.py --rung widen (sized from the report) / cong_widen_plan.py"},
    "PIN-FACE": {"fix": "spread-face-pins", "gen_env": {}, "plan_row": "lengthen the face or spread / re-layer its pins"},
    "DIE-WIDE": {"fix": "grow-outline", "gen_env": {}, "plan_row": "outline x4 (radical); M9 grant when the top layer is M8"},
    "OPEN-HOTSPOT": {"fix": "grt-discriminator", "gen_env": {}},
    "FLOW-SETTING": {"fix": "flow-default", "gen_env": {}, "config": {"DETAILED_ROUTE_END_ITERATION": "64"}},
    # asap7 routing directions: M2 M4 M6 M8 horizontal, M3 M5 M7 M9 vertical.  One direction holds >= CONG_AXIS_SHARE of the overflow:
    # V-STARVED gets M9 (a vertical layer: svc t4 M3 / M5 / M7 157035 -> 617 with M9 on the same outline; x4 at M8 left 11021), else width;
    # H-STARVED gets HEIGHT (M9 adds no horizontal track; a block in a long die row grows in height, not width: DIE-SIZE 12-07).
    "V-STARVED": {"fix": "m9-grant", "gen_env": {"OT_GEN_M9_GRANT": "1"}, "plan_row": "type_m9_grant with the die reservation; else widen in x"},
    "H-STARVED": {"fix": "grow-height", "gen_env": {}, "plan_row": "grow the outline in HEIGHT (y) only"},
    "UNLOCATED": {"fix": "none", "gen_env": {}},
    "NOT-CONGESTED": {"fix": "none", "gen_env": {}},
    # CONG-CLASS-MEASURED 12-16.  "I could not measure the congestion", which is NOT "there is no congestion": no overflow total was read,
    # or the total read contradicts this same record's congestion report.  UNLOCATED means the opposite -- a real total with no report to
    # place it in.  Never a reason to treat a unit as clean: the record's own "measured" block says what was and was not read.
    "UNMEASURED": {"fix": "measure", "gen_env": {},
                   "plan_row": "re-read the overflow total: tools/autopilot/reclass_next_iteration.py KIT (current rules); the kit's own "
                               "congestion-N.rpt per-gcell sum is a LOWER BOUND where a direction is at the marker cap"},
    # never given by cong_classify: what a READER of a stop line / NEXT_ITERATION record names a class these rules cannot give (cong_stale)
    "STALE-CLASSIFIER": {"fix": "reclass", "gen_env": {},
                         "plan_row": "tools/autopilot/reclass_next_iteration.py KIT (current rules); the kit's failfast_rules.py copy is older than its stops"},
}
CONG_LOW_TOTAL = 1000          # below this overflow: NOT-CONGESTED / FLOW-SETTING / LOCAL-DENSITY by detail-route evidence only
CONG_LOW_ONLY = ("NOT-CONGESTED",)      # a class cong_classify gives only below CONG_LOW_TOTAL whatever else the kit says
# (FLOW-SETTING is not in it: it also needs DETAILED_ROUTE_END_ITERATION <= 1, a real config defect a reader must keep seeing)
STOP_CONG_RE = re.compile(r"OT_GRT_OVERFLOW_ABORT [^\n]*?\boverflow=(\d+)\b[^\n]*?(?:\bcong_total=(\d+) )?\bcong_class=([A-Z][A-Z-]+)")


def cong_stale(overflow, cls, total=None):
    """STALE-CLASSIFIER 12-16: -> why a recorded class cannot come from these rules for this stop, or None.
    cong_classify takes the stop's own overflow as its total.  A kit copy of this file older than 7b1ac74ebf7 (12-08) read the clock-only
    'Total 0 / 0 / 0' table that ends the log of an ITERATION stop as the total and classed on it: NOT-CONGESTED, or LOCAL-DENSITY when
    pack_check / DRT said packed, for 20k-140k overflow.  Such copies live on in kits bound to a 12-07 rt snapshot (KIT_RT_BIND) or
    relaunched by hand without kit_flow_refresh (S81 dsdv_slice / pvso_entry / rs kits, 12-13..12-16).
    total: the classifier's own total (NEXT_ITERATION.json cong.total, or cong_total= on a stop line from these rules on): a total below
    CONG_LOW_TOTAL for a stop at or above it is stale whatever the class.  Without it only NOT-CONGESTED can be told apart.
    UNMEASURED is exempt: that class IS what these rules give when no total could be read or the total contradicts the report, so a low
    total beside it is the current answer, not a stale copy (CONG-CLASS-MEASURED 12-16)."""
    try:
        ovf = int(overflow)
    except (TypeError, ValueError):
        return None
    if ovf < CONG_LOW_TOTAL or cls == "UNMEASURED":
        return None
    try:
        tot = int(total) if total is not None else None
    except (TypeError, ValueError):
        tot = None
    if tot is not None and tot < CONG_LOW_TOTAL:
        return "%s classed on total %d for a stop at overflow %d (the kit's failfast_rules.py copy predates 7b1ac74ebf7)" % (cls, tot, ovf)
    if cls in CONG_LOW_ONLY:
        return "%s with stop overflow %d: these rules give it only below %d (the kit's failfast_rules.py copy predates 7b1ac74ebf7)" % (
            cls, ovf, CONG_LOW_TOTAL)
    return None


def cong_record_stale(rec):
    """a NEXT_ITERATION.json record -> cong_stale of its stop overflow, class and classifier total"""
    rec = rec or {}
    return cong_stale(rec.get("overflow"), rec.get("cong_class"), (rec.get("cong") or {}).get("total"))


def cong_stale_line(text):
    """-> (class, why stale or None) of the first stop line in text that carries a class, or (None, None)"""
    m = STOP_CONG_RE.search(text or "")
    return (m[3], cong_stale(m[1], m[3], m[2])) if m else (None, None)


CONG_AFTER_M9 = {
    "OVER-MACRO": {"fix": "widen-channel", "gen_env": {},
                   "plan_row": "widen channels at the obstructing macro and move the highest-demand crossings toward them"},
    "V-STARVED": {"fix": "grow-width", "gen_env": {}, "plan_row": "grow the outline in WIDTH (x) only"},
}
CONG_STARVED_FREE = 3          # a macro that leaves at most this many routing layers over itself starves the wires crossing it (pv pair: M6-M8)
CONG_DRT0_MASS = 300000        # iteration-0 violations: the fleet SMELL rule (col_h9_r1 routed to 5 from 165140, cbf_q11 to 0 from 33571)
CONG_DRT_LATE = 10000          # violations still open after CONG_DRT_LATE_ITERS iterations
CONG_DRT_LATE_ITERS = 3
CONG_AXIS_SHARE = 0.85
CONG_DRT_GRT_RATIO = 20        # detail-route violations this many times the global-route overflow: the router's own nets, not capacity


def cong_axis(layers):
    """{M3: ovf} -> ("V" | "H" | None, share of the larger direction)"""
    v = sum(n for k, n in layers.items() if re.fullmatch(r"M\d+", k) and int(k[1:]) % 2 == 1)
    h = sum(n for k, n in layers.items() if re.fullmatch(r"M\d+", k) and int(k[1:]) % 2 == 0)
    if v + h <= 0:
        return None, 0.0
    sh = max(v, h) / float(v + h)
    return (("V" if v >= h else "H") if sh >= CONG_AXIS_SHARE else None), round(sh, 3)
LEF_MACRO_RE = re.compile(r"(?ms)^MACRO\s+(\S+)(.*?)^END\s+\1")


def lef_blocked_layers(text, frac=0.5):
    """macro LEF text -> {master: sorted routing layers whose OBS rects cover >= frac of the macro}"""
    out = {}
    for m in LEF_MACRO_RE.finditer(text):
        body = m[2]
        sz = re.search(r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", body)
        ob = re.search(r"(?ms)^\s*OBS\b(.*?)^\s*END\s*$", body)
        if not sz or not ob:
            out[m[1]] = []
            continue
        area, cov, lay = float(sz[1]) * float(sz[2]), collections.Counter(), None
        for ln in ob[1].splitlines():
            t = ln.split()
            if len(t) >= 2 and t[0] == "LAYER":
                lay = t[1]
            elif len(t) >= 5 and t[0] == "RECT" and lay:
                try:
                    cov[lay] += abs((float(t[3]) - float(t[1])) * (float(t[4]) - float(t[2])))
                except ValueError:
                    pass
        out[m[1]] = sorted((k for k, v in cov.items() if re.fullmatch(r"M\d+", k) and area > 0 and v / area >= frac), key=lambda k: int(k[1:]))
    return out


def cong_markers(text, bin_um=CONG_BIN_UM):
    """congestion report -> ({(bx, by): overflow}, {"H": ovf, "V": ovf}, markers read, {"H": markers, "V": markers})
    The per-direction marker counts are the 4th value because the report truncates PER DIRECTION, not on the combined count
    (REPORT_DIR_MARKER_CAP): svc_hi_dsdv_svc_rs__t3 congestion-10.rpt is 10000 H + 3003 V, H-truncated at 13003 combined."""
    bins, hv, kind, cur, n = collections.Counter(), collections.Counter(), "?", 0, 0
    nhv = collections.Counter()
    for ln in text.splitlines():
        if ln.startswith("violation type:"):
            kind = "H" if "Horizontal" in ln else "V" if "Vertical" in ln else "?"
            continue
        m = CONG_RE.search(ln)
        if m:
            cur = int(m[1])
            continue
        m = BBOX_RE.search(ln)
        if m and cur:
            bins[(int((float(m[1]) + float(m[3])) / 2 // bin_um), int((float(m[2]) + float(m[4])) / 2 // bin_um))] += cur
            hv[kind] += cur
            nhv[kind] += 1
            n += 1
            cur = 0
    return bins, dict(hv), n, dict(nhv)


def _cong_where(x, y, die, macros, pins, idx, cell=100.0):
    """one point -> ("macro", i) | ("channel", gap_um) | ("face", name) | ("open", None)"""
    near = idx.get((int(x // cell), int(y // cell)), ())
    for i in near:
        a = macros[i]
        if a[0] <= x <= a[2] and a[1] <= y <= a[3]:
            return "macro", i
    W, H = die
    lx, rx, by, ty, bounded = 0.0, W, 0.0, H, [False, False]
    for a in macros:
        if a[1] <= y <= a[3]:
            if a[2] <= x and a[2] > lx:
                lx, bounded[0] = a[2], True
            if a[0] >= x and a[0] < rx:
                rx, bounded[0] = a[0], True
        if a[0] <= x <= a[2]:
            if a[3] <= y and a[3] > by:
                by, bounded[1] = a[3], True
            if a[1] >= y and a[1] < ty:
                ty, bounded[1] = a[1], True
    gaps = [g for g, b in ((rx - lx, bounded[0]), (ty - by, bounded[1])) if b]
    if gaps and min(gaps) <= CONG_CHANNEL_MAX_UM:
        return "channel", round(min(gaps), 1)
    for name, d, along in (("W", x, y), ("E", W - x, y), ("S", y, x), ("N", H - y, x)):
        if d <= CONG_FACE_UM:
            k = sum(1 for (f, c) in pins if f == name and abs(c - along) <= 43.0)
            if k >= CONG_FACE_PINS:
                return "face", name
    return "open", None


def cong_classify(f):
    """features -> {"class", "fix", "gen_env", "evidence", "shares", ...}.  f keys (all optional except total): total (final GRT overflow),
    layers {M2: ovf}, hv {H, V}, bins {(bx, by): ovf} on CONG_BIN_UM, markers, capped (report at its marker cap), die (W, H),
    macros [(x0, y0, x1, y1, master)], blocked {master: [layers]}, pins [(face, coordinate)], max_layer "M8", pack {verdict, hot_bins,
    vertical_hot_bins}, drt0 (iteration-0 violations), drt_last / drt_iters (last completed iteration), drt_end_iter, macros_unknown
    (why the kit's macros could not be read: no spatial class, UNLOCATED), markers_hv / capped_hv (markers read and cap state PER
    DIRECTION), total_source (where the total came from).
    "total" absent or None means the classifier never read one: that is UNMEASURED, never NOT-CONGESTED (CONG-CLASS-MEASURED 12-16).
    out["measured"] carries the SIZE of everything examined, on every path, whatever the class."""
    total_read = f.get("total")
    total = int(total_read or 0)
    layers = {k: int(v) for k, v in (f.get("layers") or {}).items() if int(v) > 0}
    hv = f.get("hv") or {}
    pack = f.get("pack") or {}
    drt0 = f.get("drt0")
    top = int((f.get("max_layer") or "M8")[1:])
    ev, out = [], {"schema": "opentallas.cong_class.v1", "total": total}
    if layers:
        ev.append("layers " + " ".join("%s:%d" % kv for kv in sorted(layers.items(), key=lambda kv: int(kv[0][1:]))))
    if hv:
        ev.append("H %d V %d" % (hv.get("H", 0), hv.get("V", 0)))
    packed = pack.get("verdict") == "PACKED"
    out["packed_cells"] = packed       # always present; set again below once the detail / global ratio is known
    if pack:
        ev.append("pack_check %s hot bins %s / %s vertical" % (pack.get("verdict"), pack.get("hot_bins"), pack.get("vertical_hot_bins")))
    if drt0 is not None:
        ev.append("DRT iteration 0 violations %d" % drt0)
    # CONG-CLASS-MEASURED 12-16.  Every record says the SIZE of what the classifier examined, on every path, so that "no congestion" can
    # never be mistaken for "I could not measure congestion" (lanes read fix:none as nothing-to-do; see the UNMEASURED guards below).
    marks = int(f.get("markers") or 0)
    marks_hv = {k: int(v) for k, v in (f.get("markers_hv") or {}).items()}
    cap_hv = {k: bool(v) for k, v in (f.get("capped_hv") or {}).items()}
    binsum = sum(int(v) for v in (f.get("bins") or {}).values())
    report_ovf = sum(int(v) for v in hv.values()) or binsum      # the report's own PER-GCELL sum, not the final GRT table's total
    out["measured"] = {"total_read": total_read, "total_source": f.get("total_source"), "report_file": f.get("report_file"),
                       "report_markers": marks, "report_markers_hv": marks_hv, "report_capped": bool(f.get("capped")),
                       "report_capped_hv": cap_hv, "report_overflow_pergcell": report_ovf,
                       "congested_bins": len(f.get("bins") or {}), "layer_rows": len(layers),
                       "die_known": bool(f.get("die")), "macros_read": len(f.get("macros") or []),
                       "placement_read": False}      # these rules read routing demand, never the placement verdict (auto_geom.json)
    ev.append("examined: overflow total %s%s, %s%d congestion markers (H %d V %d)%s, %d congested gcell bins, %d layer rows, die %s, %d macros"
              % ("NOT READ" if total_read is None else total, "" if not f.get("total_source") else " from %s" % f["total_source"],
                 "a sample of " if any(cap_hv.values()) else "", marks, marks_hv.get("H", 0), marks_hv.get("V", 0),
                 " AT THE PER-DIRECTION MARKER CAP (%s): its SUMS are lower bounds and its SHARES are not bounds at all"
                 % ",".join(k for k in ("H", "V") if cap_hv.get(k)) if any(cap_hv.values()) else "",
                 len(f.get("bins") or {}), len(layers), "read" if f.get("die") else "UNKNOWN", len(f.get("macros") or [])))

    if f.get("total_lower_bound_why"):
        ev.append("the stop overflow %s is a LOWER BOUND, not the router's total (%s): the class and its shares are judged on a sample of markers" % (total, f["total_lower_bound_why"]))

    def done(cls, **kw):
        fx = CONG_FIX[cls]
        if top >= 9 and cls in CONG_AFTER_M9:
            ev.append("routing already reaches M%d; adjust geometry within the existing layer budget" % top)
            fx = CONG_AFTER_M9[cls]
        out.update({"class": cls, "fix": fx["fix"], "gen_env": dict(fx["gen_env"]), "evidence": "; ".join(ev)}, **kw)
        for k in ("config", "plan_row"):
            if fx.get(k):
                out[k] = fx[k]
        return out

    # UNMEASURED guard 1: no overflow total was read at all.  A missing total used to arrive here as int(None or 0) == 0 and leave as
    # NOT-CONGESTED / fix none -- indistinguishable from a kit that really has no congestion.  A check that cannot tell those apart is a
    # failing check, so it fails here instead (fix "measure": re-read the total, tools/autopilot/reclass_next_iteration.py).
    if total_read is None:
        ev.append("no overflow total was read from this kit: neither the stop decision nor a completed final GRT table supplied one, "
                  "so this is NOT a measurement of zero congestion")
        return done("UNMEASURED", why_unmeasured="no total read")
    # UNMEASURED guard 2: the total and this same record's own evidence field disagree.  cong.total 0 was published beside evidence
    # "H 70187 V 69810" on dsdv_slice_kv512_C__t1 (stop overflow 139997, 12-15).  Both numbers may not go on one object: refuse.
    if total < CONG_LOW_TOTAL <= report_ovf:
        ev.append("overflow total %d contradicts this record's own congestion report (%d over %d markers%s): the two cannot both be "
                  "published, so no class is given" % (total, report_ovf, marks, ", a lower bound" if any(cap_hv.values()) else ""))
        return done("UNMEASURED", why_unmeasured="total %d below %d while the report shows %d" % (total, CONG_LOW_TOTAL, report_ovf))
    end_it = f.get("drt_end_iter")
    if end_it is not None and end_it <= 1 and total < CONG_LOW_TOTAL:
        ev.append("DETAILED_ROUTE_END_ITERATION = %d" % end_it)
        return done("FLOW-SETTING")
    if total < CONG_LOW_TOTAL:
        last, iters = f.get("drt_last"), int(f.get("drt_iters") or 0)
        if last is not None and iters:
            ev.append("DRT %d violations after %d iterations" % (last, iters))
        if packed:
            return done("LOCAL-DENSITY")
        if (drt0 is not None and drt0 >= CONG_DRT0_MASS) or (last is not None and iters >= CONG_DRT_LATE_ITERS and last >= CONG_DRT_LATE):
            ev.append("mass DRC under a global route below 1000 overflow: global route does not see it, detail route does")
            out["packed_cells"] = True
            return done("LOCAL-DENSITY")
        # NOT-CONGESTED is a statement about ROUTING DEMAND ONLY.  A low overflow has a second innocent explanation besides a good layout:
        # an UNDER-FILLED placement has little to route and unlimited room to route it in (ot_s81sl_leaf__t15, 12-16: GRT overflow total 0
        # beside auto_geom.json verdict FAIL -- fill 0.019 against >= 0.15, empty 0.8884 against <= 0.5, r2r 1841 against <= 405).  These
        # rules never read the placement, so the record says so rather than letting a reader infer that the unit is in good shape.
        return done("NOT-CONGESTED", note="no overflow at or above 1000 and no mass DRC; this says nothing about the PLACEMENT (fill, "
                                          "empty, r2r): an under-filled layout also routes clean -- read auto_geom.json for that")
    axis, ash = cong_axis(layers)
    if layers:
        out["axis"], out["axis_share"] = axis, ash
    # CONG-CLASS-PACKED 12-15.  pack_check reads the PLACED database (net-box demand per 5.7 um bin) and the detail / global ratio reads the
    # router's own violations: both say the cells are too tight to route, NEITHER says where the overflow is.  Until 12-15 this test returned
    # LOCAL-DENSITY here, above the spatial block, so every PACKED kit was labelled LOCAL-DENSITY whatever its congestion report said and the
    # shares were never computed: kv3_pv_v3e is 74.7 % pin face (81 % of 67455 in the 30 um west strip, 8496 west pins against 1075 east) and
    # kv3_pv_v4ne is 96.5 % macros and inter-macro channels, and pack_check's own worst windows for v3e sat in the die interior, nowhere near
    # the overflow.  The flag is evidence, not a verdict: packed cells explain overflow left in open standard-cell area (below), while a macro,
    # a channel or a pin face explains its own overflow whether the cells are packed or not.
    ratio_packed = not packed and drt0 is not None and drt0 >= CONG_DRT0_MASS and drt0 >= CONG_DRT_GRT_RATIO * total
    if ratio_packed:
        ev.append("detail route opens at %d times the global route overflow: packed cells, not track capacity" % (drt0 // max(1, total)))
    packed_cells = packed or ratio_packed
    out["packed_cells"] = packed_cells
    bins, die, macros = f.get("bins") or {}, f.get("die"), f.get("macros") or []
    if not bins or not die:
        ev.append("no congestion report or die size")
        if packed_cells:       # no report to locate the overflow in: the packed cells are the only evidence there is
            return done("LOCAL-DENSITY")
        if axis:
            ev.append("%d%% of the overflow on %s layers" % (100 * ash, "vertical (M3 M5 M7)" if axis == "V" else "horizontal (M2 M4 M6 M8)"))
            return done("V-STARVED" if axis == "V" else "H-STARVED")
        return done("UNLOCATED")
    if f.get("macros_unknown"):
        # CONG-MACROS-UNKNOWN 12-16: every class below reads where the overflow sits against the macros; without them a kit full of
        # macros would be labelled by its open area (leaf1/F: H-STARVED with "macros 0% of the die").
        ev.append(f["macros_unknown"])
        if axis:
            ev.append("%d%% of the overflow on %s layers (not a class: the macros are unknown)" % (100 * ash, "vertical" if axis == "V" else "horizontal"))
        return done("UNLOCATED", reason="macros unknown")
    idx = collections.defaultdict(list)
    for i, a in enumerate(macros):
        for cx in range(int(a[0] // 100.0), int(a[2] // 100.0) + 1):
            for cy in range(int(a[1] // 100.0), int(a[3] // 100.0) + 1):
                idx[(cx, cy)].append(i)
    sh, per_macro, gaps, faces = collections.Counter(), collections.Counter(), [], collections.Counter()
    for (bx, by), v in bins.items():
        kind, x = _cong_where((bx + 0.5) * CONG_BIN_UM, (by + 0.5) * CONG_BIN_UM, die, macros, f.get("pins") or (), idx)
        sh[kind] += v
        if kind == "macro":
            per_macro[macros[x][4] if len(macros[x]) > 4 else "?"] += v
        elif kind == "channel":
            gaps.append((v, x))
        elif kind == "face":
            faces[x] += v
    n = float(sum(sh.values())) or 1.0
    shares = {k: round(sh[k] / n, 3) for k in ("macro", "channel", "face", "open")}
    cells43 = {(int(bx * CONG_BIN_UM // 43.0), int(by * CONG_BIN_UM // 43.0)) for (bx, by) in bins}
    spread = len(cells43) / max(1.0, (die[0] / 43.0) * (die[1] / 43.0))
    marea = sum((a[2] - a[0]) * (a[3] - a[1]) for a in macros) / (die[0] * die[1])
    out.update(shares=shares, spread_frac=round(spread, 3), macro_area_frac=round(marea, 3), report_capped=bool(f.get("capped")),
               shares_of_truncated_report=bool(f.get("capped")))
    # CONG-CLASS-MEASURED 12-16: a capped report's SUMS are lower bounds, but its SHARES are NOT bounds in either direction -- numerator
    # and denominator are both truncated, so a capped share may overstate or understate the real one (measured on dsdv_slice_c1x_C__t10,
    # the one unit with a real phase-2 table to compare against: a box published as 65.0% of the capped total is 6.0% of the real total,
    # overstated about tenfold, and the capped report holds 69715 of 709605 = 9.8% of the overflow).  Never call a capped share a bound.
    ev.append("report share over macros %d%% channels %d%% pin faces %d%% open %d%%%s; hot 43 um bins %d%% of the die; macros %d%% of the die"
              % (100 * shares["macro"], 100 * shares["channel"], 100 * shares["face"], 100 * shares["open"],
                 " (shares OF THE REPORTED, TRUNCATED total: the report is at its marker cap, so these are not bounds in either direction)"
                 if f.get("capped") else "", 100 * spread, 100 * marea))
    over = shares["macro"] >= 0.4 or (shares["macro"] + shares["channel"] >= 0.6 and shares["macro"] >= shares["channel"])
    free = None
    if over:
        mm = per_macro.most_common(1)[0][0]
        bl = (f.get("blocked") or {}).get(mm)
        if bl is not None:
            free = [l for l in range(2, top + 1) if "M%d" % l not in bl]
            ev.append("worst macro master %s obstructs %s, free routing layers over it %s" % (mm, ",".join(bl) or "none", ",".join("M%d" % l for l in free) or "none"))
            out["free_layers_over_macro"] = ["M%d" % l for l in free]
    huge = bool(f.get("capped") and total >= 5 * REPORT_MARKER_CAP)
    diewide = spread >= CONG_DIEWIDE_FRAC or huge
    if f.get("capped") and total >= 5 * REPORT_MARKER_CAP:
        ev.append("overflow %d is over 5 times the report cap: die-wide" % total)
    if over and (free is None or len(free) <= CONG_STARVED_FREE or not diewide):
        if top < 8:
            ev.append("top routing layer M%d is below M8 (hard core): no M9 grant, the room has to come from the channels" % top)
            return done("CHANNEL", also="OVER-MACRO", widen_axis="x" if hv.get("V", 0) >= hv.get("H", 0) else "y")
        return done("OVER-MACRO", also="DIE-WIDE" if diewide else "CHANNEL" if shares["channel"] >= 0.25 else None)
    # A capped report is huge but says nothing about packing: packed cells fall through to the located classes and the packed test below
    # (before 12-15 they never reached here and were LOCAL-DENSITY; a truncated report must not flip that to grow-outline).
    if huge and not packed_cells:
        return done("DIE-WIDE", also="M9" if top <= 8 else None)
    if shares["channel"] >= 0.4:
        v_ov, h_ov = hv.get("V", 0), hv.get("H", 0)
        gaps.sort(reverse=True)
        ev.append("worst channel gap %.1f um" % gaps[0][1])
        return done("CHANNEL", widen_axis="x" if v_ov >= h_ov else "y", gap_um=gaps[0][1])
    if shares["face"] >= 0.4:
        ev.append("face %s" % faces.most_common(1)[0][0])
        return done("PIN-FACE", face=faces.most_common(1)[0][0])
    # No macro, channel or pin face holds the overflow, so it is in open standard-cell area -- which is exactly what over-packed placement
    # leaves behind, and what the packed evidence above can explain (cl19: GRT 1294 with 852 hot bins; rows x2 -71 %).  Not when the
    # macros hold it: `over` with free layers to spare on a die-wide spread skipped OVER-MACRO above and is DIE-WIDE, packed or not.
    if packed_cells and not over:
        ev.append("no macro, channel or pin face holds the overflow and the cells are packed: local density, not track capacity")
        return done("LOCAL-DENSITY", also="DIE-WIDE" if diewide else None)
    if diewide:
        return done("DIE-WIDE", also="M9" if top <= 8 else None)
    if axis:
        ev.append("%d%% of the overflow on %s layers" % (100 * ash, "vertical" if axis == "V" else "horizontal"))
        return done("V-STARVED" if axis == "V" else "H-STARVED")
    return done("OPEN-HOTSPOT")


def macro_rows(path):
    """macros.tsv rows -> [(x0, y0, x1, y1, master)] (header and unreadable rows skipped)"""
    out = []
    for i, ln in enumerate(_read_lines(path)):
        t = ln.rstrip("\n").split("\t")
        if i and len(t) >= 6:
            try:
                out.append((float(t[2]), float(t[3]), float(t[4]), float(t[5]), t[1]))
            except ValueError:
                pass
    return out


def cong_features(work, decision=None, macros_path=None, read_odb=False):
    """kit work dir -> features for cong_classify (every part optional; a missing file leaves its key out).  decision["log"] may be an
    absolute path (reclass_next_iteration.py hands over the log it found); macros_path replaces WORK/review/macros.tsv.  Without that file a
    kit with macro LEFs takes its macros from its placed ODB (odb_macros), else f["macros_unknown"] says why (never zero macros)."""
    f = {}
    if decision:
        f["total"] = decision.get("overflow")
        if f["total"] is not None:
            f["total_source"] = "the stop decision (%s)" % (decision.get("rule") or "overflow")
        if decision.get("overflow_lower_bound"):       # P8: said in the evidence only; the class and its fix are judged as before
            f["total_lower_bound_why"] = decision.get("overflow_total_source") or "capped congestion report"
    cfg = "".join(_read_lines(os.path.join(work, "config.mk")))
    m = re.search(r"(?m)^export DIE_AREA\s*=\s*([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", cfg)
    if m:
        f["die"] = (float(m[3]) - float(m[1]), float(m[4]) - float(m[2]))
    m = re.findall(r"(?m)^export MAX_ROUTING_LAYER\s*=\s*(M\d+)", cfg)
    if m:
        f["max_layer"] = m[-1]
    m = re.findall(r"(?m)^export DETAILED_ROUTE_END_ITERATION\s*=\s*(\d+)", cfg)
    if m:
        f["drt_end_iter"] = int(m[-1])
    lg, rp = _dirs(work)
    stop_log = decision.get("log") if decision else None
    if lg or (stop_log and os.path.isabs(stop_log)):
        logs = ([os.path.join(lg or "", stop_log)] if stop_log else
                sorted(glob.glob(os.path.join(lg, "5_1_grt*.log")), key=os.path.getmtime))
        # An iteration stop has no completed layer assignment for the stopped pass.
        # Its log can already contain a final table from a clock-only routing pass.
        if logs and (not decision or decision.get("iteration") is None):
            layers = {}
            for ln in _read_lines(logs[-1]):
                m = FINAL_RE.match(ln.rstrip("\n"))
                if m and m[1] == "Total":
                    total = int(m[4])
                    if not decision or f.get("total") is None:
                        f["total"] = total
                        f["total_source"] = "the final GRT table of %s" % os.path.basename(logs[-1])
                    f["layers"] = dict(layers) if f["total"] == total else {}
                    layers = {}
                elif m:
                    layers[m[1]] = int(m[4])
        # the detailed-route logs of the same run as the stop log (an absolute stop log may sit outside run/logs/asap7/*/base, or next to
        # the reports: run/reports/<p>/<d>/<v> -> run/logs/<p>/<d>/<v>)
        route_dir = lg
        if stop_log and os.path.isabs(stop_log):
            route_dir = os.path.dirname(stop_log).replace(os.sep + os.path.join("run", "reports") + os.sep, os.sep + os.path.join("run", "logs") + os.sep)
        for p in sorted(glob.glob(os.path.join(route_dir, "5_2_route*.log")), key=os.path.getmtime)[-1:]:
            done_ = [int(m[1]) for m in (re.search(r"Completing 100% with (\d+) violations", ln) for ln in _read_lines(p)) if m]
            if done_:
                f["drt0"], f["drt_last"], f["drt_iters"] = done_[0], done_[-1], len(done_)
    if decision and "report" in decision:
        report = decision["report"]
    else:
        reps = _grt_reports(rp, 0.0) if rp else []
        report = reps[-1] if reps else None
    if report:
        text = "".join(_read_lines(report))
        f["bins"], f["hv"], f["markers"], f["markers_hv"] = cong_markers(text)
        f["capped_hv"] = {k: n >= REPORT_DIR_MARKER_CAP for k, n in f["markers_hv"].items()}
        # truncated if EITHER direction hit its own cap, not only when the combined count reaches REPORT_MARKER_CAP
        f["capped"] = f["markers"] >= REPORT_MARKER_CAP or any(f["capped_hv"].values())
        f["report_file"] = os.path.basename(report)
    # pack_check of the same run as the report used (a report handed over by reclass_next_iteration.py may sit outside asap7/*/base)
    pack_dir = os.path.dirname(report) if report and decision and decision.get("report") else rp
    for p in sorted(glob.glob(os.path.join(pack_dir or "/nonexistent", "pack_check_*.json")), key=os.path.getmtime)[-1:]:
        try:
            f["pack"] = json.load(open(p))
        except (OSError, ValueError):
            pass
    mp = macros_path or os.path.join(work, "review", "macros.tsv")
    macros = macro_rows(mp)
    have_file = os.path.isfile(mp)
    if macros:
        f["macros_source"] = mp
    else:
        # CONG-MACROS-UNKNOWN 12-16: no macro rows is not "no macros".  A kit with macro LEFs and no macros file (or a file without a
        # single macro row: a dump cut after its header) takes its macros from its placed database: the cache cong-macros wrote before
        # the GRT (MACRO_CACHE), or offline (read_odb) the ODB itself -- only when a spatial class will be computed (overflow at or above
        # 1000 with a report and a die size).  Neither = the spatial classes are not computed (cong_classify: UNLOCATED, "macros unknown").
        why = kit_macro_evidence(work, cfg)
        if not why:
            if have_file:
                f["macros_source"] = mp
        elif int(f.get("total") or 0) >= 1000 and f.get("bins") and f.get("die"):
            res = results_dir(work, stop_log)
            got, src = macros_cache_read(res)
            if got is None and read_odb:
                got, src2 = odb_macros(work, res=res)
                src = src2 if got is not None else "%s; %s" % (src, src2)
            if got is None:
                f["macros_unknown"] = "macros unknown: %s %s and the kit has macros (%s); %s" % (
                    mp, "holds no macro rows" if have_file else "does not exist", "; ".join(why), src)
            else:
                macros, f["macros_source"] = got, src
    if macros:
        f["macros"] = macros
        bl = {}
        for p in glob.glob(os.path.join(glob.escape(work), "macros", "*.lef")):
            bl.update(lef_blocked_layers("".join(_read_lines(p))))
        for t in config_macro_lefs(cfg):      # a platform macro LEF (fakeram) named in ADDITIONAL_LEFS; macros/*.lef win
            lp = _kit_file(work, t)
            if lp:
                for k, v in lef_blocked_layers("".join(_read_lines(lp))).items():
                    bl.setdefault(k, v)
        f["blocked"] = bl
    if f.get("die"):
        W, H = f["die"]
        pins = []
        for ln in _read_lines(os.path.join(work, "io.tcl")):
            m = re.search(r"-location \{([\d.]+) ([\d.]+)\}", ln)
            if m:
                x, y = float(m[1]), float(m[2])
                d, face, c = min((x, "W", y), (W - x, "E", y), (y, "S", x), (H - y, "N", x))
                if d <= 1.0:
                    pins.append((face, c))
        f["pins"] = pins
    return f


# ---- macros of a kit without review/macros.tsv (CONG-MACROS-UNKNOWN 12-16)
# The in-kit judge read review/macros.tsv only, and a kit without it was classified as if it had no macros: leaf1/F (epyc9
# CODEX-VISUAL-1212/r8, 27 macros in its 3_place.odb) was H-STARVED with "macros 0% of the die"; pvso_entry__t1 C2 was H-STARVED and is
# OVER-MACRO.  Now: macro evidence in the kit (macros/*.lef, a macro LEF in config.mk ADDITIONAL_LEFS) -> the block instances of the
# kit's placed ODB, read by OpenROAD (read only, CONG_MACRO_DUMP_S at most; 5.5 s for leaf1/F's 333 MB 3_place.odb).  The in-kit judge
# never starts OpenROAD itself (it runs while the congested GRT still holds its design, and the stop must not wait): grt183_make.sh puts
# `failfast_rules.py cong-macros WORK` at the top of the container's global_route.tcl copy (placement final, no design loaded yet), which
# writes MACRO_CACHE next to the ODB; the judge reads that file and checks it names the ODB as it is now (name, mtime, size).  No usable cache (an older grt183_make.sh, no OpenROAD, no placed ODB) = macros unknown.  The
# offline verb cong-class reads the ODB itself.  OT_CONG_MACRO_DUMP = 0 (env or config.mk) = never start OpenROAD (macros unknown).
STDCELL_LEF = re.compile(r"(^|/)(asap7sc\w*|sky130_fd_sc\w*|Nangate\w*|gf180mcu_fd_sc\w*|\w*tech\w*)[^/]*\.lef\)?$", re.I)
VAR_ONLY = re.compile(r"^\$[({][A-Za-z_]\w*[)}]$")      # $(MACRO_LEFS): cannot be resolved here, so it may hold macros
CONG_MACRO_DUMP_S = 90      # inside the `timeout 120` around cong-macros at the top of global_route.tcl (before the GRT loads its design)
MACRO_CACHE = "ot_cong_macros.tsv"      # in the run's results dir; first line '# odb <file name> <mtime_ns> <size>', then macros.tsv columns
PLACED_ODBS = ("3_place.odb", "3_5_place_dp.odb", "3_4_place_resized.odb", "3_3_place_gp.odb", "4_1_cts.odb", "4_cts.odb",
               "2_floorplan.odb")      # macros are fixed from floorplan on; the first one present is read
OPENROAD_BIN = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
MACRO_DUMP_TCL = """read_db $::env(OT_CONG_MACRO_ODB)
set b [ord::get_db_block]
set u [expr {double([$b getDbUnitsPerMicron])}]
set n 0
foreach i [$b getInsts] {
  if {![[$i getMaster] isBlock]} { continue }
  set bb [$i getBBox]
  puts "OT_MACRO\\t[$i getName]\\t[[$i getMaster] getName]\\t[expr {[$bb xMin] / $u}]\\t[expr {[$bb yMin] / $u}]\\t[expr {[$bb xMax] / $u}]\\t[expr {[$bb yMax] / $u}]"
  incr n
}
puts "OT_MACRO_COUNT $n"
"""


def config_macro_lefs(config_text):
    """ADDITIONAL_LEFS tokens of a config.mk that may be macro LEFs (continued lines, `override`, $(wildcard ...lef), bare $(VAR) read;
    standard-cell and tech LEFs left out by name wherever they live -- a platform fakeram LEF is a macro)"""
    text = re.sub(r"\\\n", " ", config_text)
    out = []
    for m in re.finditer(r"(?m)^\s*(?:override\s+)?(?:export\s+)?ADDITIONAL_LEFS\s*[?:+]?=(.*)$", text):
        for t in re.findall(r"\$\(wildcard\s+[^)]*\)|\S+", m[1]):
            if (re.search(r"\.lef\)?$", t) and not STDCELL_LEF.search(t)) or VAR_ONLY.match(t):
                out.append(t)
    return out


def kit_macro_evidence(work, config_text=None):
    """why the kit has hard macros: macros/*.lef, or possible macro LEFs in config.mk ADDITIONAL_LEFS; empty = none in sight"""
    if config_text is None:
        config_text = "".join(_read_lines(os.path.join(work, "config.mk")))
    lefs = sorted(glob.glob(os.path.join(glob.escape(work), "macros", "*.lef")))
    return ["macros/" + os.path.basename(p) for p in lefs[:3]] + ["config.mk ADDITIONAL_LEFS " + t for t in config_macro_lefs(config_text)[:3]]


def _kit_file(work, token):
    """a config.mk LEF path as a readable file: /work/... is the kit; $(VAR) / ${VAR} from the environment (PLATFORM_DIR in the flow)"""
    t = re.sub(r"\$[({]([A-Za-z_]\w*)[)}]", lambda m: os.environ.get(m[1], "\0"), token)
    if "\0" in t or "$" in t:
        return None
    if t.startswith("/work/"):
        t = os.path.join(work, t[len("/work/"):])
    return t if os.path.isfile(t) else None


def _openroad():
    for p in (os.environ.get("OPENROAD_EXE"), OPENROAD_BIN, *(os.path.join(d, "openroad") for d in os.environ.get("PATH", "").split(os.pathsep) if d)):
        if p and os.path.isfile(p) and os.access(p, os.X_OK):
            return p
    return None


def _die_with_parent():
    """child side: SIGKILL when the judge dies (the watcher's `timeout 120` must not leave an OpenROAD holding a design behind)"""
    try:
        import ctypes
        ctypes.CDLL(None, use_errno=True).prctl(1, 9)       # PR_SET_PDEATHSIG, SIGKILL
    except Exception:       # noqa: BLE001  (not Linux: the dump's own timeout still applies)
        pass


def _dump_off(work):
    """OT_CONG_MACRO_DUMP = 0 in the environment or in config.mk ('export OT_CONG_MACRO_DUMP = 0')"""
    if os.environ.get("OT_CONG_MACRO_DUMP", "").strip() == "0":
        return True
    m = re.findall(r"(?m)^\s*(?:export\s+)?OT_CONG_MACRO_DUMP\s*[?:]?=\s*(\S*)", "".join(_read_lines(os.path.join(work, "config.mk"))))
    return bool(m) and m[-1] == "0"


def results_dir(work, stop_log=None):
    """the results dir of the run being judged: run/logs|reports/<p>/<d>/<v> of an absolute stop log -> run/results/<p>/<d>/<v>, else the
    design of _dirs(work) (run/results/asap7/<design>/base)"""
    if stop_log and os.path.isabs(stop_log):
        d = os.path.dirname(stop_log)
        # the kit as given and as resolved (reclass hands over a resolved log path; the kit may sit behind a symlinked parent)
        for w, dd in ((work, d), (os.path.realpath(work), os.path.realpath(d))):
            for part in ("logs", "reports"):
                rel = os.path.relpath(dd, os.path.join(w, "run", part)).split(os.sep)
                if len(rel) >= 3 and ".." not in rel:      # <platform>/<design>/<variant>[/deeper]
                    return os.path.join(work, "run", "results", *rel[:3])
    lg, rp = _dirs(work)
    run_dir = lg or rp
    return os.path.join(work, "run", "results", "asap7", os.path.basename(os.path.dirname(run_dir)), "base") if run_dir else None


def placed_odb(res):
    for name in PLACED_ODBS:
        if res and os.path.isfile(os.path.join(res, name)):
            return os.path.join(res, name)
    return None


def _odb_stamp(odb):
    """name, mtime, size: the same inside the container (/work/...) and on the host"""
    st = os.stat(odb)
    return "%s %d %d" % (os.path.basename(odb), st.st_mtime_ns, st.st_size)


def odb_macros(work, timeout=None, res=None):
    """-> ([(x0, y0, x1, y1, master)], source) from the block instances of the kit's placed ODB, or (None, why not).  Read only."""
    if _dump_off(work):
        return None, "OT_CONG_MACRO_DUMP = 0: the placed database is not read"
    res = res or results_dir(work)
    odb = placed_odb(res)
    if not odb:
        return None, "no placed database (%s) in %s" % (", ".join(PLACED_ODBS), res or "run/results/asap7/*/base")
    exe = _openroad()
    if not exe:
        return None, "no OpenROAD here to read %s (OPENROAD_EXE, %s, PATH)" % (odb, OPENROAD_BIN)
    import subprocess
    import tempfile
    tcl = None
    try:
        with tempfile.NamedTemporaryFile("w", suffix=".tcl", prefix="ot_cong_macros_", delete=False) as t:
            t.write(MACRO_DUMP_TCL)
            tcl = t.name
        p = subprocess.run([exe, "-no_init", "-no_splash", "-exit", tcl], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, timeout=CONG_MACRO_DUMP_S if timeout is None else timeout,
                           env=dict(os.environ, OT_CONG_MACRO_ODB=odb), preexec_fn=_die_with_parent)
        out = p.stdout.decode(errors="replace")
    except subprocess.TimeoutExpired:
        return None, "reading %s took over %d s" % (odb, CONG_MACRO_DUMP_S if timeout is None else timeout)
    except OSError as e:
        return None, "could not run %s on %s: %s" % (exe, odb, e)
    finally:
        if tcl:
            try:
                os.unlink(tcl)
            except OSError:
                pass
    macros, count = [], None
    for ln in out.splitlines():
        t = ln.split("\t")
        if t[0] == "OT_MACRO" and len(t) == 7:
            try:
                macros.append((float(t[3]), float(t[4]), float(t[5]), float(t[6]), t[2]))
            except ValueError:
                pass
        elif ln.startswith("OT_MACRO_COUNT"):
            w = ln.split()
            count = int(w[1]) if len(w) == 2 and w[1].isdigit() else None
    if count is None or count != len(macros):
        return None, "could not read the macros of %s (exit %s): %s" % (odb, p.returncode, " | ".join(out.strip().splitlines()[-3:])[:300])
    return macros, "%s (%d block instances)" % (odb, count)


def macros_cache_read(res):
    """-> ([(x0, y0, x1, y1, master)], source) from MACRO_CACHE in a results dir, or (None, why not); the cache must name the placed ODB
    as it is now (file name, mtime, size: the same in the container and on the host)"""
    p = os.path.join(res, MACRO_CACHE) if res else None
    lines = list(_read_lines(p)) if p else []
    if not lines:
        return None, "no %s in %s (written by grt183_make.sh before the GRT)" % (MACRO_CACHE, res)
    odb = placed_odb(res)
    try:
        now = _odb_stamp(odb) if odb else None
    except OSError:
        now = None
    head = lines[0].rstrip("\n")
    if not head.startswith("# odb ") or head[len("# odb "):] != now:
        return None, "%s is for '%s', the placed database now is '%s'" % (p, head[len("# odb "):], now)
    macros = []
    for i, ln in enumerate(lines[2:]):
        t = ln.rstrip("\n").split("\t")
        try:
            macros.append((float(t[2]), float(t[3]), float(t[4]), float(t[5]), t[1]))
        except (ValueError, IndexError):
            return None, "%s row %d unreadable" % (p, i + 1)
    return macros, "%s (%d block instances of %s)" % (p, len(macros), odb)


def macros_cache_write(work):
    """cong-macros verb (top of global_route.tcl via grt183_make.sh, before the GRT loads its design): a kit with macro LEFs and no macro row in review/macros.tsv -> MACRO_CACHE
    from its placed ODB.  -> one status line; never raises"""
    try:
        if macro_rows(os.path.join(work, "review", "macros.tsv")) or not kit_macro_evidence(work):
            return "OT_CONG_MACROS skip: review/macros.tsv has macros or the kit has no macro LEF"
        # inside the GRT stage ORFS names the run's results dir itself (platform, design, variant); otherwise the design of the log dir
        env_res = os.environ.get("RESULTS_DIR", "")
        rw = os.path.realpath(work) + os.sep
        res = env_res if env_res and os.path.isdir(env_res) and os.path.realpath(env_res).startswith(rw) else results_dir(work)
        got, why = macros_cache_read(res)
        if got is not None:
            return "OT_CONG_MACROS current: " + why
        got, src = odb_macros(work, res=res)
        if got is None:
            return "OT_CONG_MACROS unknown: " + src
        odb = placed_odb(res)
        tmp = os.path.join(res, MACRO_CACHE + ".tmp")
        with open(tmp, "w") as f:
            f.write("# odb %s\nname\tmaster\tx0\ty0\tx1\ty1\n" % _odb_stamp(odb))
            for i, m in enumerate(got):
                f.write("m%d\t%s\t%s\t%s\t%s\t%s\n" % (i, m[4], m[0], m[1], m[2], m[3]))
        os.replace(tmp, os.path.join(res, MACRO_CACHE))
        return "OT_CONG_MACROS written: %s" % src
    except Exception as e:      # noqa: BLE001  (never stops the stage)
        return "OT_CONG_MACROS error: %r" % (e,)


def cong_work(work, decision=None, read_odb=False):
    """kit work dir -> classification (never raises: a failure is class UNLOCATED with the error).  read_odb: may start OpenROAD on the
    placed ODB when the macros are not in a file (offline only: cong-class)"""
    try:
        return cong_classify(cong_features(work, decision, read_odb=read_odb))
    except Exception as e:      # noqa: BLE001  (a classifier fault never changes a stop)
        return {"schema": "opentallas.cong_class.v1", "class": "UNLOCATED", "fix": "none", "gen_env": {}, "evidence": "classifier error: %r" % (e,)}


# ------------------------------------------------------------------------------------------------ (c) hold
def hold_decide(caps, stall, c, config_text=""):
    if not c["OT_FF_HOLD"] or advisory(config_text):
        return None
    if stall:
        return {"rule": "HOLD_STRUCTURAL", "why": "OT_HOLD_STALL: " + stall[:200]}
    if c["OT_FF_HOLD_CAPS"] > 0 and caps >= c["OT_FF_HOLD_CAPS"]:
        return {"rule": "HOLD_STRUCTURAL", "why": "hold repair hit the buffer cap (RSZ-0060) %d times (limit %d)" % (caps, c["OT_FF_HOLD_CAPS"])}
    return None


def hold_line(d, stage, stamp=True):
    return ("OT_HOLD_STRUCTURAL stage=%s failfast class=HOLD_STRUCTURAL: %s; the build ends here instead of continuing to route "
            "(FAILFAST-1; revise plan/RTL/boundary)%s" % (stage, d["why"], time.strftime(" %Y-%m-%d %H:%M:%S", time.gmtime()) if stamp else ""))


# ------------------------------------------------------------------------------------------------ the kit-side judge
def _dirs(work):
    lg = sorted(glob.glob(os.path.join(work, "run", "logs", "asap7", "*", "base")))
    rp = sorted(glob.glob(os.path.join(work, "run", "reports", "asap7", "*", "base")))
    return (lg[0] if lg else None), (rp[0] if rp else None)


def _fresh(paths, t0):
    out = []
    for p in paths:
        try:
            if os.path.getmtime(p) >= t0:
                out.append(p)
        except OSError:
            pass
    return out


def _read_lines(path):
    try:
        with open(path, errors="replace") as f:
            for ln in f:
                yield ln
    except OSError:
        return


def reports_now(rp, t0, settle_s=20, now=None):
    """[(n, mtime, path)] of this run's complete congestion reports (older than settle_s)"""
    now = time.time() if now is None else now
    out = []
    for p in glob.glob(os.path.join(rp or "/nonexistent", "congestion-[0-9]*.rpt")):
        m = re.search(r"congestion-(\d+)\.rpt$", p)
        try:
            mt = os.path.getmtime(p)
        except OSError:
            continue
        if m and mt >= t0 and now - mt >= settle_s:
            out.append((int(m[1]), mt, p))
    return sorted(out, key=lambda x: (x[1], x[0]))


def judge(work, t0, state_path=None, env=None, settle_s=None, now=None):
    """-> list of stop lines (empty = keep going).  Reads this run's logs only (mtime >= t0).  State (the report history of the
    GRT rule) is kept in state_path as JSON; without it the history starts empty on every call."""
    config_text = ""
    try:
        config_text = open(os.path.join(work, "config.mk"), errors="replace").read()
    except OSError:
        pass
    c = config_values(env, config_text)
    if settle_s is None:      # same knob as the GRT-EARLY report settle in grt183_make.sh
        e = os.environ if env is None else env
        settle_s = int(e.get("OT_GRT_EARLY_SETTLE_S", 20)) if str(e.get("OT_GRT_EARLY_SETTLE_S", "20")).isdigit() else 20
    line = ovf_judge(work, t0, env, settle_s=settle_s, now=now)      # OVERFLOW-STOP: also with OT_FAILFAST = 0
    if line:
        return [line]
    if not c["OT_FAILFAST"]:
        return []
    lg, rp = _dirs(work)
    if not lg:
        return []
    logs = {os.path.basename(p): p for p in _fresh(glob.glob(os.path.join(lg, "*.log")), t0)}
    cts = [p for n, p in logs.items() if n.startswith("4_1_cts")]
    grt = [p for n, p in logs.items() if n.startswith("5_1_grt")]
    drt = [p for n, p in logs.items() if n.startswith("5_2_route")]
    # (c) hold: CTS + GRT logs of this run
    caps, stall, stage = 0, None, "cts"
    for p in sorted(cts + grt):
        s = scan_lines(_read_lines(p))
        caps += s["caps"]
        if s["caps"] and p in grt:
            stage = "grt"
        if s["stall"] and not stall:
            stall, stage = s["stall"], "cts" if p in cts else "grt"
    d = hold_decide(caps, stall, c, config_text)
    if d:
        return [hold_line(d, stage)]
    # (b) DRT
    resid = resid_marker(work)
    for p in sorted(drt):
        s = scan_lines(_read_lines(p))
        d = drt_decide(s["drt"], c, resid)
        if d:
            return [drt_line(d)]
    # (d) GRT restarts with no overflow gain (OWNER 11-20); an overflow value alone, or elapsed time, never stops GRT (OWNER 11-14)
    if c["OT_FF_NOCONV"] and grt:
        hist = _noconv_history(rp, t0, state_path, settle_s)
        d = noconverge_decide(hist, c) or round_wall_decide(hist, time.time() if now is None else now, c)
        if d:
            return [noconverge_line(d)]
        # FLOW-FIX-0100: repair_timing no-progress (setup tables of this run's GRT logs)
        if c["OT_FF_RT"]:
            for p in sorted(grt):
                d = rt_decide(rt_rows(_read_lines(p)), c)
                if d:
                    return [noconverge_line(d)]
    return []


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if len(a) >= 3 and a[0] == "judge":
        # failfast_rules.py judge WORK T0_EPOCH [STATE_FILE]
        for ln in judge(a[1], float(a[2]), a[3] if len(a) > 3 else None):
            print(ln)
        return 0
    if len(a) >= 2 and a[0] in ("ovf-gate", "ovf-route-gate"):
        # failfast_rules.py ovf-gate WORK [T0] (right after the first full route) | ovf-route-gate WORK (before detailed route); exit 3 = refuse
        line = ovf_judge(a[1], float(a[2]) if len(a) > 2 else 0.0, route=a[0] == "ovf-route-gate", settle_s=0)
        if line:
            print(line)
            return 3
        return 0
    if len(a) >= 2 and a[0] == "cong-class":
        # failfast_rules.py cong-class WORK: CONG-CLASS of a kit work dir from its own files (JSON; read-only)
        print(json.dumps(cong_work(a[1], read_odb=True), indent=1))
        return 0
    if len(a) >= 2 and a[0] == "cong-macros":
        # failfast_rules.py cong-macros WORK: the macros of a kit without review/macros.tsv from its placed ODB -> MACRO_CACHE (grt183_make.sh,
        # before the GRT starts; the judge reads the cache, never the ODB)
        print(macros_cache_write(a[1]))
        return 0
    if len(a) >= 2 and a[0] == "gate":
        # failfast_rules.py gate WORK [T0_EPOCH]: single-pass residual rule right after the first full route; exit 1 = refuse
        verdict, d, why = single_pass_verdict(a[1], float(a[2]) if len(a) > 2 else 0.0)
        if verdict == "accept":
            line = resid_line(d)
            print(line)
            for base in glob.glob(os.path.join(a[1], "run", "results", "asap7", "*", "base")):
                with open(os.path.join(base, "5_1_grt.resid_allow.json"), "w") as f:
                    json.dump({"schema": "opentallas.grt_resid.v1", "by": "failfast_rules.py gate", "rc_attempt1": 0, "resid_max": d["max"], "line": line[:200]}, f)
        elif verdict == "refuse":
            print("OT_GRT_RESID_REFUSE total overflow %s: %s (FLOW-GRT-RESID)" % ("unreported" if d is None else d, why))
            return 1
        return 0
    if len(a) >= 2 and a[0] == "resid":
        # failfast_rules.py resid WORK [T0_EPOCH]: print the OT_GRT_RESID class line and exit 0 when the residual rule applies, else exit 1
        d = resid_work(a[1], float(a[2]) if len(a) > 2 else 0.0)
        if d:
            print(resid_line(d))
            return 0
        return 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
