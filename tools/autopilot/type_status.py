#!/usr/bin/env python3
"""type_status.py -- one row per release-die type that is not signed off, with its ONE blocking cause (OWNER 2026-11-29:
the per-type list replaces the problem-class count).  Read-only apart from the TSV it writes.

Run on the coord hub (intel2): python3 -I tools/autopilot/type_status.py [--commit] [--out PATH] [--top 10]
  universe     the release counter's current-plan types and hard-core designs (release_tree_plan_cache.json), signed set as
               count_hourly counts it (INDEX credit included): counted rule = exported viewable detailed routing plus
               passing timing (TT setup >= -42 ps, internal FF hold >= 0, DRC 0) and no known defect (owner 11-29)
  evidence     final-stage files in the kit run dirs of every live host (this script runs itself there with --probe):
               signoff.json, stage ODBs, 6_report / 5_2_route / 5_1_grt metrics, GRT congestion table, error lines
  context      kit_wave.json holds, kit_wave_state.json, NOPROG.tsv (running jobs), OWNERS*.tsv, *-LANES.tsv
A value it cannot determine is 'unknown'.  Class rows and lane claims are never used as the cause.
"""
import argparse
import base64
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import zlib

HOSTS = ("intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3")
DIES = (("s81", "S81"), ("s81_head", "HEAD"), ("qwen_compute", "QC"), ("qwen_kvsys", "KV"), ("hbm", "HBM"))
SETUP_LIMIT = -42.0
RANK = {"none": 0, "synth": 1, "floorplan": 2, "place": 3, "cts": 4, "grt": 5, "route": 6, "signoff": 7}
ODB_STAGE = (("6_final.odb", "route"), ("5_2_route.odb", "route"), ("5_1_grt.odb", "grt"), ("4_cts.odb", "cts"),
             ("3_place.odb", "place"), ("2_floorplan.odb", "floorplan"), ("1_synth.odb", "synth"), ("1_2_yosys.v", "synth"))
NEXT_LOG = {"none": "1_*.log", "synth": "2_*.log", "floorplan": "3_*.log", "place": "4_*.log", "cts": "5_1_grt*.log",
            "grt": "5_2_route*.log", "route": "6_*.log"}
STAMP_SUFFIX = re.compile(r"_\d{10}$")
RECENT_S = 4 * 86400


# ------------------------------------------------------------------ host side (--probe): stdlib only, read-only
def _json(path):
    try:
        with open(path, errors="replace") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def _tail(path, n=65536):
    try:
        with open(path, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - n))
            return f.read().decode(errors="replace")
    except OSError:
        return ""


def _mtime(path):
    try:
        return os.path.getmtime(path)
    except OSError:
        return 0.0


def _signoff(path):
    d = _json(path)
    if not isinstance(d, dict) or "checks" not in d:
        return None
    ch = d.get("checks") or {}
    ih = d.get("internal_hold") or {}
    hold = ih.get("wns_ps") if ih.get("complete") else None
    internal = hold is not None
    if hold is None:
        hold = (ch.get("hold_ff") or {}).get("wns_ps")
    try:
        with open(path, "rb") as f:
            record = hashlib.sha256(f.read()).hexdigest()
    except OSError:
        record = ""
    bnd = (d.get("route") or {}).get("binding")
    bnd = bnd if isinstance(bnd, dict) else {}
    inputs = d.get("inputs") if isinstance(d.get("inputs"), dict) else {}
    libs = sorted({str(x) for c in (d.get("corners") or {}).values() if isinstance(c, dict) for x in c.get("macro_libs") or []})
    return {"record": record, "generated": d.get("generated"), "macro_libs": libs,
            "path": path, "t": _mtime(path), "verdict": d.get("verdict"), "setup": (ch.get("setup_tt") or {}).get("wns_ps"),
            "hold": hold, "internal": internal, "drc": (d.get("route") or {}).get("drc"), "probe": bool(d.get("probe")),
            "odb": bnd.get("odb"), "odb_sha": bnd.get("odb_sha256"), "input_sha": inputs.get("odb_sha256"),
            "bound_state": bnd.get("state"), "bound_drc": bnd.get("drc"),
            "reasons": [str(r)[:160] for r in (d.get("reasons") or [])[:4]]}


def s2close_signoff(K, newest=0):
    """Only the kept result is authoritative. An unpointed ECO iteration can be a rollback."""
    ptr = _json(os.path.join(K, "s2close", "S2CLOSE.json"))
    if not isinstance(ptr, dict):
        return None
    fin, base = ptr.get("final_signoff"), ptr.get("final_base")
    if not all(isinstance(d, str) and os.path.isabs(d) for d in (fin, base)):
        return None
    root = os.path.realpath(K)
    record = os.path.join(fin, "signoff.json")
    if any(os.path.commonpath((root, os.path.realpath(d))) != root for d in (record, base)):
        return None
    s = _signoff(record)
    if not s or s["probe"] or s["t"] < newest or not s["internal"]:
        return None
    # Match signoff.ROUTE_VERIFIED. A report-only measurement is insufficient.
    if s["bound_state"] not in ("BOUND-IDENTICAL", "BOUND-GEOMETRY", "BOUND-RECEIPT", "RECHECKED"):
        return None
    odb, sha = s["odb"], s["odb_sha"]
    if not isinstance(sha, str) or not re.fullmatch("[0-9a-f]{64}", sha) or sha != s["input_sha"]:
        return None
    if s["bound_drc"] is None or s["bound_drc"] != s["drc"]:
        return None
    if not isinstance(odb, str) or not os.path.isabs(odb) or not odb.endswith(".odb"):
        return None
    if os.path.dirname(os.path.realpath(odb)) != os.path.realpath(base) or not os.path.isfile(odb):
        return None
    if _mtime(odb) > s["t"] + 2 or not glob.glob(os.path.join(glob.escape(base), "route_binding.%s.*" % sha[:16])):
        return None
    # The receipt can survive replacement of the ODB, even when mtime is preserved.
    try:
        digest = hashlib.sha256()
        with open(odb, "rb") as f:
            before = os.fstat(f.fileno())
            for block in iter(lambda: f.read(1 << 20), b""):
                digest.update(block)
        after = os.stat(odb)
    except OSError:
        return None
    if (before.st_dev, before.st_ino, before.st_ctime_ns) != (after.st_dev, after.st_ino, after.st_ctime_ns) or not before.st_size:
        return None
    if digest.hexdigest() != sha or ptr != _json(os.path.join(K, "s2close", "S2CLOSE.json")):
        return None
    return s if _signoff(record) == s else None


def passes(s):
    return (s.get("setup") is not None and s.get("hold") is not None and s.get("drc") is not None
            and s["setup"] >= SETUP_LIMIT and s["hold"] >= 0 and s["drc"] == 0)


def gap(s):
    """sort key of a sign-off record: smaller = closer to the counting rule"""
    miss = lambda v, f: 1e12 if v is None else max(0.0, f(v))
    parts = (miss(s.get("drc"), lambda v: v), miss(s.get("setup"), lambda v: SETUP_LIMIT - v), miss(s.get("hold"), lambda v: -v))
    return (sum(1 for p in parts if p > 0), sum(parts))


def terminal_cause(tail, fail_text=""):
    """why a run STOPPED, from the END of its newest run log: (kind, text) or None when the log ends without a stop.  An [ERROR] line is not a
    cause by itself: RSZ-0060 'Max buffer count reached' is the caught hold-buffer chunk cap and the run goes on (REGISTER-CLEAN 11-29), and an
    earlier GRT-0116 is retried; a tool error counts only when the make / Tcl failure follows it at the end of the log.
    tail = last lines of the log, fail_text = FAIL_* / PROBE_STOPS marker text written by this run."""
    last = lambda n, pat: next((l for l in reversed(tail[-n:]) if re.search(pat, l)), None)
    hit = last(40, r"OT_\w*NO_PROGRESS") or last(40, r"OT_GRT_STOP")
    if hit:
        return "GUARD-STOP", hit.strip()[:220]
    end = "\n".join(tail[-25:])
    if re.search(r"FAIL_POSTCTS|SETUP_TRIAGE setup_est .*PLAN-TRIAGE\) FAIL", end):
        m = re.search(r"SETUP_TRIAGE[^\n]*?setup_est (-?[\d.]+)", end) or re.search(r"SETUP_TRIAGE[^\n]*?setup_est (-?[\d.]+)", fail_text)
        if m and float(m.group(1)) < 0:
            return "SETUP-TRIAGE", m.group(1)
        gate = last(25, r"OT_LEGACY_GATE \w+ FAIL|OT_POSTCTS_GATE .* FAIL\b") or last(25, r"FAIL_POSTCTS")
        return "FAIL", gate.strip()[:220]
    fatal = [i for i, l in enumerate(tail) if re.match(r"make(\[\d+\])?: \*\*\*", l) and i >= len(tail) - 40]
    tcl = last(15, r"^Error: .*\b[A-Z]{3}-\d{4}")
    if fatal or tcl:
        before = tail[max(0, (fatal[0] if fatal else len(tail)) - 80):]
        code = re.search(r"\b([A-Z]{3}-\d{4})", tcl).group(1) if tcl else None
        errs = [l for l in before if l.startswith("[ERROR") and ("RSZ-0060" not in l or code == "RSZ-0060")]
        pick = next((l for l in reversed(errs) if code and code in l), errs[-1] if errs else None)
        return "ERROR", (pick or tcl or next((l for l in reversed(before) if l.startswith(("Error", "FAIL"))), tail[fatal[0]])).strip()[:220]
    hit = last(8, r"^FAIL[_ A-Z-]*[: ]")
    if hit:
        return "FAIL", hit.strip()[:220]
    hit = last(6, r"^(Terminated|Killed)|out of memory")
    if hit:
        during = next((l for l in reversed(tail[-400:]) if re.search(r"with \d+ violations|optimization iteration|GRT-010[1-3]", l)), "")
        n = re.search(r"with (\d+) violations", during)
        where = "detailed route at %s violations" % n.group(1) if n else "detailed route" if "optimization iteration" in during else \
                "global route iterations" if during else ""
        return "TERMINATED", where
    hit = last(4, r"^(\[ERROR|ERROR[: ])")
    if hit and "RSZ-0060" not in hit:
        return "ERROR", hit.strip()[:220]
    return None


def ideal_port_macro_path(text, wns):
    """True when the place report's worst path `wns` is a port -> macro check against an ideal clock with the macro's insertion
    applied: the forwarded port-direct landing clocks have no tree to deliver them early, so the number is not data setup
    (QC st_a t_rst_n: -176.7 at place, -11.3 with the port clock propagated, -9.6 at finish)."""
    for block in text.split("Startpoint:")[1:]:
        hit = re.search(r"(-?[\d.]+)\s+slack", block)
        if not hit or abs(float(hit.group(1)) - wns) > 0.05:
            continue
        body = block[:hit.end()]
        return all(x in body for x in ("(input port clocked by", "Path Type: max", "clock network delay (ideal)",
                                       "macro clock tree delay"))
    return False


def place_setup_truth(m, K, rundir, design, logs):
    """replace the raw detail-place setup metric by the kit's own measurement (place_setup_stop.json: port-direct macro clocks
    propagated); without one, drop a metric whose worst path is the ideal port-clock artifact (setup is then unmeasured)"""
    if "place_setup" not in m:
        return
    stop = os.path.join(K, "place_setup_stop.json")
    d = _json(stop)
    if d and isinstance(d.get("wns"), (int, float)) and _mtime(stop) >= _mtime(os.path.join(logs, "3_5_place_dp.json")) - 60:
        m["place_setup"] = d["wns"]
        return
    try:
        with open(os.path.join(rundir, "reports/asap7", design, "base", "3_detailed_place.rpt"), errors="replace") as f:
            text = f.read()
    except OSError:
        return
    if ideal_port_macro_path(text, m["place_setup"]):
        del m["place_setup"]


def probe_kit(rundir, design, base):
    K = os.path.dirname(rundir) if os.path.basename(rundir) == "run" else rundir
    logs = os.path.join(rundir, "logs/asap7", design, "base")
    out = {"K": K, "design": design, "stage": "none", "t": 0.0}
    for odb, st in ODB_STAGE:
        if os.path.exists(os.path.join(base, odb)):
            out["stage"] = st
            break
    m = {}
    for fn, keys in (("3_5_place_dp.json", (("place_setup", "detailedplace__timing__setup__ws"),)),
                     ("4_1_cts.json", (("cts_setup", "cts__timing__setup__ws"),)),
                     ("5_1_grt.json", (("grt_setup", "globalroute__timing__setup__ws"),)),
                     ("6_report.json", (("fin_setup", "finish__timing__setup__ws"), ("fin_hold", "finish__timing__hold__ws")))):
        d = _json(os.path.join(logs, fn))
        if d:
            for k, src in keys:
                if isinstance(d.get(src), (int, float)):
                    m[k] = d[src]
    place_setup_truth(m, K, rundir, design, logs)
    d = _json(os.path.join(logs, "5_2_route.json"))
    if d and isinstance(d.get("detailedroute__route__drc_errors"), (int, float)):
        m["drc"] = d["detailedroute__route__drc_errors"]
    else:
        for fn in sorted(glob.glob(os.path.join(logs, "5_2_route*log")), key=_mtime, reverse=True)[:1]:
            hits = re.findall(r"(?:Completing \d+% with|violations =)\s*(\d+)", _tail(fn))
            if hits:
                m["drc_running"] = int(hits[-1])
    for fn in sorted(glob.glob(os.path.join(logs, "5_1_grt*log")), key=_mtime, reverse=True):
        hits = re.findall(r"^Total\s+-?\d+\s+-?\d+\s+-?[\d.]+%\s+\d+\s*/\s*\d+\s*/\s*(\d+)", _tail(fn, 1 << 18), re.M)
        if hits:
            m["grt_overflow"] = int(hits[-1])
            break
    out["m"] = m
    out["resid"] = os.path.exists(os.path.join(base, "5_1_grt.resid_allow.json"))     # FLOW-GRT-RESID accepted residual: not a GRT failure
    files = glob.glob(os.path.join(logs, "*")) + glob.glob(os.path.join(K, "*.log")) + glob.glob(os.path.join(base, "*.odb"))
    out["t"] = max([_mtime(f) for f in files] or [_mtime(base)])
    sos = []
    for pat in ("signoff*/signoff.json", "signoff*/*/signoff.json", "eco*/signoff*/signoff.json", "eco*/i*/signoff*/signoff.json",
                "eco*/*/*/signoff*/signoff.json"):
        sos += glob.glob(os.path.join(K, pat))
    got = [s for s in (_signoff(p) for p in sorted(set(sos), key=_mtime, reverse=True)[:8]) if s]
    if got:
        out["so"] = sorted(got, key=lambda s: (gap(s), -s["t"]))[0]
        out["stage"] = "signoff"
        out["t"] = max(out["t"], max(s["t"] for s in got))
    s2 = s2close_signoff(K, max((s["t"] for s in got), default=0))
    if s2:
        out["so"] = s2
        out["stage"] = "signoff"
        out["t"] = max(out["t"], s2["t"])
    runlogs = sorted(glob.glob(os.path.join(K, "run_*.log")), key=_mtime)
    stage_logs = glob.glob(os.path.join(logs, "*"))
    newest = max([_mtime(f) for f in runlogs + stage_logs] or [0.0])
    if out["stage"] != "signoff":
        out["goal"] = os.path.basename(runlogs[-1])[4:-4] if runlogs else ""
        log = runlogs[-1] if runlogs else (sorted(glob.glob(os.path.join(logs, NEXT_LOG.get(out["stage"], "*.log"))), key=_mtime) or [""])[-1]
        started = max([_mtime(os.path.join(base, o)) for o, st in ODB_STAGE if st == out["stage"]] or [0.0]) - 60
        marks = [f for f in glob.glob(os.path.join(K, "FAIL*")) + [os.path.join(K, "PROBE_STOPS.log")] if os.path.isfile(f) and _mtime(f) >= started]
        fail_text = "\n".join(_tail(f, 4000) for f in sorted(marks, key=_mtime, reverse=True))
        tail = _tail(log, 1 << 17).splitlines()
        term = terminal_cause(tail, fail_text)
        out["term"] = term
        hits = re.findall(r"OT_POSTCTS_GATE TT \(global_routing\)[^\n]*?setup_est (-?[\d.]+)", "\n".join(tail[-400:]))
        if hits and out["stage"] == "grt":
            m["grt_tt_est"] = float(hits[-1])
        # a log written in the last 45 min that has not ended in a stop belongs to a run still going (sealed ot-job copies are not in NOPROG)
        out["recent"] = not term and time.time() - newest < 2700
    m.pop("grt_setup", None)     # the kit's GRT report is the FF corner: never a TT setup number
    rev = _json(os.path.join(K, "tools_rev.json")) or {}
    out["rt"] = os.path.basename(str(rev.get("rt") or "")) if rev.get("rt") else ""
    return out


def probe(wanted):
    """-> [kit dict] for every run dir on this host whose design / kit name is in `wanted`"""
    roots = glob.glob("/srv/opentallas-scratch*/claude")
    cmd = ["find"] + roots + ["-maxdepth", "16", "(", "-name", "ot-store", "-o", "-name", ".git", "-o", "-name", "obj_dir*", "-o",
           "-name", "rt-data", "-o", "-name", "objects", "-o", "-name", "layout_review", "-o", "-name", "tools", "-o", "-name", "physical",
           "-o", "-name", "rtl", "-o", "-name", "logs", "-o", "-name", ".push-tmp", ")", "-prune", "-o", "-type", "d", "-name", "results", "-print", "-prune"]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    out = []
    for res in p.stdout.splitlines():
        for base in glob.glob(os.path.join(res, "asap7", "*", "base")):
            design = os.path.basename(os.path.dirname(base))
            rundir = os.path.dirname(res)
            K = os.path.dirname(rundir) if os.path.basename(rundir) == "run" else rundir
            names = [design, design[3:] if design.startswith("dp_") else design]
            if os.path.basename(K) not in ("work", "run"):
                names.append(STAMP_SUFFIX.sub("", os.path.basename(K)))
            hit = [n for n in names if n in wanted]
            if not hit:
                continue
            try:
                kit = probe_kit(rundir, design, base)
            except OSError:
                continue
            kit["names"] = sorted(set(hit))
            out.append(kit)
    return out


# ------------------------------------------------------------------ hub side
def scan_hosts(wanted, hosts=HOSTS):
    """-> (kits with 'host', [hosts that failed])"""
    import concurrent.futures as cf
    here = os.uname().nodename
    src = open(os.path.abspath(__file__), "rb").read()
    arg = base64.b64encode(zlib.compress(json.dumps(sorted(wanted)).encode(), 9)).decode()

    def one(h):
        if h == "intel2" and here in ("tolerant-swine", "intel2"):
            cmd = [sys.executable, "-I", "-", "--probe", arg]
        else:
            cmd = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", h, "nice python3 -I - --probe " + arg]
        try:
            p = subprocess.run(cmd, input=src, capture_output=True, timeout=1200)
            return h, json.loads(p.stdout) if p.returncode == 0 else None
        except (subprocess.TimeoutExpired, ValueError, OSError):
            return h, None

    kits, bad = [], []
    with cf.ThreadPoolExecutor(len(hosts)) as ex:
        for h, got in ex.map(one, hosts):
            if got is None:
                bad.append(h)
                continue
            for k in got:
                k["host"] = h
                kits.append(k)
    return kits, bad


def tsv_rows(path, header=True):
    try:
        L = [l.rstrip("\n").split("\t") for l in open(path, errors="replace") if l.strip() and not l.startswith("#")]
    except OSError:
        return []
    if not header or not L:
        return L
    return [dict(zip(L[0], r)) for r in L[1:]]


def base_name(n):
    n = re.sub(r"__(a\d+_\d{4}|legalrows_\d+)$", "", n)
    return re.sub(r"(?:__(?:cl|pv|r)[0-9a-f]{7,10})+$", "", n)


def family(n):
    return re.sub(r"\d+", "#", base_name(n))


def clean(s, n=300):
    return re.sub(r"[\t\r\n]+", " ", str(s or "")).strip()[:n]


def num(v):
    return "unknown" if v is None else ("%d" % v if float(v) == int(v) else "%.1f" % v)


def stamp(t):
    return time.strftime("%m-%d %H:%M", time.localtime(t)) if t else ""


def plan_of(k, current):
    m = re.search(r"/kit-wave/[^/]+/([^/]+)/(?:items|private)/", k["K"])
    if not m:
        m = re.search(r"/kit-wave/[^/]+/([^/]+)/", k["K"])
    if not m:
        return ("sealed job" if "/ot-jobs/" in k["K"] else "lane kit"), False
    ev = m.group(1)
    return ev, bool(current) and (ev == current or current.startswith(ev) or ev.startswith(current))


def lane_of(path):
    m = re.search(r"/private/([^/]+)/", path)
    if m:
        return m.group(1)
    if "/kit-wave/" in path:
        return "KIT-WAVE"
    m = re.search(r"/claude/([^/]+)/", path)
    return m.group(1) if m and m.group(1) not in ("ot-jobs", "autopilot") else ""


def signoff_cause(s):
    bad = []
    if s.get("drc") is None:
        bad.append(("DRC", "DRC unknown"))
    elif s["drc"] > 0:
        bad.append(("DRC", "DRC %s violations" % num(s["drc"])))
    if s.get("setup") is None:
        bad.append(("SETUP", "TT setup not measured"))
    elif s["setup"] < SETUP_LIMIT:
        bad.append(("SETUP", "TT setup %s ps (limit -42)" % num(s["setup"])))
    if s.get("hold") is None:
        bad.append(("HOLD", "FF hold not measured"))
    elif s["hold"] < 0:
        bad.append(("HOLD", "FF %shold %s ps" % ("internal " if s.get("internal") else "(incl. input-port starts) ", num(s["hold"]))))
    if not bad:
        return None
    others = "; also " + ", ".join(b[1] for b in bad[1:]) if len(bad) > 1 else ""
    return bad[0][0], bad[0][1] + others


def stage_cause(k):
    """(class, text) of a measured blocker in a kit without a sign-off record, or None"""
    m, st, term = k.get("m", {}), k["stage"], k.get("term")
    last = next(("; TT setup %s %s" % (num(m[k]), n) for k, n in (("grt_tt_est", "after GRT"), ("cts_setup", "at cts"), ("place_setup", "at place"))
                 if m.get(k) is not None), "")
    if st == "route":
        if m.get("drc", 0) > 0:
            return "DRC", "route DRC %s violations, no sign-off record" % num(m["drc"])
        if m.get("fin_setup") is not None and m["fin_setup"] < SETUP_LIMIT:
            return "SETUP", "finish-stage TT setup %s ps, no sign-off record" % num(m["fin_setup"])
        return "NO-SIGNOFF", "routed (finish setup %s, DRC %s), sign-off record missing%s" % (
            num(m.get("fin_setup")), num(m.get("drc")), ("; " + term[1]) if term else "")
    if term:
        kind, text = term
        if kind == "SETUP-TRIAGE":
            return "SETUP", "TT setup estimate %s ps after GRT: stopped by the pre-route triage (limit -150), not routed" % text
        if kind == "GUARD-STOP":
            if re.search(r"drt_|DRT_|stage=route", text):
                return "DRC", "detailed route stopped on no progress: %s" % text
            if "congested" in text:
                return "OVERFLOW", "global route stopped as congested, overflow %s%s" % (num(m.get("grt_overflow")), last)
            if "hold_structural" in text:
                return "HOLD", "stopped by the structural-hold guard after %s%s" % (st, last)
            return "STOPPED", "stopped by a run guard after %s%s: %s" % (st, last, text[:140])
        if kind == "TERMINATED":
            return "STOPPED", "run killed (SIGTERM / kill: cancel or watchdog) %safter %s%s, no tool error" % ("during " + text + ", " if text else "", st, last)
        if re.search(r"GRT-0(?:116|118|183)|ongestion", text):
            return "OVERFLOW", "global route congestion, overflow %s%s: %s" % (num(m.get("grt_overflow")), last, text[:140])
        return "STAGE-FAIL", "failed after %s%s: %s" % (st, last, text)
    if st == "grt":
        if m.get("drc_running"):
            return "DRC", "detailed route unfinished at %d violations" % m["drc_running"]
        if m.get("grt_overflow") and not k.get("resid"):
            return "OVERFLOW", "GRT overflow %d" % m["grt_overflow"]
    for key, name in (("grt_tt_est", "grt"), ("cts_setup", "cts"), ("place_setup", "place")):
        if m.get(key) is not None:
            return ("SETUP", "TT setup %s ps at %s (not routed)" % (num(m[key]), name)) if m[key] < SETUP_LIMIT else None
    return None


def choose(kits, current, now):
    """the evidence kit: furthest stage among the recent runs, then current plan, then newest"""
    pool = [k for k in kits if now - k["t"] < RECENT_S] or kits
    so = lambda k: (-gap(k["so"])[0], -gap(k["so"])[1]) if k.get("so") else (0, 0)
    return max(pool, key=lambda k: (RANK[k["stage"]], plan_of(k, current)[1], so(k), k["t"]))


def export_wait(s, exported, verdicts, needs_mgd):
    """why a passing record is not counted yet -> (blocker stage, text).  exported = {record sha: element} of the AGIdock INDEX,
    verdicts = rows of lanes/MERGED-DRC.tsv, needs_mgd = merged_drc_gate.mgd_needed"""
    exported, sha = exported or {}, s.get("record")
    el = exported.get(sha)
    if el is None:      # a later record of the same kit (same routed DB, exports are one per database) waits on the exported one
        found = exported.get("kit:" + os.path.dirname(os.path.dirname(str(s.get("path") or ""))))
        if found is None:
            return "export", "not exported to the AGIdock index"
        el, sha = found
    record = {"generated": s.get("generated"), "corners": {"ff": {"macro_libs": s.get("macro_libs") or []}}}
    if needs_mgd and needs_mgd(record):
        rows = [r for r in verdicts or [] if len(r) > 5 and r[1] == sha]
        if not any(r[5] == "PASS" for r in rows) or any(r[5] in ("FAIL", "LANDING-FAIL") for r in rows):
            if not rows:
                return "merged-drc", "merged DRC pending (exported as %s)" % el
            v = rows[-1]
            return "merged-drc", "merged DRC %s (exported as %s)%s" % (v[5], el, ": " + v[6][:120] if len(v) > 6 and v[6] else "")
    return "count", "exported as %s; waits for the next count (signed-store ingest) or its name does not match this type" % el


def classify(kits, current, running, hold, wave, now, index_hit, cancelled=None, exports=None):
    """-> dict of the evidence / cause columns of one type.  kits = probe dicts, running = [(host, dir, stage)], hold = reason or '',
    wave = latest kit_wave_state row or None, cancelled = CANCEL-DESIGN-FAIL evidence {host: text} of this type"""
    r = {"stage": "none", "ev": None, "cause_class": "", "cause": "", "blocker_stage": ""}
    live = {(h, d.rstrip("/")) for h, d, _ in running}
    for k in kits:
        k["live"] = (k["host"], k["K"]) in live or bool(k.get("recent"))
    if kits:
        ev = choose(kits, current, now)
        r["ev"], r["stage"] = ev, ev["stage"]
        ok = [k for k in kits if k.get("so") and passes(k["so"])]
        if ok:
            k = max(ok, key=lambda k: k["so"]["t"])
            s = k["so"]
            why = "; record says %s%s" % (s.get("verdict"), ": " + s["reasons"][0][:90] if s.get("reasons") else "") if s.get("verdict") != "SIGNED" else ""
            blocker, waits = export_wait(s, *(exports or ({}, [], None)))
            if blocker == "export" and index_hit:
                waits = "name is in the AGIdock index only on another block/plan"
            r.update(ev=k, stage="signoff", blocker_stage=blocker, cause_class="PASS-NOT-COUNTED",
                     cause="passes (setup %s, internal hold %s, DRC 0%s) but not counted: %s%s" % (
                         num(s["setup"]), num(s["hold"]), ", probe kit" if s.get("probe") else "", waits, why))
            return r
        if ev.get("so"):
            c = signoff_cause(ev["so"])
            if c:
                r.update(blocker_stage="signoff", cause_class=c[0], cause=c[1])
                return r
        elif not ev["live"]:
            c = stage_cause(ev)
            if c:
                r.update(blocker_stage=ev["stage"], cause_class=c[0], cause=c[1])
                if hold and c[0] not in ("DRC", "SETUP", "OVERFLOW"):
                    r.update(cause_class="HELD", cause="held: " + clean(hold, 220) + " | last: " + c[1][:120])
                return r
    if running or (r["ev"] and r["ev"]["live"]):
        st = running[0][2] if running else r["ev"]["stage"]
        m = r["ev"].get("m", {}) if r["ev"] else {}
        last = ", ".join("%s %s" % (k, num(v)) for k, v in sorted(m.items()))
        r.update(blocker_stage=st or r["stage"], cause_class="RUNNING", cause="running (%s), no result%s" % (st or "stage unknown", "; so far " + last if last else ""))
        return r
    if hold:
        r.update(blocker_stage=r["stage"], cause_class="HELD", cause="held: " + clean(hold, 260))
        return r
    if wave:
        st, reason = wave.get("status"), clean(wave.get("reason"), 240)
        at = wave.get("stage") or "unknown"
        if st == "ROUTE-HELD":
            r.update(blocker_stage=at, cause_class="HELD", cause="held: route-held " + clean(wave.get("route_hold") or reason, 220))
            return r
        if st in ("RUNNING", "ENQUEUED", "RETRY-INFRA"):
            r.update(blocker_stage=at, cause_class="QUEUED", cause="wave row %s at %s, no live job and no result %s" % (st, at, reason))
            return r
        if st == "FAIL" or (reason and not r["ev"]):
            cls = "HELD" if reason.startswith("WAIT") or "WAIT-" in reason[:40] else "STAGE-FAIL" if st == "FAIL" else "NOT-LAUNCHED"
            r.update(blocker_stage=at, cause_class=cls, cause="%s at %s: %s" % (st, at, reason or "unknown"))
            return r
    if r["ev"]:
        ev, st = r["ev"], r["stage"]
        m = ev.get("m", {})
        last = ", ".join("%s %s" % (k, num(v)) for k, v in sorted(m.items())) or "no metric"
        r["blocker_stage"] = st
        if cancelled and ev["host"] in cancelled:
            r.update(cause_class="STOPPED", cause="stopped by watchdog: " + clean(cancelled[ev["host"]], 220))
        elif wave and wave.get("status") == "CANCELLED" and wave.get("class") not in ("SUPERSEDED", None, "") and wave.get("reason"):
            r.update(cause_class="STOPPED", cause="cancelled: " + clean(wave["reason"], 220) + " | " + last[:80])
        elif ev.get("goal") != "route" and RANK[st] <= (RANK["grt"] if ev.get("goal") else RANK["place"]):
            what = "run dir with no stage result" if st == "none" else "%s-goal run ended after %s" % (ev["goal"], st) if ev.get("goal") else "%s-only run" % st
            r.update(cause_class="ROUTE-NOT-LAUNCHED", cause="%s, route never launched (%s)" % (what, last))
        else:
            r.update(cause_class="UNKNOWN", cause="stopped after %s with no failing measurement or error line, reason unknown (%s)" % (st, last))
        return r
    r.update(blocker_stage="none", cause_class="NEVER-LAUNCHED", cause="never launched (no run dir on any live host, no wave launch record)")
    return r


def apply_holds(c, defect, held_dirs):
    """the known-defect rule on top of the evidence: a measured failure or a live run stays the cause (the defect is appended); anything else
    (passing record, never routed, unknown) is blocked by the defect.  A passing kit under a COUNT-DO-NOT-COUNT HOLD dir says so."""
    ev = c.get("ev")
    if ev and c["cause_class"] == "PASS-NOT-COUNTED":
        for h, d, why in held_dirs:
            if h == ev["host"] and (ev["K"] + "/").startswith(d):
                c.update(cause_class="KNOWN-DEFECT" if why.startswith("KNOWN-DEFECT") else "COUNT-HOLD",
                         cause="passing record held in COUNT-DO-NOT-COUNT: " + why[:200])
                return c
    if defect:
        text = "KNOWN-DEFECT[%s] record held (owner 11-29: signed off needs no known defect)" % ",".join(defect)
        if c["cause_class"] in ("SETUP", "HOLD", "DRC", "OVERFLOW", "STAGE-FAIL", "RUNNING"):
            c["cause"] += "; also " + text
        else:
            c.update(cause_class="KNOWN-DEFECT", cause=text)
    return c


def closeness(row):
    """sort key: smaller = closer to counting"""
    c, st, ev = row["cause_class"], row["stage"], row["ev"]
    s = ev.get("so") if ev else None
    if c == "PASS-NOT-COUNTED":
        return (0, 0, 0)
    if s and gap(s)[1] <= 150:
        return (1, gap(s)[0], gap(s)[1])
    if st == "route" or c == "RUNNING" and st == "grt":
        return (2, 0, (ev or {}).get("m", {}).get("drc", 0) or 0)
    if s:
        return (3, gap(s)[0], gap(s)[1])
    pen = (ev or {}).get("m", {})
    return (4, -RANK[st], max(0.0, SETUP_LIMIT - pen.get("grt_tt_est", pen.get("cts_setup", pen.get("place_setup", -1e6)))))


def signed_exclusions(coord):
    """COUNT-AUDIT I9 (R79): {(die short name, unit): why} of lanes/SIGNED-EXCLUDE.tsv -- the rows by which stage1_tally withholds a signed unit
    (12-08 rulings: counted layout does not fit the die plan, built from older RTL).  The counter's signed set does not know them, so this
    file counted them as signed (QC header 182 against the published 176)."""
    out = {}
    try:
        with open(os.path.join(coord, "lanes/SIGNED-EXCLUDE.tsv")) as fh:
            for ln in fh:
                f = ln.rstrip("\n").split("\t")
                if ln.strip() and not ln.startswith("#") and len(f) >= 3:
                    out[(f[0], f[1])] = f[2]
    except OSError:
        pass
    return out


def apply_signed_exclude(rows, excluded):
    """a unit with a SIGNED-EXCLUDE row is not signed (same rule as stage1_tally); marks r["excluded"]; returns the number changed"""
    short = dict(DIES)
    n = 0
    for r in rows:
        why = excluded.get((short.get(r["die"], r["die"]), r["type"]))
        if why and r["signed"]:
            r["signed"], r["any"], r["excluded"] = False, "yes", why
            n += 1
    return n


def load_universe(here, coord, state_dir):
    """-> (rows {die, type, kind, names, signed, any}, totals) from the counter's cache + AGIdock index"""
    sys.path.insert(0, here)
    import count_hourly as CH
    cache = json.load(open(os.path.join(state_dir, "release_tree_plan_cache.json")))
    idx = os.path.join(state_dir, "agidock_archive_index.json")
    rev, hold = CH.stop_rows(coord)
    cache, _ = CH.credit_archived(cache, CH.index_units(idx), CH.ledger_by_odb(CH.LEDGER), rev, hold)
    alias = CH.load_element_alias()
    index = {}
    for die, el, kind in CH.index_rows(idx):
        el = alias.get((die, el), el)
        index.setdefault(die, set()).add(CH.VARIANT.sub("", el))
    records = set()
    for r in cache.get("signed_records") or []:
        records |= {r.get("name"), r.get("top")}
    defects = {}                                                   # OWNER 11-29 22:40: a record with a known defect is not signed off
    for r in cache.get("retired_records") or []:
        if r.get("known_defect"):
            for n in (r.get("name"), r.get("top")):
                defects.setdefault(n, set()).add(r["known_defect"])
    rows = []
    for e in (cache.get("plans") or {}).values():
        die = e.get("die")
        ix = index.get(die, set())
        bases = {base_name(x) for x in ix}
        sd = set(e.get("signed_designs") or {})
        st = set(e.get("signed_types") or {})
        items = [(t, "type", m) for t, m in (e.get("plan_types") or {}).items()]
        items += [(d, "core", (v or {}).get("module") or d) for d, v in (e.get("designs") or {}).items()]
        for name, kind, module in items:
            signed = name in (st if kind == "type" else sd)
            names = {name, module}
            if names & ix or (not signed and names & records):
                anyp = "yes"
            elif base_name(name) in bases:
                anyp = "other-block"
            else:
                anyp = "no"
            rows.append(dict(die=die, type=name, kind=kind, names=names, signed=signed, any="yes" if signed else anyp, index_hit=bool(names & ix),
                             defect=sorted(set().union(*[defects.get(n, set()) for n in names]))))
    apply_signed_exclude(rows, signed_exclusions(coord))
    return rows, cache


def export_state(here, coord, state_dir):
    """-> (exported {record sha: element}, MERGED-DRC rows, mgd_needed or None) for export_wait"""
    index = (_json(os.path.join(state_dir, "agidock_archive_index.json")) or {}).get("agidock_index_tsv") or ""
    exported = {}
    for f in (ln.split("\t") for ln in index.splitlines()[1:]):
        if len(f) > 3 and f[3]:
            exported[f[3]] = f[1]
            m = re.search(r"[\w.-]+:(/\S+)/signoff\.json", f[11] if len(f) > 11 else "")
            if m:
                exported["kit:" + os.path.dirname(m.group(1))] = (f[1], f[3])
    try:
        with open(os.path.join(coord, "lanes/MERGED-DRC.tsv")) as fh:
            verdicts = [ln.rstrip("\n").split("\t") for ln in fh if not ln.startswith("#")]
    except OSError:
        verdicts = []
    sys.path.insert(0, here)
    try:
        from merged_drc_gate import mgd_needed
    except ImportError:
        mgd_needed = None
    return exported, verdicts, mgd_needed


class EmptyDie(RuntimeError):
    """a die of DIES has no plan type: the plan cache was read half written (12-23 20:40: all five dies read 0 types)"""


def empty_dies(rows):
    return [s for d, s in DIES if not any(r["die"] == d and r["kind"] == "type" for r in rows)]


def load_checked(here, coord, state_dir, retries=2, wait=90):
    """load_universe, re-read after `wait` s while a die has 0 types (count_hourly rewrites the cache about :35-:45); EmptyDie if it stays"""
    for i in range(retries + 1):
        rows, cache = load_universe(here, coord, state_dir)
        bad = empty_dies(rows)
        if not bad:
            return rows, cache
        if i < retries:
            time.sleep(wait)
    raise EmptyDie("no plan types for %s after %d reads" % (",".join(bad), retries + 1))


def build(coord, state_dir, here, now=None, hosts=HOSTS):
    now = now or time.time()
    rows, _ = load_checked(here, coord, state_dir)
    todo = [r for r in rows if not r["signed"]]
    # a name used by both a type and a module of another type resolves to the type itself
    type_names = {(r["die"], r["type"]) for r in rows}
    users = {}
    for r in rows:
        for n in r["names"]:
            users.setdefault((r["die"], n), set()).add(r["type"])
    for r in todo:
        r["match"] = {n for n in r["names"] if n == r["type"] or ((r["die"], n) not in type_names and len(users[(r["die"], n)]) == 1)}
    wanted = {n for r in todo for n in r["match"]}
    kits, bad = scan_hosts(wanted, hosts)
    by_name = {}
    for k in kits:
        for n in k["names"]:
            by_name.setdefault(n, []).append(k)

    cfg = _json(os.path.join(coord, "autopilot/kit_wave.json")) or {}
    wave = {}
    for v in ((_json(os.path.join(coord, "autopilot/kit_wave_state.json")) or {}).get("items") or {}).values():
        key = (v.get("die"), v.get("item"))
        rank = (v.get("class") != "SUPERSEDED", v.get("updated") or 0)
        if key not in wave or rank > wave[key][0]:
            wave[key] = (rank, v)
    running = {}
    for x in tsv_rows(os.path.join(coord, "lanes/NOPROG.tsv")):
        kit = (x.get("kit") or "").rstrip("/")
        # the kit dir names the type (NOPROG's type column can be a family base, which would match another type)
        running.setdefault(kit_name(kit), []).append((x.get("host"), kit, x.get("stage") if x.get("stage") != "-" else ""))
    live = {x.get("lane") for x in tsv_rows(os.path.join(coord, "lanes/LIVE-LANES.tsv"))}
    dead = {x.get("lane") for x in tsv_rows(os.path.join(coord, "lanes/DEAD-LANES.tsv"))} - live
    sweep = {}
    short = {s: d for d, s in DIES}
    for x in tsv_rows(os.path.join(coord, "lanes/OWNERS-SWEEP.tsv")):
        sweep[(short.get(x.get("die")), x.get("type"))] = x.get("fresh_owner") or x.get("owning_lane")
    owners = {}
    for f in tsv_rows(os.path.join(coord, "autopilot/OWNERS.tsv"), header=False):
        if len(f) >= 12:
            for n in [f[1]] + f[11].split(","):
                owners.setdefault((f[0], n.strip()), f[4])

    short_die = {s: d for d, s in DIES}
    cancelled = {}
    for f in tsv_rows(os.path.join(coord, "lanes/CANCEL-DESIGN-FAIL.tsv"), header=False):
        if len(f) >= 8:
            die = short_die.get(f[4].split()[0].upper() if f[4] else "", f[4].split()[0] if f[4] else "")
            cancelled.setdefault((die, f[3]), {})[f[2]] = f[7]
    held_dirs = []
    for f in tsv_rows(os.path.join(coord, "lanes/COUNT-DO-NOT-COUNT.tsv"), header=False):
        if len(f) >= 3 and f[1].strip() == "HOLD" and ":" in f[0]:
            h, _, p = f[0].strip().partition(":")
            held_dirs.append((h, p.rstrip("/") + "/", f[2]))
    exports = export_state(here, coord, state_dir)
    AL = _autoloop(here)
    looped = AL.owned(coord) if AL else {}
    out = []
    for r in todo:
        die, name = r["die"], r["type"]
        d = (cfg.get("dies") or {}).get(die) or {}
        current = str(d.get("event") or "")
        mine = [k for n in r["match"] for k in by_name.get(n, []) if die_ok(k, die)]
        run = [x for n in r["match"] for x in running.get(n, []) if die_ok({"K": x[1]}, die)]
        run = sorted(set(run))
        holds = d.get("hold_items") or {}
        hold = next((str(holds[n]) for n in [name] + sorted(r["names"]) if n in holds), "")
        w = next((wave[(die, n)][1] for n in [name] + sorted(r["match"]) if (die, n) in wave), None)
        canc = next((cancelled[(die, n)] for n in [name] + sorted(r["match"]) if (die, n) in cancelled), None)
        c = apply_holds(classify(mine, current, run, hold, w, now, r["index_hit"], canc, exports), r.get("defect"), held_dirs)
        if die == "hbm" and d.get("parked"):
            c["cause"] += " [HBM parked by owner]"
        ev = c["ev"]
        newest = max(mine, key=lambda k: k["t"]) if mine else None
        m_owner = re.search(r"owner=([\w.+/-]+)", hold)
        owner = (m_owner.group(1) if m_owner else (lane_of(run[0][1]) if run and "/private/" in run[0][1] else "")  # a private kit path names its lane
                 or sweep.get((die, name)) or owners.get((die, name)) or "unknown")
        if owner in dead:
            owner += " (lane silent)"
        m_eta = re.search(r"eta=(\d{4}-\d\d-\d\d \d\d:\d\d|[\w:.-]+)", hold)
        eta = m_eta.group(1) if m_eta else "unknown"
        if m_eta and re.match(r"\d{4}-", eta) and eta < time.strftime("%Y-%m-%d %H:%M", time.localtime(now)):
            eta += " (overdue)"
        al = AL.owned_row(die, [name] + sorted(r["match"]), table=looped) if looped else None
        if al:                                     # AUTOLOOP/WIRE: the automatic timing loop owns this type
            owner = AL.OWNER
        if al and not run:
            fix = "live: %s (AUTOLOOP)" % AL.describe(al) if al["verdict"] in ("LAUNCHING", "RUNNING") else AL.describe(al)
        elif run:
            fix = "live: " + "; ".join("%s %s (%s)" % (h, s or "?", lane_of(p) or "?") for h, p, s in run[:3]) + (" +%d" % (len(run) - 3) if len(run) > 3 else "")
        elif die == "hbm" and d.get("parked"):
            fix = "none (parked)"
        elif hold:
            fix = "hold note: " + clean(hold, 200)
        else:
            fix = "none seen"
        plan, cur = plan_of(ev, current) if ev else ("", False)
        out.append(dict(
            die=dict(DIES).get(die, die), type=name, kind=r["kind"], family=family(name), signed_any_plan=r["any"],
            stage=c["stage"], blocker_stage=c["blocker_stage"], cause_class=c["cause_class"], cause=clean(c["cause"], 320),
            host=ev["host"] if ev else "", kit_dir=ev["K"] if ev else "", plan=(plan + (" (current)" if cur else " (not current)")) if ev else "",
            tool_release=(ev.get("rt") or "unknown") if ev else "", evidence_time=stamp(ev["t"]) if ev else "",
            newest_run=("%s:%s %s" % (newest["host"], newest["K"], stamp(newest["t"]))) if newest and newest is not ev else "",
            wave_state=clean("%s/%s/%s %s" % (w.get("status"), w.get("stage"), w.get("class"), stamp(w.get("updated"))), 80) if w else "",
            fix_in_flight=fix, owner_lane=owner, eta=eta, ev=ev))
    return rows, out, bad


def _autoloop(here):
    """tools/autoloop/ledger.py next to this tree, None when the tree has none"""
    sys.path.insert(0, os.path.join(here, "..", "autoloop"))
    try:
        import ledger
    except ImportError:
        return None
    return ledger


def kit_name(path):
    """type / kit name of a run dir: .../gen/<name>[_<stamp>], or .../ot-jobs/<name>-<stage>-<host>-.../work"""
    n = os.path.basename(path)
    if n == "work":
        n = re.split(r"-(?:route|grt|cts|place|synth|floorplan|signoff)-", os.path.basename(os.path.dirname(path)))[0]
    return STAMP_SUFFIX.sub("", n)


def die_ok(k, die):
    """a run dir under another die's wave tree is not this die's type"""
    m = re.search(r"/kit-wave/([^/]+)/", k["K"])
    return not m or m.group(1) == die


COLS = ("die", "type", "kind", "family", "signed_any_plan", "stage", "blocker_stage", "cause_class", "cause", "host", "kit_dir",
        "plan", "tool_release", "evidence_time", "newest_run", "wave_state", "fix_in_flight", "owner_lane", "eta")


def summary(rows, out, top):
    L = []
    for die, short in DIES:
        mine = [r for r in rows if r["die"] == die]
        rest = [r for r in out if r["die"] == short]
        t = [r for r in mine if r["kind"] == "type"]
        c = [r for r in mine if r["kind"] == "core"]
        L.append("%s: types %d signed %d | hard-core designs %d signed %d | not signed %d (of them signed on some plan %d)" % (
            short, len(t), sum(r["signed"] for r in t), len(c), sum(r["signed"] for r in c), len(rest),
            sum(r["signed_any_plan"] == "yes" for r in rest)))
        for label, key in (("furthest stage", "stage"), ("cause", "cause_class")):
            n = {}
            for r in rest:
                n[r[key]] = n.get(r[key], 0) + 1
            L.append("  by %s: %s" % (label, ", ".join("%s %d" % kv for kv in sorted(n.items(), key=lambda kv: -kv[1])) or "-"))
        for i, r in enumerate(sorted(rest, key=closeness)[:top]):
            L.append("  close %2d %s [%s] %s | %s %s | owner %s" % (i + 1, r["type"], r["stage"], r["cause"][:150], r["host"], r["evidence_time"], r["owner_lane"]))
    return L


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--probe", help="host side: base64(zlib(json wanted names))")
    ap.add_argument("--coord", default=os.path.expanduser("~/coord"))
    ap.add_argument("--state-dir", default=os.path.expanduser("~/.local/state/fleet-viz"))
    ap.add_argument("--out", help="default <coord>/lanes/TYPE-STATUS.tsv")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--commit", action="store_true", help="commit lanes/TYPE-STATUS.tsv with <coord>/bin/coord-commit.sh")
    a = ap.parse_args(argv)
    if a.probe:
        sys.stdout.write(json.dumps(probe(set(json.loads(zlib.decompress(base64.b64decode(a.probe)))))))
        return 0
    os.environ.setdefault("TZ", "America/Los_Angeles")
    time.tzset()
    here = os.path.dirname(os.path.abspath(__file__))
    path = a.out or os.path.join(a.coord, "lanes/TYPE-STATUS.tsv")
    alarm = os.path.join(os.path.dirname(path), "TYPE-STATUS-ALARM.txt")
    try:
        rows, out, bad = build(a.coord, a.state_dir, here)
    except EmptyDie as e:
        # keep the old file; the alarm file and the non-zero exit make the failure visible
        msg = "type_status: %s: kept %s unchanged, nothing written or committed" % (e, path)
        print(msg, file=sys.stderr)
        try:
            with open(alarm, "w") as f:
                f.write("ALARM %s PST %s\n" % (time.strftime("%Y-%m-%d %H:%M"), msg))
        except OSError:
            pass
        return 2
    if len(bad) > 2:
        print("type_status: %d hosts did not answer (%s): no file written" % (len(bad), ",".join(bad)), file=sys.stderr)
        return 1
    text = ["# TYPE-STATUS (tools/autopilot/type_status.py) %s PST: one row per current-plan type / hard-core design NOT signed off; counting rule = "
            "exported viewable routing + TT setup >= -42, internal FF hold >= 0, DRC 0, no known defect" % time.strftime("%Y-%m-%d %H:%M")]
    if bad:
        text.append("# INCOMPLETE: no answer from %s; their run dirs are missing below" % ",".join(bad))
    summ = summary(rows, out, a.top)
    text += ["# " + l for l in summ]
    text.append("\t".join(COLS))
    order = {s: i for i, (_, s) in enumerate(DIES)}
    for r in sorted(out, key=lambda r: (order[r["die"]], closeness(r), r["type"])):
        text.append("\t".join(clean(r[c], 400) for c in COLS))
    try:
        os.unlink(alarm)
    except OSError:
        pass
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        f.write("\n".join(text) + "\n")
    os.replace(tmp, path)
    print("\n".join(summ))
    print("type_status: %d rows -> %s%s" % (len(out), path, " (hosts missing: %s)" % ",".join(bad) if bad else ""))
    if a.commit:
        p = subprocess.run([os.path.join(a.coord, "bin/coord-commit.sh"), "TYPE-STATUS hourly (auto)", "lanes/TYPE-STATUS.tsv"],
                           capture_output=True, text=True, timeout=280)
        if p.returncode:
            print("type_status: coord-commit rc %d: %s" % (p.returncode, p.stderr[-300:]), file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
