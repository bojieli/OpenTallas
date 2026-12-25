#!/usr/bin/env python3
"""gap_audit.py -- GAP-AUDIT step 2: raw/ probes + scheduler tables -> lanes/GAP-AUDIT/GAP-UNITS.tsv (one row per open unit, first
blocker read from the kit directory / process / queue) and lanes/BLOCKERS.tsv (cause classes).  Read-only except those outputs.
    python3 -I gap_collect.py && python3 -I gap_audit.py          (every 3 h: gap_run.sh)
Hand-kept inputs in this directory:  live_lanes.txt (lanes with a live agent), class_notes.tsv (class -> owner / next action / first seen),
die_rows.tsv (die-level and validity-gap rows that no probe can derive).  State: first_seen.tsv, prev_units.tsv (for the 3 h progress test)."""
import fnmatch, re, sys, time, os
from collections import Counter, defaultdict
from pathlib import Path


_TIERS = None
def tier_records(unit):
    """R5x 12-12 (COORD): records of this unit name in the count tiers file (tiers.tsv of the tally): [(tier, routed, reason)] ; used to split ROUTED-DB-NO-STAGE1-RECORD by actual state"""
    global _TIERS
    if _TIERS is None:
        _TIERS = {}
        try:
            import csv
            rows = list(csv.reader(open(os.path.expanduser("~/.local/state/count-tally/tiers.tsv")), delimiter="\t"))
            h = rows[0]
            for r in rows[1:]:
                d = dict(zip(h, r))
                _TIERS.setdefault(d["element"].split("__ax_")[0], []).append((d["tier"], d["routed"], d["reason"]))
        except OSError:
            _TIERS = {}
    return _TIERS.get(unit, [])
HERE = Path(__file__).resolve().parent
HUB_ABS = "/srv/opentallas-scratch2/claude/hub-coord/lanes/GAP-AUDIT"


def hub_dir():
    """The ONE GAP-AUDIT directory.  No side effects, never raises, never guesses.

    OT_GAP_AUDIT_DIR wins (tests, a deliberate dry run on a copy).  Otherwise the ABSOLUTE hub path, not ~/coord:
    ~/coord is a symlink to hub-coord on the hub, but on other hosts it is a REAL, STALE directory or absent (the
    PUBLISH-PATH-TRUTH lane found a 28-row ledger there against 1047 live), and .resolve() cannot tell a stale real
    directory from the hub -- it only follows a symlink that exists.  ~/coord is used only when it IS the hub.  When
    neither is the hub this returns the absent absolute path, so a read fails loudly instead of returning stale rows.
    """
    e = os.environ.get("OT_GAP_AUDIT_DIR")
    if e:
        return Path(e).resolve()
    p = Path(HUB_ABS)
    if p.is_dir():
        return p
    try:
        h = (Path.home() / "coord/lanes/GAP-AUDIT").resolve()
    except OSError:
        return p
    return h if "hub-coord" in h.parts else p


HUB = hub_dir()
# LEDGER-ONE-PATH 12-16 (S81-DSDV-PREFLOOR; a lane read a FROZEN FULL COPY of this directory and reported three-day-old
# ownership): every ledger these scripts read, and every file they write, lives at HUB, never beside the script.  The copy
# under ~/grt_tooling_run/lanes/GAP-AUDIT (frozen 12-13 23:21) carries a byte-identical gap_audit.py and gap_run.sh next to
# a stale owner_override.tsv, and gap_run.sh does `cd "$(dirname "$0")"`, so running it there republished GAP-UNITS /
# BLOCKERS from the stale ledger while looking like a correct run.  A plain `find ~` shows only that copy, because ~/coord
# is a symlink and find does not follow it.  OT_GAP_AUDIT_DIR overrides HUB for tests and a deliberate dry run on a copy.

def _load_aliases():
    """lanes/OWNER-ALIAS.tsv: name <tab> die (S81/HEAD/QC/KV or *) <tab> alias target <tab> live agent id"""
    out, ids = {}, {}
    try:
        for ln in open(HUB.parent / "OWNER-ALIAS.tsv"):
            f = ln.rstrip("\n").split("\t")
            if ln.startswith("#") or len(f) < 3:
                continue
            out[(f[0], f[1])] = (f[2], f[3] if len(f) > 3 else "")
            ids[f[2]] = f[3] if len(f) > 3 else ""
    except OSError:
        pass
    return out, ids

ALIASES, ALIAS_IDS = _load_aliases()
ALIAS_TARGETS = {v[0] for v in ALIASES.values()}
COORD = Path.home() / "coord"
RAW = HUB / "raw"
HOSTNAME = {"tolerant-swine": "intel2", "mighty-parakeet": "epyc13", "exact-sole": "epyc14", "helped-puma": "intel3"}
CHAIN = ["none", "bind", "kit", "synth", "floorplan", "place", "cts", "grt", "route", "final"]
RANK = {s: i for i, s in enumerate(CHAIN)}
NOW = time.time()

def rows(path):
    try:
        lines = [l for l in Path(path).read_text(errors="replace").split("\n") if l and not l.startswith("#")]
    except OSError:
        return []
    head = lines[0].split("\t") if lines else []
    return [dict(zip(head, l.split("\t"))) for l in lines[1:]]

def stage_of_text(t):
    t = t or ""
    for pat, st in ((r"detail_route|5_2_route|drt\.tcl|/drt", "route"), (r"global_route|5_1_grt|grt", "grt"), (r"4_1_cts|cts\.tcl|\bcts\b", "cts"),
                    (r"3_\d_place|global_place|detail_place|resize\.tcl|place", "place"), (r"2_\d_floorplan|floorplan|pdn|tapcell|macro_place", "floorplan"),
                    (r"yosys|synth|1_1_|1_2_", "synth"), (r"6_final|final_report|klayout|6_1_|gds", "final")):
        if re.search(pat, t):
            return st
    return ""

def parse_kit_line(p):
    """one `K` line of a host probe (already split on tabs) -> the kit-dir dict the audit reads"""
    return dict(state=p[2], design=p[3] if len(p) > 3 else "", odbs=p[4] if len(p) > 4 else "", log=p[5] if len(p) > 5 else "",
                log_t=int(p[6]) if len(p) > 6 and p[6].isdigit() else 0, last=p[7] if len(p) > 7 else "", err=p[8] if len(p) > 8 else "",
                nit=p[9] if len(p) > 9 else "", gst=p[10] if len(p) > 10 else "", fail=p[11] if len(p) > 11 else "")


def odb_times(odbs):
    """mtimes (epoch s) of every .odb the probe listed for a kit dir (`name.odb@mtime`, any stage name: a database of any stage is resumable state)"""
    return [int(t) for _n, t in re.findall(r"(\S+?\.odb)@(\d+)", odbs or "")]


def stage_of_odbs(odbs):
    best = "none"
    for name in re.findall(r"(\S+?)@\d+", odbs or ""):
        st = ("final" if name.startswith("6_") else "route" if name.startswith("5_2") or name.startswith("5_route") else "grt" if name.startswith("5_1")
              else "cts" if name.startswith("4_") else "place" if name.startswith("3_place") or name.startswith("3_5") else "floorplan" if name.startswith("2_floorplan") or name.startswith("2_4")
              else "synth" if name.startswith("1_") else "")
        if st and RANK[st] > RANK[best]:
            best = st
    return best

CONG_LOW_TOTAL = 1000     # = physical/common_flow/failfast_rules.CONG_LOW_TOTAL (pinned by tools/fleet/test_gap_audit_writer.py): NOT-CONGESTED is only a verdict below it


def nit_text(nit):
    """K7 / K8 (R84 12-18): the kit NEXT_ITERATION.json quote (host_probe.sh: `rule:X overflow:N cong_class:Y fix:Z [report_capped:true|false]`) as GAP-UNITS prints it.
      K7  the overflow is a sum over a congestion report truncated at 10000 markers per direction: `report_capped:true` -> `overflow:N+ (capped: lower bound, real is higher)`;
          a quote from a probe that predates the token -> `(cap status unknown: probe predates report_capped)`; false -> unchanged.
      K8  `cong_class:NOT-CONGESTED fix:none` at overflow >= CONG_LOW_TOTAL is the stale kit-copy classifier's false zero (clock-only Total 0/0/0;
          COUNT-AUDIT-R82-K9-1218): printed as UNMEASURED with the one-line fix `measure`, never `fix:none`."""
    nit = (nit or "").strip()
    m = re.search(r"overflow:(\d+)", nit)
    if not m:
        return nit
    n = int(m.group(1))
    cap = re.search(r"report_capped:(true|false)", nit)
    ct = re.search(r"cong_total:(\d+)", nit)
    nit = re.sub(r"\s*(?:report_capped:(?:true|false)|cong_total:\d+)", "", nit)
    if cap and cap.group(1) == "true" and ct and int(ct.group(1)) != n:
        # `report_capped` describes the congestion REPORT; this overflow came from the log (final table / iteration line), not from that sum: label it so
        nit = nit.replace("overflow:%d" % n, "overflow:%d (from the log; the congestion report is capped, its own sum %d is a lower bound)" % (n, int(ct.group(1))), 1)
    elif cap and cap.group(1) == "true":
        nit = nit.replace("overflow:%d" % n, "overflow:%d+ (capped: lower bound, real is higher)" % n, 1)
    elif not cap and n >= CONG_LOW_TOTAL:
        nit = nit.replace("overflow:%d" % n, "overflow:%d (cap status unknown: probe predates report_capped)" % n, 1)
    if n >= CONG_LOW_TOTAL:
        nit = re.sub(r"cong_class:NOT-CONGESTED\s+fix:none",
                     "cong_class:UNMEASURED(stale kit classifier said NOT-CONGESTED at overflow %d; ignored) fix:measure" % n, nit)
    return nit.strip()


STALE_EVIDENCE_H = 24
STALE_EVIDENCE_NOTE = "all evidence is old (no live job, newest log and newest database more than %d h old): rebuild from the plan, do not resume" % STALE_EVIDENCE_H


def stale_evidence_age_h(containers, kit_dirs, now):
    """COORD 12-18 (S81-SVC-OWNER, review of #350): hours of age of the unit's newest log when ALL of its evidence is old: no container, the newest log of
    any of the unit's kit dirs and the newest .odb of ANY of them (a database in another dir is resumable too) are each older than STALE_EVIDENCE_H;
    else None.  kit_dirs: the dicts of parse_kit_line for the unit's existing dirs.  The row stays listed (BLOCKERS counts it) under its own class."""
    if containers:
        return None
    logs = [k["log_t"] for k in kit_dirs if k.get("log_t")]
    if not logs:
        return None
    newest = max(logs + [t for k in kit_dirs for t in odb_times(k.get("odbs"))])
    age = int((now - newest) // 3600)
    return int((now - max(logs)) // 3600) if age >= STALE_EVIDENCE_H else None


def grt_stop_blocker(lastraw, lastnit, lastlog):
    """the first_blocker text of a unit whose GRT was stopped by the overflow watchdog (the quote of NEXT_ITERATION goes through nit_text)"""
    return "GRT overflow watchdog stop (%s); NEXT_ITERATION: %s; fix class = floorplan/placement change, NOT resume || %s" % (
        lastraw[:90], nit_text(lastnit) or "not read (older probe; re-run gap_collect)", lastlog[:140])


LIVE_CLASS = re.compile(r"^(RUNNING|PAUSED|SILENT-3H)(-|$)")
DEADISH_CLASS = re.compile(r"^(DEAD|NEVER-STARTED|RETIRED)(-|$)")
STAGE_IN_CLASS = re.compile(r"^(?:RUNNING|PAUSED|SILENT-3H)-(?:IN-)?([A-Z]+)$")


def class_state_conflict(cls, state, active):
    """K9 (R84 12-18): '' when the class agrees with the unit's state, else why not.  A hand-kept owner_override.tsv class replaced the computed one
    whatever the unit was doing: kv_leaf t2 RUNNING but class DEAD, rs__t5 NEVER-STARTED but RUNNING-IN-PLACE, pvso_entry t2_rs in grt but RUNNING-IN-FLOORPLAN.
    Three tests: a live job (RUNNING / PAUSED) with a DEAD / NEVER-STARTED / RETIRED class; no live job (DEAD / NEVER-STARTED / QUEUED) with a RUNNING / PAUSED /
    SILENT class; a RUNNING-IN-<STAGE> class whose stage is not the stage of the live job."""
    cls = cls or ""
    if state in ("RUNNING", "PAUSED") and DEADISH_CLASS.match(cls):
        return "class %s but state %s (a job is live)" % (cls, state)
    if state not in ("RUNNING", "PAUSED") and LIVE_CLASS.match(cls):
        return "class %s but state %s (no live job)" % (cls, state)
    m = STAGE_IN_CLASS.match(cls)
    if m and state in ("RUNNING", "PAUSED") and active in RANK and m.group(1).lower() != active:
        return "class %s names stage %s but the live job is in %s" % (cls, m.group(1).lower(), active)
    return ""


def lane_of(path):
    m = re.search(r"/private/([^/]+)/", path) or re.search(r"/claude/([^/]+)/", path) or re.search(r"/dev/shm/([^/]+)/", path)
    l = m.group(1) if m else ""
    if l.startswith("kw4") or l == "ot-jobs":
        return "KIT-WAVE"
    return l

def load():
    units = {r["unit"]: r for r in rows(COORD / "lanes/STAGE1-TALLY.tsv") if r.get("stage1") == "no" and r.get("die") != "HBM"}
    # 12-11 COORD: units retired by their owner (hand-kept retired_units.tsv) are not open; dirs are kept, never deleted here
    try:
        ret = {l.split("\t")[1] for l in (HUB / "retired_units.tsv").read_text().split("\n") if l.strip() and not l.startswith("#") and len(l.split("\t")) > 1}
    except OSError:
        ret = set()
    for u in list(ret):
        if u in units and (units[u].get("signed") == "yes" or units[u].get("stage1") == "yes"): ret.discard(u)
    units = {k: v for k, v in units.items() if k not in ret}
    wave = defaultdict(list)
    for r in rows(COORD / "autopilot/kit_wave_stages.tsv"):
        if r.get("plan_current") == "yes" and r.get("item") in units:
            wave[r["item"]].append(r)
    conts, kits, hosts = [], {}, {}
    for f in sorted(RAW.glob("probe_*.tsv")):
        host = f.stem.split("_", 1)[1]
        procs = defaultdict(list)
        cl = []
        for l in f.read_text(errors="replace").split("\n"):
            p = l.split("\t")
            if p[0] == "H" and len(p) >= 7:
                hosts[host] = dict(load=p[3], threads=p[4], mem_avail_gb=p[5], swap_free_gb=p[6], t=int(p[2]))
            elif p[0] == "C" and len(p) >= 7:
                cl.append(dict(host=host, cid=p[1], name=p[2].lstrip("/"), paused=p[3] == "true", started=p[4], mounts=p[5], args=p[6]))
            elif p[0] == "P" and len(p) >= 10:
                procs[p[8]].append(dict(pid=p[1], stat=p[2], et=int(p[3]), ct=int(p[4]), nlwp=int(p[5]), comm=p[7], args=p[9]))
            elif p[0] == "K" and len(p) >= 3 and p[2] != "SHALLOW":
                kits[(host, p[1])] = parse_kit_line(p)
        for c in cl:
            c["procs"] = procs.get(c["cid"], [])
            c["dirs"] = [m.split(">")[0] for m in c["mounts"].split() if re.match(r"^/(srv|dev/shm|home)", m) and not re.search(r">/(OpenROAD|usr|etc|opt|platforms)", m)]
            c["dirs"] = [d for d in c["dirs"] if d.count("/") >= 4]
            conts.append(c)
    try:
        clients = [l for l in (RAW / "hub_clients.txt").read_text(errors="replace").split("\n") if l.strip()]
    except OSError:
        clients = []
    return units, wave, conts, kits, hosts, clients

class Matcher:
    def __init__(self, names):
        self.names = sorted(names, key=len, reverse=True)
    def find(self, text):
        """all open units named in text; a name counts when it is not the prefix of a longer type name"""
        out, used = set(), []
        for n in self.names:
            i = text.find(n)
            while i >= 0:
                j = i + len(n)
                nxt = text[j:j + 4]
                ok = not (nxt[:1].isalnum() or nxt.startswith("__"))
                if ok and not any(a <= i < b for a, b in used):
                    out.add(n); used.append((i, j))
                elif not ok:
                    used.append((i, j))
                i = text.find(n, j)
        return out

ERR_CLASSES = [
    (r"GRT-0116|GRT-0118|congestion|overflow", "GRT-OVERFLOW"),
    (r"DRT-0255|Maze Route cannot find", "DRT-MAZE-NO-PATH"),
    (r"DRT-0073|pin access|No access point", "DRT-PIN-ACCESS"),
    (r"PDN-|pdn|psm|unconnected", "PDN-PG"),
    (r"DPL-|detail(ed)? placement|legal", "PLACE-LEGALIZE"),
    (r"GPL-|global placement|diverg", "PLACE-GLOBAL"),
    (r"MPL-|macro", "MACRO-PLACE"),
    (r"CTS-|clock tree|OT_CLAND|clock land", "CTS-CLOCK-LANDING"),
    (r"Killed|exit 137|SIGKILL|oom|137", "KILLED-OOM-OR-STOP"),
    (r"Terminated|143|SIGTERM", "TERMINATED-STOPPED"),
    (r"No such file|cannot open|not found|FileNotFound|missing", "MISSING-INPUT-FILE"),
    (r"STA-|ORD-|invalid command|syntax|Traceback|Error: \S+\.tcl", "SCRIPT-OR-TOOL-ERROR"),
    (r"BIND|bind|TOPOLOGY|plan mismatch|stale", "BIND-OR-PLAN-STALE"),
    (r"preflight|PREFLIGHT|lint|LINT", "PREFLIGHT-OR-LINT"),
    (r"synth|yosys|ABC", "SYNTH-ERROR"),
]

def err_class(text):
    for pat, c in ERR_CLASSES:
        if re.search(pat, text or ""):
            return c
    return "OTHER-ERROR" if (text or "").strip() else ""

def apply_overrides(out, ovr):
    """owner_override.tsv rows (die, unit glob, class, lane, agent id, fix, next) onto the computed rows, then the K9 class-vs-state check on every row"""
    for r in out:
        r["ovr_lane"] = r["ovr_fix"] = r["ovr_next"] = r["class_check"] = ""
        for o in ovr:
            if len(o) >= 7 and o[0] == r["die"] and fnmatch.fnmatchcase(r["unit"], o[1]):
                if o[2]:
                    # K9: a hand-kept class that contradicts the probed state / stage is NOT printed; the computed class stays and the override is named
                    bad = class_state_conflict(o[2], r["state"], r["active_stage"])
                    if bad:
                        r["class_check"] = "OVERRIDE-CLASS-IGNORED (owner_override.tsv %s %s): %s" % (o[0], o[1], bad)
                    else:
                        r["class"] = o[2]
                if o[3]: r["live_owner"], r["owner_id"], r["ovr_lane"] = o[3], o[4], o[3]
                r["ovr_fix"], r["ovr_next"] = o[5], o[6]
                break
    for r in out:
        if not r["class_check"]:
            bad = class_state_conflict(r["class"], r["state"], r["active_stage"])
            if bad:
                r["class_check"] = "CLASS-STATE-CONFLICT: " + bad
        if (r["active_stage"] in RANK and r["done_stage"] in RANK and RANK[r["active_stage"]] <= RANK["synth"]
                and RANK[r["done_stage"]] >= RANK["grt"]):      # a restart from synthesis over a grt / route / final database; a rebuild in place after an older cts database is normal (review of #349)
            # K9: a live job behind the newest database of the unit (a column in synth with done_stage final): a rebuild or an older kit dir, say which stage is which
            r["class_check"] = (r["class_check"] + "; " if r["class_check"] else "") + "STAGE-BEHIND: live job in %s, newest database stage %s (a restart from scratch, or a stale kit dir)" % (r["active_stage"], r["done_stage"])


def main():
    if not HUB.is_dir():
        raise SystemExit("gap_audit: hub ledger directory %s is not there -- refusing to run rather than publishing "
                         "from a stale local copy.  Set OT_GAP_AUDIT_DIR to run against a copy." % HUB)
    units, wave, conts, kits, hosts, clients = load()
    live = {l.split()[0] for l in (HUB / "live_lanes.txt").read_text().split("\n") if l.strip() and not l.startswith("#")} if (HUB / "live_lanes.txt").exists() else set()
    M = Matcher(units)
    alias = {}   # (host, dir) -> unit from the type_status scan and the scheduler (lane kits whose path has no type name)
    for l in (COORD / "lanes/TYPE-STATUS.tsv").read_text(errors="replace").split("\n"):
        f = l.split("\t")
        if len(f) > 14 and f[1] in units:
            if f[10].startswith("/"): alias[(f[9], f[10].rstrip("/"))] = f[1]
            m = re.match(r"^(\w+):(/\S+)", f[14])
            if m: alias[(m.group(1), m.group(2).rstrip("/"))] = f[1]
    for u, rs in wave.items():
        for r in rs:
            m = re.match(r"^(\w+):(/\S+)", r.get("kit") or "")
            if m: alias[(m.group(1), m.group(2).rstrip("/"))] = u
    def units_of(host, dirs, text):
        found = set(M.find(text))
        for d in dirs:
            k = kits.get((host, d)) or {}
            found |= M.find(d + " " + (k.get("design") or ""))
            for (h, a), u in alias.items():
                if h == host and d.count("/") >= 5 and (d == a or d.startswith(a + "/") or a.startswith(d + "/")):
                    found.add(u)
        return found
    per = defaultdict(lambda: dict(conts=[], dirs=[], clients=0))
    for c in conts:
        for u in units_of(c["host"], c["dirs"], c["mounts"] + " " + c["args"] + " " + " ".join(p["args"] for p in c["procs"])):
            per[u]["conts"].append(c)
    for (host, d), k in kits.items():
        for u in units_of(host, [d], d):
            per[u]["dirs"].append((host, d, k))
    for l in clients:
        for u in M.find(l):
            per[u]["clients"] += 1
    prev = {r["unit"]: r for r in rows(HUB / "prev_units.tsv")}
    noprog = {}
    for l in (COORD / "lanes/NOPROG.tsv").read_text(errors="replace").split("\n") if (COORD / "lanes/NOPROG.tsv").exists() else []:
        f = l.split("\t")
        if len(f) > 10 and not l.startswith("#"): noprog[f[9]] = (f[0], f[10][:160])
    out = []
    for u, t in sorted(units.items(), key=lambda kv: (kv[1]["die"], kv[0])):
        p = per[u]
        ws = sorted(wave.get(u, []), key=lambda r: r.get("updated", ""))
        real = [r for r in ws if r.get("status") != "LINT-ADVISORY"]
        wlast = real[-1] if real else (ws[-1] if ws else {})
        wfail = [r for r in ws if r.get("status") in ("FAIL", "RETRY-INFRA")]
        attempts = max([int(m) for r in ws for m in re.findall(r"attempt_(\d+)", r.get("kit", "") + r.get("evidence", ""))] +
                       [int(m) for c in p["conts"] for m in re.findall(r"attempt_(\d+)", c["mounts"])] + [0])
        done = "none"; newest_log_t = 0; err = ""; lastlog = ""; lastnit = ""; lastraw = ""; bestgst = ""; bestnit = ""; gone = 0; exist = 0; lanes = Counter(); route_dirs = []; fails = []
        for host, d, k in p["dirs"]:
            if k["state"] == "GONE":
                gone += 1; continue
            exist += 1
            st = stage_of_odbs(k["odbs"])
            if RANK[st] > RANK[done]: done = st; bestgst = k.get("gst") or ""; bestnit = k.get("nit") or ""
            elif RANK[st] == RANK[done] and k.get("gst") and not bestgst: bestgst = k["gst"]
            if RANK[st] >= RANK["route"]: route_dirs.append("%s:%s" % (host, d))
            if k["log_t"] > newest_log_t:
                newest_log_t = k["log_t"]; err = k["err"] or ""; lastlog = "%s:%s | %s" % (host, k["log"], k["last"]); lastnit = k.get("nit", ""); lastraw = (k.get("gst") or k["last"] or "")
            lanes[lane_of(d)] += 1
            if k.get("fail"): fails.append("%s:%s | %s" % (host, d, k["fail"]))
        act = []
        for c in p["conts"]:
            st = ""
            for pr in c["procs"]:
                s = stage_of_text(pr["args"])
                if s and (not st or RANK[s] > RANK[st]): st = s
            st = st or stage_of_text(c["args"]) or "wrapper"
            logt = max([kits.get((c["host"], d), {}).get("log_t", 0) for d in c["dirs"]] + [0])
            act.append(dict(host=c["host"], name=c["name"], paused=c["paused"], stage=st, log_age_h=round((NOW - logt) / 3600, 1) if logt else -1,
                            cpu_h=round(sum(pr["ct"] for pr in c["procs"]) / 3600, 1), lane=lane_of(" ".join(c["dirs"])),
                            codex=("CODEX" in (str(c.get("name","")) + " " + str(c.get("args","")) + " " + " ".join(c["dirs"]) + " " + " ".join(pr.get("args","") for pr in c["procs"])).upper())))
            lanes[act[-1]["lane"]] += 2
        running = [a for a in act if not a["paused"]]
        paused = [a for a in act if a["paused"]]
        if running: state = "RUNNING"
        elif paused: state = "PAUSED"
        elif p["clients"]: state = "QUEUED"
        elif exist or gone or real: state = "DEAD"
        else: state = "NEVER-STARTED"
        furthest_active = max([a["stage"] for a in act if a["stage"] in RANK], key=lambda s: RANK[s], default="")
        flagged = [(a, noprog[a["name"]]) for a in act if noprog.get(a["name"], ("PROGRESSING",))[0] != "PROGRESSING"]
        silent = state == "RUNNING" and bool(flagged) and len(flagged) == len(running)
        wreason = (wlast.get("reason") or "")[:240]
        wstat = "%s/%s/%s" % (wlast.get("stage", ""), wlast.get("status", ""), wlast.get("class", "")) if wlast else "no-wave-row"
        if route_dirs:
            recs = tier_records(u)
            if any(r[1] == "True" for r in recs):
                cls = "ROUTED-EXPORTED-NOT-COUNTED"
                first = "a record of this unit is ROUTED in the tiers file but the tally does not count it (see tally_blocker); routed database %s" % route_dirs[0]
            elif recs:
                cls = "RECORD-BOUND-NOT-ROUTED"
                first = "record exists and fails stage 1: %s (%d record(s)); routed database %s" % (recs[-1][2][:110], len(recs), route_dirs[0])
            elif state == "RUNNING":
                cls = "ROUTED-DB-NO-RECORD-ECO-RUNNING"
                first = "routed database exists (%s), no exported record of this unit name, a job is running on it" % route_dirs[0]
            else:
                cls = "ROUTED-DB-NO-EXPORT-RECORD"
                first = "routed database exists (%s) but no exported record of this unit name: export + short scan + PG not done" % route_dirs[0]
        elif state in ("RUNNING", "PAUSED"):
            st = furthest_active or done
            cls = "%s-IN-%s" % ("SILENT-3H" if silent else state, (st or "unknown").upper())
            first = "; ".join("%s %s %s%s log_age %sh cpu %sh [%s]" % (a["host"], a["name"], a["stage"], " PAUSED" if a["paused"] else "", a["log_age_h"], a["cpu_h"], a["lane"]) for a in act[:4])
            if flagged: first += " || NOPROG: " + "; ".join("%s %s %s" % (a["name"], v[0], v[1]) for a, v in flagged[:2])
        elif state == "QUEUED":
            pre = wlast.get("status") == "RUNNING" and wlast.get("stage") in ("gen", "gen_lint", "kit_rtl", "preflight", "kit_plan_copy", "kit_topology", "kit_snap", "src_manifest", "env_effect", "geom", "geom_run", "")
            cls = "KIT-GENERATION-ON-HUB" if pre else "QUEUED-NOT-ADMITTED"
            first = "%d hub client process(es), no container on any host; scheduler %s (updated %s)" % (p["clients"], wstat, wlast.get("updated", ""))
        elif state == "DEAD":
            ec = err_class(err) if exist else ""
            if bestgst: lastraw = bestgst; lastnit = bestnit or lastnit
            if re.search(r"OT_GRT_STOP|GRT-0116|OT_GRT_OVERFLOW_ABORT", lastraw):   # 12-11 COORD (S81-DEAD-RESUME): global-route overflow watchdog stop, not "no error line"; a resume repeats the same GRT
                cls = "DEAD-AFTER-%s-GRT-OVERFLOW-STOP" % done.upper()
                first = grt_stop_blocker(lastraw, lastnit, lastlog)
            elif fails:   # GRT-TOOLING: a FAIL_* marker file in the kit dir is the first blocker (was shown as NO-ERROR-LINE)
                mk = re.match(r".*\| (FAIL_[A-Za-z0-9_]+):", fails[0])
                cls = "DEAD-AFTER-%s-%s" % (done.upper(), (mk.group(1) if mk else "FAIL-MARKER").replace("_", "-"))
                first = "marker %s || last log: %s" % (fails[0][:260], lastlog[:120])
            elif ec:
                cls = "DEAD-AFTER-%s-%s" % (done.upper(), ec); first = "%s || err: %s" % (lastlog[:200], err[:200])
            elif exist and wlast.get("status") == "RUNNING":
                cls = "SCHEDULER-SAYS-RUNNING-NO-PROCESS"; first = "scheduler %s (updated %s) but no container and no hub client; last file: %s" % (wstat, wlast.get("updated", ""), lastlog[:220])
            elif exist:
                age = stale_evidence_age_h(len(act), [k for _h, _d, k in p["dirs"] if k["state"] != "GONE"], NOW)
                if age is not None:   # COORD 12-18: a DEAD row whose evidence is all old is a rebuild from the plan, not a resume
                    cls = "STALE-EVIDENCE-%s" % ((t.get("blocker") or "unknown")[:60])
                    first = "newest log %d h old, no container, no stage odb newer than %d h || %s" % (age, STALE_EVIDENCE_H, lastlog[:240])
                else:
                    cls = "DEAD-AFTER-%s-NO-ERROR-LINE" % done.upper(); first = lastlog[:300]
            else:
                wc = err_class(wreason)
                if wlast.get("status") == "RUNNING":
                    cls = "SCHEDULER-SAYS-RUNNING-NO-PROCESS"
                elif re.search(r"KIT_PREFLIGHT", wreason): cls = "DEAD-KIT-PREFLIGHT-FAIL"
                elif re.search(r"OOM|earlyoom|Error 24[17]|rc 137", wreason): cls = "DEAD-OOM-KILLED-NOT-RELAUNCHED"
                elif re.search(r"NOT-RUN|missing input|kit dir missing|snapshot", wreason): cls = "DEAD-KIT-INPUT-OR-SNAPSHOT-MISSING"
                elif re.search(r"Tcl error|Error: \S+\.tcl|MPL-|overlaps", wreason): cls = "DEAD-TOOL-ERROR-" + (re.search(r"(macro_place|global_place|floorplan|cts|global_route|detail_route)", wreason) or re.search(r"(place)", "place")).group(1).upper()
                else: cls = "DEAD-KIT-DIR-GONE-" + (wlast.get("status") or "NO-SCHEDULER-ROW")
                first = "kit dir deleted (%d known paths gone, 0 exist); scheduler: %s (updated %s) %s" % (gone, wstat, wlast.get("updated", ""), wreason)
        else:
            cls = "NEVER-STARTED-" + (t.get("blocker") or "unknown")[:60]; first = "no process, no queue client, no kit dir; scheduler: %s %s; tally blocker %s" % (wstat, wreason, t.get("blocker"))
        ll = [l for l, _ in lanes.most_common() if l]
        # COORD R37 O2 12-10: lanes with no live agent hand their units to the live lane that took the area over
        # COORD 12-11: ONE owner-alias map, lanes/OWNER-ALIAS.tsv (name, die or *, alias target, live agent id); a name that is not live is replaced by its alias
        # target with the agent id next to it, and the original name goes to the owner_original column.  Targets named in the map count as live.
        ll_o = list(ll); alias_used = []
        def _alias(name, die):
            a = ALIASES.get((name, t["die"])) or ALIASES.get((name, "*"))
            return a
        ll = []
        for l in ll_o:
            a = _alias(l, t["die"])
            if a: ll.append(a[0]); alias_used.append(l)
            else: ll.append(l)
        live_owner = next((l for l in ll if l in live or l in ALIAS_TARGETS), "")
        if not live_owner and t.get("owner"):
            a = _alias(t.get("owner"), t["die"])
            if a: live_owner = a[0]; alias_used.append(t.get("owner"))
        alias_id = ALIAS_IDS.get(live_owner, "")
        pv = prev.get(u, {})
        changed = "" if not pv else ("same" if (pv.get("class"), pv.get("done_stage"), pv.get("state")) == (cls, done, state) else "changed")
        out.append(dict(die=t["die"], unit=u, state=state, done_stage=done, active_stage=furthest_active, **{"class": cls}, first_blocker=first.replace("\t", " "),
                        jobs_running=len(running), jobs_running_codex=sum(1 for a in running if a["codex"]), jobs_running_production=sum(1 for a in running if not a["codex"]), jobs_paused=len(paused), hub_clients=p["clients"], kit_dirs_exist=exist, kit_dirs_gone=gone, attempts=attempts,
                        wave=wstat, wave_fail_rows=len(wfail), tally_stage=t.get("stage"), tally_blocker=t.get("blocker"), tally_owner=t.get("owner"),
                        lanes_from_paths=",".join(ll[:4]), live_owner=live_owner or "NONE", owner_id=alias_id, owner_was=",".join(sorted(set(alias_used))), vs_prev=changed))
    ovr = [l.split("\t") for l in (HUB / "owner_override.tsv").read_text().split("\n") if l and not l.startswith("#")] if (HUB / "owner_override.tsv").exists() else []
    apply_overrides(out, ovr)
    cols = list(out[0].keys())
    stamp = time.strftime("%Y-%m-%d %H:%M %Z")
    (HUB / "GAP-UNITS.tsv").write_text("# GAP-UNITS %s: one row per open unit of STAGE1-TALLY (%d), first blocker from host probes (raw/) + scheduler rows; generated by lanes/GAP-AUDIT/gap_audit.py\n" % (stamp, len(out))
                                         + "\t".join(cols) + "\n" + "\n".join("\t".join(str(r[c]) for c in cols) for r in out) + "\n")
    # ---- classes
    notes = {r["class"]: r for r in rows(HUB / "class_notes.tsv")}
    seen = {r["class"]: r["first_seen"] for r in rows(HUB / "first_seen.tsv")}
    groups = defaultdict(list)
    for r in out:
        groups[(r["class"], r["die"], r.get("ovr_lane", ""))].append(r)
    brow = []
    for (cls, die, _ol), g in groups.items():
        n = notes.get(cls) or (lambda ms: notes[max(ms, key=len)] if ms else {})([k for k in notes if "*" in k and fnmatch.fnmatchcase(cls, k)])
        owners = Counter((r["live_owner"] + (" " + r["owner_id"] if r.get("owner_id") else "")) for r in g)
        own = n.get("owner") or "; ".join("%s %d" % kv for kv in owners.most_common(3))
        was = Counter(w for r in g for w in r.get("owner_was", "").split(",") if w)
        dead_owners = Counter(r["tally_owner"] for r in g if r["live_owner"] == "NONE")
        if dead_owners and not n.get("owner"):
            own += " (table names non-live: %s)" % ", ".join("%s %d" % kv for kv in dead_owners.most_common(3))
        eff = lambda r: (r["ovr_fix"] == "yes") if r.get("ovr_fix") else r["state"] in ("RUNNING", "PAUSED", "QUEUED")
        fix = "yes" if any(eff(r) for r in g) else "no"
        if fix == "yes" and any(r.get("ovr_fix") for r in g):
            fix = "yes (%d of %d units with a live job or arm)" % (sum(eff(r) for r in g), len(g))
        elif fix == "yes":
            fix = "yes (%d running, %d paused-only, %d queued-only of %d)" % (sum(r["state"] == "RUNNING" for r in g), sum(r["state"] == "PAUSED" for r in g), sum(r["state"] == "QUEUED" for r in g), len(g))
        ev = g[0]["unit"] + ": " + g[0]["first_blocker"][:260]
        key = cls + "|" + die
        seen.setdefault(key, n.get("first_seen") or stamp)
        brow.append(dict(**{"class": cls}, units=len(g), die=die, evidence=ev, first_seen=seen[key], owner=own, fix_running=fix,
                         next_action=("; ".join("%s: %s" % (r["unit"].replace("ot_s81sl_leaf__", "").replace("kv3_", ""), r["ovr_next"]) for r in g if r.get("ovr_next")) if any(r.get("ovr_next") for r in g) else "") or n.get("next_action") or (STALE_EVIDENCE_NOTE if cls.startswith("STALE-EVIDENCE-") else "") or "", same_as_prev_run=sum(r["vs_prev"] == "same" for r in g), source="units",
                         owner_original="; ".join("%s %d" % kv for kv in was.most_common(4))))
    for r in rows(HUB / "die_rows.tsv"):
        key = r["class"] + "|" + r["die"]
        seen.setdefault(key, r.get("first_seen") or stamp)
        brow.append(dict(**{"class": r["class"]}, units=r["units"], die=r["die"], evidence=r["evidence"], first_seen=seen[key], owner=r["owner"],
                         fix_running=r["fix_running"], next_action=r["next_action"], same_as_prev_run="", source="die_rows.tsv (hand-kept, re-verify)", owner_original=""))
    def unowned(b): return b["owner"].startswith("NONE")
    brow.sort(key=lambda b: (not unowned(b), 0 if b["source"] != "units" else 1, -int(b["units"]) if str(b["units"]).isdigit() else -9999, b["die"]))
    bc = ["class", "units", "die", "evidence", "first_seen", "owner", "owner_original", "fix_running", "next_action", "same_as_prev_run", "source"]
    hl = " | ".join("%s load %s/%s thr, swap free %s GB" % (h, v["load"].split()[0], v["threads"], v["swap_free_gb"]) for h, v in sorted(hosts.items()))
    np_, nc = sum(c["paused"] for c in conts), len(conts)
    mix = Counter()
    for c in conts:
        st = ""
        for pr in c["procs"]:
            s = stage_of_text(pr["args"])
            if s and (not st or RANK[s] > RANK[st]): st = s
        mix[(st or "other", "paused" if c["paused"] else "running")] += 1
    mixs = ", ".join("%s %d run/%d paused" % (s, mix[(s, "running")], mix[(s, "paused")]) for s in ["synth", "floorplan", "place", "cts", "grt", "route", "final", "other"])
    matched = {id(c) for u in per for c in per[u]["conts"]}
    rl = Counter()
    for c in conts:
        st = ""
        for pr in c["procs"]:
            s = stage_of_text(pr["args"])
            if s and (not st or RANK[s] > RANK[st]): st = s
        if st == "route":
            rl[(lane_of(" ".join(c["dirs"])) or "?", "open-unit" if id(c) in matched else "not-an-open-unit")] += 1
    route_txt = "; ".join("%s %s %d" % (k[0], k[1], v) for k, v in rl.most_common(40))
    (HUB / "ROUTE-CONTAINERS.txt").write_text("detail-route containers by lane dir and whether the kit maps to an open unit of STAGE1-TALLY (%s)\n" % stamp + "\n".join("%d\t%s\t%s" % (v, k[0], k[1]) for k, v in rl.most_common()) + "\n")
    target = COORD / "lanes/BLOCKERS.tsv"
    text = ("# BLOCKERS %s (lane GAP-AUDIT; generated by lanes/GAP-AUDIT/gap_run.sh = gap_collect.py + gap_audit.py; do not edit, edit class_notes.tsv / die_rows.tsv / live_lanes.txt there). "
            "Open units %d (STAGE1-TALLY). Per unit: lanes/GAP-AUDIT/GAP-UNITS.tsv. Unit classes are read from processes, kit directories and the queue, not from lane posts. Unowned first.\n"
            "# FLEET at probe: containers %d, paused %d | stage mix: %s | %s\n" % (stamp, len(out), nc, np_, mixs, hl)
            + "\t".join(bc) + "\n" + "\n".join("\t".join(str(b[c]).replace("\t", " ").replace("\n", " ") for c in bc) for b in brow) + "\n")
    if "--dry" in sys.argv:
        target = HUB / "BLOCKERS.dry.tsv"
    tmp = str(target) + ".tmp"; Path(tmp).write_text(text); os.replace(tmp, target)
    (HUB / "first_seen.tsv").write_text("class\tfirst_seen\n" + "\n".join("%s\t%s" % kv for kv in sorted(seen.items())) + "\n")
    if "--dry" not in sys.argv:
        (HUB / "prev_units.tsv").write_text("\t".join(cols) + "\n" + "\n".join("\t".join(str(r[c]) for c in cols) for r in out) + "\n")
    st = Counter((r["die"], r["state"]) for r in out)
    print(stamp, "units", len(out), dict(Counter(r["state"] for r in out)))
    print("RUNNING units with only Codex-tagged jobs (CODEX in name/args/dir; not production):", sum(1 for r in out if r["state"]=="RUNNING" and r["jobs_running_production"]==0), "; units with a production job running:", sum(1 for r in out if r["jobs_running_production"]>0))
    for (cls, die, _ol), g in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        print("%4d %-5s %s" % (len(g), die, cls))
    print("FLEET containers %d paused %d | %s" % (nc, np_, mixs))

if __name__ == "__main__":
    main()
