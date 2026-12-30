#!/usr/bin/env python3
"""auto_visual_review.py: automatic reviewer for WAIT-VISUAL (review-before-route) rows.

OWNER 11-13: visual review improves layouts and never blocks; the only blocking facts are functional.  ROUTE-RELEASE-1300
11-20 (COORD): 55 rows sat in WAIT-VISUAL with no reviewer.  This module reads the exact placed kit (placed_scan / auto_geom /
detailed-place log + report) and decides:

  ACCEPT        placement legal (no cells on macros, no placement failure, no macro overlap) and the worst setup estimate
                is better than SETUP_FLOOR_PS (-300) -> the wave writes an ISSUES-ACCEPT GEOM VERDICT line (exact kit=...)
  SLEW-LIMITED  the worst setup path has a pin slew above SLEW_LIMIT_PS (1000, FABLE-CLOSURE-1315): the WNS is untrustworthy,
                not "can't sign" -> no verdict, listed for CORE-LIB-LIMITS-1330 (regen with e7ebced0c4e)
  SETUP         worst setup <= -300 ps with trusted slews: cannot sign -> no verdict, listed for the die owner
  ILLEGAL       cells on macros / placement failures / macro overlap (functional) -> no verdict, die owner
  NODATA        a needed file is missing or unreadable -> nothing written, retried later

It never writes BAD / ISSUES (those would send the row to WAIT-FORM): a row that does not pass simply stays held and is listed
in lanes/AUTO-REVIEW-HELD.tsv with its reason.  The remote read is a few greps on the kit host, not heavy work.
"""
import os
import pwd
import tempfile
import fnmatch
import json
import re
import socket
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import private_place_review as PPV

try:                                   # RST-SPREAD-PLACED (report-only section, CLASS-OWNERS-R2 C-RST-PLACED)
    import rst_spread_placed as RSP
except ImportError:                    # pragma: no cover
    RSP = None

SETUP_FLOOR_PS = -300.0
REVIEW_WORKERS = 8          # concurrent kit-host reads (under sshd MaxStartups 10)
SLEW_LIMIT_PS = 1000.0
HELD_TSV = "AUTO-REVIEW-HELD.tsv"
HELD_HEAD = "die\ttype\tattempt\tclass\treason\twns_ps\tworst_slew_ps\tkit\towner\n"
# default die owners for a row that is held (override per die: kit_wave.json dies.<die>.auto_visual_review_owner)
DIE_OWNER = {"qwen_kvsys": "KV-INT-R3", "qwen_compute": "QC-INT-R3", "s81": "S81-BIND", "s81_head": "HEAD-INT-R4"}
SLEW_OWNER = "CORE-LIB-LIMITS-1330"


def owner_for(die, item, cls, cfg=None):
    """who gets a held row: slew-limited -> CORE-LIB-LIMITS-1330 (KV pv rows also FABLE-FIX-KV-PV-R2); else the die owner"""
    own = (((cfg or {}).get("dies") or {}).get(die) or {}).get("auto_visual_review_owner") or DIE_OWNER.get(die, "COORD")
    if cls == "SLEW-LIMITED":
        return SLEW_OWNER + ("+FABLE-FIX-KV-PV-R2" if die == "qwen_kvsys" and str(item).startswith("kv3_pv") else "")
    return own

# runs on the kit host: python3 -I - <kit dir> < REMOTE_SCRIPT ; prints one JSON line
REMOTE_SCRIPT = r'''
import sys, json, os, re, glob
kit = sys.argv[1].rstrip("/")
X = kit.rsplit("/gen/", 1)[0]
out = {}
G = sys.argv[2] if len(sys.argv) > 2 else os.path.join(X, "geom")      # private kits keep AUTO-GEOM under geom/place-<checkpoint>
import hashlib
out["images"] = {}
for n, f in (("layout.png", os.path.join(kit, "run/layout_review/place/layout.png")),
             ("density.png", os.path.join(kit, "run/layout_review/place/density.png")), ("auto_geom.png", os.path.join(G, "auto_geom.png"))):
    try:
        out["images"][n] = hashlib.sha256(open(f, "rb").read()).hexdigest()
    except OSError:
        pass
def rd(p):
    try:
        return open(p, errors="replace").read()
    except OSError:
        return None
try:
    j = json.load(open(os.path.join(G, "auto_geom.json")))
    line = j.get("line", "")
    m = re.search(r"cells_on_macros=(\w+)\(([^)]*)\)", line)
    out["cells_on_macros"] = None if not m else (0 if m.group(1) == "ok" else m.group(2))
    rules = {r.get("rule"): r for r in j.get("rules", [])}
    if m is None and rules:                      # a rule that is not listed was not violated (auto_geom lists failing / warned rules)
        r = rules.get("cells_on_macros")
        out["cells_on_macros"] = 0 if r is None or r.get("status") == "PASS" else r.get("value")
    out["clock_on_macro"] = (re.search(r"clock_on_macro=(\w+)\(([^)]*)\)", line) or [None, None, None])[2]
    m = re.search(r"comb_loops=(\w+)\(([^)]*)\)", line)
    out["comb_loops"] = None if not m else (0 if m.group(1) == "ok" else m.group(2))
    m = re.search(r"grt=(\w+)\(([^)]*)\)", line)
    out["grt"] = None if not m else m.group(2)
except Exception as e:
    out["geom_err"] = str(e)[:80]
try:
    j = json.load(open(os.path.join(G, "placed_scan.json")))
    gs = j.get("groups", [])
    out["scan"] = dict(over_reach=j.get("groups_over_reach"), need_station=j.get("groups_need_station"),
                       bits_over_cycle=j.get("bits_over_cycle"),
                       max_um=max([g.get("max_um", 0) for g in gs]) if gs else 0)
except Exception as e:
    out["scan_err"] = str(e)[:80]
run = os.path.join(kit, "run")
for key, pat in (("dp", "3_5_place_dp.log"), ("macro", "2_2_floorplan_macro.log")):
    f = glob.glob(os.path.join(run, "logs/asap7/*/base", pat))
    t = rd(f[0]) if f else None
    if t is None:
        out[key] = None
        continue
    out[key] = [l.strip()[:160] for l in t.splitlines()
                if re.search(r"(?<!non)overlap|unplaced|Total Placement Failures|Found \d+ overlaps", l, re.I)][:6]
f = glob.glob(os.path.join(run, "reports/asap7/*/base/3_detailed_place.rpt"))
out["rpt"] = rd(f[0]) if f else None
try:                                           # propagated-clock post-place measure, only when not older than the placed report
    p = os.path.join(kit, "place_setup_stop.json")
    if f and os.path.getmtime(p) >= os.path.getmtime(f[0]) - 60:
        out["place_setup"] = json.load(open(p)).get("wns")
except Exception:
    pass
print(json.dumps(out))
'''

_PIN_EDGE = re.compile(r"^\s*(?P<nums>[-\d.\s]+?)\s+[\^v]\s+\S")


def parse_report(text):
    """-> dict(wns, worst_slew, paths) from a 3_detailed_place.rpt.  wns = the 'worst slack max' value; worst_slew = the largest
    pin slew on the lowest-slack path of the 'report_checks -path_delay max' section (None when no path is readable)."""
    if not text:
        return dict(wns=None, worst_slew=None, paths=0)
    wns = None
    m = re.search(r"report_worst_slack[\s=-]*worst slack max\s+(-?[\d.]+)", text)
    if m:
        wns = float(m.group(1))
    else:
        m = re.search(r"report_wns[\s=-]*wns max\s+(-?[\d.]+)", text)
        if m:
            wns = float(m.group(1))
    start = text.find("report_checks -path_delay max\n")
    sect = ""
    if start >= 0:
        end = text.find("\ndetailed place ", start + 10)
        sect = text[start:end if end > 0 else len(text)]
    best = None                          # (slack, max slew) over the paths that count (see port_into_cland)
    all_worst = None
    paths = 0
    cur = []
    for ln in sect.splitlines() + ["Startpoint: END"]:
        if ln.startswith("Startpoint:"):
            if cur:
                slack = None
                slew = 0.0
                for c in cur:
                    ms = re.search(r"(-?[\d.]+)\s+slack \((?:MET|VIOLATED)\)", c)
                    if ms:
                        slack = float(ms.group(1))
                    mp = _PIN_EDGE.match(c)
                    if mp:
                        nums = mp.group("nums").split()
                        if len(nums) in (3, 5):
                            try:
                                slew = max(slew, float(nums[-3]))
                            except ValueError:
                                pass
                if slack is not None:
                    paths += 1
                    all_worst = slack if all_worst is None else min(all_worst, slack)
                    if not port_into_cland(cur) and (best is None or slack < best[0]):
                        best = (slack, slew)
            cur = [ln]
        else:
            cur.append(ln)
    return dict(wns=wns, worst_slew=best[1] if best else None, path_slack=best[0] if best else None,
                paths=paths, all_worst=all_worst)


def port_into_cland(block_lines):
    """True for an input-port -> hard landing core (cland) path.  Its setup floor under an ideal clock is fixed by the core's
    macro tree (kv_cland_*: -275 ps at zero wire) and the kit pads the clock at POST_CTS (cland_fclk_target.tcl), so the
    placed estimate says nothing about signability (FABLE-PD-KV-1500 11-20: KV hgi v3-v8 -315..-353, clk group -5 ps)."""
    sp = ep = ""
    cur = None                           # OpenSTA wraps a long name's "(input port clocked by ...)" onto the next line
    for c in block_lines:
        if c.startswith("Startpoint:"):
            cur, sp = "s", c
        elif c.startswith("Endpoint:"):
            cur, ep = "e", c
        elif c.startswith("Path Group:"):
            break
        elif cur == "s":
            sp += " " + c.strip()
        elif cur == "e":
            ep += " " + c.strip()
    return "input port" in sp and "cland" in ep


def decide(info):
    """info = remote JSON (rpt text included) -> (CLASS, reason, facts dict)"""
    rep = parse_report(info.get("rpt"))
    # setup estimate = worst path that counts (ports into cland cores excluded); falls back to the report wns when no path is readable
    setup = rep["path_slack"] if rep.get("path_slack") is not None else rep["wns"]
    measured = info.get("place_setup")             # KV-HGRR 12-03: the kit's propagated-clock number replaces the ideal-clock estimate
    measured = float(measured) if isinstance(measured, (int, float)) else None
    if measured is not None:
        setup = measured
    facts = dict(wns=setup, wns_report=rep["wns"], worst_slew=rep["worst_slew"], rst_spread=info.get("rst_spread"), **(info.get("scan") or {}))
    if info.get("rpt") is None or rep["wns"] is None or info.get("dp") is None or info.get("cells_on_macros") is None:
        return "NODATA", "placed report / auto_geom / place log not readable", facts
    illegal = []
    if info.get("cells_on_macros") not in (0, "0"):
        illegal.append(f"cells_on_macros {info['cells_on_macros']}")
    for l in (info.get("dp") or []) + (info.get("macro") or []):
        if re.search(r"Found 0 overlaps", l):
            continue
        if (re.search(r"Total Placement Failures:\s+[1-9]", l) or re.search(r"Found [1-9]\d* overlaps", l)
                or (re.search(r"(?<!non)overlap|unplaced", l, re.I) and "OT_" not in l and "Found" not in l)):
            illegal.append(l[:80])
    if illegal:
        return "ILLEGAL", "; ".join(illegal[:3]), facts
    if setup > SETUP_FLOOR_PS:
        extra = "" if rep["wns"] == setup else f" (report wns {rep['wns']:.0f} ps is port->cland paths, floored until POST_CTS)"
        if measured is not None:
            extra = f" (propagated-clock frame; ideal-clock report wns {rep['wns']:.0f} ps)"
        return "ACCEPT", f"placement legal, post-place setup estimate {setup:.0f} ps{extra}", facts
    if measured is None and rep["worst_slew"] is not None and rep["worst_slew"] > SLEW_LIMIT_PS:
        return ("SLEW-LIMITED",
                f"setup {setup:.0f} ps but worst-path slew {rep['worst_slew']:.0f} ps > {SLEW_LIMIT_PS:.0f}: untrustworthy; "
                "slew-limited -> regen with e7ebced0c4e (CORE-LIB-LIMITS-1330)", facts)
    return "SETUP", f"post-place setup {setup:.0f} ps worse than {SETUP_FLOOR_PS:.0f}: cannot sign", facts


def remote_info(kit_loc, timeout=120, geom=None):
    """kit_loc 'host:/path' (geom: the AUTO-GEOM directory when it is not <item>/geom) -> remote JSON dict or None"""
    host, _, path = kit_loc.partition(":")
    if not host or not path.startswith("/"):
        return None
    try:
        p = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", "-o", "ControlPath=none", host,
                            "python3", "-I", "-", path] + ([geom] if geom else []), input=REMOTE_SCRIPT, capture_output=True, text=True, timeout=timeout)
        out = json.loads(p.stdout.strip().splitlines()[-1])
    except (OSError, subprocess.TimeoutExpired, ValueError, IndexError):
        return None
    out["rst_spread"] = remote_rst_spread(kit_loc)       # report-only; None when geom.tsv is absent
    return out


def remote_rst_spread(kit_loc, timeout=240):
    """report-only RST-SPREAD-PLACED section: run rst_spread_placed.py on the kit host over the geom.tsv the review already has
    (3_place.odb dump), write geom/rst_spread.json + geom/rst_spread_proposal.json next to it.  -> summary dict or None.  Never raises."""
    host, _, path = kit_loc.partition(":")
    if not host or not path.startswith("/") or RSP is None:
        return None
    X = path.rstrip("/").rsplit("/gen/", 1)[0]
    try:
        src = Path(RSP.__file__).read_text()
        p = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", "-o", "ControlPath=none", host, "python3", "-I", "-",
                            X + "/geom/geom.tsv", "--print-json", "--json", X + "/geom/rst_spread.json",
                            "--proposal", X + "/geom/rst_spread_proposal.json"], input=src, capture_output=True, text=True, timeout=timeout)
        return json.loads(p.stdout.strip().splitlines()[-1])
    except (OSError, subprocess.TimeoutExpired, ValueError, IndexError):
        return None


def rst_line(facts):
    s = (facts or {}).get("rst_spread")
    try:
        return RSP.line(s) if s and RSP else ""
    except (KeyError, TypeError, ValueError):
        return ""


def verdict_line(rec, kit_loc, reason, facts, now=None):
    ts = time.strftime("%Y-%m-%d %H:%M", time.localtime(now))
    scan = ""
    if facts.get("bits_over_cycle") is not None:
        scan = f"; {facts.get('over_reach')} hop groups over 405 um, {facts.get('bits_over_cycle')} bits over one cycle"
    return (f"- {ts} PST GEOM VERDICT [AUTO-VISUAL-REVIEW viewed auto_geom.json + placed_scan.json + place log/report] "
            f"{rec['die']}/{rec['item']} attempt_{int(rec.get('attempt') or 0)}: ISSUES-ACCEPT (advisory; owner 11-13 visual review "
            f"never blocks) kit={kit_loc} . {reason}{scan}{('; ' + rst_line(facts)) if rst_line(facts) else ''}. Layout smells are improvements for the die owner, not route blockers.")


def needs_review(hold, hold_text):
    """WAIT-VISUAL rows, plus WAIT-FORM rows held only by a non-blocking ISSUES verdict that landed before this reviewer read the kit
    (without its exact-kit result the ISSUES-is-advisory route rule can never apply).  BAD holds are left to the reviewer who wrote them."""
    return hold.startswith(hold_text) or (hold.startswith("WAIT-FORM") and "visual verdict ISSUES;" in hold)


def auto_review_pass(cfg, st, review_before_route, review_kit_location, hold_text="WAIT-VISUAL", max_rows=None, log=None,
                     info_fn=None, coord=None, commit=True):
    """One wave tick: review every WAIT-VISUAL row (max_rows: at most that many) that has no verdict and was not judged yet.
    ACCEPT -> append an ISSUES-ACCEPT line to lanes/GEOM-REVIEW.md; else list in lanes/AUTO-REVIEW-HELD.tsv.  Returns counts."""
    coord = Path(coord) if coord else default_coord()
    done = st.setdefault("auto_review", {})
    todo = []
    for rec in (st.get("items") or {}).values():
        if rec.get("status") != "ROUTE-HELD" or not needs_review(str(rec.get("route_hold") or ""), hold_text):
            continue
        if not review_before_route(cfg, rec):
            continue
        skip = (((cfg.get("dies") or {}).get(rec["die"]) or {}).get("auto_visual_review_skip") or [])
        if any(fnmatch.fnmatchcase(str(rec["item"]), g) for g in skip):
            continue                      # die-owner exclusion (e.g. items superseded by a pending plan event)
        kit = review_kit_location(rec)
        key = f"{rec['die']}|{rec['item']}|{rec.get('attempt')}|{kit}"
        if not kit or key in done:
            continue
        todo.append((key, rec, kit))
    counts = dict(ACCEPT=0, SLEW_LIMITED=0, SETUP=0, ILLEGAL=0, NODATA=0)
    lines, held = [], []
    # TOOL-SCHED 11-29 (OWNER: no per-tick cap): 8 rows per pass left 95 ROUTE-HELD rows queued while the serial remote reads cost ~8 s
    # each; the reads are independent greps on the kit hosts, so they run in parallel and every waiting row is judged in the same pass
    batch = todo if max_rows is None else todo[:max_rows]
    infos = []
    if batch:
        with ThreadPoolExecutor(max_workers=min(REVIEW_WORKERS, len(batch))) as ex:
            infos = list(ex.map(info_fn or remote_info, [kit for _, _, kit in batch]))
    for (key, rec, kit), info in zip(batch, infos):
        if info is None:
            counts["NODATA"] += 1
            continue
        cls, reason, facts = decide(info)
        if cls == "NODATA":
            counts["NODATA"] += 1
            continue
        counts[cls.replace("-", "_")] += 1
        done[key] = dict(cls=cls, t=int(time.time()), reason=reason[:200])
        if cls == "ACCEPT":
            lines.append(verdict_line(rec, kit, reason, facts))
        else:
            held.append("\t".join([rec["die"], rec["item"], str(rec.get("attempt")), cls, reason + (("; " + rst_line(facts)) if rst_line(facts) else ""),
                                   "" if facts.get("wns") is None else f"{facts['wns']:.0f}",
                                   "" if facts.get("worst_slew") is None else f"{facts['worst_slew']:.0f}", kit,
                                   owner_for(rec["die"], rec["item"], cls, cfg)]))
    if commit and (lines or held):
        _publish(coord, lines, held)
    if log and (lines or held):
        log(f"KIT-WAVE AUTO-VISUAL-REVIEW accepted {len(lines)} held {len(held)} {counts}")
    return counts


def _publish(coord, lines, held):
    files = []
    if lines:
        with open(coord / "lanes" / "GEOM-REVIEW.md", "a") as f:
            f.write("\n".join(lines) + "\n")
        files.append("lanes/GEOM-REVIEW.md")
    if held:
        p = coord / "lanes" / HELD_TSV
        head = HELD_HEAD
        rows = {}
        for ln in (p.read_text().splitlines()[1:] if p.exists() else []):
            f = ln.split("\t")
            if len(f) == 8:          # older row without an owner column
                ln = "\t".join(f + [owner_for(f[0], f[1], f[3])])
            rows["\t".join(f[:3])] = ln
        for ln in held:                  # one row per die/type/attempt: a re-review replaces it
            rows["\t".join(ln.split("\t")[:3])] = ln
        p.write_text(head + "\n".join(rows[k] for k in sorted(rows)) + "\n")
        files.append(f"lanes/{HELD_TSV}")
    try:
        subprocess.run([str(coord / "bin" / "coord-commit.sh"), "KIT-WAVE AUTO-VISUAL-REVIEW", *files],
                       capture_output=True, timeout=180, cwd=str(coord))
    except (OSError, subprocess.TimeoutExpired):
        pass


# ---- private placements -------------------------------------------------------------------------------------------------
# OWNER 12-01: the image-model reviewer (rtx-pro opentallas-placement-review.timer) is retired.  It was the only writer of the
# private kits' visual_review.json and the only resumer of the held controller; this pass does both, from the same measured rule
# as the wave rows (decide()), with a lane's own GEOM VERDICT naming the exact kit taking precedence.
PRIVATE_MAX_AGE_H = 24.0
PRIVATE_DIES = ("s81", "s81_head", "qwen_compute", "qwen_kvsys")
IDENTITY = ("die", "item", "attempt", "kit", "stage_fingerprint", "odb_sha256")
_LANE_LINE = re.compile(r"^- (\d{4}-\d\d-\d\d \d\d:\d\d) .*?GEOM VERDICT \[([^\]]*)\].*?: (ISSUES-ACCEPT|GOOD|OK|BAD|ISSUES)\b")

# runs on the controller host: python3 -I - <request json> ; schedules the held private placement's --resume-reviewed
RESUME_SCRIPT = r'''
import hashlib, json, re, subprocess, sys
from pathlib import Path
q = json.loads(__REQUEST__)
spec, out = Path(q["spec_path"]), Path(q["request_dir"])
try:
    res = json.loads((out / "result.json").read_text())
    ok = (res.get("stage") == "visual_review" and res.get("verdict") in ("WAIT-VISUAL", "WAIT-FORM")
          and res.get("goal") in ("auto", "grt", "route", "finish")
          and (res.get("visual_request") or {}).get("request_id") == q["request_id"]
          and hashlib.sha256(spec.read_bytes()).hexdigest() == q["spec_sha256"])
except (KeyError, OSError, ValueError):
    ok = False
if not ok:
    print("NOT-WAITING")
    sys.exit(0)
try:
    saved = json.loads((spec.parent / "launch_env.json").read_text())["env"]
    env = ["--setenv=%s=%s" % kv for kv in sorted(saved.items()) if re.fullmatch(r"(OT|KW|AP)_[A-Za-z0-9_]+", kv[0])]
except (OSError, KeyError, TypeError, AttributeError, ValueError):
    env = []
takeover = __TAKEOVER_ENV__
if takeover:
    env = [entry for entry in env if not entry.startswith("--setenv=" + takeover + "=")]
    env.append("--setenv=" + takeover + "=1")
unit = "private-visual-resume-" + q["request_id"][:24]
run = subprocess.run(["systemd-run", "--user", "--collect", "--unit", unit, *env, "python3", "-I",
                      "/srv/opentallas-scratch2/claude/rt/current/tools/autopilot/kit_wave.py", "run-item", str(spec),
                      "--resume-reviewed"], text=True, capture_output=True, timeout=30)
print("QUEUED " + unit if not run.returncode else "FAILED " + run.stderr.strip()[:160])
'''


def controller_resume(req, host_alias, timeout=90):
    """-> 'QUEUED <unit>' | 'NOT-WAITING' | 'FAILED ...' ; host_alias None = this host"""
    takeover = PPV.VIEWED_ROUTE_ENV if PPV.requires_viewed_review(req.get("die")) else ""
    script = RESUME_SCRIPT.replace("__TAKEOVER_ENV__", repr(takeover)).replace("__REQUEST__", repr(json.dumps(req)))
    argv = ["python3", "-I", "-"]
    if host_alias:
        argv = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", "-o", "ControlPath=none", host_alias] + argv
    try:
        p = subprocess.run(argv, input=script, capture_output=True, text=True, timeout=timeout)
        return (p.stdout.strip().splitlines() or ["FAILED " + p.stderr.strip()[-160:]])[-1]
    except (OSError, subprocess.TimeoutExpired) as e:
        return "FAILED " + type(e).__name__


def controller_alias(name, st, hosts):
    """ssh alias of the host whose hostname is NAME (None = this host, '' = unknown); the hostname map is cached in st"""
    if name == socket.gethostname():
        return None
    known = st.setdefault("host_names", {})
    if name not in known.values():
        for h in sorted(set(hosts) - set(known)):
            try:
                p = subprocess.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", "-o", "ControlPath=none", h,
                                    "hostname"], capture_output=True, text=True, timeout=20)
                if p.returncode == 0 and p.stdout.strip():
                    known[h] = p.stdout.strip()
            except (OSError, subprocess.TimeoutExpired):
                pass
    return next((h for h, n in known.items() if n == name), "")


def lane_verdict(text, kit, since):
    """latest (verdict, reviewer) a lane recorded for the exact kit at or after SINCE (epoch); automatic and image-model lines excluded"""
    floor = time.strftime("%Y-%m-%d %H:%M", time.localtime(since))
    found = None
    for ln in text.splitlines():
        m = _LANE_LINE.match(ln)
        kit_word = "kit=" + kit
        if (m and any(token.rstrip(".,;") == kit_word for token in ln.split()) and m[1] >= floor
                and not m[2].startswith("AUTO-VISUAL-REVIEW")
                and not m[2].startswith("CODEX-PLACEMENT-AGENT")):
            found = (m[3], m[2])
    return found


def _write_json(path, doc):
    tmp = path.with_name(path.name + ".new")
    tmp.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    tmp.replace(path)


_NOPREFETCH = object()


# runs on the target host: python3 -I - ; writes the copy only when that host cannot open a session to the review hub
DELIVER_SCRIPT = r'''
import json, os, subprocess, tempfile
from pathlib import Path
q = json.loads(__REQUEST__)
hub, path = q["hub"], Path(q["path"])
try:
    reach = subprocess.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=5", hub, "true"],
                           capture_output=True, timeout=15).returncode != 255
except (OSError, subprocess.SubprocessError):
    reach = False
if reach:
    print("REACHABLE")
elif not path.parent.is_dir():
    print("NO-DIR")
else:
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as f:
        json.dump(q["doc"], f, indent=1)
    os.chmod(f.name, 0o644)
    os.replace(f.name, path)
    print("DELIVERED")
'''
DELIVERY_REFRESH_S = 1800


def deliver_copy(host_alias, hub, path, doc, timeout=60):
    """-> 'DELIVERED' | 'REACHABLE' | 'NO-DIR' | 'FAILED ...' ; host_alias None = this host"""
    script = DELIVER_SCRIPT.replace("__REQUEST__", repr(json.dumps(dict(hub=hub, path=path, doc=doc))))
    argv = ["python3", "-I", "-"]
    if host_alias:
        argv = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", "-o", "ControlPath=none", host_alias] + argv
    try:
        p = subprocess.run(argv, input=script, capture_output=True, text=True, timeout=timeout)
        return (p.stdout.strip().splitlines() or ["FAILED " + p.stderr.strip()[-160:]])[-1]
    except (OSError, subprocess.TimeoutExpired) as e:
        return "FAILED " + type(e).__name__


def deliver_review(directory, q, review, controller, deliver_fn, now, log=None):
    """Copy the request's review, with its request and sha, to the controller (request_dir) and the kit host (kit) that cannot read the
    hub.  Refreshed every DELIVERY_REFRESH_S and at once when the review changes.  -> True on the controller's FIRST delivery"""
    hub = q.get("review_hub")
    if not hub or not review or any(review.get(k) != q[k] for k in IDENTITY):
        return False
    kit_host, _, kit = q["kit"].partition(":")
    sha, first = PPV.review_sha(review), False
    state = PPV.load(directory / "delivery.json")
    doc = dict(schema=PPV.DELIVERY_SCHEMA, request_id=q["request_id"], hub=hub, delivered_at=now, review_sha256=sha, review=review, request=q)
    for role, alias, path in (("controller", controller, q["request_dir"]), ("kit", kit_host, kit)):
        if alias in ("", None):           # unknown host, or this host (it reads the hub files itself)
            continue
        old = state.get(role) or {}
        if old.get("sha") == sha and (old.get("status") == "REACHABLE"
                                      or (old.get("status") == "DELIVERED" and now - old.get("at", 0) < DELIVERY_REFRESH_S)):
            continue
        got = deliver_fn(alias, hub, path.rstrip("/") + "/" + PPV.DELIVERED, doc)
        if got == "DELIVERED" and role == "controller" and old.get("status") != "DELIVERED":
            first = True
        state[role] = dict(sha=sha, status=got.split()[0], at=now, host=alias)
        if log and got != "REACHABLE" and old.get("status") != got:
            log("KIT-WAVE PRIVATE-VISUAL-DELIVER %s/%s %s %s: %s" % (q["die"], q["item"], role, alias, got))
    if state:
        _write_json(directory / "delivery.json", state)
    return first


def private_review_pass(cfg, st, log=None, info_fn=None, resume_fn=None, alias_fn=None, coord=None, now=None, commit=True, deliver_fn=None):
    """Judge every fresh private placement review request and resume the held controller of every GOOD one.  -> counts"""
    coord = Path(coord) if coord else default_coord()
    now = now or time.time()
    done = st.setdefault("auto_review_private", {})
    counts = dict(GOOD=0, BAD=0, HELD=0, NODATA=0, RESUMED=0)
    try:
        geom_text = (coord / "lanes" / "GEOM-REVIEW.md").read_text(errors="replace")
    except OSError:
        geom_text = ""
    held, hosts, notes = [], set(), []
    for d in ((cfg.get("dies") or {}).values()):
        hosts.update(d.get("gen_hosts") or [])
    todo = []
    for path in sorted((coord / "autopilot" / "private_visual_requests").glob("*/visual_request.json")):
        try:
            q = json.loads(path.read_text())
            since = float(q.get("ready_at") or path.stat().st_mtime)
        except (OSError, ValueError, TypeError):
            continue
        if (q.get("schema") != "placement-visual-request.v1" or q.get("die") not in PRIVATE_DIES or now - since > PRIVATE_MAX_AGE_H * 3600
                or not all(q.get(k) for k in IDENTITY + ("request_id", "request_dir", "spec_path", "spec_sha256", "controller"))):
            continue
        hosts.add(q["kit"].partition(":")[0])
        todo.append((path.parent, q, since))
    prefetched = {}
    need = [q for directory, q, since in todo
            if not (directory / "visual_review.json").exists() and not (directory / "resume-scheduled.json").exists()]
    if need:
        fn = info_fn or (lambda k, g: remote_info(k, geom=g))
        def one(q):
            try:
                return fn(q["kit"], str(q.get("auto_geom") or "").partition(":")[2].rsplit("/", 1)[0] or None)
            except Exception:                                  # noqa: BLE001 - the judging loop reads it again if it needs it
                return _NOPREFETCH
        with ThreadPoolExecutor(max_workers=min(REVIEW_WORKERS, len(need))) as ex:
            res = list(ex.map(one, need))
        prefetched = {q["kit"]: r for q, r in zip(need, res) if r is not _NOPREFETCH}
    deliver_fn = deliver_fn or deliver_copy
    alias_of = alias_fn or (lambda n: controller_alias(n, st, hosts))

    def deliver(directory, q, review):
        marker = directory / "resume-scheduled.json"
        if deliver_review(directory, q, review, alias_of(q["controller"]) if q.get("review_hub") else "", deliver_fn, now, log) and marker.exists():
            # the resume already scheduled ran before the controller had the review and parked again: schedule it once more
            marker.replace(directory / "resume-before-delivery.json")

    for directory, q, since in todo:                       # reviews already written (by this pass, a lane or a withdrawal)
        deliver(directory, q, PPV.load(directory / "visual_review.json"))
    for directory, q, since in todo:
        side = directory / "visual_review.json"
        try:
            review = json.loads(side.read_text()) if side.exists() else None
        except (OSError, ValueError):
            review = None
        strict = PPV.requires_viewed_review(q["die"])
        lane = lane_verdict(geom_text, q["kit"], since - 60)
        if strict and lane and not PPV.viewed_reviewer(lane[1]):
            lane = None
        # a sidecar without a "reviewer" field came from the retired image model: its rejection no longer counts
        retired = bool(review) and not review.get("reviewer") and review.get("verdict") != "GOOD"
        accept = lane and lane[0] in ("GOOD", "OK", "ISSUES-ACCEPT")
        unviewed = strict and not PPV.viewed_reviewer((review or {}).get("reviewer"))
        if unviewed and not lane:
            if not (directory / "resume-scheduled.json").exists() and (review or {}).get("verdict") != "BAD":
                key = "viewed:" + q["request_id"]
                if key not in done:
                    done[key] = "HELD"
                    counts["HELD"] += 1
                    held.append("\t".join([q["die"], q["item"], str(q["attempt"]), "VIEWED",
                                           "private: awaiting exact viewed placement", "", "", q["kit"],
                                           owner_for(q["die"], q["item"], "VIEWED", cfg)]))
            continue
        if review is None or retired or unviewed or (accept and review.get("verdict") != "GOOD"):
            kit = q["kit"]
            key = "%s|%s|%s|%s" % (q["request_id"], lane, retired, strict)
            if key in done:
                continue
            geom = str(q.get("auto_geom") or "").partition(":")[2].rsplit("/", 1)[0] or None
            info = prefetched.pop(kit, None) if kit in prefetched else (info_fn or (lambda k, g: remote_info(k, geom=g)))(kit, geom)
            cls, reason, facts = decide(info) if info else ("NODATA", "kit host not readable", {})
            images = (info or {}).get("images") or {}
            if lane and lane[0] == "BAD":
                verdict, who = "BAD", lane[1]
            elif accept and images:
                verdict, who = "GOOD", lane[1]
            elif cls == "ACCEPT" and images:
                verdict, who = "GOOD", "AUTO-VISUAL-REVIEW measured placement"
            elif cls == "NODATA" or not images:
                counts["NODATA"] += 1
                if "nodata:" + key not in done:
                    done["nodata:" + key] = "NODATA"
                    notes.append("- %s PST GEOM REPLY [PRIVATE-REVIEW %s] ACK NODATA [AUTO-VISUAL-REVIEW]: %s/%s %s kit not readable or no render images; retried each tick kit=%s"
                                 % (time.strftime("%Y-%m-%d %H:%M", time.localtime(now)), q["request_id"][:12], q["die"], q["item"], q["attempt"], kit))
                continue
            else:
                counts["HELD"] += 1
                done[key] = cls
                notes.append("- %s PST GEOM REPLY [PRIVATE-REVIEW %s] ACK HELD-%s [AUTO-VISUAL-REVIEW]: %s/%s %s %s; no review written, the controller stays parked; the owner reads the timing, a lane GEOM VERDICT with this exact kit= releases it kit=%s"
                             % (time.strftime("%Y-%m-%d %H:%M", time.localtime(now)), q["request_id"][:12], cls, q["die"], q["item"], q["attempt"], reason, kit))
                held.append("\t".join([q["die"], q["item"], str(q["attempt"]), cls, "private: " + reason,
                                       "" if facts.get("wns") is None else "%.0f" % facts["wns"],
                                       "" if facts.get("worst_slew") is None else "%.0f" % facts["worst_slew"], kit,
                                       owner_for(q["die"], q["item"], cls, cfg)]))
                continue
            if review is not None:
                side.replace(directory / "visual_review.superseded.json")
            review = {k: q[k] for k in IDENTITY}
            review.update(schema="placement-visual-review.v1", verdict=verdict, reviewer=who, image_sha256=images,
                          observation=reason, findings=[], reviewed_at=time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(now)))
            _write_json(side, review)
            counts[verdict] += 1
            done[key] = verdict
        marker = directory / "resume-scheduled.json"
        deliver(directory, q, review)                      # before the resume: the controller must find it
        if review.get("verdict") != "GOOD" or marker.exists() or any(review.get(k) != q[k] for k in IDENTITY):
            continue
        alias = alias_of(q["controller"])
        if alias == "":
            continue
        got = (resume_fn or controller_resume)(q, alias)
        if got.startswith("QUEUED "):
            _write_json(marker, {"unit": got.split()[1], "request_id": q["request_id"]})
            counts["RESUMED"] += 1
        if log and got != "NOT-WAITING":
            log("KIT-WAVE PRIVATE-VISUAL-RESUME %s/%s %s: %s" % (q["die"], q["item"], q["controller"], got))
    if commit and (held or notes):
        _publish(coord, notes, held)
    if log and any(counts.values()):
        log("KIT-WAVE PRIVATE-VISUAL-REVIEW %s" % counts)
    return counts


# ---- sample requests and explicit HELD / NODATA answers ----------------------------------------------------------------------
# A wave 1-in-N "GEOM REQ [KIT-WAVE-n sample die/item]" names a routed kit; nothing answered it (the wave routes without a verdict), so
# it sat in LOOP-GAPS as GEOM-REQ-UNANSWERED.  Every such request now gets an explicit GEOM REPLY line from the measured rule:
# ISSUES-ACCEPT (legal placement), HELD (measured SETUP / ILLEGAL / SLEW-LIMITED: the reason is in the line) or NODATA (kit unreadable);
# the placement setup estimate alone never makes a geometry verdict BAD.  Private requests that the pass holds get the same kind of line.
_SAMPLE_REQ = re.compile(r"^- (\d{4}-\d\d-\d\d \d\d:\d\d) PST GEOM REQ \[(KIT-WAVE-\d+ sample ([\w.-]+)/([\w.-]+))\] 3_place (\S+:/\S+)")
SAMPLE_MAX_AGE_H = 30.0


def default_coord():
    """~/coord, except under pytest with the account's real HOME: then a throwaway directory.  FLEET-R3 12-03: tests that ran the
    wave step on the hub appended thousands of 'ACK NODATA' lines to the live lanes/GEOM-REVIEW.md and committed them."""
    home = Path.home()
    if "PYTEST_CURRENT_TEST" in os.environ and home == Path(pwd.getpwuid(os.getuid()).pw_dir):
        d = Path(tempfile.gettempdir()) / ("ot-pytest-coord-%d" % os.getpid())
        (d / "lanes").mkdir(parents=True, exist_ok=True)
        return d
    return home / "coord"


def _answered(text, tag, die, item, since):
    floor = since
    pat = re.compile(r"GEOM (?:VERDICT|REPLY) .*?(?:\[" + re.escape(tag) + r"\]|" + re.escape(die) + "/" + re.escape(item) + r" attempt_\d+:)")
    # a NODATA reply says nothing was read: it does not answer the request (the live pass remembers its own and does not repeat it)
    return any(pat.search(ln) and ln[2:18] >= floor for ln in text.splitlines()
               if ln.startswith("- 20") and "GEOM REQ" not in ln and " ACK NODATA " not in ln)


def geom_summary(info):
    f = []
    if info.get("cells_on_macros") not in (None, 0, "0"):
        f.append("cells_on_macros=%s" % info["cells_on_macros"])
    else:
        f.append("cells_on_macros=0")
    sc = info.get("scan") or {}
    f.append("%s hop groups over 405 um, %s bits over one cycle" % (sc.get("over_reach"), sc.get("bits_over_cycle")))
    return "; ".join(f)


def sample_request_pass(cfg, st, log=None, info_fn=None, coord=None, now=None, commit=True):
    """Answer every unanswered wave sample GEOM REQ with an explicit line.  -> counts"""
    coord = Path(coord) if coord else default_coord()
    now = now or time.time()
    path = coord / "lanes" / "GEOM-REVIEW.md"
    try:
        text = path.read_text(errors="replace")
    except OSError:
        return {}
    cutoff = time.strftime("%Y-%m-%d %H:%M", time.localtime(now - SAMPLE_MAX_AGE_H * 3600))
    done = st.setdefault("auto_review_sample", {})
    counts = dict(ACCEPT=0, HELD=0, NODATA=0)
    lines, held = [], []
    reqs = []
    for ln in text.splitlines():
        m = _SAMPLE_REQ.match(ln)
        if m and m[1] >= cutoff and not _answered(text, m[2], m[3], m[4], m[1]):
            reqs.append((m[1], m[2], m[3], m[4], m[5]))
    todo, seen = [], set()
    for r in reqs:
        key = "%s|%s" % (r[1], r[4])
        if key not in done and (r[1], r[4]) not in seen:
            seen.add((r[1], r[4]))
            todo.append(r)
    infos = []
    if todo:
        with ThreadPoolExecutor(max_workers=min(REVIEW_WORKERS, len(todo))) as ex:
            infos = list(ex.map(lambda r: (info_fn or remote_info)(r[4]), todo))
    for (stamp, tag, die, item, kit), info in zip(todo, infos):
        key = "%s|%s" % (tag, kit)
        cls, reason, facts = decide(info) if info else ("NODATA", "kit not readable on its host (superseded or host gone)", {})
        when = time.strftime("%Y-%m-%d %H:%M", time.localtime(now))
        if cls == "ACCEPT":
            word, body = "ISSUES-ACCEPT", "measured: %s; %s" % (reason, geom_summary(info))
            counts["ACCEPT"] += 1
        elif cls == "NODATA":
            word, body = "NODATA", reason
            counts["NODATA"] += 1
        else:
            word, body = "HELD-" + cls, "%s; %s; routing is not blocked by this reply, the owner reads the timing" % (reason, geom_summary(info))
            counts["HELD"] += 1
            held.append("\t".join([die, item, "sample", cls, reason, "" if facts.get("wns") is None else "%.0f" % facts["wns"],
                                   "" if facts.get("worst_slew") is None else "%.0f" % facts["worst_slew"], kit, owner_for(die, item, cls, cfg)]))
        lines.append("- %s PST GEOM REPLY [%s] ACK %s [AUTO-VISUAL-REVIEW]: %s kit=%s" % (when, tag, word, body, kit))
        done[key] = word
    if commit and (lines or held):
        files = []
        if lines:
            with open(path, "a") as f:
                f.write("\n".join(lines) + "\n")
            files.append("lanes/GEOM-REVIEW.md")
        if held:
            _publish(coord, [], held)
        if lines:
            try:
                subprocess.run([str(coord / "bin" / "coord-commit.sh"), "KIT-WAVE AUTO-VISUAL-REVIEW sample replies", *files],
                               capture_output=True, timeout=180, cwd=str(coord))
            except (OSError, subprocess.TimeoutExpired):
                pass
    if log and lines:
        log("KIT-WAVE SAMPLE-REQUEST replies %s" % counts)
    return counts
