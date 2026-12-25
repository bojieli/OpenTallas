#!/usr/bin/env python3
"""stage2_close.py -- AUTO-CLOSE: one driver for automatic setup + hold closure of a ROUTED block (stage 2).

OWNER 2026-12-06: "if timing does not pass, add relay registers; we do not care the latency introduced by the relay registers; if clock
skew, rebalance the clock tree; if hold fails, add a hold register" and "yes, start it, one owner, no latency or equivalence gate".
Stage 2 = after the stage-1 routed export; it never gates stage 1 and runs at low CPU priority (OT_HEAVY_STAGE=2).

  stage2_close.py run  --kit KIT --base KIT/run/results/<plat>/<design>/base --name NAME [--out KIT/s2close] [--first-signoff DIR]
                       [--max-iter 6] [--threads 16] [--amax 300] [--target 8] [--steps clock,pads,register]
  stage2_close.py plan --signoff DIR [--pairs DUMPDIR]        (report only: what the driver would do, as JSON)

Works on the routed database, never rebuilds the kit and has NO latency, calendar, plan-row or equivalence gate
(EQUIVALENCE_PENDING.json is written).  Loop, each step judged by a fresh sign-off on EXTRACTED parasitics and kept only on gain:
  measure   the sign-off's own endpoint tables (ff/ep_ff.tsv: FF hold < 0, tt/ep_tt.tsv: TT setup of every endpoint)
  clock     when a setup end is below -42 ps or a hold end has no setup room for its pads: clk_rebal difference-constraint solve on the
            extracted launch/capture pairs (TT setup and FF hold together, add-only, internal pairs), realised by
            post_route_drv/clk_trim_insert.tcl (chains sized from the delay measured in place; never above target)
  pads      HB4 hold pads on the internal ends that can pay them inside TT -42 (hold_eco_internal insert; the 15 ps / 100 end limits of
            the manual tool do not apply here)
  register  a setup end no clock offset can close needs a register stage: the driver names every such end with its numbers, runs the
            autoclose cut-set loop on the kit's CTS (else placed) database, forks the kit around the resulting database and restarts
            the stage-1 route of the fork from the next stage (stage1_resume.py); the fork enters stage 2 again when it has routed
Ends that start at an input port or end at an output port are the parent's (delay buffers there) and never count.
PASS = TT setup >= -42 ps and internal FF hold >= 0 on the extracted routed database.  Exit 0 PASS, 1 not closed (S2CLOSE.json says
exactly which ends remain and why), 3 a step failed.
"""
import argparse
import hashlib
import json
import math
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal as HEI  # noqa: E402
import hold_eco_internal_run as HR  # noqa: E402
import signoff_profile as SP  # noqa: E402

GS, GH = -42.0, 0.0
HEI_AVOID_FROZEN_M2 = False
def freeze_default(name, on=False, off=False):
    """HEI-FREEZE-DEFAULT 12-24 (COORD): EVERY ECO route holds every unrelated net FIXED by default (was: S81 flat columns col_h9_* / col_h10_* only; two other S81 runs
    printed 'OT_ECO_DRT guard: 0 FIXED-wired nets snapshotted', routed the whole block again, 33,007 violations in iteration 0, 10 h without finishing).  Measured on columns:
    without it DRT re-routes kept neighbours and plateaus (30..2900 violations), leaving 42-352 shorts and DRT-1231.  --hei-no-freeze-unrelated restores the old route
    (the explicit opposite flag wins over --hei-freeze-unrelated); `name` is kept for the callers."""
    if off:
        return False
    return True


def release_pass_default(name, on=False, off=False):
    """S81-COL-STAGE2 12-22 (PR-REVIEW): the released-net second route pass is on by default for S81 flat columns only; --hei-release-pass opts any other unit in,
    --hei-no-release-pass turns it off"""
    if off:
        return False
    return bool(on) or re.match(r"^(dp_)?col_h(9|10)_", os.path.basename(str(name or ""))) is not None


def drt_end_iter_default(name, n=None):
    """S81-COL-STAGE2 12-22 (COORD): S81 flat columns end the ECO detail route at iteration 16 (57 of 66 measured routes end worse than their minimum, which sits at 15-16;
    the late iterations use other cost settings).  --hei-drt-end-iter N overrides (0 = the router guard's 22)."""
    if n is not None:
        return int(n)
    return 16 if re.match(r"^(dp_)?col_h(9|10)_", os.path.basename(str(name or ""))) else 0


HEI_DRT_END_ITER = 0
EXTRA_NETS_SPENT = [False]
HEI_EXTRA_NETS = ""             # --hei-extra-nets (EXTRA-NETS 12-24): odb nets the first pads ECO route also rips and routes again
SLOT_RADIUS_UM = 20.0           # free-site search radius around a padded capture pin (--slot-radius-um; 20 = the value every earlier run used; S81-COL-STAGE2 12-24: pv0a45e191 / pvd9381c1d were refused 'no_site ... within 20 um')
HEI_RELEASE_PASS = False       # S81-COL-STAGE2 12-22: a frozen ECO route that ends with DRC markers gets the released-net second pass (--hei-no-release-pass = off)
HEI_FREEZE_UNRELATED = False   # the ECO routes hold every unrelated net FIXED (main() sets it True by default, freeze_default; --hei-no-freeze-unrelated = off)
HEI_ALLOW_CONGESTION = 0        # --hei-allow-congestion N (AUTO-CLOSE2 12-11): tolerate up to N global-route overflows in the ECO route (0 = off)
PAD_CAP = 12                      # pads per end (the manual tool stops at 4; here the setup room decides)


def read_tsv(path):
    p = Path(path)
    if not p.is_file():
        return []
    rows = [ln.split("\t") for ln in p.read_text().splitlines() if ln.strip() and not ln.startswith("#")]
    return rows[1:] if rows and not _num(rows[0][-1]) else rows


def _num(t):
    try:
        return math.isfinite(float(t))
    except ValueError:
        return False


# a landing ring's write data captured on the falling forwarded-clock edge: a half-cycle path from the input port.  No ECO, pad or
# cut-set register can repair it (h9r0c: 207 ends, -440.5 ps; the loop skips them as PHASE-BOUND): it needs the RTL face stage.
RTL_STAGE_END = re.compile(r"/u_ring\.dch\[\d+\]\.sd_c\[\d+\]\$_DFFE?_N")


def rtl_stage_ends(setup_fail):
    """pure: [(endpoint, slack)] of the failing setup ends that only an RTL capture stage can repair"""
    return [(e, s) for e, s in setup_fail if RTL_STAGE_END.search(e)]


def stage_nomcap(kit):
    """a kit whose config.mk reads /work/nomcap/* but has no KIT/nomcap (partial / restored copy) cannot be signed off: stage the
    tool's own r708 copies there.  -> the number of files staged (0 = nothing to do)"""
    cfg, dst = Path(kit) / "config.mk", Path(kit) / "nomcap"
    if not cfg.is_file() or dst.exists():
        return 0
    want = sorted(set(re.findall(r"/work/nomcap/([A-Za-z0-9_.-]+)", cfg.read_text(errors="replace"))))
    have = [HERE / "nomcap_libs" / w for w in want]
    if not want or not all(f.is_file() for f in have):
        return 0
    dst.mkdir()
    for f in have + sorted((HERE / "nomcap_libs").glob("MANIFEST.json")):
        shutil.copyfile(f, dst / f.name)
    return len(want)


def signoff_error(so_log, so):
    """pure-ish: the line that says why a sign-off wrote no tables, or '' when it just stopped (killed: no error anywhere)"""
    for f in (Path(so) / "tt" / "sta.log", Path(so) / "ff" / "sta.log", Path(so_log)):
        if not f.is_file():
            continue
        hit = [ln.strip() for ln in f.read_text(errors="replace").splitlines()
               if re.match(r"\s*(Error:|\[ERROR|\w*Error:|ValueError|permission denied)", ln)]
        if hit:
            return hit[-1][:300]
    return ""


def _d(v):
    return v if isinstance(v, dict) else {}


def load_record(so):
    """-> (record dict | None, gap).  gap '' = a readable object record, or no sign-off of its own at all (the unit tests).  Otherwise the
    reason the record cannot be trusted: truncated / not JSON, not an object, the path cannot be read (permission, a directory, a dangling
    link), or timing tables / a sign-off log with no record beside them (#57: such a record never reaches PASS)."""
    so = Path(so)
    sj = so / "signoff.json"
    try:
        j = json.loads(sj.read_text())
    except ValueError:
        return None, "signoff.json unreadable (truncated or not JSON)"
    except OSError as e:
        try:
            present = os.path.lexists(sj)               # a dangling link is present but unreadable
            tables = any((so / x).is_file() for x in ("tt/ep_tt.tsv", "ff/ep_ff.tsv", "tt/sta.log", "ff/sta.log"))
        except OSError:                                 # the directory itself cannot be searched (root-owned container output)
            return None, "signoff.json unreadable (%s)" % type(e).__name__
        if present:
            return None, "signoff.json unreadable (%s)" % ("a directory" if sj.is_dir() else type(e).__name__)
        if tables:
            return None, "no signoff.json beside the timing tables (the record was never written)"
        return None, ""
    if not isinstance(j, dict):
        return None, "signoff.json is not a record (%s)" % type(j).__name__
    return j, ""


def short_fail(so):
    """the number of shorts when the sign-off's own short scan FAILed (0 = pass or no scan): timing alone never closes such a database"""
    j, _gap = load_record(so)
    if j is None:
        return 0                                    # an untrusted record is a measurement gap (measurement_gap), which blocks PASS / KEEP
    s = _d(_d(j.get("checks")).get("short_scan") or j.get("short_scan"))
    if s.get("verdict") != "FAIL":
        return 0
    try:
        return int(s.get("shorts") or 1)
    except (TypeError, ValueError):
        return 1


def _int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


DRC_BOUND = ("BOUND-IDENTICAL", "BOUND-GEOMETRY", "BOUND-RECEIPT", "RECHECKED", "FLOW-UNEDITED")   # route_rule.VERIFIED + FLOW


def physical_counts(so):
    """-> {drc, drc_bound, short, pairs, open_pairs, open_signal_pins} of a sign-off record.
    drc: checks.drc.count; drc_bound: that count is bound to THIS database (route_bind VERIFIED or FLOW-UNEDITED; 'RECHECKED added=N'
    read as RECHECKED).  short: the short scan verdict.  pairs: {(layer, net, net): overlaps} of every different-net pair outside the
    '<open>' class, COMPLETE, from the scanner's uncapped pairs_full ([layer, a, b, count] rows); {} for a PASS; None when it cannot be
    known completely (no or unreadable report, a scanner older than pairs_full, a row without its count).  open_pairs: overlaps that
    involve an unconnected signal pin ('<open>' after #147), summed from pairs_full.  open_signal_pins: the scanner's own count of
    unconnected signal pins (report stats), None when absent."""
    out = {"drc": None, "drc_bound": False, "short": None, "pairs": None, "open_pairs": None, "open_signal_pins": None}
    j, _gap = load_record(so)
    if j is None:
        return out
    c = _d(j.get("checks"))
    drc = _d(c.get("drc"))
    out["drc"] = _int(drc.get("count"))
    out["drc_bound"] = str(drc.get("binding") or "").split(" ")[0] in DRC_BOUND
    sc = _d(c.get("short_scan") or j.get("short_scan"))
    out["short"] = sc.get("verdict")
    rep = sc.get("report_file") or _d(j.get("short_scan")).get("report_file")
    try:
        r = json.loads(Path(rep).read_text()) if rep else None
    except (OSError, ValueError):
        r = None
    r = r if isinstance(r, dict) else {}
    out["open_signal_pins"] = _int(_d(r.get("stats")).get("open_signal_pins"))
    full = r.get("pairs_full")
    if out["short"] == "PASS" and full is None:
        out["pairs"], out["open_pairs"] = {}, 0
    elif isinstance(full, list):
        pairs, opens, ok = {}, 0, True
        for x in full:
            n = _int(x[3]) if isinstance(x, (list, tuple)) and len(x) >= 4 else None
            if n is None:
                ok = False
                break
            if "<open>" in (str(x[1]) + str(x[2])):
                opens += n
            else:
                key = (str(x[0]), *sorted((str(x[1]), str(x[2]))))
                pairs[key] = pairs.get(key, 0) + n
        if ok:
            out["pairs"], out["open_pairs"] = pairs, opens
    return out


def physical_regression(so_base, so_step):
    """-> why, when an ECO step's database cannot be shown to be physically no worse than the base it was made from, else ''.
    The old keep check (short_fail(step) and not short_fail(base)) is blind once the base already reads FAIL: on hd_lep0N_w (12-16) the
    clean base (router DRC 0) read 29,676 'M1 VDD vs <open>' shorts and pad ECOs that added router DRC 46 and 15 real different-net shorts
    were KEPT.  Fail-closed rules, whatever the base's verdict:
      router DRC: both counts must be readable, the step's bound to the step's own database, and the step's must not exceed the base's;
      unconnected signal pins: the step may not raise the scanner's open_signal_pins count, nor the overlaps that involve one ('<open>');
      shorts: the complete per-pair overlap counts of both sides must be known unless the step's scan PASSes, and no different-net pair
      may appear or grow (a pair already in the base may not gain overlaps)."""
    b, t = physical_counts(so_base), physical_counts(so_step)
    if t["drc"] is None or not t["drc_bound"]:
        return "the step's router DRC is not measured on its own database (count %s, binding not verified)" % t["drc"]
    if b["drc"] is None:
        return "the base's router DRC count is unreadable: cannot show the step adds none"
    if t["drc"] > b["drc"]:
        return "router DRC rises %d -> %d" % (b["drc"], t["drc"])
    if b["open_signal_pins"] is not None:
        if t["open_signal_pins"] is None:
            return "the step's scan has no open_signal_pins count (the base has %d): cannot show it adds none" % b["open_signal_pins"]
        if t["open_signal_pins"] > b["open_signal_pins"]:
            return "unconnected signal pins rise %d -> %d" % (b["open_signal_pins"], t["open_signal_pins"])
    if b["open_pairs"] is not None and t["open_pairs"] is not None and t["open_pairs"] > b["open_pairs"]:
        return "overlaps on unconnected signal pins ('<open>') rise %d -> %d" % (b["open_pairs"], t["open_pairs"])
    if t["short"] == "PASS" and not t["pairs"]:
        return ""
    if t["pairs"] is None:
        return "the step's short scan %s has no complete per-pair overlap list (pairs_full): cannot show it adds no short" % t["short"]
    if b["pairs"] is None:
        return "the base's short scan %s has no complete per-pair overlap list (pairs_full): cannot compare" % b["short"]
    worse = sorted(((k, b["pairs"].get(k, 0), n) for k, n in t["pairs"].items() if n > b["pairs"].get(k, 0)), key=str)
    if worse:
        (lay, x, y), n0, n1 = worse[0]
        return "%d different-net pair(s) appear or grow, e.g. %s: %s vs %s %d -> %d overlaps" % (len(worse), lay, x, y, n0, n1)
    return ""


def record_keep(keep, why, so, so2):
    """the record checks a timing gain must also pass before a step is KEPT (so = the base's sign-off, so2 = the step's) -> (keep, why)"""
    if keep and load_record(so2)[1]:                            # #57 review: the step's record itself is untrusted: never kept
        return False, "the step's record is not readable: %s" % load_record(so2)[1]
    if keep and measurement_gap(so2) and not measurement_gap(so):
        return False, "the step's record is not fully measured: %s" % measurement_gap(so2)
    if keep and short_fail(so2) and not short_fail(so):          # a step that creates shorts is never kept
        return False, "the step's database has %d shorts (short scan FAIL)" % short_fail(so2)
    if keep and (worse := physical_regression(so, so2)):         # counts against the base: not blind when the base already FAILs
        return False, "the step's database is physically worse than its base: %s" % worse
    return keep, why


def measurement_gap(so, internal_ends=None):
    """Why a record cannot close despite clean endpoint tables. An optional count checks the tables against the internal census.
    R73 follow-up (12-16): a sign-off that exits normally but leaves an unreadable, truncated or non-object signoff.json, or timing tables
    with no record beside them, is NOT measured: its clean tables must never reach PASS (before, both read as '' and could close)."""
    j, gap = load_record(so)
    if j is None:
        return gap                                  # '' only when there is no sign-off of its own at all (the unit tests)
    for k in ("checks", "internal_hold", "corners"):
        if j.get(k) is not None and not isinstance(j[k], dict):
            return "signoff.json %s is not an object" % k
    for corner in ("tt", "ff"):
        gap = SP.unclocked_reason(j, corner)
        if gap:
            return gap
    s = _d(j.get("checks")).get("short_scan") or j.get("short_scan") or {}
    if not isinstance(s, dict):
        return "signoff.json short_scan is not an object"
    if s and s.get("verdict") not in ("PASS", "FAIL"):
        return "short scan %s" % (s.get("verdict") or "NOT RUN")
    h = _d(j.get("internal_hold"))
    if h.get("complete") is False:
        return "internal FF hold census incomplete (%s)" % str(h.get("reason") or "")[:80]
    n = h.get("violators")
    if internal_ends is not None and h.get("complete") is True and isinstance(n, (int, float)) and n > internal_ends:
        return "internal FF hold census found %d violating capture(s); endpoint tables expose %d" % (n, internal_ends)
    return ""


def neg_zero(v):
    """the report prints 2 decimals: a printed -0.00 is a violation below half a quantum, not a pass (the sign-off census counts it)"""
    return -0.005 if v == 0 and math.copysign(1.0, v) < 0 else v


def read_hold_rows(ff_dir):
    """Read the overall worst path per endpoint and the supplemental register paths."""
    def endpoints(name):
        return [dict(end=r[0], start=r[1], sk=r[2], ek=r[3], ff=neg_zero(float(r[4])))
                for r in read_tsv(ff_dir / name) if len(r) >= 5 and _num(r[4])]

    ff = endpoints("ep_ff.tsv")
    register_paths = endpoints("ep_ff_reg.tsv")
    if not register_paths:
        return ff
    port = [r for r in ff if "port" in (r["sk"], r["ek"])]
    internal = {r["end"]: r for r in ff if "port" not in (r["sk"], r["ek"])}
    for row in register_paths:
        if "port" in (row["sk"], row["ek"]):
            continue
        previous = internal.get(row["end"])
        if previous is None or row["ff"] < previous["ff"]:
            internal[row["end"]] = row
    return port + list(internal.values())


def read_signoff(so):
    """-> (ff rows [{end,start,sk,ek,ff}], {endpoint: tt setup ps}) from a sign-off output directory"""
    so = Path(so)
    tt = {}
    for r in read_tsv(so / "tt" / "ep_tt.tsv"):          # an endpoint can be listed twice (several paths): the WORST one counts (hd_spn_wshim_rx 12-10: 179.44 was dropped for 552.66)
        if len(r) >= 2 and _num(r[1]):
            tt[r[0]] = min(float(r[1]), tt.get(r[0], float("inf")))
    return read_hold_rows(so / "ff"), tt


def is_port(name):
    return "/" not in name


def classify(ff, tt, gs=GS, gh=GH):
    """pure: split the measured ends.  internal = neither side is a block port."""
    hold_int = sorted((r for r in ff if r["ff"] < gh and r["sk"] != "port" and r["ek"] != "port"), key=lambda r: r["ff"])
    hold_port = [r for r in ff if r["ff"] < gh and (r["sk"] == "port" or r["ek"] == "port")]
    setup = sorted(((e, s) for e, s in tt.items() if s < gs), key=lambda x: x[1])
    return {"hold_internal": hold_int, "hold_port": hold_port, "setup_fail": setup,
            "tt_wns": min(tt.values()) if tt else None, "hold_wns": hold_int[0]["ff"] if hold_int else 0.0,
            "passed": bool(tt) and not hold_int and not setup}


def summary(c):
    return {"tt_wns_ps": c["tt_wns"], "setup_ends_below_gate": len(c["setup_fail"]), "internal_hold_wns_ps": c["hold_wns"],
            "internal_hold_ends": len(c["hold_internal"]), "port_hold_ends_parent": len(c["hold_port"]), "passed": c["passed"]}


def pad_plan(hold_int, tt, target=HEI.TARGET_PS, hb4_ff=HEI.HB4_FF_PS, hb4_tt=HEI.HB4_TT_MAX_PS, floor=GS, cap=PAD_CAP):
    """pure: -> (rows [(capture_pin, n)], unpaid [{end, need, pay, why}]).  An end gets the pads its hold need asks for, cut to what its
    TT setup can pay above the floor; an end with no TT path (constant / false) pays any number."""
    rows, unpaid = [], []
    for r in hold_int:
        kind = "macro" if r["ek"] == "macro" else "reg"
        if not HEI.capture_pin(r["end"], kind):
            unpaid.append({"end": r["end"], "ff": r["ff"], "need": 0, "pay": 0, "why": "not a data capture pin"})
            continue
        need = HEI.need_to_cells(target - r["ff"], hb4_ff, cap=10 ** 6)
        room = tt.get(r["end"])
        pay = need if room is None or room >= HEI.NO_TT_PATH_PS / 10 else max(0, int(math.floor((room - floor) / hb4_tt)))
        n = min(need, pay, cap)
        if n > 0:
            rows.append((r["end"], n))
        if n < need:
            unpaid.append({"end": r["end"], "ff": r["ff"], "tt": room, "need": need, "pay": n,
                           "why": "pad cap %d" % cap if pay >= need else "TT setup %.1f ps pays %d of %d pads (%.1f ps each, floor %g)" % (room, pay, need, hb4_tt, floor)})
    return rows, unpaid


def port_setup(c):
    """pure: the failing setup ends that are block ports"""
    return [e for e, _s in c["setup_fail"] if is_port(e)]


PAD_FIRST_MAX_ENDS, PAD_FIRST_MAX_CELLS = 100, 400


def pad_first_ok(c, rows, unpaid):
    """pure (COORD R35 4.3): a hold pad is tried before the CTS rebuild only when it can pay: every failing end gets all the pads its hold need asks
    for (no end is cut by its TT setup room or the pad cap, so `unpaid` is empty), there are at most PAD_FIRST_MAX_ENDS ends and PAD_FIRST_MAX_CELLS
    pad cells.  hd_st_n3_transit: 12 ends, TT +187 ps of room: yes.  hd_st_str: 585 ends: no, straight to the rebuild."""
    return bool(rows) and not unpaid and len(c["hold_internal"]) <= PAD_FIRST_MAX_ENDS and sum(n for _p, n in rows) <= PAD_FIRST_MAX_CELLS


def choose(c, rows, unpaid, tried, clock_first=False, can_register=False, can_affinity=False, can_setup=False):
    """pure: the next step.  tried = steps that already ran without gain (never repeated).  clock_first: rebalance before any pad
    (a pad costs about 4.4 ps of TT setup per ps of FF hold, a clock offset about 1.3)."""
    if c["passed"]:
        return None
    # SIGN-S81 12-08: an internal setup end needs the register stage, whose re-route throws away every ECO made on this database
    # (hours each): when it can be run (runner + CTS / GRT database) it goes first
    # COORD 12-09: data-path setup repair (resize / swap / buffer / split, no RTL change) goes before the register stage, which changes the latency
    if can_setup and "setup" not in tried and any(e not in set(port_setup(c)) for e, _s in c["setup_fail"]):
        return "setup"
    if can_register and "register" not in tried and any(e not in set(port_setup(c)) for e, _s in c["setup_fail"]):
        return "register"
    # R35 4.3: a CTS rebuild only when a hold pad cannot do it (the pads were tried without gain, or no end can pay a pad): hd_st_n3_transit
    # (12 ends, TT +187 ps of room) fell back to a rebuild without a single pad
    if can_affinity and "affinity" not in tried and c["hold_internal"] and ("pads" in tried or not pad_first_ok(c, rows, unpaid)):      # a CTS rebuild: before any ECO it would discard
        return "affinity"
    if port_setup(c):               # a setup end that is an output port: its own wire (and then a relay register), not the clock
        for s in ("port", "portreg"):
            if s not in tried:
                return s
    if (c["setup_fail"] or unpaid or ((clock_first or "pads" in tried or not rows) and c["hold_internal"])) and "clock" not in tried:
        return "clock"
    if rows and "pads" not in tried:
        return "pads"
    if c["setup_fail"] and "register" not in tried:
        return "register"
    return None


def neg_sum(c):
    """pure: the sum of the internal hold slacks below 0 (ps, <= 0): the total hold violation of a database"""
    return sum(r["ff"] for r in c["hold_internal"])


def gain(before, after, eps=0.5, sum_better=False):
    """pure keep-only-on-gain: fewer failing ends without a worse worst margin, or a better worst margin without more failing ends,
    or (12-19) neither worst slack worse and one better, where an end count may rise only in a dimension whose own worst slack improved;
    a gate that passed must still pass."""
    def m(c):
        return min((c["tt_wns"] if c["tt_wns"] is not None else -1e9) - GS, c["hold_wns"] - GH)

    def n(c):
        return len(c["setup_fail"]) + len(c["hold_internal"])
    if not before["setup_fail"] and after["setup_fail"]:
        return False, "setup gate passed before and fails now (%.2f)" % after["tt_wns"]
    if not before["hold_internal"] and after["hold_internal"]:
        return False, "internal hold passed before and fails now (%.2f)" % after["hold_wns"]
    mb, ma, nb, na = m(before), m(after), n(before), n(after)
    # COORD 12-10 (hd_st_m: worst -29.38 -> -1.91 with 2 -> 5 ends was restored): with sum_better a round that improves the WORST hold slack and
    # shrinks the total hold violation is progress even when the END COUNT rises; setup must not newly fail (checked above)
    if sum_better and before["hold_internal"] and after["hold_wns"] >= before["hold_wns"] + eps and neg_sum(after) > neg_sum(before) + eps \
            and len(after["setup_fail"]) <= len(before["setup_fail"]):
        return True, "worst hold %.2f -> %.2f, total hold violation %.2f -> %.2f ps, failing ends %d -> %d (accept-sum-better)" % (
            before["hold_wns"], after["hold_wns"], neg_sum(before), neg_sum(after), len(before["hold_internal"]), len(after["hold_internal"]))
    if after["passed"] or (na < nb and ma >= mb - 1.0) or (ma > mb + eps and na <= nb):
        return True, "margin %.2f -> %.2f, failing ends %d -> %d" % (mb, ma, nb, na)

    # one dimension closed or improved while the other stayed: the single worst margin hides it (S81 spine h9r2: the port fix took TT
    # -154.96 -> -30.81, PASS, and was restored because the untouched -195 ps hold set the margin)
    def dim(c, k):
        w = min((c["tt_wns"] if c["tt_wns"] is not None else -1e9) - GS, 0.0) if k == "setup_fail" else min(c["hold_wns"] - GH, 0.0)
        return w, len(c[k])
    for k, other in (("setup_fail", "hold_internal"), ("hold_internal", "setup_fail")):
        (wb, cb), (wa, ca), (ob, ocb), (oa, oca) = dim(before, k), dim(after, k), dim(before, other), dim(after, other)
        if ca <= cb and (ca < cb or wa > wb + eps) and wa >= wb - eps and oca <= ocb and oa >= ob - 2.0:
            return True, "%s %.2f/%d -> %.2f/%d, the other unchanged" % (k.split("_")[0], wb, cb, wa, ca)
    # CLOSURE-TIMING 12-19 (COORD): the count-rule metrics are the two worst slacks (TT setup vs the gate, internal FF hold vs 0), not the
    # number of failing ends.  hd_lep0N_w 12-16: a clock step took TT -52.03 -> -38.38 (setup gate crossed, 1 -> 0 ends) and worst
    # internal hold -16.38 -> -1.83, and was restored because the hold ENDS went 5 -> 10 (a database 1.83 ps from PASS thrown away); leaf
    # t44__clf4ea6d4b step 4 (-276.98/-126.63 -> -89.82/-56.29, hold ends 405 -> 465) is the same shape.  Kept when NEITHER violation depth
    # is worse (beyond eps), at least one is better (beyond eps), and a dimension whose end count rises has itself a better worst slack AND
    # no larger total violation (the hd_st_m 12-10 contract: more ends with a worse total is not progress).
    def tot(c, k):
        return sum(s - GS for _e, s in c["setup_fail"]) if k == "setup_fail" else neg_sum(c)

    def more_ok(k, wb, cb, wa, ca):
        return ca <= cb or (wa > wb + eps and tot(after, k) >= tot(before, k) - eps)
    (sb, scb), (sa, sca) = dim(before, "setup_fail"), dim(after, "setup_fail")
    (hb, hcb), (ha, hca) = dim(before, "hold_internal"), dim(after, "hold_internal")
    if sa >= sb - eps and ha >= hb - eps and (sa > sb + eps or ha > hb + eps) \
            and more_ok("setup_fail", sb, scb, sa, sca) and more_ok("hold_internal", hb, hcb, ha, hca):
        return True, ("worst slacks not worse and one better: setup %.2f/%d -> %.2f/%d, hold %.2f/%d -> %.2f/%d (violation depth ps / failing "
                      "ends); totals setup %.2f -> %.2f, hold %.2f -> %.2f ps") % (
            sb, scb, sa, sca, hb, hcb, ha, hca, tot(before, "setup_fail"), tot(after, "setup_fail"), neg_sum(before), neg_sum(after))
    return False, "no gain: margin %.2f -> %.2f, failing ends %d -> %d" % (mb, ma, nb, na)


CLOCK_MIN_PS = 20.0               # smallest chain a sink group can get: the load-isolating driver alone (measured 20.2 ps FF, hd_serdes 12-06)


def margin_of(pairs, x, ratio, gs=GS, gh=GH):
    """pure: worst internal margin of the pairs under per-sink added latencies x (FF ps; setup sees ratio x the difference)"""
    m = 1e9
    for (u, v), (s, h, _sk, _hk) in pairs.items():
        if u is None or v is None:
            continue
        d = x.get(v, 0.0) - x.get(u, 0.0)
        m = min(m, s + ratio * d - gs, h - d - gh)
    return m


def realizable(pairs, x, ratio, dmin=CLOCK_MIN_PS, gs=GS, gh=GH, eps=1.0):
    """pure: the solver's offsets with every one below dmin either raised to dmin (when the worst margin keeps within eps of the
    solved one) or dropped (hold pads take that end).  -> (x', raised, dropped)"""
    out = {k: v for k, v in x.items() if v >= dmin}
    small = sorted((k for k, v in x.items() if 0 < v < dmin), key=lambda k: -x[k])
    want = margin_of(pairs, x, ratio, gs, gh) - eps
    trial = dict(out)
    trial.update({k: dmin for k in small})
    if margin_of(pairs, trial, ratio, gs, gh) >= want:
        return trial, len(small), 0
    raised = dropped = 0
    for k in small:
        base = margin_of(pairs, out, ratio, gs, gh)
        t = dict(out); t[k] = dmin
        if margin_of(pairs, t, ratio, gs, gh) > base + 1e-6:
            out = t; raised += 1
        else:
            dropped += 1
    return out, raised, dropped


def clock_plan(dump, amax=300.0, target=8.0, gs=GS, gh=GH, min_ps=4.0, dmin=CLOCK_MIN_PS):
    """the add-only per-sink clock latency (FF ps) that maximises the worst internal margin on the extracted pairs of DUMP
    (clk_rebal_dump.tcl output) -> (rows [(clock_pin, ps)], info).  Port pairs are left out: they are the parent's."""
    import statistics
    import clk_rebal as CR
    S, H, sinks, cnt, top = CR.load(str(dump))
    pairs = CR.build_pairs(S, H, cnt, top, 8, CR.smax_of(str(dump)), CR.smax_of(str(dump)))
    rat = [v["TT"][0] / v["FF"][0] for v in sinks.values() if v.get("TT") and v.get("FF") and v["TT"][0] and v["FF"][0]]
    ratio = statistics.median(rat) if rat else 1.3
    big = 1e5                                    # the 80 ps related-pair skew is INFO only (signoff.py pair_skew_info_only)
    r = CR.solve_level(pairs, sinks, "inst", amax, gs, gh, big, ports=False, r=ratio)
    m0 = CR.baseline(pairs, gs, gh)[0]
    if r["M"] is not None and r["M"] > target:
        ok, x, _cyc, _g, _why = CR.feasible(pairs, sinks, "inst", target, amax, gs, gh, big, False, ratio)
        if ok:
            r = {"M": target, "x": {k: v for k, v in x.items() if v > 1e-6}, "limit": None}
    pin_of = {}
    for row in CR.rd(os.path.join(str(dump), "sinks_FF.tsv")):
        pin_of.setdefault(CR.inst_of(row[0]), row[0])
    x, raised, dropped = realizable(pairs, {i: a for i, a in (r.get("x") or {}).items() if a >= min_ps and i in pin_of}, ratio, dmin, gs, gh)
    rows = sorted((pin_of[i], round(a, 1)) for i, a in x.items())
    return rows, {"margin_before": m0, "margin_predicted": r["M"], "margin_realizable": round(margin_of(pairs, x, ratio, gs, gh), 2),
                  "raised_to_min_chain": raised, "dropped_below_min_chain": dropped, "min_chain_ps": dmin, "limit": r.get("limit"), "ratio_tt_over_ff": ratio, "sinks": len(rows),
                  "max_add_ps": max((a for _p, a in rows), default=0.0), "pairs": len(pairs)}


def residual(c, unpaid, clock_info, failed=None):
    """pure: the exact reason list of what is still open.  failed = {step: why} of the steps that ran without a kept result"""
    out = []
    tail = "".join("; %s: %s" % kv for kv in sorted((failed or {}).items()))
    for e, s in c["setup_fail"]:
        why = "TT setup %.2f ps < %g" % (s, GS)
        if clock_info and clock_info.get("margin_predicted") is not None and clock_info["margin_predicted"] < 0:
            why += "; clock solve margin %.1f ps (limit %s): no add-only offset closes it -> register stage" % (clock_info["margin_predicted"], clock_info.get("limit"))
        elif clock_info:
            why += "; clock chains did not reach it -> register stage"
        else:
            why += "; no clock step ran"
        out.append({"end": e, "kind": "setup", "slack_ps": s, "why": why + tail})
    up = {u["end"]: u for u in unpaid}
    for r in c["hold_internal"]:
        u = up.get(r["end"])
        out.append({"end": r["end"], "start": r["start"], "kind": "hold", "slack_ps": r["ff"],
                    "why": (u["why"] if u else "open after every step") + tail})
    return out


# ---------------------------------------------------------------- execution (docker, through ot-run on a build host)
def sh(cmd, log, **kw):
    print("+", " ".join(map(str, cmd)), flush=True)
    with open(log, "w") as fh:
        return subprocess.run(list(map(str, cmd)), stdout=fh, stderr=subprocess.STDOUT, **kw).returncode


def nomcap_dir(so):
    import re
    f = Path(so) / "tt" / "cmd.sh"
    m = re.search(r"-v (\S+):/nomcap:ro", f.read_text()) if f.is_file() else None
    return m.group(1) if m else ""


def pair_spefs(kit, base, so, db):
    """Reuse the extracted parasitics of this routed database, including fresh ECO sign-off."""
    routed_spef = base / (db.stem + ".spef")
    if routed_spef.is_file():
        return {"SPEF": routed_spef.relative_to(kit)}
    corners = {f"SPEF_{corner.upper()}": so / corner / "rcx.spef" for corner in ("tt", "ff")}
    if not all(path.is_file() for path in corners.values()):
        return {}
    try:
        receipt = json.loads((so / "signoff.json").read_text())
        if receipt.get("inputs", {}).get("odb_sha256") != odb_sha256(db):
            return {}
        return {key: path.resolve().relative_to(kit) for key, path in corners.items()}
    except (OSError, ValueError):
        return {}


def pair_sdc_frame(kit, so):
    """The archived sign-off constraints, including an FF-only tap overlay when it was actually read."""
    files = {}
    try:
        golden = so / "tt" / "sdcdir" / "golden.sdc"
        if golden.is_file():
            files["SDC"] = golden.resolve().relative_to(kit)
        overlay = so / "ff" / "sdcdir" / "core_taps_ff.sdc"
        session = so / "ff" / "session.tcl"
        if (overlay.is_file() and session.is_file()
                and "read_sdc /sdc/core_taps_ff.sdc" in session.read_text().splitlines()):
            files["CR_OVERLAY"] = overlay.resolve().relative_to(kit)
    except (OSError, ValueError):
        pass
    return files


def pairs_dump(kit, base, so, out, smax=150):
    """extracted launch/capture pairs of the routed DB (clk_rebal_dump.tcl, both corners); the DB and SPEF must sit under KIT"""
    try:
        rel = base.resolve().relative_to(kit.resolve())
    except ValueError:
        return False, {"error": "routed base %s is not under the kit %s (the dump mounts the kit only)" % (base, kit)}
    db = "6_final.odb" if (base / "6_final.odb").is_file() else "5_route.odb"
    spefs = pair_spefs(kit, base, so, base / db)
    out.mkdir(parents=True, exist_ok=True)
    spec = out / "spec"
    values = {"K": kit, "DB": rel / db, "SDC": rel / (db[:-4] + ".sdc"),
              "OUT": out, "CR_SMAX_S": smax, "CR_SMAX_H": smax, **spefs}
    values.update(pair_sdc_frame(kit, so))
    if nomcap := nomcap_dir(so):
        values["NOMCAP"] = nomcap
    spec.write_text("".join(f"{key}={shlex.quote(str(value))}\n" for key, value in values.items()))
    rc = sh(["bash", HERE / "clk_rebal_run.sh", spec], out / "dump.log")
    ok = (out / "pairs_TT_max.tsv").is_file() and (out / "pairs_FF_min.tsv").is_file() and (out / "sinks_FF.tsv").is_file()
    return ok, {"rc": rc, "spef": bool(spefs)}


def out_not_under_kit(kit, out):
    """-> the refusal line when the step tree `out` is not inside `kit`, else ''.  The clock step dumps launch/capture pairs in a container
    that mounts ONLY the kit (pairs_dump), so a routed database outside the kit cannot be read there.  With --out outside the kit the first
    clock step still works (the base is the kit's own routed database) and every later one refuses, once a kept pad / setup round has moved
    the base into --out: the lever silently stops being available after the first improvement, and the refusal names a condition rather than
    the two paths (SIGN-QC-HEAD-R2 12-16, hd_lep0N_w: 4 clock steps lost this way).  The tool's own default, <kit>/s2close, always passes."""
    try:
        Path(out).resolve().relative_to(Path(kit).resolve())
    except ValueError:
        return ("--out %s is not under --kit %s: the clock step mounts only the kit, so every clock step after the first kept round would "
                "refuse to read the routed database. Use --out %s (the default) or a directory under the kit."
                % (Path(out).resolve(), Path(kit).resolve(), Path(kit).resolve() / "s2close"))
    return ""


def mem_available_gb(path="/proc/meminfo"):
    try:
        for ln in open(path):
            if ln.startswith("MemAvailable:"):
                return int(ln.split()[1]) / 2 ** 20
    except (OSError, ValueError, IndexError):
        pass
    return None


MEMORY_WAIT_MAX_S = 7200


def wait_for_memory(need_gb, poll_s=60, max_s=MEMORY_WAIT_MAX_S, read=mem_available_gb, sleep=None):
    """hold a heavy step until the host really has need_gb free (the young stage-2 containers are the first an out-of-memory host
    loses: five incremental routes died that way on 12-06).  Returns the seconds waited; gives up after max_s and lets the step try."""
    import time
    sleep = sleep or time.sleep
    t = 0
    while t < max_s:
        a = read()
        if a is None or a >= need_gb:
            break
        sleep(poll_s); t += poll_s
    return t


def memory_wait(need_gb, wait=None, read=mem_available_gb, max_s=MEMORY_WAIT_MAX_S):
    """-> {need_gb, mem_available_start_gb, mem_available_end_gb, waited_for_memory_s, enough}: wait_for_memory plus what it saw.
    enough is False only when the wait ran out (max_s) with the host still under need_gb: the step must NOT start then (S81-COL-STAGE2 12-24: 37 insert
    containers were killed rc 137 after the wait gave up and the step tried with 19 to 47 GB free against a 64 GB need).  An unreadable
    /proc/meminfo (None) counts as enough, as before."""
    start = read()
    waited = (wait or wait_for_memory)(need_gb)
    end = read()
    return {"need_gb": need_gb, "mem_available_start_gb": start, "mem_available_end_gb": end, "waited_for_memory_s": waited,
            "enough": waited < max_s or end is None or end >= need_gb}


def cgroup_memory_peak_gb(root="/sys/fs/cgroup", self_cgroup="/proc/self/cgroup"):
    """peak memory (GB) of the cgroup this driver runs in (cgroup v2 memory.peak, the ot-run container), or None.  The insert / route containers
    the driver starts are siblings, not children: this is the driver's own container, recorded as memory_peak_source."""
    try:
        rel = ""
        for ln in open(self_cgroup):
            if ln.startswith("0::"):
                rel = ln.strip()[3:]
        v = (Path(root) / rel.lstrip("/") / "memory.peak").read_text().strip()
        return round(int(v) / 2 ** 30, 2)
    except (OSError, ValueError):
        return None


def record_memory(out, mem, peak_gb, create=False):
    """merge the memory facts into OUT/RESULT.json atomically; never raises.  A step that left no RESULT.json keeps meaning "none" (the
    runner's rc decides, and an unreadable one was renamed .bad): the facts then go to OUT/MEMORY.json, only when OUT exists (or create)."""
    out = Path(out)
    f = out / "RESULT.json"
    try:
        facts = dict(mem, memory_peak_gb=peak_gb, memory_peak_source="driver cgroup memory.peak" if peak_gb is not None else "unavailable")
        facts.pop("enough", None)
        target = f
        try:
            cur = json.loads(f.read_text())
            if not isinstance(cur, dict):
                return
        except FileNotFoundError:
            cur, target = {}, (f if create else out / "MEMORY.json")
            if not create and not out.is_dir():
                return
        cur.update(facts)
        out.mkdir(parents=True, exist_ok=True)
        tmp = target.with_name(target.name + ".tmp%d" % os.getpid())
        tmp.write_text(json.dumps(cur, indent=1) + "\n")
        os.replace(tmp, target)
    except (OSError, ValueError):
        pass


NOT_RUN_MEMORY_RC = 75


def not_run_memory(res):
    return bool(res.get("not_run_memory"))


def killed_route(res, out):
    """pure-ish: the ECO ended because its incremental route stopped without an error line of its own (killed: memory)"""
    if not str(res.get("why", "")).startswith("incremental route failed"):
        return False
    log = Path(out) / "ins" / "route.log"
    try:
        tail = log.read_text(errors="replace")[-4000:]
    except OSError:
        return True
    match = re.search(r"^OT_HEI_ROUTE_EXIT rc (\d+)\b", tail, re.M)
    if match and int(match.group(1)) not in (137, 143):
        return False
    return not any(k in tail for k in ("[ERROR", "Error:", "OT_HEI_ROUTE_DONE"))


def killed_insert(res):
    """the ECO ended because its INSERT container was killed (earlyoom / docker kill, rc 137 or 143): nothing is wrong with the plan, run it again.  Not the setup step's own S2S_FRAME_UNRELIABLE refusal.
    Known limits: a DELIBERATE `docker stop` of the container (operator, eco_loop.stop_eco_container, a hold) also ends rc 137 / 143 and is retried too; a killed docker CLIENT (negative rc) is
    not recognised (clients sit at adj -100, so it is rare)."""
    why = str(res.get("why", ""))
    return why.startswith("insert failed") and ("SIGKILL" in why or "SIGTERM" in why) and "S2S_FRAME_UNRELIABLE" not in why


def eco(kit, base, name, so, out, threads, plan_file, insert_tcl=None, tries=3, need_gb=64, corner="ff", sign_image=None, extra_nets=False):
    """one ECO step (insert -> incremental route -> refill -> sign-off); a route or insert that was killed is run again (up to tries) in a new
    directory, each time after the host has need_gb really free"""
    rc, res = 3, {}
    previous = None
    for k in range(tries):
        o = out if k == 0 else out.with_name("%s_try%d" % (out.name, k + 1))
        mem = memory_wait(need_gb)
        waited = mem["waited_for_memory_s"]
        if not mem["enough"]:
            # the host never reached need_gb: starting anyway is what got 37 inserts killed.  Nothing was started, so the kit is as it was and the run can be started again.
            why = ("NOT-RUN MEMORY: host MemAvailable %.0f GB after waiting %d s, the step needs %g GB; nothing was started, the kit is resumable (start the run again on a host with room)"
                   % (mem["mem_available_end_gb"], waited, need_gb))
            print("S2CLOSE " + why, flush=True)
            res = {"why": why, "not_run_memory": True, "dir": str(o), "attempt": k + 1}
            record_memory(o, dict(mem, **res), cgroup_memory_peak_gb(), create=True)
            return NOT_RUN_MEMORY_RC, dict(res, **{x: mem[x] for x in ("mem_available_start_gb", "waited_for_memory_s")})
        restart = {"resume_from": previous} if previous is not None else {}
        rc, res = eco_once(kit, base, name, so, o, threads, plan_file, insert_tcl,
                           **dict(restart, **({"corner": corner} if corner != "ff" else {}), **({"sign_image": sign_image} if sign_image else {}),
                                 **({"extra_nets": True} if extra_nets else {})))
        res["dir"], res["waited_for_memory_s"], res["attempt"] = str(o), waited, k + 1
        record_memory(o, mem, cgroup_memory_peak_gb())          # on success and on failure: RESULT.json carries the wait, MemAvailable at start and the memory peak
        if rc == 3 and killed_insert(res):
            print("S2CLOSE insert killed (attempt %d of %d): %s" % (k + 1, tries, o), flush=True)
            # no insert checkpoint exists: a resumed attempt skips the insert, so `previous` is already None whenever an insert runs; the next attempt starts the step again, after the host has room
            continue
        if not (rc == 3 and killed_route(res, o)):
            break
        print("S2CLOSE route killed without an error (attempt %d of %d): %s" % (k + 1, tries, o), flush=True)
        routed = Path(base) / "6_final.odb"
        if not routed.is_file():
            routed = Path(base) / "5_route.odb"
        if HR.route_checkpoint(o, base, kit, name, routed) and (previous is None or HR.grt_checkpoint(o) is not None):
            previous = o
    return rc, res


def die_spots_file(name):
    """COORD 12-10: the die clock-spot list of a HEAD block type (die_spots/s81_head/<type>.tsv, or $OT_DIE_SPOTS_DIR), or None; the pads / clock ECO of a HEAD unit keeps off those spots by default
    (OT_S2_DIE_SPOTS=0 turns it off)"""
    if os.environ.get("OT_S2_DIE_SPOTS", "1") == "0":
        return None
    t = re.sub(r"^dp_", "", str(name))
    root = Path(os.environ.get("OT_DIE_SPOTS_DIR") or HERE / "die_spots") / "s81_head"
    f = root / (t + ".tsv")
    return f if t.startswith("hd_") and f.is_file() else None


def eco_once(kit, base, name, so, out, threads, plan_file, insert_tcl=None, resume_from=None, corner="ff", sign_image=None, extra_nets=False):
    cmd = [sys.executable, "-I", HERE / "hold_eco_internal_run.py", "--base", base, "--kit", kit, "--name", name, "--out", out,
           "--first-signoff", so, "--threads", threads, "--plan-file", plan_file, "--max-ends", 10 ** 7, "--max-worst-ps", 10 ** 7,
           "--min-setup-room-ps", GS, "--slot-radius-um", SLOT_RADIUS_UM,
           "--skip-setup-room"]             # pad_plan() judged the room (an end with no TT path, e.g. a macro data pin, pays any count); the sign-off after decides
    ds = die_spots_file(name)
    if ds is not None:
        cmd += ["--die-spots", ds]
    if HEI_ALLOW_CONGESTION > 0:
        cmd += ["--allow-congestion", HEI_ALLOW_CONGESTION]
    if HEI_AVOID_FROZEN_M2 and not insert_tcl:
        cmd += ["--avoid-frozen-m2"]
    if HEI_FREEZE_UNRELATED:
        cmd += ["--freeze-unrelated"]
        if HEI_RELEASE_PASS:
            cmd += ["--release-pass"]
    else:
        cmd += ["--no-freeze-unrelated"]                  # the run's default is the frozen route: the plain one is asked for by name
    if HEI_DRT_END_ITER > 0:
        cmd += ["--drt-end-iter", HEI_DRT_END_ITER]
    if HEI_EXTRA_NETS and extra_nets:
        cmd += ["--extra-nets", HEI_EXTRA_NETS]
    if insert_tcl:
        cmd += ["--insert-tcl", insert_tcl, "--insert-corner", corner]
    if resume_from is not None:
        cmd += ["--resume-route-from", resume_from]
    if sign_image:                                  # the ECO's own sign-off uses the image the driver signs with (the re-measure does too)
        cmd += ["--sign-image", sign_image]
    rc = sh(cmd, str(out) + ".log")
    return read_step_result(out, rc)


def read_step_result(out, rc):
    """-> (rc, res) of one ECO step from OUT/RESULT.json.  STAGE2-RESULT 12-17 (t12le, epyc8): a RESULT.json left at 0 bytes by the 12-14
    i2_clock step made every later start of this driver die in json.loads (JSONDecodeError: 61 of 64 restarts 12-14 22:13 .. 12-17 01:37),
    and each restart re-ran the first sign-off.  An empty or unparsable (or non-object) RESULT.json is now a FAILED STEP with its reason:
    the file is renamed RESULT.json.bad.<epoch> (kept as evidence, never read again) and the loop's failed-step policy goes on (rc 3 when
    the runner itself said 0 / 1).  No RESULT.json at all keeps the old meaning (res {}, the runner's rc decides)."""
    f = Path(out) / "RESULT.json"
    if not f.is_file():
        return rc, {}
    try:
        raw = f.read_bytes()
    except OSError as e:
        raw, err = None, e
    else:
        try:
            res = json.loads(raw)
            if isinstance(res, dict):
                return rc, res
            err = ValueError("RESULT.json is a %s, not an object" % type(res).__name__)
        except ValueError as e:
            err = e
    bad = f.with_name("RESULT.json.bad.%d" % time.time_ns())
    try:
        os.replace(f, bad)
        where = "renamed to %s" % bad.name
    except OSError as e:
        where = "could not be renamed (%s)" % type(e).__name__
    why = "step RESULT.json %s (%s bytes, %s: %s); %s: the step is FAILED" % (
        "empty" if raw == b"" else "unreadable" if raw is None else "unparsable", "?" if raw is None else len(raw),
        type(err).__name__, str(err)[:120], where)
    print("S2CLOSE " + why, flush=True)
    return (3 if rc in (0, 1) else rc), {"why": why, "result_json_bad": str(bad)}


def stage_db(base):
    """the pre-route stage database the register loop works on: the CTS one (new flops get a clock leaf and a legal seat, the route
    restarts at global route), else the placed one (restart at CTS)"""
    for n in ("4_cts.odb", "5_1_grt.odb", "3_place.odb"):       # 5_1_grt: a kit that kept no CTS database (KV core kits); the route restarts at detail route
        if (base / n).is_file():
            return n
    return None


def can_register(kit, base):
    """the register step can run to its end: a runner beside the kit and a CTS (or GRT) database to restart from"""
    gen = Path(kit).parent
    return any((gen / r).is_file() for r in ("run_kit.sh", "run_kit_kv.sh")) and str(stage_db(Path(base))).startswith(("4_", "5_1")) \
        and (HERE / "autoclose_run.sh").is_file()


def wide_hold_table(so, d, guard):
    """COORD 12-10 (lep_west whack-a-mole): the sign-off's FF endpoint table lists only the ends at or below 0 ps, but a pad route moves its
    neighbours by 1-2 ps, so ends just above 0 flip.  Re-run the sign-off's own FF session with that table cut at +guard ps (a copy of its
    dump dir, fresh container name) -> {end: ff slack} read like read_signoff's ff rows, or None when the session wrote no table."""
    so, d = Path(so), Path(d)
    if (d / "ep_ff.tsv").is_file():
        d_ok = True
    else:
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(so / "ff", d, symlinks=True, ignore=shutil.ignore_patterns("rcx.spef"))
        sess = (so / "ff" / "session.tcl").read_text()
        old = "find_timing_paths -path_delay min -slack_max 0 -group_path_count 1000000 -unique_paths_to_endpoint -sort_by_slack"
        if sess.count(old) != 1:
            return None
        (d / "session.tcl").write_text(sess.replace(old, old.replace("-slack_max 0", "-slack_max %g" % guard)))
        (d / "ep_ff.tsv").unlink(missing_ok=True)
        cmd = (so / "ff" / "cmd.sh").read_text()
        (d / "cmd.sh").write_text(HR.retarget_cmd(cmd, str(so / "ff"), str(d), "s2wide_%d" % os.getpid()))
        # the copied session extracts the parasitics again and writes its own rcx.spef into the copy
        sh(["bash", d / "cmd.sh"], str(d) + ".log")
    f = d / "ep_ff.tsv"
    if not f.is_file():
        return None
    return read_hold_rows(d)


def verdict_of(so):
    j, _gap = load_record(so)
    return j.get("verdict") if j is not None else None


KILL_RC = (137, 143, -9, -15)   # SIGKILL / SIGTERM (shell 128+n, or subprocess -n): memory or docker kill, not a design result
INFRA_TRIES = 2                 # re-measures of one ECO database whose sign-off was killed
_KILL_RE = re.compile(r"\brc[ =:]*(137|143)\b")


def killed_signoff(so, rc=None):
    """-> why, when an ECO's sign-off record is incomplete ONLY because a subprocess of it was killed (rc 137 / 143), else ''.
    SIGN-QC-HEAD-R2 12-15 (R73): an OOM kill of the short scan or of the record left 'short scan NOT RUN' and the step RESTOREd a routed,
    DRC-0 pad ECO (sle_sc_v1__cl7479a5ec, slw_stm_v1__cle34a73c3, sle_stm_v2__cl55be2264 on 12-12); the same database re-measured later
    SIGNED.  A record that says why it failed (an error of its own) is a design / tool result and stays a step failure.
    rc = the exit status of the sign-off process that should have written the record.  With no (or an unreadable) record it is a kill ONLY
    when rc is a kill signal: signoff.py's own refusals (e.g. 'signoff: no SDC') print no error line the log check knows, and must never be
    retried as infrastructure (#52 review follow-up).  rc None (a RESULT.json from a runner older than final_signoff_rc) keeps the old rule:
    a log with no error line of its own.  A missing log is never a kill (nothing says what happened)."""
    so = Path(so)
    try:
        j = json.loads((so / "signoff.json").read_text())
    except (OSError, ValueError) as e:              # no record, or one cut short by the kill: the process must have been killed
        if rc is not None and rc not in KILL_RC:
            return ""
        log = Path(str(so) + ".log")                # a re-measure's own log (so_out_retryN.log), else the ECO runner's so.log
        log = log if log.is_file() else so.parent / "so.log"
        if not log.is_file() or signoff_error(log, so):
            return ""
        return "sign-off %s (rc %s, killed)" % ("wrote no signoff.json" if isinstance(e, OSError) else "left an unreadable signoff.json", rc)
    if not isinstance(j, dict):                     # an object-less record is a measurement gap (measurement_gap), not a kill
        return ""
    for name, c in sorted(_d(j.get("checks")).items()):
        if isinstance(c, dict) and c.get("verdict") == "NOT RUN" and _KILL_RE.search(str(c.get("reason") or "")):
            return "%s NOT RUN (%s)" % (name, str(c.get("reason"))[:120])
    for r in (j.get("reasons") if isinstance(j.get("reasons"), list) else []):
        if "NOT RUN" in str(r) and _KILL_RE.search(str(r)):
            return str(r)[:160]
    return ""


def eco_routed_base(res, eco_dir):
    """the base directory holding the ECO's routed database: the runner's final_routed_db, else the one its sign-off staged (a runner whose
    sign-off died before it wrote final_routed_db), else None"""
    if res.get("final_routed_db") and Path(res["final_routed_db"]).is_file():
        return Path(res["final_routed_db"]).parent
    hits = sorted(Path(eco_dir).glob("so_run/results/*/*/base/6_final.odb"))
    return hits[0].parent if len(hits) == 1 else None


def remeasure_allowed(rc, res):
    """the runner's own result leaves only the measurement open: it measured (rc 0 / 1), or its one rc-3 reason is the missing record.
    Any other rc 3 is the runner's verdict on the ECO itself and is never replaced by a re-measure."""
    return rc in (0, 1) or str(res.get("why") or "").startswith("final sign-off wrote no signoff.json")


def signed_by_tool(so):
    """the runner's own judgement of a record (hold_eco_internal_run: signoff.py verdict rc 0 = SIGNED)"""
    sj = Path(so) / "signoff.json"
    if not sj.is_file():
        return False
    return subprocess.run([sys.executable, "-I", str(HERE / "signoff.py"), "verdict", str(sj)], capture_output=True).returncode == 0


def next_retry_dir(parent):
    """the next so_out_retryN that does not exist yet: an earlier retry record (a resumed run in the same tree) is never written into"""
    n = 1
    while (Path(parent) / ("so_out_retry%d" % n)).exists() or Path(str(Path(parent) / ("so_out_retry%d" % n)) + ".log").exists():
        n += 1
    return Path(parent) / ("so_out_retry%d" % n)


def remeasure_killed(kit, name, image, res, eco_dir, so, tries=INFRA_TRIES, need_gb=64, run=None, wait=None, judge=None):
    """re-run the ECO database's own minimal sign-off while the record says only that a subprocess was killed; each try writes a NEW
    directory (so_out_retryN: a record is never overwritten) after the host has need_gb free.  -> (so, rc, attempts [{attempt, why, db, so}])
    rc 0 = SIGNED, 1 = measured but not signed, 3 = still killed / nothing to re-measure, 4 = the re-measure was refused (no record, not a
    kill: attempts[-1]['refused'] says why).  The ECO database itself is never touched."""
    run = run or sh
    wait = wait or wait_for_memory
    judge = judge or signed_by_tool
    so, attempts = Path(so), []
    why = killed_signoff(so, res.get("final_signoff_rc"))
    if not why:
        return so, None, attempts
    for k in range(tries):
        routed = eco_routed_base(res, eco_dir)
        if routed is None:
            attempts.append({"attempt": k + 1, "why": why, "db": None, "so": None})
            break
        new = next_retry_dir(so.parent)
        attempts.append({"attempt": k + 1, "why": why, "db": str(routed / "6_final.odb"), "so": str(new)})
        print("S2CLOSE INFRA-RETRY sign-off killed (%s): re-measure %d of %d of %s" % (why, k + 1, tries, routed), flush=True)
        wait(need_gb)
        env = dict(os.environ, OT_SIGNOFF_PROFILE="minimal")           # the environment the runner gives its final sign-off of an edited db
        env.setdefault("OT_ROUTE_BIND_BUDGET_S", "10800")
        rc_s = run(HR.signoff_cmd(HERE.parent.parent, routed, kit, name, new, image), str(new) + ".log", env=env, cwd=str(HERE.parent.parent))
        so = new
        why = killed_signoff(so, rc_s)
        if why:
            continue
        if not (so / "signoff.json").is_file():                     # refused (no SDC, bad kit ...): a real result of its own, not a kill
            attempts[-1]["refused"] = "re-measure wrote no record (rc %s, %s)" % (rc_s, signoff_error(str(so) + ".log", so) or "no error line")
            return so, 4, attempts
        res["final_routed_db"] = str(routed / "6_final.odb")             # the database just measured, never a stale path
        return so, (0 if judge(so) else 1), attempts
    return so, 3, attempts


def remeasure_checkpoints(s2close_json, image=None, run=None, wait=None, judge=None, need_gb=64, tries=INFRA_TRIES):
    """`stage2_close.py remeasure`: measure again every ECO database an earlier run left in S2CLOSE.json infra_checkpoints (its sign-off was
    killed), up to `tries` times each (wait for memory first), each try into a new so_out_retryN beside the killed record, with the image the
    run signed with (S2CLOSE.json sign_image) unless one is given.  S2CLOSE.json is never rewritten: INFRA_REMEASURE.json beside it keeps one
    entry per invocation (earlier entries are kept) and is written after every checkpoint, so a later error loses nothing.  A checkpoint
    whose database is gone reads NO DATABASE; a refused sign-off NO RECORD (rc N); an exception ERROR.  -> this invocation's results"""
    run, wait, judge = run or sh, wait or wait_for_memory, judge or signed_by_tool
    f = Path(s2close_json)
    rec = json.loads(f.read_text())
    kit, name = Path(rec["kit"]), rec["name"]
    image = image or rec.get("sign_image") or "openroad/orfs:latest"
    out_f = f.parent / "INFRA_REMEASURE.json"
    try:
        runs = json.loads(out_f.read_text()).get("runs") or []
    except (OSError, ValueError, AttributeError):
        runs = []
    entry = {"s2close": str(f), "image": image, "started": time.strftime("%Y-%m-%dT%H:%M:%S"), "results": []}
    runs.append(entry)

    def save():
        out_f.write_text(json.dumps({"runs": runs}, indent=1) + "\n")

    for ck in rec.get("infra_checkpoints") or []:
        r = dict(ck, attempts=[])
        entry["results"].append(r)
        try:
            db = Path(ck.get("db") or "")
            if not db.is_file():
                r["result"] = "NO DATABASE (%s)" % (ck.get("db") or "none recorded")
                continue
            par = db.parents
            eco_dir = par[5] if len(par) > 5 and par[3].name == "results" and par[4].name == "so_run" else db.parent
            for _k in range(tries):
                new = next_retry_dir(eco_dir)
                wait(need_gb)
                env = dict(os.environ, OT_SIGNOFF_PROFILE="minimal")
                env.setdefault("OT_ROUTE_BIND_BUDGET_S", "10800")
                rc_s = run(HR.signoff_cmd(HERE.parent.parent, db.parent, kit, name, new, image), str(new) + ".log", env=env,
                           cwd=str(HERE.parent.parent))
                r["attempts"].append({"signoff": str(new), "rc": rc_s})
                r["signoff"] = str(new)
                why = killed_signoff(new, rc_s)
                if why:
                    r["result"] = "STILL KILLED: %s" % why
                    continue
                if not (new / "signoff.json").is_file():
                    r["result"] = "NO RECORD (rc %s, %s)" % (rc_s, signoff_error(str(new) + ".log", new) or "no error line")
                    break
                r["result"] = "SIGNED" if judge(new) else "NOT SIGNED"
                ff, tt = read_signoff(new)
                r["measured"] = summary(classify(ff, tt)) if tt else None
                break
        except (Exception, SystemExit) as e:                    # noqa: BLE001 - one bad checkpoint never loses the others' results
            r["result"] = "ERROR: %s: %s" % (type(e).__name__, str(e)[:200])
        finally:
            save()
    save()
    return entry["results"]


def killed_pairs(info, out):
    """True when the clock pair dump stopped because its container was killed (rc 137 / 143 in the rc or in its log)"""
    if info.get("rc") in KILL_RC:
        return True
    try:
        return bool(_KILL_RE.search(Path(out, "dump.log").read_text(errors="replace")[-4000:]))
    except OSError:
        return False


def setup_changes(eco_dir):
    """the setup repair's change list summarised for the stage-2 record: counts by kind and EVERY VT change (COORD 12-09)"""
    f = Path(eco_dir) / "ins" / "setup_repair.tsv"
    if not f.is_file():
        return {"changes": None}
    rows = [ln.split("\t") for ln in f.read_text().splitlines()[1:] if ln]
    kinds = {}
    for r in rows:
        kinds[r[1]] = kinds.get(r[1], 0) + 1
    vt = [{"inst": r[0], "from": r[2], "to": r[3]} for r in rows if len(r) >= 6 and r[1] == "SIZED" and r[4] != r[5]]
    return {"changes": kinds, "vt_changes": vt, "list": str(f)}


def register_reason(kit, base):
    """why the register step cannot run on this database ("" = it can): written to S2CLOSE.json, COORD 12-09 asked why a 170-185 end 'register stage' verdict did not run"""
    gen = Path(kit).parent
    if not any((gen / r).is_file() for r in ("run_kit.sh", "run_kit_kv.sh")):
        return "no run_kit.sh / run_kit_kv.sh beside the kit (%s)" % gen
    sd = stage_db(Path(base))
    if sd is None:
        return "no 4_cts.odb / 5_1_grt.odb / 3_place.odb in the routed base %s (the register loop restarts from a pre-route stage database)" % base
    if not sd.startswith(("4_", "5_1")):
        return "only %s in the routed base: the register restart needs a CTS or GRT database" % sd
    if not (HERE / "autoclose_run.sh").is_file():
        return "autoclose_run.sh missing from the tool tree"
    return ""


# COORD ruling 12-08: leaf_affinity is off in stage 1 and no ECO can apply it, so a HEAD / QC block that fails internal hold and was
# built without it gets one CTS rebuild with it, in a private copy (the exported kit is never written)
AFF_DIE = re.compile(r"^(dp_)?(hd_|cbn_|cbf_|cbx_|cbk|sle_|slw_|slc_|coll_|su_)")


def affinity_skipped(design, kit_path, cfg_text, cts_logs):
    """pure: HEAD / QC block, affinity not asked for in config.mk, and its CTS log shows stage 1 skipped it"""
    if not (AFF_DIE.match(design) or re.search(r"/(qwen_compute|s81_head)/", str(kit_path))):
        return False
    if re.search(r"(?m)^(?:override\s+)?export\s+OT_LEAF_AFFINITY\s*[:?]?=\s*1\s*$", cfg_text):
        return False
    return any("STAGE1-FAST skip leaf_affinity.tcl" in t for t in cts_logs)


def can_affinity(kit, base, name):
    kit, gen = Path(kit), Path(kit).parent
    if not (kit / "config.mk").is_file() or not (Path(base) / "3_place.odb").is_file() or not list(kit.glob("stage1*/signoff.json")):
        return False
    if not any((gen / r).is_file() for r in ("run_kit.sh", "run_kit_kv.sh")):
        return False
    logs = [f.read_text(errors="replace") for f in kit.glob("run/logs/*/*/base/4_*.log")]
    return affinity_skipped(name, kit, (kit / "config.mk").read_text(errors="replace"), logs)


def own_copy(f):
    """give a hard-linked file its own inode, so that writing the copy never writes the original"""
    if f.is_file():
        data, mode, st = f.read_bytes(), f.stat().st_mode, f.stat()
        f.unlink()
        f.write_bytes(data)
        os.chmod(f, mode | 0o200)
        os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns))


def affinity_fork(kit, base, launch=True):
    """a private copy of the kit rebuilt from CTS with OT_LEAF_AFFINITY=1 (stage1_resume.py --stage 2 --mode cts)"""
    kit, base = Path(kit), Path(base)
    gen = kit.parent
    fgen = gen.with_name(gen.name + "__s2aff")
    fkit = fgen / kit.name
    if fgen.exists():
        return {"why": "%s exists (an earlier affinity copy of this kit)" % fgen}
    fgen.mkdir(parents=True)
    for f in gen.iterdir():
        if f.is_file() and f.stat().st_size < (8 << 20):
            shutil.copy2(f, fgen / f.name)
    if not link_tree(kit, fkit, base=base, discard=("4_", "5_", "6_", "route")):
        return {"why": "copy of the kit failed"}
    for d in list(fkit.glob("s2*")) + list(fkit.glob("signoff*")) + [fkit / n for n in ("resume.json", "resume_auto_none.json", ".no_stage2", ".resume_from")]:
        if d.is_dir():
            shutil.rmtree(d, ignore_errors=True)
        elif d.exists() and d.suffix != ".py":
            d.unlink()
    for n in ("config.mk", "leaf_affinity.tcl", "STAGE1_ADVISORY.log"):
        own_copy(fkit / n)
    for f in fkit.glob("run/logs/*/*/base/*"):
        if f.name.startswith(("4_", "5_", "6_")):
            f.unlink()
    write_baseline(fkit)
    cmd = [sys.executable, "-I", str(HERE.parent / "autopilot" / "stage1_resume.py"), str(fkit), "--stage", "2", "--mode", "cts",
           "--from", "cts", "--set", "OT_LEAF_AFFINITY=1", "--priority", "none", "--launch"]
    out = {"fork": str(fkit), "cmd": " ".join(cmd)}
    # COORD ruling (LAYER-DEFAULT 12-17): a stage-2 sign-off fork of an ALREADY ROUTED kit that sits below M9 is admitted with an auto-recorded reason (an owner-exception
    # class created by COORD for sign-off).  Decided on the SOURCE kit (its routed database), stage 2 only; the reason is recorded in the fork's stack_ceiling.json, passed
    # to the launcher, and one line goes to the hub-readable LOW-STACK-SIGNOFF.tsv when the fork launches.
    env = dict(os.environ)
    try:
        sys.path.insert(0, str(HERE.parent / "fleet"))
        import low_stack_signoff as LSS
        low = LSS.grant(kit, kit.name, 2)
    except Exception:
        low = {}
    if low:
        LSS.write_fork_receipt(fkit, low["OT_ALLOW_LOW_STACK_REASON"])
        env.update(low)
        out["low_stack_signoff"] = low["OT_ALLOW_LOW_STACK_REASON"]
    if launch:
        if low:
            where = LSS.record(kit.name, str(kit), str(fkit), low["OT_ALLOW_LOW_STACK_REASON"])
            out["low_stack_signoff_recorded"] = where
            if not where:      # the hub list could not be written: keep the line beside the fork, loudly
                print("S2CLOSE WARN LOW-STACK-SIGNOFF could not be recorded on the hub; kept in %s" % (fgen / "LOW-STACK-SIGNOFF.tsv"), flush=True)
                with open(fgen / "LOW-STACK-SIGNOFF.tsv", "a") as fh:
                    fh.write(LSS._row(kit.name, str(kit), str(fkit), os.uname().nodename, low["OT_ALLOW_LOW_STACK_REASON"], time.time()) + "\n")
        log = open(fgen / "s2_affinity_resume.log", "w")
        subprocess.Popen(["setsid"] + cmd, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, cwd=str(fgen), env=env)
        out["launched"] = str(fgen / "s2_affinity_resume.log")
    return out


def acl_iters(tsv):
    """pure-ish: (stage-frame WNS of iteration 0, flops added in total) from the register loop's iters.tsv.  A "rollback" row undoes
    the iteration before it (SIGN-QC-HEAD 12-07: 2169 rolled-back flops were reported as inserted and the unchanged netlist re-routed)."""
    rows = []
    for r in read_tsv(tsv):
        if r and r[0] == "rollback" and rows:
            rows.pop()
        elif r and r[0].lstrip("-").isdigit() and len(r) >= 5:
            rows.append(r)
    if not rows:
        return None, 0
    try:
        return float(rows[0][1]), int(float(rows[-1][4]))
    except ValueError:
        return None, 0


def register_target(frame_wns, extracted_wns, gate=GS, guard=10.0):
    """pure: the slack below which the register loop cuts in the stage frame, so that an end failing the gate on extraction is cut:
    gate + (frame - extracted) + guard"""
    return gate + max(0.0, frame_wns - extracted_wns) + guard


def odb_sha256(p):
    import hashlib
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def matching_signoff(kit, routed, given=None):
    """the newest timing sign-off directory (ff/ep_ff.tsv + tt/ep_tt.tsv) whose record names THIS routed database (inputs.odb_sha256), else
    None: an older record of another database must never be read as this block's timing (first automatic runs 12-06 passed kits on
    KIT/signoff without that check)."""
    cands = [Path(given)] if given else sorted((p.parent for p in Path(kit).glob("signoff*/signoff.json")), key=lambda p: -p.stat().st_mtime)
    sha = None
    for so in cands:
        rec, _gap = load_record(so)
        if rec is None:
            continue
        if not ((so / "tt" / "ep_tt.tsv").is_file() and (so / "ff" / "ep_ff.tsv").is_file()):
            continue
        want = _d(rec.get("inputs")).get("odb_sha256")
        if not want:
            continue
        sha = sha or odb_sha256(routed)
        if want == sha:
            return so
    return None


# STAGE2-SO0 12-17 (t12le, epyc8: 68 first sign-offs in OUT/so0 in 64 restarts, which filled epyc9): matching_signoff() looks only in
# KIT/signoff*/ (or --first-signoff), never in this driver's own OUT/so0, so every start signed off again.  OUT/so0 is now reused when the
# inputs it was made from match the current ones BY SHA.  The record alone cannot say that: signoff.json "inputs" carries odb_sha256 but
# the SDC only as a path ("sdc": ".../constraint.sdc", no sha), the image as {"tag", "id"}, "tool_commit" null, and liberty shas only for
# the clock-endpoint models.  So the driver writes its own manifest, OUT/so0/S2_SO0_INPUTS.json, after a first sign-off that left the
# timing tables and a trusted record, and reuses so0 only when every entry of it equals the current one.
SO0_MANIFEST = "S2_SO0_INPUTS.json"
SIGNOFF_SOURCE = None       # the directory signoff.signoff_bundle_sources() lists (None = the tree signoff.py lives in; tests point it at a copy)


def _sha_or_none(p, memo={}):
    p = Path(p)
    if not p.is_file():
        return None
    st = p.stat()
    k = (str(p), st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)
    if k not in memo:
        memo[k] = odb_sha256(p)
    return memo[k]


def image_id(image):
    """the local docker image id of IMAGE (the sign-off image), or None when it cannot be read"""
    if not image:
        return None
    try:
        r = subprocess.run(["docker", "image", "inspect", "--format", "{{.Id}}", str(image)], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    if r.returncode != 0:
        return None
    return r.stdout.strip() or None


def kit_libs(kit):
    """the liberty files the kit's config.mk names inside the kit (/work/... -> KIT/...); platform libraries are in the image"""
    import signoff as SO
    cfg, kit = SO.kit_config(kit)
    if cfg is None:
        return []
    out = set()
    for tok in re.findall(r"(/work/\S+?\.lib(?:\.gz)?)\b", cfg.read_text(errors="replace")):
        p = Path(kit) / tok[len("/work/"):]
        if p.is_file():
            out.add(p)
    return sorted(out)


def signoff_tool_shas(source=None):
    """-> {bundle file: sha256} of the WHOLE sign-off tool the first sign-off runs: signoff.signoff_bundle_sources() (signoff.py and every
    file it ships into the sign-off: route_bind.py, route_digest.py, route_geom.py, clock_family.tcl, the PG / bays bundles ...), so a change
    to any of them forces a new first sign-off (#197 review B1: signoff.py alone let a changed route_bind.py reuse an old so0).  A bundle
    that cannot be listed is recorded as such (the key then never matches a good manifest, so so0 is signed again)."""
    import signoff as SO
    try:
        paths = SO.signoff_bundle_sources(source or SO.HERE, running=True)
    except (ValueError, OSError) as e:
        return {"<bundle>": "unlisted: %s" % e}
    return {n: _sha_or_none(p) for n, p in sorted(paths.items())}


def so0_inputs(kit, base, routed, image, name):
    """-> the inputs a first sign-off is made from, each by sha256 (None = absent): the routed database, the SDC signoff_cmd passes
    (KIT/constraint.sdc), the FF overlay and the routed SDC when present, the kit config.mk and every kit liberty it names, every file of
    the sign-off tool bundle (signoff_tool_shas), and the sign image (tag and LOCAL id: the same tag with another id on another host means
    another image, so a so0 made on one host is signed again on a host whose id differs); plus the fixed run settings (profile minimal,
    margin policy nominal, corners tt,ff)"""
    kit, base = Path(kit), Path(base)
    sha = {"routed_db": _sha_or_none(routed), "sdc": _sha_or_none(kit / "constraint.sdc"), "ff_overlay_sdc": _sha_or_none(kit / "core_taps_ff.sdc"),
           "routed_sdc": _sha_or_none(base / "6_final.sdc"), "config_mk": _sha_or_none(kit / "config.mk")}
    sha.update({"tool:" + n: s for n, s in signoff_tool_shas(SIGNOFF_SOURCE).items()})
    import signoff as SO
    cfg, root = SO.kit_config(kit)
    sha.update({"lib:" + str(p.relative_to(root)): _sha_or_none(p) for p in kit_libs(kit)})
    sha["effective_config"] = _sha_or_none(cfg) if cfg else None
    sha["spef"] = _sha_or_none(base / "6_final.spef")
    for n in ("ft_ports.json", "sdc_lint.json", "core_taps_ff.sdc", "pins.json",
              "core_latency.txt", "core_latency_ff.txt"):
        sha["context:" + n] = _sha_or_none(kit / n if (kit / n).is_file() else root / n)
    hooks = set(SO.KIT_TOOL_DEPENDENCIES)
    hooks.update(dep for deps in SO.KIT_TOOL_DEPENDENCIES.values() for dep in deps)
    for n in sorted(hooks | {"core_latency.json", "core_latency.txt", "core_latency_ff.txt", "kit_rtl_paths.json",
                             "pins.json", "plan_pins.json", "record.json", "KITLESS.json", "NO_SDC.json"}):
        sha["kit:" + n] = _sha_or_none(kit / n)
    for view in sorted(set(SO.signed_hard_instances(kit).values())):
        sha["child:" + view] = _sha_or_none(Path(view) / "signoff.json")
    return {"schema": "opentallas.stage2_close.so0_inputs.v3", "nomcap": os.environ.get("OT_NOMCAP", "1"), "name": str(name), "profile": "minimal", "margin_policy": "nominal",
            "corners": "tt,ff", "sign_image": image, "sign_image_id": image_id(image), "sha256": sha}


def so0_outputs(so):
    return {n: _sha_or_none(so / n) for n in ("signoff.json", "tt/ep_tt.tsv", "ff/ep_ff.tsv", "ff/ep_ff_reg.tsv")}


SO0_RUN = "S2_SO0_RUN"          # the run id of the sign-off attempt that made so0: written before the sign-off starts, copied into the manifest
SO0_KEEP_PREVIOUS = 3           # archived so0 attempts kept (small evidence only: files above SO0_ARCHIVE_MAX_BYTES are dropped)
SO0_ARCHIVE_MAX_BYTES = 64 << 20


def archive_so0(so):
    """#197 review B1: every (re-)sign starts from an EMPTY so0.  The previous attempt (a complete old run, or one killed or failed half
    way) is moved aside to so0.previous.<ns>.<pid>, so its tables and record can never be read as this attempt's.  Disk: the 68 so0 runs of
    t12le filled epyc9, so an archive keeps only its small evidence (record, tables, logs; files above SO0_ARCHIVE_MAX_BYTES, i.e. the
    generated 1 GB view liberties, are removed) and only the newest SO0_KEEP_PREVIOUS archives stay."""
    so = Path(so)
    if so.is_symlink():
        raise ValueError("refusing symlink sign-off directory %s" % so)
    if not so.exists():
        return None
    dst = so.with_name("so0.previous.%d.%d" % (time.time_ns(), os.getpid()))
    so.rename(dst)
    for f in dst.rglob("*"):
        try:
            if f.is_file() and not f.is_symlink() and f.stat().st_size > SO0_ARCHIVE_MAX_BYTES:
                f.unlink()
        except OSError:
            pass
    # Only rotate directories with the exact timestamp/PID names generated above.
    old = sorted((d for d in so.parent.glob("so0.previous.*")
                  if re.fullmatch(r"so0\.previous\.[0-9]+\.[0-9]+", d.name)
                  and not d.is_symlink() and d.is_dir()),
                 key=lambda d: tuple(map(int, d.name.split(".")[-2:])))
    for d in old[:-SO0_KEEP_PREVIOUS]:
        if d.is_dir() and not d.is_symlink():
            shutil.rmtree(d, ignore_errors=True)
    return dst


def start_so0(so):
    """-> (run id, start ns): a fresh so0 carrying the id of the attempt about to run"""
    so = Path(so)
    so.mkdir(parents=True, exist_ok=False)
    run_id = "%d.%d.%s" % (time.time_ns(), os.getpid(), os.urandom(6).hex())
    (so / SO0_RUN).write_text(run_id + "\n")
    return run_id, time.time_ns()


def so0_reuse(so, want):
    """-> None when the first sign-off in SO may be reused for the inputs WANT, else why not (it is then signed again)"""
    so = Path(so)
    if so.is_symlink():
        return "symlink sign-off directory"
    mf = so / SO0_MANIFEST
    if not mf.is_file():
        return "no %s (a first sign-off that did not finish, or one from before this check): signed again" % SO0_MANIFEST
    try:
        have = json.loads(mf.read_text())
    except (OSError, ValueError) as e:
        return "%s unreadable (%s): signed again" % (SO0_MANIFEST, type(e).__name__)
    if not isinstance(have, dict):
        return "%s is not a record: signed again" % SO0_MANIFEST
    outputs = have.pop("outputs", None)
    run_id = have.pop("run_id", None)
    try:
        here = (so / SO0_RUN).read_text().strip()
    except OSError:
        here = None
    if not run_id or here != run_id:
        return "the manifest's run id is not this so0's (%s vs %s): signed again" % (run_id, here)
    if not want.get("sign_image_id") or "tool:<bundle>" in want["sha256"]:
        return "unresolved sign-off image or bundle"
    for k in sorted(set(want) | set(have)):
        if k == "sha256":
            continue
        if have.get(k) != want.get(k):
            return "%s changed (%s -> %s): signed again" % (k, have.get(k), want.get(k))
    hs, ws = _d(have.get("sha256")), _d(want.get("sha256"))
    for k in sorted(set(hs) | set(ws)):
        if hs.get(k) != ws.get(k):
            return "input %s changed by sha (%s -> %s): signed again" % (k, str(hs.get(k))[:12], str(ws.get(k))[:12])
    if outputs != so0_outputs(so):
        return "sign-off record or timing tables changed"
    rec, gap = load_record(so)
    if rec is None:
        return "no trusted record (%s): signed again" % (gap or "no signoff.json")
    if _d(rec.get("inputs")).get("odb_sha256") != ws.get("routed_db"):
        return "the record names another database (inputs.odb_sha256 %s): signed again" % str(_d(rec.get("inputs")).get("odb_sha256"))[:12]
    if not ((so / "tt" / "ep_tt.tsv").is_file() and (so / "ff" / "ep_ff.tsv").is_file()) or not read_signoff(so)[1]:
        return "timing tables missing: signed again"
    return None


RESUME_AFTER = {"4_cts.odb": "grt", "5_1_grt.odb": "route", "3_place.odb": "cts"}
LATER = {"4_cts.odb": ("5_", "6_"), "5_1_grt.odb": ("5_2", "5_3", "5_route", "6_"), "3_place.odb": ("4_", "5_", "6_")}


def _private_file(src, dst):
    # Both tools follow file symlinks. Keep checkpoint mtimes for kit_resume.
    if os.stat(src).st_size < (1 << 20):
        return shutil.copy2(src, dst)
    subprocess.run(["cp", "-L", "--reflink=auto", "--preserve=mode,timestamps",
                    "--", str(src), str(dst)], check=True)
    return dst


def link_tree(src, dst, *, base=None, discard=()):
    """Copy a mutable resume tree with private inodes, including reports and helper scripts.

    OpenROAD truncates existing outputs in place, including files outside
    run/results.  A list of known outputs to unlink cannot isolate a fork.
    Skip expensive products that the caller would immediately discard.
    """
    src = Path(src)
    base = Path(base) if base is not None else None

    def skip(directory, names):
        directory = Path(directory)
        if directory == src:
            return [n for n in names if n.startswith(("s2", "signoff")) and (src / n).is_dir()]
        if directory == base:
            return [n for n in names if n.startswith(discard)]
        return []

    try:
        shutil.copytree(src, dst, copy_function=_private_file, ignore=skip)
    except (OSError, subprocess.CalledProcessError) as exc:
        print("S2CLOSE copy failed: %s" % exc, flush=True)
        return False
    return True


def write_baseline(kit):
    """kit_resume's content baseline (sha256 of every kit input): the fork's inputs are the original's, whatever their mtimes say; without
    it the in-place resume discards the checkpoint and rebuilds from synthesis, losing the inserted registers"""
    kit = Path(kit)
    out = {}
    for f in kit.rglob("*"):
        rel = f.relative_to(kit)
        if rel.parts[0] != "run" and f.is_file() and f.stat().st_size < (256 << 20):
            out[str(rel)] = hashlib.sha256(f.read_bytes()).hexdigest()
    (kit / ".kit_resume_inputs.json").write_text(json.dumps(out))
    return len(out)


def reroute_fork(kit, base, sd, acl, n, launch=True):
    """the register step's second half: a fork of the kit (private files, its own gen dir with the runner) whose stage database SD is the
    register loop's acl.odb, restarted through the stage-1 flow from the next stage (stage1_resume.py --from).  The routed database of
    the original kit is never touched; the fork routes as an ordinary stage-1 job and enters stage 2 again through its own run / the
    host scan.  -> dict (fork, cmd, launched | why)"""
    kit, base, acl = Path(kit), Path(base), Path(acl)
    gen = kit.parent
    runner = next((gen / r for r in ("run_kit.sh", "run_kit_kv.sh") if (gen / r).is_file()), None)
    if runner is None:
        return {"why": "no run_kit.sh next to the kit (%s): the route cannot be resumed from the register database" % gen}
    fgen = gen.with_name("%s__s2r%d" % (gen.name, n))
    fkit = fgen / kit.name
    if fgen.exists():
        return {"why": "%s exists (an earlier register fork of this kit)" % fgen}
    fgen.mkdir(parents=True)
    for f in gen.iterdir():                                   # the runner and its small helpers; never sibling kits
        if f.is_file() and f.stat().st_size < (8 << 20):
            shutil.copy2(f, fgen / f.name)
    if not link_tree(kit, fkit, base=base, discard=LATER[sd]):
        return {"why": "copy of the kit failed"}
    fbase = fkit / base.relative_to(kit)
    for d in list(fkit.glob("s2*")) + list(fkit.glob("signoff*")) + list(fkit.glob("stage1*")) + [fkit / "resume.json", fkit / "resume_auto_none.json"]:
        if d.is_dir():
            shutil.rmtree(d, ignore_errors=True)
        elif d.exists() and d.suffix != ".py":              # the runner's preflight wants signoff.py / signoff_profile.py
            d.unlink()
    (fbase / sd).unlink()
    shutil.copyfile(acl, fbase / sd)
    (fkit / "EQUIVALENCE_PENDING.json").write_text(json.dumps({"reason": "stage-2 register insertion (autoclose cut-set loop) on %s" % sd, "from": str(acl)}) + "\n")
    write_baseline(fkit)
    cmd = [sys.executable, "-I", str(HERE.parent / "autopilot" / "stage1_resume.py"), str(fkit), "--from", RESUME_AFTER[sd], "--priority", "none", "--launch"]
    out = {"fork": str(fkit), "cmd": " ".join(cmd), "resume_from": RESUME_AFTER[sd]}
    if launch:
        log = open(fgen / "s2_register_resume.log", "w")
        subprocess.Popen(["setsid"] + cmd, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, cwd=str(fgen))
        out["launched"] = str(fgen / "s2_register_resume.log")
    return out


def fresh_step_dir(out, it, step):
    """Keep interrupted step records and sibling logs intact across queue retries."""
    stem = "i%d_%s" % (it, step)
    retry = 0
    while True:
        d = out / (stem if retry == 0 else "%s_retry%d" % (stem, retry))
        retry += 1
        if os.path.lexists(str(d) + ".log"):
            continue
        try:
            d.mkdir()
        except FileExistsError:
            continue
        return d


def run(a):
    os.environ.setdefault("OT_HEAVY_STAGE", "2")            # every container of this driver starts at stage-2 CPU priority
    if not a.no_docker_check and subprocess.run(["docker", "ps", "-q"], capture_output=True).returncode:
        # no S2CLOSE.json: the block was not judged, the scan queues it again
        print("S2CLOSE 3 docker is not reachable from this process (group / socket): nothing ran", flush=True)
        return 3
    if getattr(a, "kitless", None):
        # KITLESS: the kit was swept; build a private kit from the surviving export / archive / donor files (kitless.py), never an SDC edit
        import kitless as KL
        if not (a.odb and a.sha and a.out):
            print("S2CLOSE 3 --kitless needs --odb, --sha and --out", flush=True)
            return 3
        kdir = Path(a.out).resolve() / "kit"
        try:
            made = KL.build_kit(a.kitless, a.odb, a.sha, kdir, a.export_root, a.donor, a.macro_root, a.spef, plan=a.plan, allow_missing_overlay=a.allow_missing_overlay, spef_manifest=a.spef_manifest) if not (kdir / "KITLESS.json").is_file() \
                else KL.cached_kit(kdir / "KITLESS.json", a.sha)
        except KL.KitlessError as e:
            Path(a.out).mkdir(parents=True, exist_ok=True)
            (Path(a.out) / "S2CLOSE.json").write_text(json.dumps({"name": a.name, "exit": 3, "verdict": "FAILED-INPUT: kitless: %s" % e}) + "\n")
            print("S2CLOSE 3 FAILED-INPUT: kitless: %s" % e, flush=True)
            return 3
        a.kit, a.base = made["kit"], made["base"]
        os.environ.setdefault("OT_AUTO_EXPORT", "0")        # a kitless re-sign never spools an export over a counted record
    kit, base = Path(a.kit).resolve(), Path(a.base).resolve()
    out = Path(a.out).resolve() if a.out else kit / "s2close"
    out.mkdir(parents=True, exist_ok=True)
    steps_allowed = a.steps.split(",")
    why = out_not_under_kit(kit, out)               # kitless only (the parser refuses it for an explicit --kit with the clock step)
    if why and "clock" in steps_allowed:
        kitless = Path(kit).resolve().parent == Path(out).resolve()
        print("S2CLOSE ADVISORY clock lever limited: %s" % (
            "the kitless kit %s is built under --out %s, so a kept round moves the routed database outside the kit and the clock step "
            "cannot read it there; the clock lever is available for the first round only" % (Path(kit).resolve(), Path(out).resolve())
            if kitless else why), flush=True)
    rec = {"schema": "opentallas.stage2_close.v1", "name": a.name, "kit": str(kit), "out": str(out), "out_under_kit": not why,
           "gates": {"tt_setup_ps": GS, "internal_ff_hold_ps": GH},
           "equivalence": "PENDING", "steps": [], "sign_image": a.sign_image, "slot_radius_um": SLOT_RADIUS_UM}

    def finish(code, verdict):
        if (kit / "RECORD_NOTE.txt").is_file():
            verdict += "; FF HOLD UNVERIFIED (core_taps_ff.sdc overlay missing)"
            rec["ff_hold_unverified"] = True
        rec.update(exit=code, verdict=verdict)
        if code == NOT_RUN_MEMORY_RC:
            # nothing ran: S2CLOSE.json means "stage 2 done" to stage2_queue.sh, stage2_scan.decide and ot_delete_guard, so it must not exist; the reason goes beside it
            (out / "S2CLOSE.notrun.json").write_text(json.dumps(rec, indent=1) + "\n")
            print("S2CLOSE", code, verdict, flush=True)
            return code
        (out / "S2CLOSE.json").write_text(json.dumps(rec, indent=1) + "\n")
        (out / "EQUIVALENCE_PENDING.json").write_text(json.dumps({"name": a.name, "reason": "stage 2 ECO (owner 12-06: no equivalence gate)"}) + "\n")
        print("S2CLOSE", code, verdict, json.dumps(rec.get("final", {})), flush=True)
        return code

    routed0 = base / "6_final.odb" if (base / "6_final.odb").is_file() else base / "5_route.odb"
    found = matching_signoff(kit, routed0, a.first_signoff) if routed0.is_file() else None
    rec["first_signoff"] = str(found) if found else "fresh (no record of this database%s)" % (": --first-signoff is of another database" if a.first_signoff else "")
    so = found.resolve() if found else out / "so0"
    so0_want = so0_inputs(kit, base, routed0, a.sign_image, a.name) if not found else None
    so0_why = so0_reuse(so, so0_want) if not found else None
    if not found and so0_why is None:
        rec["first_signoff"] = "reused %s: every input it recorded in %s matches by sha" % (so, SO0_MANIFEST)
        print("S2CLOSE first sign-off reused: %s (inputs match by sha)" % so, flush=True)
    elif not found:
        rec["first_signoff_redo"] = so0_why
        n = stage_nomcap(kit)
        if n:
            print("S2CLOSE staged %d nomcap libraries the kit's config.mk reads but did not carry" % n, flush=True)
        for k in range(3):                      # a sign-off that was killed (no error line) is run again once the host has room
            if k:
                print("S2CLOSE first sign-off stopped without an error (attempt %d of 3)" % k, flush=True)
                wait_for_memory(64)
            try:
                archive_so0(so)
                run_id, started = start_so0(so)
            except (OSError, ValueError) as exc:
                return finish(3, "cannot isolate previous sign-off: %s" % exc)
            rc = sh(HR.signoff_cmd(HERE.parent.parent, base, kit, a.name, so, a.sign_image), out / "so0.log",
                    env=dict(os.environ, OT_SIGNOFF_PROFILE="minimal"), cwd=str(HERE.parent.parent))
            error = signoff_error(out / "so0.log", so)
            if error:
                return finish(3, "first sign-off error: %s" % error)
            # signoff.py returns 1 for a completed NOT SIGNED verdict. ECO needs its tables.
            if rc not in (0, 1):
                continue
            record, gap = load_record(so)
            if gap or record is None:
                continue
            if (so / "signoff.json").stat().st_mtime_ns < started - 2 * 10 ** 9:   # written by THIS attempt (2 s for coarse clocks)
                continue
            if _d(record.get("inputs")).get("odb_sha256") != so0_want["sha256"]["routed_db"]:
                return finish(3, "first sign-off record names a different database")
            outputs = so0_outputs(so)
            if not outputs["ff/ep_ff.tsv"] or not (so / "ff/ep_ff.tsv").stat().st_size:
                return finish(3, "first sign-off has no FF table")
            if read_signoff(so)[1]:
                manifest = dict(so0_want, outputs=outputs, run_id=run_id)
                (so / SO0_MANIFEST).write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n")
                break
        else:
            if rc not in (0, 1) or read_signoff(so)[1]:
                return finish(3, "first sign-off interrupted or incomplete (rc %s)" % rc)
    ff, tt = read_signoff(so)
    if not tt and not (kit / "constraint.sdc").is_file() and not (base / "6_final.sdc").is_file():
        # R34: a job dir without its constraint.sdc cannot be signed off: name the missing file (the result used to read "first null, final null")
        return finish(3, "FAILED-INPUT: missing %s (no %s either); the kit context file was removed or never staged" % (kit / "constraint.sdc", base / "6_final.sdc"))
    if not tt:
        return finish(3, "first sign-off has no tt/ep_tt.tsv (%s): %s" % (signoff_error(out / "so0.log", so) or "killed, no error line", so))
    cur = classify(ff, tt)
    rec["first"] = summary(cur)
    need = rtl_stage_ends(cur["setup_fail"])
    if need and not os.environ.get("OT_S2_IGNORE_RTL_STAGE"):
        rec["needs_rtl_stage"] = {"ends": len(need), "of_setup_ends": len(cur["setup_fail"]), "worst_ps": min(s for _e, s in need),
                                  "first": [e for e, _s in need[:20]], "fix": "ot_dp_clk_landing_cas FREG=1 (s81_spine_recipe.py freg KIT; die strap K + 1)"}
        rec["final"] = summary(cur)
        return finish(5, "NEEDS RTL STAGE: %d half-cycle input ends into landing rings (worst %.1f ps); nothing run, so no padding is redone"
                      % (len(need), rec["needs_rtl_stage"]["worst_ps"]))
    tried, clock_info, unpaid, failed = set(s for s in ("clock", "pads", "register", "port", "portreg", "affinity", "setup") if s not in steps_allowed), None, [], {}
    rec["register_unavailable"] = register_reason(kit, base) if "register" in steps_allowed else "register not in --steps"
    for it in range(a.max_iter):
        rows, unpaid = pad_plan(cur["hold_internal"], tt)
        step = choose(cur, rows, unpaid, tried, a.clock_first, can_register=can_register(kit, base), can_affinity=can_affinity(kit, base, a.name), can_setup=True)
        if step is None:
            break
        d = fresh_step_dir(out, it, step)
        st = {"iter": it, "step": step, "before": summary(cur), "step_dir": str(d)}
        rec["steps"].append(st)
        if step == "affinity":
            tried.add("affinity")
            st["reroute"] = affinity_fork(kit, base, launch=not a.no_reroute)
            st["result"] = "leaf affinity: %s" % (st["reroute"].get("launched") and "CTS rebuild started in %s" % st["reroute"]["fork"] or st["reroute"].get("why") or "copy ready, not launched")
            if st["reroute"].get("launched"):                 # the copy replaces this database: no further ECO on it
                print("S2CLOSE step", it, step, st["result"], flush=True)
                rec["steps"].append(st)
                break
            failed["affinity"] = st["result"]
            rec["steps"].append(st)
            continue
        if step == "register":
            tried.add("register")
            sd = stage_db(base)
            st["note"] = "register stage needed on %d setup ends; newest pre-route stage database: %s" % (len(cur["setup_fail"]), sd)
            if sd and (HERE / "autoclose_run.sh").is_file():
                d.mkdir(parents=True, exist_ok=True)
                # OWNER rule "if timing does not pass, add relay registers" at any cost: no flops-per-path cap (the S81 spine h9r2 paths
                # were all dropped as FANIN-WIDE) and the nearest clock leaf of another tap when the own tap is out of reach
                env = dict(dict({"ACL_SOLVE_ARGS": "--profile free", "ACL_TAP_FALLBACK": "1"}, **os.environ), ACL_RC="grt" if sd.startswith("5_1") else "placement", ACL_POST="1" if sd.startswith("3_") else "0", ACL_THREADS=str(a.threads))
                try:
                    rel = base.relative_to(kit)
                except ValueError:
                    st["result"] = failed["register"] = "routed base is not under the kit: no register loop"; continue
                st["rc"] = sh(["bash", HERE / "autoclose_run.sh", kit, "/work/%s/%s" % (rel, sd), d, 6], str(d) + ".log", env=env)
                fw, added = acl_iters(d / "iters.tsv")
                if not added and fw is not None and cur["tt_wns"] is not None and fw > cur["tt_wns"]:
                    # the stage frame does not see the failure the extracted route has (KV ec3: +3.58 in the frame, -61.28 extracted): run
                    # again with the cut target raised by that gap, so the same paths are cut
                    tgt = register_target(fw, cur["tt_wns"])
                    st["frame"] = {"stage_frame_wns_ps": fw, "extracted_wns_ps": cur["tt_wns"], "cut_target_ps": tgt}
                    d = fresh_step_dir(out, it, "register_guard")
                    st["guard_dir"] = str(d)
                    d.mkdir(parents=True, exist_ok=True)
                    st["rc"] = sh(["bash", HERE / "autoclose_run.sh", kit, "/work/%s/%s" % (rel, sd), d, 6], str(d) + ".log", env=dict(env, ACL_TARGET="%.1f" % tgt))
                    fw, added = acl_iters(d / "iters.tsv")
                st["flops_added"] = added
                st["acl_odb"] = str(d / "acl.odb") if added and (d / "acl.odb").is_file() else None
                it_tsv = d / "iters.tsv"
                st["iters"] = it_tsv.read_text()[-600:] if it_tsv.is_file() else None
                if st["acl_odb"]:
                    st["reroute"] = reroute_fork(kit, base, sd, d / "acl.odb", it, launch=not a.no_reroute)
                    st["result"] = "registers inserted on %s; %s" % (sd, st["reroute"].get("launched") and "route resumed in %s" % st["reroute"]["fork"] or st["reroute"].get("why") or "fork ready, not launched")
                else:
                    st["rc"] = st["rc"] or 3                  # R34: no database written is a failure whatever the loop's rc
                    st["result"] = failed["register"] = "register loop wrote no certified acl.odb (rc %s, %s.log)" % (st["rc"], d)
                if st.get("reroute", {}).get("launched"):         # the fork replaces this database: no further ECO on it
                    print("S2CLOSE step", it, step, st["result"], flush=True)
                    break
            continue
        if step in ("port", "portreg"):
            d.mkdir(parents=True, exist_ok=True)
            ports = port_setup(cur)
            plan = d / "port_plan.tsv"
            plan.write_text("# output port\tbuf|reg\n" + "".join("%s\t%s\n" % (p, "reg" if step == "portreg" else "buf") for p in ports))
            st["ports"] = {"ends": len(ports), "mode": "reg" if step == "portreg" else "buf"}
            rc, res = eco(kit, base, a.name, so, d / "eco", a.threads, plan, HERE / "post_route_drv" / "port_fix_insert.tcl", sign_image=a.sign_image)
        elif step == "setup":
            d.mkdir(parents=True, exist_ok=True)
            ends = [(e, s) for e, s in cur["setup_fail"] if not is_port(e)]
            plan = d / "setup_plan.tsv"
            signed_in = verdict_of(so) == "SIGNED"             # owner rule: no low-VT swap on a record that is signed
            plan.write_text("# endpoint\textracted TT slack ps (internal failing setup ends of the sign-off)\n" + ("# no_vt 1\n" if signed_in else "") + ("# target_ps %g\n" % a.setup_target_ps if a.setup_target_ps is not None else "") + "".join("%s\t%.2f\n" % r for r in ends))
            st["setup"] = {"ends": len(ends), "worst_ps": min(s for _e, s in ends), "vt_swaps_allowed": not signed_in}
            rc, res = eco(kit, base, a.name, so, d / "eco", a.threads, plan, HERE / "post_route_drv" / "setup_repair_insert.tcl", corner="tt", sign_image=a.sign_image)
        elif step == "clock":
            ok, info = pairs_dump(kit, base, so, d / "pairs")
            if not ok and killed_pairs(info, d / "pairs"):          # R73: a killed dump is infrastructure: once more after memory is back
                print("S2CLOSE INFRA-RETRY pair dump killed (rc %s): once more in %s" % (info.get("rc"), d / "pairs_retry"), flush=True)
                wait_for_memory(64)
                ok, info2 = pairs_dump(kit, base, so, d / "pairs_retry")
                info = dict(info2, infra_retry={"first_rc": info.get("rc"), "dir": str(d / "pairs_retry")})
            st["pairs"] = info
            if not ok:
                pd = d / ("pairs_retry" if "infra_retry" in info else "pairs")
                kind = "INFRA-RETRY: pair dump killed" if killed_pairs(info, pd) else "pair dump failed"
                tried.add("clock"); st["result"] = failed["clock"] = "%s (%s/dump.log)" % (kind, pd); continue
            crow, clock_info = clock_plan(d / ("pairs_retry" if "infra_retry" in info else "pairs"), a.amax, a.target)
            st["clock"] = clock_info
            if not crow:
                tried.add("clock"); st["result"] = failed["clock"] = "clock solve moves no sink (margin %s -> %s)" % (clock_info["margin_before"], clock_info["margin_predicted"]); continue
            plan = d / "clock_plan.tsv"
            plan.write_text("# clock_pin\tadded_ff_ps (clk_rebal inst-level solve, internal pairs)\n" + "".join("%s\t%.1f\n" % r for r in crow))
            rc, res = eco(kit, base, a.name, so, d / "eco", a.threads, plan, HERE / "post_route_drv" / "clk_trim_insert.tcl", sign_image=a.sign_image)
        else:
            plan = d / "pad_plan.tsv"
            d.mkdir(parents=True, exist_ok=True)
            if a.hold_guard_ps > 0:
                wide = wide_hold_table(so, d / "wide_ff", a.hold_guard_ps)
                if wide is None:
                    st["wide"] = "FAILED: no wide FF table (%s.log); the narrow plan is used" % (d / "wide_ff")
                else:
                    cw = classify(wide, tt, gh=a.hold_guard_ps)
                    rows, unpaid = pad_plan(cw["hold_internal"], tt)
                    st["wide"] = {"guard_ps": a.hold_guard_ps, "ends_below_guard": len(cw["hold_internal"]), "ends_below_zero": len(cur["hold_internal"]), "unpaid": len(unpaid)}
            plan.write_text("".join("%s\t%d\n" % r for r in rows))
            st["pads"] = {"ends": len(rows), "cells": sum(n for _p, n in rows), "unpaid": len(unpaid)}
            rc, res = eco(kit, base, a.name, so, d / "eco", a.threads, plan, sign_image=a.sign_image, extra_nets=not EXTRA_NETS_SPENT[0])
            EXTRA_NETS_SPENT[0] = True          # EXTRA-NETS 12-24: the named nets ride the FIRST pads route only (the next rounds start from its routed result)
        if not_run_memory(res):                         # nothing started: not a failed step, not a design result; the record says so and the run stops
            st["result"] = res["why"]
            return finish(NOT_RUN_MEMORY_RC, res["why"])
        st["eco_rc"], st["eco_why"], st["eco_attempts"] = rc, res.get("why"), res.get("attempt")
        if step == "setup":
            st["setup"].update(setup_changes(Path(res.get("dir") or (d / "eco"))))
        eco_dir = Path(res.get("dir") or (d / "eco"))
        so2 = eco_dir / "so_out"
        so_r, rc_r, attempts = remeasure_killed(kit, a.name, a.sign_image, res, eco_dir, so2) if remeasure_allowed(rc, res) else (so2, None, [])
        if attempts:                                    # R73: the sign-off of this ECO was killed: re-measured, the ECO itself kept
            st["infra_retry"] = attempts
            if rc_r == 3:
                ck = {"step": step, "iter": it, "db": attempts[-1]["db"], "why": attempts[-1]["why"]}
                rec.setdefault("infra_checkpoints", []).append(ck)
                tried.add(step)
                st["result"] = failed[step] = ("INFRA-RETRY: the sign-off of this ECO was killed %d time(s) (%s); not a design result: the "
                                               "routed ECO database is kept for a re-measure: %s" % (len(attempts), ck["why"], ck["db"]))
                print("S2CLOSE step", it, step, st["result"], flush=True)
                continue
            if rc_r == 4:
                tried.add(step)
                st["result"] = failed[step] = "step failed: %s" % attempts[-1]["refused"]
                print("S2CLOSE step", it, step, st["result"], flush=True)
                continue
            so2, rc = so_r, rc_r
            st["remeasure"] = {"rc": rc_r, "signoff": str(so_r)}       # eco_rc / eco_why above stay the runner's own; this is what was judged
        ff2, tt2 = read_signoff(so2)
        if rc not in (0, 1) or not tt2:
            tried.add(step); st["result"] = failed[step] = "step failed: %s" % res.get("why"); continue
        new = classify(ff2, tt2)
        st["after"] = summary(new)
        keep, why = gain(cur, new, sum_better=a.accept_sum_better)
        if step == "pads" and can_affinity(kit, base, a.name):
            tried.add("pads")                           # time box: the pad attempt that precedes a CTS rebuild is one round; its gain is in the record
            st["pad_round"] = {"hold_wns_before_ps": cur["hold_wns"], "hold_wns_after_ps": new["hold_wns"], "internal_hold_ends": [len(cur["hold_internal"]), len(new["hold_internal"])]}
        keep, why = record_keep(keep, why, so, so2)
        st["result"] = ("KEEP: " if keep else "RESTORE: ") + why
        print("S2CLOSE step", it, step, st["result"], flush=True)
        if keep:
            cur, ff, tt, so, base = new, ff2, tt2, so2, Path(res["final_routed_db"]).parent
            tried.discard("pads")                       # a kept clock step changes what pads can pay
            if step == "pads":
                tried.discard("clock") if "clock" in steps_allowed and new["setup_fail"] else None
        else:
            tried.add(step); failed[step] = st["result"]
    rows, unpaid = pad_plan(cur["hold_internal"], tt)
    rec["final"] = summary(cur)
    rec["final_base"], rec["final_signoff"] = str(base), str(so)
    if cur["passed"]:
        gap = measurement_gap(so, len(cur["hold_internal"]))
        if gap:
            rec["final"]["passed"] = False
            return finish(1, "NOT CLOSED: timing tables look clean but the record is not fully measured: %s" % gap)
    if cur["passed"] and short_fail(so):
        return finish(1, "NOT CLOSED: timing passes but the short scan FAILs (%d shorts)" % short_fail(so))
    if cur["passed"]:
        return finish(0, "PASS: extracted TT setup %.2f >= %g, internal FF hold >= 0" % (cur["tt_wns"], GS))
    rec["residual"] = residual(cur, unpaid, clock_info, failed)
    if failed:                               # R34: a step that wrote no database / kept no result is FAILED (exit 3, as the header says), never a quiet "not closed" loop
        return finish(3, "FAILED: " + "; ".join("%s: %s" % kv for kv in sorted(failed.items())) + " (%d setup ends, %d internal hold ends still open)" % (len(cur["setup_fail"]), len(cur["hold_internal"])))
    # R35 4.2: a step that wrote no database is a failure of the run, not an rc 0 the caller can read as progress
    nodb = [st["step"] for st in rec["steps"] if st.get("rc") == 3 and "no certified" in str(st.get("result"))]
    return finish(3 if nodb else 1, "NOT CLOSED: %d setup ends, %d internal hold ends (residual lists each with its reason)%s" % (len(cur["setup_fail"]), len(cur["hold_internal"]), "; no database written by step %s" % ",".join(nodb) if nodb else ""))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("run")
    r.add_argument("--kit"); r.add_argument("--base"); r.add_argument("--name", required=True)
    r.add_argument("--kitless", metavar="UNIT", help="no kit: build a private kit for this unit from --odb (sha256 --sha), the signed export and donor dirs (kitless.py); first sign-off + closure run on it; --out required")
    r.add_argument("--odb"); r.add_argument("--sha"); r.add_argument("--spef"); r.add_argument("--spef-manifest"); r.add_argument("--allow-missing-overlay", action="store_true", help="kitless: no overlay donor / plan row -> empty overlay, FF hold diagnostic only"); r.add_argument("--plan", help="kitless: plan JSON with the unit row (regenerates a missing FF clock-tap overlay)")
    r.add_argument("--export-root", action="append", default=[]); r.add_argument("--donor", action="append", default=[]); r.add_argument("--macro-root", action="append", default=[])
    r.add_argument("--out"); r.add_argument("--first-signoff"); r.add_argument("--max-iter", type=int, default=6)
    r.add_argument("--threads", type=int, default=16); r.add_argument("--amax", type=float, default=300.0)
    r.add_argument("--slot-radius-um", type=float, default=20.0, help="free-site search radius (um) around a padded capture pin for the hold insert (default 20, the value of every earlier run; 60 for units refused with 'no_site ... within 20 um')")
    r.add_argument("--accept-sum-better", action="store_true", help="accept a pad round that improves the worst internal hold slack and lowers the total hold violation even if more ends fail (keep it as the next round's base)")
    r.add_argument("--setup-target-ps", type=float, default=None, help="sign-off slack the setup repair aims at (default -37: the session is optimistic after the route, aim lower, e.g. -7)")
    r.add_argument("--hold-guard-ps", type=float, default=0.0, help="pad every internal end whose FF hold slack is below this (a pad route moves neighbours by 1-2 ps); default 0 = failing ends only")
    r.add_argument("--target", type=float, default=8.0); r.add_argument("--steps", default="port,portreg,clock,pads,setup,register,affinity")
    r.add_argument("--sign-image", default="openroad/orfs:latest")
    r.add_argument("--no-docker-check", action="store_true")
    r.add_argument("--no-reroute", action="store_true", help="register step: build the fork but do not start its route")
    r.add_argument("--hei-allow-congestion", type=int, default=0, metavar="N", help="ECO routes (pads, setup): tolerate up to N global-route congestion overflows (a single capacity-0 gcell artefact) instead of dying with GRT-0116; detail route and the DRC check decide (0 = off)")
    r.add_argument("--hei-extra-nets", default="", metavar="NAMES|@FILE", help="pads step: the FIRST ECO route also rips and routes again these odb nets (hold_eco_internal_run --extra-nets; e.g. a net carrying a known DRC marker). Default none")
    r.add_argument("--hei-avoid-frozen-m2", action="store_true", help="avoid unrelated M2 wires and via enclosures at HB4 pad sites (20 um search, default off)")
    r.add_argument("--hei-freeze-unrelated", action="store_true", help="ECO routes (clock, pads, setup, port): hold every net the ECO does not change FIXED during the route and give its wire back byte for byte, so the route adds no DRC / short outside the inserted cells' nets (default off)")
    r.add_argument("--hei-release-pass", action="store_true", help="a frozen ECO route that ends with DRC markers gets the released-net second pass (default on for S81 flat columns only)")
    r.add_argument("--hei-no-release-pass", action="store_true", help="a frozen ECO route that ends with DRC markers does not get the released-net second pass (release_pass)")
    r.add_argument("--hei-no-freeze-unrelated", action="store_true", help="S81 flat columns freeze unrelated nets by default (freeze_default); this switch restores the plain ECO route")
    r.add_argument("--hei-drt-end-iter", type=int, default=None, metavar="N", help="ECO routes: end the detail route at iteration N (columns default 16, others the router guard's 22; 0 = guard default)")
    r.add_argument("--clock-first", action="store_true", help="try the clock offsets before any hold pad (default: only when pads cannot pay or setup fails)")
    m = sp.add_parser("remeasure", help="measure again the ECO databases a run left in S2CLOSE.json infra_checkpoints (killed sign-offs)")
    m.add_argument("s2close", help="the S2CLOSE.json of the run")
    m.add_argument("--sign-image", default=None, help="default: the image the run signed with (S2CLOSE.json sign_image), else openroad/orfs:latest")
    p = sp.add_parser("plan")
    p.add_argument("--signoff", required=True); p.add_argument("--pairs"); p.add_argument("--amax", type=float, default=300.0)
    p.add_argument("--target", type=float, default=8.0)
    a = ap.parse_args(argv)
    if a.cmd == "run":
        global HEI_ALLOW_CONGESTION, HEI_FREEZE_UNRELATED, HEI_AVOID_FROZEN_M2, HEI_DRT_END_ITER, HEI_RELEASE_PASS, SLOT_RADIUS_UM, HEI_EXTRA_NETS
        SLOT_RADIUS_UM = a.slot_radius_um
        HEI_EXTRA_NETS = a.hei_extra_nets
        HEI_AVOID_FROZEN_M2 = a.hei_avoid_frozen_m2
        HEI_ALLOW_CONGESTION = max(0, a.hei_allow_congestion)
        HEI_RELEASE_PASS = release_pass_default(a.name or a.kit or a.kitless, a.hei_release_pass, a.hei_no_release_pass or a.hei_no_freeze_unrelated)
        HEI_DRT_END_ITER = drt_end_iter_default(a.name or a.kit or a.kitless, 0 if (a.hei_no_freeze_unrelated and a.hei_drt_end_iter is None) else a.hei_drt_end_iter)
        HEI_FREEZE_UNRELATED = freeze_default(a.name or a.kit or a.kitless, a.hei_freeze_unrelated, a.hei_no_freeze_unrelated)
        if not a.kitless and not (a.kit and a.base):
            ap.error("run needs --kit and --base (or --kitless UNIT --odb --sha --out)")
        if not a.kitless and a.kit and a.out and "clock" in a.steps.split(","):
            why = out_not_under_kit(a.kit, a.out)       # only the clock lever needs the kit mount: --steps without it runs anywhere
            if why:
                ap.error(why)
        return run(a)
    if a.cmd == "remeasure":
        res = remeasure_checkpoints(a.s2close, a.sign_image)
        if not res:
            print("S2CLOSE REMEASURE nothing to re-measure (no infra_checkpoints)", flush=True)
            return 0
        for r in res:
            print("S2CLOSE REMEASURE", r.get("step"), r.get("db"), r.get("result"), flush=True)
        return 0 if all(r.get("result") == "SIGNED" for r in res) else 1
    ff, tt = read_signoff(a.signoff)
    c = classify(ff, tt)
    rows, unpaid = pad_plan(c["hold_internal"], tt)
    o = {"measured": summary(c), "next_step": choose(c, rows, unpaid, set()), "pads": {"ends": len(rows), "cells": sum(n for _p, n in rows)},
         "unpaid": unpaid[:50]}
    if a.pairs:
        crow, info = clock_plan(a.pairs, a.amax, a.target)
        o["clock"] = info
    print(json.dumps(o, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
