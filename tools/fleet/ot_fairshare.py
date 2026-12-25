#!/usr/bin/env python3
"""ot_fairshare.py -- FAIRSHARE-1207: per-host running-thread cap with pause, never kill.

OWNER 2026-12-06 (verbatim): "yes, cap running jobs to 2x threads, pause don't kill".  The declared threads of the jobs that
are NOT paused total at most FACTOR (2) x the host's hardware threads; the excess is frozen (systemd freeze of the ot-heavy
scope + docker pause of its containers) and resumed automatically as slots free.  Nothing is ever signalled or killed here.
Memory admission is untouched: a newly admitted job that does not fit the cap is paused on the next tick.

  ot_fairshare.py run [--once] [--dry-run]   the controller (user service ot-fairshare.service on every build host)
  ot_fairshare.py status [--fleet] [--json]  one line per host: running / paused jobs and threads
  ot_fairshare.py off | on [--fleet]         THE off switch: off resumes everything and keeps it resumed until `on`
  ot_fairshare.py thaw                       resume everything this controller paused (ExecStopPost)
  ot_fairshare.py deadman                    thaw if the controller heartbeat is stale (ot-fairshare-deadman.timer)
  ot_fairshare.py is-paused NAME             exit 0 if unit / container NAME is paused now
  ot_fairshare.py push-done                  hub: send the stage-1-exported unit names to every host (priority input)
  ot_fairshare.py install [--fleet]          install + start the user service and deadman timer
  ot_fairshare.py hub | install-hub          hub tick: status file ~/coord/lanes/FAIRSHARE-STATUS.txt; a host below
                                             mem_hold_gb gets a FAIRSHARE-MEM line in ot-run held_hosts (no NEW job) until
                                             mem_release_gb: paused jobs keep their memory

Order of who runs: first jobs in the late passes of detail route, then jobs whose names / paths match ~/.config/ot-fairshare/conf.json "priority" (list order), inside the cap; 0. rotation (up to rotate_share of the cap: jobs paused longer than max_pause_s, for rotate_s); 1. die / gate jobs, up to DIE_SHARE of the cap; 2. everything else by (tier, stage, already running,
age).  tier 0 = the best build of each open type; 1 = unnamed; 2 = duplicate arm of an open type; 3 = die route tiles (until a tile set is listed in conf tiles_clean), stage-2/3,
diagnostic, or type already exported at stage 1.  stage: export > detail route > GRT > CTS > detail place > global place >
floorplan > synth.  A job with no tool process and no CPU (waiter, wrapper) counts 0 and is never paused; a job holding a
file lock another job waits for is never paused.
"""
import argparse, concurrent.futures as cf, contextlib, fcntl, glob, json, os, re, subprocess, sys, time

HOME = os.path.expanduser("~")
STATE_DIR = os.environ.get("OT_FAIRSHARE_STATE", os.path.join(HOME, ".local/state/ot-fairshare"))
CONF_DIR = os.environ.get("OT_FAIRSHARE_CONF", os.path.join(HOME, ".config/ot-fairshare"))
OFF = os.path.join(CONF_DIR, "off")
CONF = os.path.join(CONF_DIR, "conf.json")
STATE = os.path.join(STATE_DIR, "state.json")
BEAT = os.path.join(STATE_DIR, "heartbeat")
DONE = os.path.join(STATE_DIR, "stage1_done.txt")
UNITS = os.path.join(STATE_DIR, "units.txt")
HEAVY_D = "/var/tmp/ot-heavy"
def fleet(ot_run=None):
    """the build hosts = ot-run's own HOSTS table (a new host, e.g. epyc14, joins by being listed there); localhost = the hub"""
    for p in ([ot_run] if ot_run else [os.path.join(HOME, ".local/bin/ot-run"), "/srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot-run"]):
        try:
            with open(p) as f:
                m = re.search(r"^HOSTS = \[([^\]]*)\]", f.read(), re.M)
            if m:
                return re.findall(r'"([\w.-]+)"', m.group(1))
        except OSError:
            pass
    return ["localhost", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]
DEFAULTS = dict(factor=2.0, die_share=0.25, tick_s=20, idle_cores=0.2, stale_s=900, mem_hold_gb=80, mem_release_gb=100, hub_hold_gb=120, hub_release_gb=150,
                max_pause_s=4 * 3600, rotate_s=1200, rotate_share=0.15, eco_slots=2, reserved=[], reserved_threads=96, mem_short_gb=200, small_wait_s=900, small_job_threads=8, small_job_mem_gb=24, small_share_threads=24,
                resume_max=1, mem_resume_gb=80, hub_resume_gb=80, mem_pause_gb=60, hub_pause_gb=64, mem_min_running=8, mem_escape_gb=34, mem_pause_max=4, mem_paused_max=12, tiles_clean=[], priority=["drdfull_"],
                never_pause=["LAYERS-M10M11/kit_", "layers-hg-", "layers-pv-", "/dev/shm/CODEX-X/kit", "signoff.py stage1", "odb_short_scan"])   # OWNER layer test (real kits + pv/hg arms); 40 h near-clean route

TOOL_RE = re.compile(r"(^|/)(openroad|yosys|yosys-abc|klayout|strm2|verilator_bin\w*|cc1plus|cc1|vvp|sta|V[\w]+)( |$)")
LATE_RE = re.compile(r"OT_HEAVY_STAGE=[23]|stage[23](?![0-9])|s2close|hold_eco|eco_loop|(?<![a-z])lec(?![a-z])|equiv_|mdrc|merged[_-]drc|drc_deck|clk_rebal|clkrebal|"
                     r"[/_-]diag[/_.-]|PG-AUDIT", re.I)   # matched on the job's COMMAND only: kits name these words in env and hooks
DIE_RE = re.compile(r"DIE-S1|die_region|DIE-|/die[-_]|die_r0|[/_-]gate|gate[/_.-]|bind[_.-]|[_/-]bind|compose|latcheck|merge3|HEAD-FULL|die_ci")   # the unit command only
TILE_RE = re.compile(r"qc_tiles|/tiles[/_]|_tiles_|tiles\.py|htree_\w+/tiles|/work/drt\.tcl")   # die route TILES only, not the die GRT / prep job
DIEPREP_RE = re.compile(r"drdfull|region_drt\.py (full|prep)|route_prep")                     # the ONE die checkpoint job: die level
ECO_RE = re.compile(r"stage2_close\.py\s+run|hold_eco_internal_(route|insert|run)|clk_trim_insert|clk_rebal_run")   # the running stage-2 closure job (not its holder)
KIT_RE = re.compile(r"/items/|run_kit\.sh")
# GATE CLASS 12-08 (REVIEW-R23): bind gates and plan probes unblock many types: they run ahead of builds, in a bounded share
GATE_RE = re.compile(r"[/_-]gate\d*(?![a-z])|gate[/_.-]|bind[\w.-]*\.sh|[/_-]bind(?![a-z])|[Bb]ind_?gate|latcheck|probe|kvgrt-|KV-AREA/(grt|pvtile|hgtile)|[/_-]g0(?![a-z0-9])")
STAGES = [(7, r"final_report|generate_abstract|abstract_exact|odb_short|short_scan|pg_connectivity|\bdrv\b|export_v|export\.tcl|6_report"), (6, r"detail_route|drt\.tcl|\bdrt\b|5_2_route"),
          (5, r"global_route|grt|tapbal_grt"), (4, r"\bcts\b|cts\.tcl"), (3, r"detail_place|resize|3_4|3_5"), (2, r"global_place"),
          (1, r"floorplan|pdn|tapcell|macro_place|io_placement"), (0, r"synth|yosys|kit_rtl|kit_gen|\bgen_kit")]


def rd(p, d=""):
    try:
        with open(p, errors="replace") as f:
            return f.read()
    except OSError:
        return d


def sh(*a, timeout=180):
    try:
        r = subprocess.run(a, capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout, r.stderr
    except (subprocess.TimeoutExpired, OSError) as e:
        return 99, "", str(e)


@contextlib.contextmanager
def locked(wait_s=120):
    """one writer of the state file at a time (loop / thaw / deadman); after wait_s a hung holder is overridden"""
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(os.path.join(STATE_DIR, "lock"), "a") as f:
        end = time.time() + wait_s
        while True:
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if time.time() > end:
                    break
                time.sleep(0.5)
        yield


def stop_requested(pids):
    """a TERM / INT / HUP is pending on a frozen process (cancel, watchdog, earlyoom): it can only act once resumed"""
    want = (1 << 14) | (1 << 1) | (1 << 0)
    for p in pids:
        for m in re.finditer(r"^(?:SigPnd|ShdPnd):\s*([0-9a-f]+)", rd("/proc/%d/status" % p), re.M):
            if int(m.group(1), 16) & want:
                return True
    return False


def exempt_names(now=None):
    """units / containers a stopper announced (ot-heavy-stop writes <STATE_DIR>/stopping.<name>): never (re-)paused for 15 min"""
    out = set()
    now = now or time.time()
    try:
        for n in os.listdir(STATE_DIR):
            if n.startswith("stopping."):
                p = os.path.join(STATE_DIR, n)
                if now - os.path.getmtime(p) < 900:
                    out.add(n[len("stopping."):])
                else:
                    os.unlink(p)
    except OSError:
        pass
    return out


HEADQC_SIGNOFF_RE = re.compile(r"SIGN-QC-HEAD|MDRC-CORES|DIE-QC|QC-STAGE|QC-SIGNFIX|QC-PLACE|HEAD-FIX|HEAD-LEP0N|DIE-ASSEMBLY|DIE-S1-OTHERS|AUTO-CLOSE/head|/hd_|/sle_|/slw_|/cb[fn]_")

def active_never_pause(entries, now=None):
    """FLEET 12-09 (R30): a never_pause entry is a substring, or {"m": substring, "until": epoch s}; an expired entry no longer protects"""
    now = time.time() if now is None else now
    out = []
    for e in entries or []:
        if isinstance(e, dict):
            if e.get("m") and float(e.get("until", 0) or 0) > now:
                out.append(str(e["m"]))
        elif e:
            out.append(str(e))
    return out


def conf():
    c = dict(DEFAULTS)
    try:
        c.update(json.loads(rd(CONF) or "{}"))
    except ValueError:
        pass
    c["never_pause"] = active_never_pause(c.get("never_pause"))
    return c


def load_state():
    try:
        s = json.loads(rd(STATE) or "{}")
    except ValueError:
        s = {}
    s.setdefault("paused", {})      # key -> {since, unit, units, containers}
    s.setdefault("hist", {})        # unit / container name -> {total_s, last_resume}
    return s


def save_state(s):
    os.makedirs(STATE_DIR, exist_ok=True)
    tmp = STATE + ".%d.tmp" % os.getpid()
    with open(tmp, "w") as f:
        json.dump(s, f)
    os.replace(tmp, STATE)


# ---------------------------------------------------------------- pure decision (tested)
def stage_rank(text):
    for r, pat in STAGES:
        if re.search(pat, text, re.I):
            return r
    return 1


def is_gate(text, threads, mem):
    """a bind gate or plan probe: named as one, a few threads, modest memory, and not a kit build"""
    return threads <= 8 and mem <= 96e9 and bool(GATE_RE.search(text)) and not KIT_RE.search(text)


def clip(a, n, tail=1500):
    """head and tail of a command line: a wrapper script puts the job's own folder at the END of a very long argument, and the
    priority / exemption names are matched against this text"""
    return a if len(a) <= n + tail else a[:n] + " ... " + a[-tail:]


def near_text(log_tail):
    """detail route in its late passes: the next export is close (PRIORITY-1207 class 1)"""
    it = [int(x) for x in re.findall(r"Start (\d+)(?:st|nd|rd|th) (?:optimization|stubborn tiles|guides tiles) iteration", log_tail)]
    v = [int(x) for x in re.findall(r"(?:violations =|with) (\d+)(?: violations)?", log_tail)]
    return bool(it and v) and (it[-1] >= 15 or (it[-1] >= 3 and v[-1] <= 2000))


def near_export(work):
    for f in glob.glob(os.path.join(glob.escape(work), "run/logs/*/*/base/5_2_route.tmp.log")):
        try:
            with open(f, "rb") as h:
                h.seek(max(0, os.path.getsize(f) - 65536))
                if near_text(h.read().decode(errors="replace")):
                    return True
        except OSError:
            pass
    return False


def late_of(cmd):
    """stage-2/3 or diagnostic work, from the job's command.  Environment settings are not work (OT_LEC_ASYNC=0 switches LEC
    OFF); only OT_STAGE / OT_HEAVY_STAGE say which stage runs, and stage 1 declared there wins"""
    head = cmd[:1500]
    if re.search(r"\b(OT_HEAVY_STAGE|OT_STAGE)=[23]\b", head):
        return True
    if re.search(r"\b(OT_HEAVY_STAGE|OT_STAGE)=1\b", head):
        return False
    return bool(LATE_RE.search(re.sub(r"(?<![\w-])[A-Z][A-Z0-9_]{2,}=(\"[^\"]*\"|'[^']*'|\S*)", " ", head)))


def unit_in(text, units):
    """the plan unit a job names: for pre-generation jobs that have no ORFS design path yet"""
    named = [u for u in set(re.findall(r"[A-Za-z0-9]+(?:_[A-Za-z0-9]+)*(?:__[A-Za-z0-9_]+)+|kv3_\w+|hd_\w+", text)) if u in units]
    if named:
        return max(named, key=len)
    m = re.search(r"(?:HICHAIN|LEAFREP|leaf)[^ ]{0,60}?[/_-](t\d+)(?![0-9a-z])", text)
    u = "ot_s81sl_leaf__" + m.group(1) if m else None
    return u if u in units else None


def scrub(text):
    """drop base64 blobs (ot-job specs): random text must not match a classifier"""
    return re.sub(r"[A-Za-z0-9+=]{120,}|--spec-b64 \S+", " ", text)


# OWNER 2026-12-07 (verbatim): "cap count the threads each build step actually uses".  Cores measured per step on an
# uncontended host (epyc7 01:1x, intel2 23:54): place / CTS / synth ~1, global place, CTS and global route ~2, detailed
# route all its threads.  A running job that measures more counts what it measures; never more than it claims.
STEP_THREADS = [(r"detail_route|drt\.tcl|hold_eco_internal_route|resume-child-drt|session\.tcl|detailed_route", 0),   # 0 = claimed
                (r"global_route|global_place|grt|cts\.tcl", 2)]


# REAL THREADS (OWNER 12-07 "cap counts real threads"; epyc14 held 75 jobs paused at load 141 on a 192 cap because 16-thread routes were counted
# as 16 while using fewer): a running job counts its measured peak cores of the last CORE_SAMPLES ticks.  Under oversubscription (load near the
# cap) measured cores read low, so the declared estimate stands.
CORE_SAMPLES, CORE_HIST = 6, {}


def real_threads(key, cores, estimate, claimed, load, cap, frozen):
    if frozen or cores is None:
        CORE_HIST.pop(key, None)
        return estimate
    h = CORE_HIST.setdefault(key, [])
    h.append(cores)
    del h[:-CORE_SAMPLES]
    if len(h) < 3 or load >= 0.9 * cap:
        return estimate
    return max(1, min(max(claimed, 1), int(max(h) + 0.99)))


# DEMAND 12-08 (KV-AREA: load 300 on a 192 cap): a job may run far more threads than it declares (an ECO route started with
# OT_HEI_THREADS=16 under an 8-thread request) and, once the host is oversubscribed, its measured cores read LOW, so the cap saw
# room that was not there.  Count at least the threads that are runnable (state R or D), whatever was declared.
DEMAND = {}


def runnable_threads(pids):
    n = 0
    for p in pids:
        try:
            tasks = os.listdir("/proc/%d/task" % p)
        except OSError:
            continue
        for t in tasks:
            s = rd("/proc/%d/task/%s/stat" % (p, t))
            if s and s.rsplit(")", 1)[1].split()[0] in ("R", "D"):
                n += 1
    return n


def demand_threads(key, sample, frozen):
    """the middle value of the last samples of runnable threads; a frozen job keeps what it showed while it ran"""
    h = DEMAND.setdefault(key, [])
    if not frozen:
        h.append(sample)
        del h[:-CORE_SAMPLES]
    return sorted(h)[len(h) // 2] if h else 0


def step_threads(now, claimed, cores=None):
    n = 1
    for pat, t in STEP_THREADS:
        if re.search(pat, now or "", re.I):
            n = t or claimed
            break
    if cores is not None:
        n = max(n, int(cores + 0.7))
    return max(1, min(n, max(claimed, 1)))


def type_of(text):
    """unit / design name of a build, or None"""
    for pat in (r"logs/asap7/dp_([A-Za-z0-9_]+?)/", r"/gen/([A-Za-z0-9_]+?)(?:/| |$|'|\")", r"/items/([A-Za-z0-9_]+?)/"):
        m = re.search(pat, text)
        if m and m.group(1) not in ("run", "gen"):
            return m.group(1)
    return None


# OWNER 12-08 05:25 (OWNER-RULES-1206 "DECEMBER 31 SCOPE"): sign-off (stage 2/3) goes to HEAD and QC first.  S81/KV stage-2/3
# work may continue but must not starve HEAD/QC sign-off or any stage-1 work.
STAGE23_RE = re.compile(r"prd-s2eco|stage[23#]_close|SIGN-(S81|KV)\b|SIGN-(S81|KV)/|/eco_[A-Za-z0-9]|hold_eco|merged_drc|/mdrc|MDRC-")
S81KV_RE = re.compile(r"s81|S81|kv3_|SIGN-KV|/KV[-/]|qwen_kvsys|col_h\d|/serdes|dpkit-serdes|t1cl")


# COORD 12-08: a short repair / record job yields a counted route: it ranks above long speculative builds (S81 repair+record jobs
# were paused within a minute of starting, classed as S81 stage-2/3 work).
REPAIR_RE = re.compile(r"s81disp-eco|stage1_backfill|signoff\.py stage1|short.?repair|so_\d+_short|odb_short_scan")


def repair_job(hay, threads):
    return threads <= 16 and bool(REPAIR_RE.search(hay))


def behind_signoff(hay):
    """an S81 / KV job doing stage-2/3 work"""
    return bool(STAGE23_RE.search(hay)) and bool(S81KV_RE.search(hay))


# R24 12-08 ONE PAUSE MECHANISM: lanes froze / SIGSTOPped their own units and this controller resumed what it had paused itself.  A
# held job (any match of its container / unit names or command text) is paused and stays paused until released; it counts no threads.
#   ot_fairshare.py hold MATCH --who LANE --reason "..."     ot_fairshare.py release MATCH        (per host)
HOLDS = os.path.join(CONF_DIR, "held")


def holds():
    return [ln.split("\t")[0] for ln in (rd(HOLDS) or "").splitlines() if ln.split("\t")[0].strip() and not ln.startswith("#")]


def set_hold(match, who="", reason="", release=False):
    if len(match) < 6:
        raise SystemExit("hold match too short: name the unit, container or kit directory")
    os.makedirs(CONF_DIR, exist_ok=True)
    with locked():
        lines = [ln for ln in (rd(HOLDS) or "").splitlines() if ln and ln.split("\t")[0] != match]
        if not release:
            lines.append("\t".join([match, who, reason, time.strftime("%F %H:%M %Z")]))
        with open(HOLDS + ".t", "w") as f:
            f.write("".join(x + "\n" for x in lines))
        os.replace(HOLDS + ".t", HOLDS)


def hold_step(s, k, j, listed, now):
    """-> 'held' (keep it paused, never ours to resume) | None.  A released hold becomes an ordinary controller pause."""
    hay = " ".join(j["containers"] + j["units"]) + " " + str(j.get("text", ""))[:8000]
    hit = next((m for m in listed if m in hay), None)
    if hit:
        s["paused"].pop(k, None)
        s.setdefault("held", {})[k] = dict(since=now, units=j["units"], containers=j["containers"], threads=j.get("threads", 1), match=hit)
        return "held"
    if k in s.get("held", {}):
        s["paused"][k] = s["held"].pop(k)
    return None


def plan(jobs, cap, die_share, done=frozenset(), rotate_share=0.0, max_pause_s=0, eco_slots=0, reserved_threads=0, mem_short=False, small=None):
    """jobs: dict(key, threads, stage, type, die, late, idle, locked, running, age).  -> set of keys that run"""
    run, used = set(), 0
    for j in sorted(jobs, key=lambda j: not (j["idle"] or j["locked"])):   # never paused: idle (counts 0), lock holders
        if j["idle"] or j["locked"]:
            run.add(j["key"])
            used += 0 if j["idle"] or j.get("reserved") else j["threads"]
    # RESERVED (HEAD-FULL 12-07): a named job that never pauses and takes its threads OUTSIDE the cap, so it displaces nobody; bounded:
    # whatever the named jobs use beyond reserved_threads counts against the cap like any other job
    used += max(0, sum(j["threads"] for j in jobs if j.get("reserved") and not j["idle"]) - reserved_threads)
    order = lambda j: (-j["stage"], not j["running"], -j["age"], j["key"])
    rest = [j for j in jobs if j["key"] not in run]
    best = {}
    for j in sorted(jobs, key=order):
        if j["type"] and not j["late"]:
            best.setdefault(j["type"], j["key"])
    for j in rest:
        # R20 12-07, pause order from last to first: 4 a rebuild of a unit that already has its stage-1 record, 3 a second build of a unit,
        # 2 stage-2/3, diagnostics and unproven die tiles, then the first builds
        if j.get("behind"):
            j["tier"] = 5
        elif j.get("die") and not j.get("tile"):
            j["tier"] = -1         # OWNER 11-24 die-level first: a die gate / bind is never ranked as a second build or a rebuild
        elif j["late"] and not j.get("tile") and HEADQC_SIGNOFF_RE.search(str(j.get("text", "")) + " " + str(j.get("cmd", ""))):
            j["tier"] = 0          # OWNER 12-08 (stage 2/3 equal CPU) + Dec 31 scope: HEAD / QC sign-off ranks with the first builds, not below them
        elif j["late"] or j.get("tile"):
            j["tier"] = 2
        elif j["type"] in done:
            j["tier"] = 4
        elif not j["type"]:
            j["tier"] = 1
        else:
            j["tier"] = 0 if best.get(j["type"]) == j["key"] else 3
    # a paused job keeps its memory: on a host short of memory the big jobs of a tier run first, so they finish and give it back
    rest.sort(key=lambda j: (j["tier"], -(j.get("mem") or 0) if mem_short else 0) + order(j))
    # PRIORITY-1207 (COORD): 1 jobs near an export / record, 2 the named first examples of a fix, in list order (conf
    # "priority"), 3 everything else by tier (second builds and experiments last); all inside the cap
    named = sorted((j for j in rest if j.get("near") or j.get("first")), key=lambda j: (not j.get("near"), j.get("first_rank", 0)))
    for j in named:
        if used + j["threads"] <= cap:
            run.add(j["key"]); used += j["threads"]
    gate_slot, gate_used = int(cap * 0.2), 0              # GATE CLASS: running ones first, then the longest paused
    for j in sorted((j for j in rest if j.get("gate")), key=lambda j: (not j["running"], -j.get("paused_for", 0), j["key"])):
        if j["key"] not in run and used + j["threads"] <= cap and gate_used + j["threads"] <= gate_slot:
            run.add(j["key"]); used += j["threads"]; gate_used += j["threads"]
    # STAGE2-SLOT (AUTO-CLOSE 12-07): stage-2 closure jobs are tier 3, so on a saturated host they never ran (incremental routes
    # of a few nets paused for hours).  A small reserved slot: up to eco_slots of them run, inside the cap.
    eco = sum(1 for j in jobs if j.get("eco") and j["key"] in run and not j["idle"])
    for j in sorted((j for j in rest if j.get("eco")), key=lambda j: (not j["running"], -j["age"], j["key"])):
        if eco < eco_slots and (j["key"] in run or used + j["threads"] <= cap):
            if j["key"] not in run:
                run.add(j["key"]); used += j["threads"]
            j["slot"] = True; eco += 1
    # rotation: nothing stays paused for ever.  A job in its rotation quantum, then the longest-paused ones past
    # max_pause_s, take up to rotate_share of the cap ahead of every priority
    # SMALL-WAIT 12-08 (COORD: token jobs of a few threads sat frozen behind long routes): a small job paused long enough runs,
    # inside the cap, in a small share of its own; it keeps running for the rotation quantum
    if small:
        slot, used_s = small["small_share_threads"], 0
        due_s = [j for j in rest if j["threads"] <= small["small_job_threads"] and (j.get("mem") or 0) <= small["small_job_mem_gb"] * 1e9
                 and (j.get("boost") or j.get("paused_for", 0) >= small["small_wait_s"])]
        for j in sorted(due_s, key=lambda j: (not j.get("boost"), -j.get("paused_for", 0), j["key"])):
            if j["key"] not in run and used + j["threads"] <= cap and used_s + j["threads"] <= slot:
                run.add(j["key"]); used += j["threads"]; used_s += j["threads"]; j["rotated"] = True
    rot, rot_used = int(cap * rotate_share), 0
    due = [j for j in rest if j.get("boost") or (max_pause_s and j.get("paused_for", 0) > max_pause_s)]
    for j in sorted(due, key=lambda j: (not j.get("boost"), -j.get("paused_for", 0), j["key"])):
        if rot and j["key"] not in run and used + j["threads"] <= cap and (rot_used + j["threads"] <= rot or rot_used == 0):
            run.add(j["key"]); used += j["threads"]; rot_used += j["threads"]
            j["rotated"] = True
    reserve, die_used = int(cap * die_share), 0
    for j in rest:                                   # reserved share for die-level jobs and gates
        if j["key"] not in run and j["die"] and j["tier"] < 3 and die_used + j["threads"] <= reserve and used + j["threads"] <= cap:
            run.add(j["key"]); used += j["threads"]; die_used += j["threads"]
    for j in rest:
        if j["key"] in run:
            continue
        if used + j["threads"] <= cap or used == 0:
            run.add(j["key"]); used += j["threads"]
    return run


# ---------------------------------------------------------------- host inventory
def cg_unit(unit):
    return "/sys/fs/cgroup/user.slice/user-%d.slice/user@%d.service/app.slice/%s.scope" % (os.getuid(), os.getuid(), unit)


def cg_pids(d):
    out = []
    for root, _, files in os.walk(d):
        if "cgroup.procs" in files:
            out += [int(x) for x in rd(os.path.join(root, "cgroup.procs")).split()]
    return out


def cg_cpu(d):
    m = re.search(r"usage_usec (\d+)", rd(d + "/cpu.stat"))
    return int(m.group(1)) if m else 0


def lock_blockers():
    """pids that hold a file lock someone else is blocked on -> {holder: [waiter pids]}"""
    held, out = {}, {}
    for line in rd("/proc/locks").splitlines():
        p = line.split()
        if len(p) < 6:
            continue
        if p[1] == "->":
            h = held.get(p[0])
            if h:
                out.setdefault(h, []).append(int(p[5]))
        else:
            held[p[0]] = int(p[4])
    return out


_INSPECT = {}
_STUCK = {}


def inspect_some(ids, run=None, now=None):
    """docker inspect in one batch; one wedged container makes the whole batch hang (epyc13 12-07: ticks of > 5 min), so on
    a failure ask one by one with a short timeout and leave a silent one alone for 30 min"""
    run, now = run or sh, now or time.time()
    ids = [i for i in ids if _STUCK.get(i, 0) < now]
    if not ids:
        return []
    rc, o, _ = run("docker", "inspect", *ids, timeout=45)
    if not rc:
        return json.loads(o or "[]")
    out = []
    for i in ids:
        beat()
        rc, o, _ = run("docker", "inspect", i, timeout=15)
        if rc:
            _STUCK[i] = now + 1800
        else:
            out += json.loads(o or "[]")
    return out


def inventory(prev_cpu):
    rc, out, _ = sh("systemctl", "--user", "list-units", "--type=scope", "--no-legend", "--plain", "--full")
    if rc:
        raise RuntimeError("systemctl list-units failed")
    units = [l.split()[0][:-6] for l in out.splitlines() if l.startswith("oth-")]
    rc, out, err = sh("docker", "ps", "--no-trunc", "--format", "{{.ID}}\t{{.Names}}\t{{.State}}")
    if rc:
        raise RuntimeError("docker ps failed: " + err[-200:])
    rows = [l.split("\t") for l in out.splitlines() if l]
    new = [r[0] for r in rows if r[0] not in _INSPECT]
    for i in range(0, len(new), 50):
        for c in inspect_some(new[i:i + 50]):
            _INSPECT[c["Id"]] = dict(unit=(c["Config"].get("Labels") or {}).get("ot.unit"),
                                     text=" ".join([c["Path"]] + c["Args"] + [m["Source"] for m in c["Mounts"]])[-4000:],
                                     work=next((m["Source"] for m in c["Mounts"] if m.get("Destination") == "/work"), ""))
    parent = {}
    jobs = {}

    def job(key):
        return jobs.setdefault(key, dict(key=key, units=[], containers=[], pids=[], cgs=[], text="", cmd="", declared=0, cthreads=0, paused_c=0))
    upids = {u: cg_pids(cg_unit(u)) for u in units}
    for u, pids in upids.items():
        for p in pids[:3]:
            m = re.search(r"(?:^|\0)OT_HEAVY_PARENT_UNIT=(oth-[\w-]+)", rd("/proc/%d/environ" % p))
            if m and m.group(1) != u and m.group(1) in upids:
                parent[u] = m.group(1)
                break

    def root(u):
        seen = set()
        while u in parent and u not in seen:
            seen.add(u); u = parent[u]
        return u
    for u, pids in upids.items():
        j = job(root(u))
        j["cmd"] += " " + " ".join(clip(rd("/proc/%d/cmdline" % p).replace("\0", " "), 3000) for p in pids[:4])
        j["units"].append(u); j["pids"] += pids; j["cgs"].append(cg_unit(u))
        j["declared"] = max(j["declared"], int((rd("%s/cthr.%s" % (HEAVY_D, u)) or "0").strip() or 0))
        j["text"] += " " + " ".join(clip(rd("/proc/%d/cmdline" % p).replace("\0", " "), 1500) for p in pids[:12])
    for cid, name, state in rows:
        i = _INSPECT.get(cid)
        if not i:
            continue
        u = i["unit"]
        j = job(root(u) if u in upids else "c:" + name)
        d = "/sys/fs/cgroup/system.slice/docker-%s.scope" % cid
        pids = cg_pids(d)
        j["containers"].append(name); j["cgs"].append(d); j["pids"] += pids
        j["paused_c"] += state == "paused"
        j["text"] += " " + i["text"]
        if i.get("work"):
            j.setdefault("works", []).append(i["work"])
        t = 0
        for p in pids:
            a = rd("/proc/%d/cmdline" % p).replace("\0", " ")
            if TOOL_RE.search(a.split(" -")[0] + " "):
                m = re.search(r" -threads (\d+)", a)
                t = max(t, int(m.group(1)) if m else 1)
                j["text"] += " " + a[:600]
                j["now"] = j.get("now", "") + " " + a[:600]
        j["cthreads"] += t
    blockers = lock_blockers()
    units = set(rd(UNITS).split())
    now, up = time.time(), float(rd("/proc/uptime").split()[0])
    tck = os.sysconf("SC_CLK_TCK")
    cpu_now = {}
    for k, j in jobs.items():
        beat()                                     # a slow inventory (loaded host) is not a dead controller
        tool, busy, oldest = False, False, 0.0
        for p in j["pids"]:
            a = rd("/proc/%d/cmdline" % p).replace("\0", " ")
            exe = a.split(" ", 1)[0]
            if TOOL_RE.search(exe + " "):
                tool = True
                j["now"] = j.get("now", "") + " " + a[:600]
            s = rd("/proc/%d/stat" % p)
            if s:
                busy = busy or s.rsplit(")", 1)[1].split()[0] in ("R", "D")     # D: paging / I/O stalled, not waiting
                oldest = max(oldest, up - int(s.rsplit(")", 1)[1].split()[19]) / tck)
        cpu = sum(cg_cpu(d) for d in j["cgs"])
        cpu_now[k] = (now, cpu)
        prev = prev_cpu.get(k)
        cores = (cpu - prev[1]) / 1e6 / max(now - prev[0], 1) if prev else None
        pidset = set(j["pids"])
        j.update(age=oldest, cores=cores, tool=tool, busy=busy, mem=sum(int(rd(d + "/memory.current") or 0) for d in j["cgs"]),
                 locked=any(h in pidset and any(w not in pidset for w in ws) for h, ws in blockers.items()),
                 frozen=any("frozen 1" in rd(d + "/cgroup.events") for d in j["cgs"]),
                 die=False)
        j["claimed"] = max(j["declared"], j["cthreads"]) or 1
        j["threads"] = real_threads(k, cores, step_threads(j.get("now", ""), j["claimed"], cores), j["claimed"], os.getloadavg()[0],
                                    int(conf()["factor"] * (os.cpu_count() or 96)), j["frozen"] or bool(j["paused_c"]))
        stopped = j["frozen"] or bool(j["paused_c"])
        j["threads"] = max(j["threads"], demand_threads(k, 0 if stopped else runnable_threads(j["pids"]), stopped))
        j["text"], j["cmd"] = scrub(j["text"]), scrub(j["cmd"])
        cur = j.get("now") or j["text"]
        j["stage"] = stage_rank(cur)
        j["type"] = type_of(j.get("now", "") + " " + j["text"]) or unit_in((j["cmd"] or "")[:4000] + " " + j["text"][:4000], units)
        j["late"] = late_of(j["cmd"] or j["text"])
        j["near"] = j["stage"] >= stage_rank("detail_route") and any(near_export(w) for w in j.get("works", []))
        j["gate"] = is_gate(j["cmd"] + " " + " ".join(j["containers"] + j.get("works", [])), j["claimed"], j.get("mem") or 0)
        j["eco"] = bool(ECO_RE.search(j["cmd"] + " " + j.get("now", "")))
        j["tile"] = not KIT_RE.search(j["cmd"]) and not j["type"] and bool(TILE_RE.search(j["text"][:6000]))
        prep = bool(DIEPREP_RE.search(j["cmd"] + " " + " ".join(j["containers"])))
        j["tile"] = j["tile"] and not prep
        j["die"] = prep or not j["tile"] and not KIT_RE.search(j["cmd"]) and bool(DIE_RE.search(j["cmd"]))
    return jobs, cpu_now


# ---------------------------------------------------------------- freeze policy
FREEZE_MIN_GB = 16


def freeze_allowed(j, mem_short, min_gb=FREEZE_MIN_GB):
    """MEMPOLICY_1210 (COORD 12-10, R42): a freeze keeps all of a job's RAM, so it only helps when memory is the constraint and the job holds enough RAM to matter;
    freezing for the CPU cap alone frees nothing, makes wall-clock budgets fire and leaves earlyoom to pick victims (epyc7 12-10 21:16 PST).  A job that is
    already frozen is not asked again here."""
    return bool(mem_short) and (j.get("mem") or 0) >= min_gb * 1e9


# ---------------------------------------------------------------- actions
FREEZE_LOG = os.path.join(STATE_DIR, "freeze.log")


def log_freeze(j, pause, reason):
    """R42 12-10 (COORD): every freeze / thaw of a scope or container, with the unit ids, the time and the reason (the PAUSE/RESUME rows of `log` carry only the
    job key, so a nested scope that died after a thaw could not be traced).  Never raises."""
    try:
        with open(FREEZE_LOG, "a") as f:
            f.write("%s %s key=%s units=%s containers=%s thr=%s mem_gb=%.1f avail_gb=%s reason=%s\n" % (
                time.strftime("%F %T"), "FREEZE" if pause else "THAW", j.get("key"), ",".join(j.get("units", [])), ",".join(j.get("containers", [])),
                j.get("threads"), (j.get("mem") or 0) / 1e9, round(mem_avail_gb()), reason or "unspecified"))
    except Exception:
        pass


def set_job(j, pause, reason=""):
    """freeze / resume one job (units + containers).  Errors (job ended meanwhile) are ignored."""
    log_freeze(j, pause, reason)
    if pause:
        for u in j["units"]:
            sh("systemctl", "--user", "freeze", u + ".scope", timeout=60)
        for c in j["containers"]:
            sh("docker", "pause", c, timeout=120)
    else:
        for c in j["containers"]:
            sh("docker", "unpause", c, timeout=120)
        for u in j["units"]:
            sh("systemctl", "--user", "thaw", u + ".scope", timeout=60)


def note_resume(s, e, now):
    for n in e.get("units", []) + e.get("containers", []):
        h = s["hist"].setdefault(n, dict(total_s=0, last_resume=0))
        h["total_s"] += now - e["since"]; h["last_resume"] = now


# 12-08: ExecStopPost thawed every paused job on each tool-update restart (41 at once on epyc14 while memory was short).  A planned
# restart touches this marker; the new controller reads the same state file and keeps what it had paused.  A crash or a plain stop
# still thaws, and the deadman still thaws if the controller does not come back.
KEEP = os.path.join(STATE_DIR, "keep-paused")


def keep_paused(now=None):
    try:
        age = (now or time.time()) - os.path.getmtime(KEEP)
        os.unlink(KEEP)
    except OSError:
        return False
    return age < 120


def thaw_all(why):
    with locked():
        return _thaw_all(why)


def _thaw_all(why):
    s = load_state()
    now = time.time()
    with cf.ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda e: set_job(e, False, "controller stop: thaw everything"), list(s["paused"].values())))
    for e in s["paused"].values():
        note_resume(s, e, now)
    n = len(s["paused"])
    s["paused"] = {}
    save_state(s)
    if n:
        print("ot-fairshare: resumed %d job(s): %s" % (n, why))
    return n


STAGE_LOW_SHARES = "128"      # what the installed docker shim still gives stage-2/3 containers; OWNER 12-08: same priority as builds


def raise_stage_shares(run=None):
    """-> names raised to 1024.  Only the old stage-2/3 value: a job that set its own lower weight (read-only dumps) keeps it"""
    run = run or sh
    rc, out, _ = run("docker", "ps", "-q", "--no-trunc", timeout=60)
    ids = out.split()
    if rc or not ids:
        return []
    rc, out, _ = run("docker", "inspect", "-f", "{{.HostConfig.CpuShares}} {{.Name}}", *ids, timeout=90)
    done = []
    for line in out.splitlines():
        shares, _, name = line.partition(" ")
        if shares == STAGE_LOW_SHARES and not run("docker", "update", "--cpu-shares=1024", name.lstrip("/"), timeout=120)[0]:
            done.append(name.lstrip("/"))
    return done


def mem_avail_gb():
    return int(re.search(r"MemAvailable:\s+(\d+)", rd("/proc/meminfo")).group(1)) // 1048576


def memory_guard(items, keep, paused, avail_gb, c, hub=False, memset=None, cap=0, escape=None):
    """memory protection on top of the thread cap: resume a few jobs per tick and none below the resume floor (a resumed
    job grows); below the pause floor also pause the lowest-ranked running jobs (youngest, earliest stage)"""
    floor = c["hub_resume_gb"] if hub else c["mem_resume_gb"]
    low = c.get("hub_pause_gb", c["mem_pause_gb"]) if hub else c["mem_pause_gb"]
    memset = set() if memset is None else memset
    memset &= set(paused)
    by = {j["key"]: j for j in items}
    coming = sorted((k for k in keep if k in paused and not by[k].get("locked")),
                    key=lambda k: (not by[k].get("near"), not by[k].get("first"), by[k].get("first_rank", 0), not by[k].get("gate"), not by[k].get("rotated"), by[k].get("tier", 0), -by[k]["stage"], -by[k]["age"], k))
    allowed = coming[:c["resume_max"]] if avail_gb >= floor else []
    # a paused job already holds its memory: the two highest named classes resume a pair per tick above the pause floor
    if not allowed and avail_gb >= low + 8:
        allowed = [k for k in coming if by[k].get("near") or by[k].get("first")][:1]
    # paused jobs keep their memory: if few jobs are left running nothing will free it, so resume one per tick above the pause floor
    least = c.get("mem_min_running", 0)
    active = sum(1 for k in keep if k not in paused and not by[k]["idle"])
    if not allowed and active < least and avail_gb >= min(low, c.get("mem_escape_gb", low)):
        allowed = coming[:1]
    # R24: with most of the thread cap idle, one job per tick resumes above the pause floor (it already holds its memory and can finish)
    busy = sum(by[k].get("threads", 0) for k in keep if k not in paused and not by[k]["idle"])
    if not allowed and cap and avail_gb >= low and busy < c.get("mem_underuse_share", 0.7) * cap:
        allowed = coming[:1]
    # R25: between the escape floor and the pause floor nothing resumed, so a host with most threads idle stayed frozen on memory that only
    # a finishing job can free: resume ONE (the furthest ranked) and do not re-pause it while memory stays above the escape floor
    escape = set() if escape is None else escape
    deep = c.get("mem_lock_gb", 40)          # stays above earlyoom (about 30 GB)
    escape &= set(by)
    if avail_gb < deep:
        escape.clear()
    elif not allowed and not escape and cap and coming and busy < c.get("mem_escape_share", 0.5) * cap:
        allowed = coming[:1]
        escape.add(allowed[0])
    keep = keep | (escape & set(paused) & set(coming))
    allowed = list(allowed) + [k for k in coming if k in escape and k not in allowed]
    keep = keep - (set(coming) - set(allowed))
    if avail_gb < low:                    # admission hold is the control; pausing frees nothing, so one at a time and never more than a few
        running = [by[k] for k in keep if k not in paused and k not in escape and not by[k]["idle"] and not by[k]["locked"]]
        for j in sorted(running, key=lambda j: (bool(j.get("near")), bool(j.get("first")), -j.get("tier", 0), j["stage"], j["age"]))[:max(0, min(c["mem_pause_max"], active - least, c.get("mem_paused_max", 10 ** 6) - len(memset)))]:
            keep = keep - {j["key"]}
            memset.add(j["key"])
    return keep


def tick(prev_cpu, dry=False):
    with locked():
        return _tick(prev_cpu, dry)


def _tick(prev_cpu, dry):
    if not dry:
        try:
            raise_stage_shares()
        except Exception:                                  # never let the weight pass stop the cap controller
            pass
    c = conf()
    jobs, cpu_now = inventory(prev_cpu)
    s = load_state()
    now = time.time()
    done = frozenset(rd(DONE).split())
    cap = int(c["factor"] * os.cpu_count())
    items = []
    others = []                                       # R16: paused by somebody else; reported, never touched
    listed = holds()
    exempt = exempt_names(now)
    containers_now = {n for j in jobs.values() for n in j["containers"]}
    for k, j in jobs.items():
        if hold_step(s, k, j, listed, now):
            if not dry and not (j["frozen"] and j["paused_c"] == len(j["containers"])):
                set_job(j, True, "hold (ot_fairshare hold / listed)")
            others.append(j)
            continue
        ours = k in s["paused"]
        if not ours and (j["frozen"] or (j["paused_c"] and j["paused_c"] == len(j["containers"]))):
            others.append(j)
            continue                                  # paused by somebody else: not ours to resume, not running
        # an idle job = no tool process and (measured) no CPU; a job we paused keeps the threads it had
        j["idle"] = not ours and not j["tool"] and not j["busy"] and (j["cores"] is not None and j["cores"] < c["idle_cores"])
        j["running"] = not ours
        j["locked"] = j["locked"] or bool(exempt & set(j["units"] + j["containers"])) or (ours and stop_requested(j["pids"]))
        hay = " ".join(j["containers"] + j["units"]) + " " + j["text"][:8000]
        ranks = [i for i, x in enumerate(c["priority"]) if x in hay]
        j["behind"] = behind_signoff(hay)
        j["first"], j["first_rank"] = bool(ranks) and not j["behind"], min(ranks, default=0)
        if repair_job(hay, j["threads"]):                     # after every named job, before everything unnamed
            j["behind"], j["first"], j["first_rank"] = False, True, min(ranks, default=len(c["priority"]))
        j["paused_for"] = now - s["paused"][k]["since"] if ours else 0
        j["boost"] = s.get("boost", {}).get(k, 0) > now
        j["tile"] = j["tile"] and not any(x in j["text"] for x in c["tiles_clean"])
        if any(x in j["text"] or x in j["cmd"] or x in " ".join(j["containers"]) for x in c["never_pause"]) or signoff_check(j["containers"]) or record_step(j):
            j["locked"] = True
        j["reserved"] = any(x in j["cmd"] or any(x in n for n in j["containers"]) for x in c["reserved"])
        j["locked"] = j["locked"] or j["reserved"]
        if ours and set(s["paused"][k].get("containers", [])) - containers_now:
            j["locked"] = True        # a container of a paused job was stopped from outside (a cancel): let it finish
        items.append(j)
    keep = plan(items, cap, c["die_share"], done, c["rotate_share"], c["max_pause_s"], c["eco_slots"], c["reserved_threads"], mem_short=mem_avail_gb() < c["mem_short_gb"], small=c)
    memset = set(s.get("mem_paused", []))
    escape = set(s.get("mem_escape", []))
    keep = memory_guard(items, keep, set(s["paused"]), mem_avail_gb(), c, hub=os.path.isdir(os.path.join(HOME, "coord/lanes")), memset=memset, cap=cap, escape=escape)
    s["mem_escape"] = sorted(escape)
    s["mem_paused"] = sorted(memset)
    s["boost"] = {k: v for k, v in s.get("boost", {}).items() if v > now and k in jobs}
    for j in items:
        if j.get("rotated") and j["key"] in s["paused"]:
            s["boost"][j["key"]] = now + c["rotate_s"]
    pause = [j for j in items if j["key"] not in keep]
    # MEMPOLICY_1210: only new freezes are filtered (a job we already froze follows the plan); a job the policy leaves running stays in `keep` so it is resumed if it was frozen
    _ms = mem_avail_gb() < c["mem_short_gb"]
    _nofreeze = [j for j in pause if j["key"] not in s["paused"] and not freeze_allowed(j, _ms, c.get("freeze_min_gb", FREEZE_MIN_GB))]
    if _nofreeze:
        keep = set(keep) | {j["key"] for j in _nofreeze}
        pause = [j for j in pause if j not in _nofreeze]
    resume = [j for j in items if j["key"] in keep and j["key"] in s["paused"]]
    for k in [k for k in s["paused"] if k not in jobs]:
        note_resume(s, s["paused"].pop(k), now)       # ended while paused (cancelled by its owner)
    if not dry:
        for j in resume:
            note_resume(s, s["paused"].pop(j["key"]), now)
        todo = []
        for j in pause:
            e = s["paused"].get(j["key"])
            if e is None:
                e = s["paused"][j["key"]] = dict(since=now, units=j["units"], containers=j["containers"], threads=j["threads"])
                todo.append(j)
            else:                                      # a new container / nested unit of an already paused job
                if set(j["containers"]) - set(e["containers"]) or set(j["units"]) - set(e["units"]) or not j["frozen"] and j["units"]:
                    todo.append(j)
                e["units"], e["containers"] = j["units"], j["containers"]
        save_state(s)                                  # intent first: a crash can never lose a paused job
        with cf.ThreadPoolExecutor(8) as ex:
            list(ex.map(lambda j: (set_job(j, False, "resume: kept by the plan (slot or rotation)"), beat()), resume))
            list(ex.map(lambda j: (set_job(j, True, ("memory guard (avail %d GB)" % mem_avail_gb()) if j["key"] in memset else ("cpu cap %d thr%s" % (cap, ", rotated" if j.get("rotated") else ""))), beat()), todo))
        # a slot holder also gets the default CPU weight (stage-2 containers start at 128 = about a fifth of a stage-1 job)
        raised = set(s.get("eco_shares", []))
        for n in [n for j in items if j.get("slot") for n in j["containers"] if n not in raised]:
            if not sh("docker", "update", "--cpu-shares=1024", n, timeout=120)[0]:
                raised.add(n)
        s["eco_shares"] = sorted(raised & containers_now)
        save_state(s)
    live = {n for j in jobs.values() for n in j["units"] + j["containers"]}
    s["hist"] = {n: v for n, v in s["hist"].items() if n in live}
    run = [j for j in items if j["key"] in keep]
    summ = dict(t=now, host=os.uname().nodename, cap=cap, hw=os.cpu_count(),
                run_jobs=sum(not j["idle"] for j in run), idle_jobs=sum(j["idle"] for j in run),
                run_threads=sum(j["threads"] for j in run if not j["idle"]), paused_jobs=len(pause),
                paused_threads=sum(j["threads"] for j in pause), max_paused_min=int(max([j["paused_for"] for j in pause] or [0]) // 60), paused_mem_gb=round(sum(j["mem"] for j in pause) / 1e9),
                mem_avail_gb=mem_avail_gb(),
                other_paused_jobs=len(others), other_paused_mem_gb=round(sum(j["mem"] for j in others) / 1e9),
                load=float(rd("/proc/loadavg").split()[0]), off=False)
    rows = [dict(key=j["key"], run=j["key"] in keep, eco_slot=bool(j.get("slot")), tile=j["tile"], paused_s=int(j["paused_for"]), rotated=bool(j.get("rotated")), tier=j.get("tier"), stage=j["stage"], type=j["type"], die=j["die"], late=j["late"],
                 idle=j["idle"], locked=j["locked"], threads=j["threads"], mem_gb=round(j["mem"] / 1e9, 1), age_s=int(j["age"]),
                 containers=j["containers"], cmd=j["text"].strip()[:300]) for j in items]
    if not dry:
        s["summary"] = summ
        save_state(s)
        with open(os.path.join(STATE_DIR, "jobs.json"), "w") as f:
            json.dump(rows, f)
        if todo or resume:
            with open(os.path.join(STATE_DIR, "log"), "a") as f:
                for j in todo:
                    f.write("%s PAUSE %s tier %s stage %d thr %d %s\n" % (time.strftime("%F %T"), j["key"], j.get("tier"), j["stage"], j["threads"], j["type"]))
                for j in resume:
                    f.write("%s RESUME %s stage %d thr %d %s\n" % (time.strftime("%F %T"), j["key"], j["stage"], j["threads"], j["type"]))
    return summ, rows, cpu_now


def beat():
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(BEAT, "w") as f:
        f.write(str(time.time()))


def run(once=False, dry=False):
    prev, fails = {}, 0
    if not once:
        _, prev = inventory({})
        time.sleep(10)
    while True:
        if not dry:
            beat()
        if os.path.exists(OFF):
            if not dry:
                thaw_all("off switch")
                s = load_state(); s["summary"] = dict(s.get("summary", {}), off=True, t=time.time()); save_state(s)
        else:
            try:
                summ, rows, prev = tick(prev, dry)
                fails = 0
                if once:
                    print(json.dumps(dict(summary=summ, jobs=rows)))
            except Exception as e:
                # cannot see the host: do not hold anything paused on stale information
                print("ot-fairshare: tick failed: %r" % e, flush=True)
                fails += 1
                if not dry and fails >= 3:
                    thaw_all("tick failed %d times" % fails)
        if once:
            return
        time.sleep(conf()["tick_s"])


def deadman(now=None):
    try:
        age = (now or time.time()) - float(rd(BEAT) or 0)
    except ValueError:
        age = 1e9
    if os.path.exists(OFF) or age > conf()["stale_s"]:
        return thaw_all("deadman: heartbeat %d s old" % age)
    return 0


def paused_info(name, window_s=0, now=None, state=None):
    """for watchdogs: -> (paused_now, seconds paused in total, seconds since last resume or None)"""
    s = state or load_state()
    now = now or time.time()
    for e in s["paused"].values():
        if name in e.get("units", []) or name in e.get("containers", []):
            h = s["hist"].get(name, {})
            return True, h.get("total_s", 0) + now - e["since"], 0
    h = s["hist"].get(name)
    return (False, h["total_s"], now - h["last_resume"]) if h else (False, 0, None)


RECORD_RE = re.compile(r"final_report|generate_abstract|abstract_exact|odb_short|pg_connectivity|6_report|export_v|export\.tcl")


def record_step(j):
    """a routed job in the steps that write its record (report, abstract, PG, short scan, export): the tool command it runs NOW"""
    return bool(RECORD_RE.search(j.get("now") or ""))


def signoff_check(containers):
    """sign-off checks (PG connectivity, short scan, STA: signoff.py names them so_<pid>_...) are short and gate records: never paused"""
    return any(n.startswith("so_") for n in containers)


def status_line(h, s):
    if not s:
        return "%s: no controller state" % h
    if s.get("off"):
        return "%s: OFF" % h
    other = ""
    if s.get("other_paused_jobs"):
        other = " | paused by others %d jobs %d GB" % (s["other_paused_jobs"], s["other_paused_mem_gb"])
    return "%s: running %d jobs %d/%d thr (+%d idle) | paused %d jobs %d thr %d GB%s | load %.0f avail %d GB | %d s ago" % (
        h, s["run_jobs"], s["run_threads"], s["cap"], s["idle_jobs"], s["paused_jobs"], s["paused_threads"], s["paused_mem_gb"],
        other, s["load"], s["mem_avail_gb"], time.time() - s["t"])


def on_host(h, args, inp=None):
    me = "ot_fairshare.py"
    cmd = 'f=/srv/opentallas-scratch2/claude/rt/current/tools/fleet/%s; [ -f $f ] || f=$HOME/.local/lib/ot-fairshare/%s; python3 -I $f %s' % (me, me, args)
    base = ["bash", "-c", cmd] if h == "localhost" else ["ssh", "-o", "ConnectTimeout=30", "-o", "BatchMode=yes", h, cmd]
    r = subprocess.run(base, input=inp, capture_output=True, text=True, timeout=600)
    return r.returncode, r.stdout, r.stderr


RUN_SH = r"""#!/bin/sh
# ot-fairshare launcher: the promoted runtime copy, or the installed one when it is newer (a fix ahead of promotion); `sg docker` where the user manager predates the group
f=/srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot_fairshare.py
i=$HOME/.local/lib/ot-fairshare/ot_fairshare.py
{ [ ! -f $f ] || [ $i -nt $f ]; } && f=$i
if docker version >/dev/null 2>&1; then exec /usr/bin/python3 -I $f "$@"; fi
exec /usr/bin/sg docker -c "exec /usr/bin/python3 -I $f $*"
"""
SERVICE = """[Unit]
Description=FAIRSHARE-1207 running-thread cap (pause, never kill)
[Service]
ExecStart=/bin/sh -c '%h/.local/lib/ot-fairshare/run.sh run'
ExecStopPost=/bin/sh -c '%h/.local/lib/ot-fairshare/run.sh thaw'
Restart=always
RestartSec=10
CPUWeight=2000
[Install]
WantedBy=default.target
"""
DEAD_SVC = """[Unit]
Description=FAIRSHARE-1207 deadman: resume everything if the controller is gone
[Service]
Type=oneshot
ExecStart=/bin/sh -c '%h/.local/lib/ot-fairshare/run.sh deadman'
"""
DEAD_TMR = """[Unit]
Description=FAIRSHARE-1207 deadman timer
[Timer]
OnBootSec=120
OnUnitActiveSec=120
[Install]
WantedBy=timers.target
"""


def install():
    lib = os.path.join(HOME, ".local/lib/ot-fairshare")
    os.makedirs(lib, exist_ok=True)
    src = os.path.abspath(__file__)
    if src != os.path.join(lib, "ot_fairshare.py"):
        with open(src) as f, open(os.path.join(lib, "ot_fairshare.py"), "w") as g:
            g.write(f.read())
    with open(os.path.join(lib, "run.sh"), "w") as f:
        f.write(RUN_SH)
    os.chmod(os.path.join(lib, "run.sh"), 0o755)
    ud = os.path.join(HOME, ".config/systemd/user")
    os.makedirs(ud, exist_ok=True)
    for n, t in (("ot-fairshare.service", SERVICE), ("ot-fairshare-deadman.service", DEAD_SVC), ("ot-fairshare-deadman.timer", DEAD_TMR)):
        with open(os.path.join(ud, n), "w") as f:
            f.write(t)
    for a in (("daemon-reload",), ("enable", "--now", "ot-fairshare-deadman.timer"), ("enable", "ot-fairshare.service"), ("restart", "ot-fairshare.service")):
        rc, _, err = sh("systemctl", "--user", *a, timeout=300)
        if rc:
            raise SystemExit("systemctl %s: %s" % (a, err))
    print("installed on", os.uname().nodename)


def unit_names(tsv):
    return sorted({p[1] for p in (l.split("\t") for l in tsv.splitlines()) if len(p) > 3 and p[0] != "die"})


def done_names(tsv, old_stack=""):
    """units whose stage-1 record counts.  OWNER 12-08: rebuilds of already-counted blocks wait; unrouted, held or old-stack
    units are not counted, so a record whose database is listed in lanes/OLD-STACK.tsv does not make its unit done."""
    old = {line.split("\t")[0] for line in old_stack.splitlines() if line and not line.startswith("#")}
    col = next((x.split("\t").index("odb_sha256") for x in tsv.splitlines() if x.startswith("die\t") and "odb_sha256" in x), None)
    out = set()
    for line in tsv.splitlines():
        p = line.split("\t")
        if len(p) > 3 and p[0] != "die" and not p[0].startswith("#") and p[3].strip() not in ("", "no") and not (col is not None and len(p) > col and p[col] in old):
            out.add(p[1])
    return sorted(out)


HELD = os.path.join(HOME, ".config/ot-run/held_hosts")
HOLD_TAG = "FAIRSHARE-MEM"


def hold_lines(text, summaries, c, off=False):
    """held_hosts text -> new text: a host short of memory takes no NEW ot-run job (hysteresis); other lines untouched"""
    keep, mine = [], {}
    for line in text.splitlines():
        if HOLD_TAG in line and line.split():
            mine[line.split()[0]] = line
        elif line.strip():
            keep.append(line)
    for h, s in summaries.items():
        hold, release = c["mem_hold_gb"], c["mem_release_gb"]
        if h == "localhost":                         # the hub also runs the scheduler, git, sync and count services
            hold, release = c.get("hub_hold_gb", hold), c.get("hub_release_gb", release)
        hold, release = (c.get("host_hold") or {}).get(h, (hold, release))   # a host with kills holds earlier (COORD 12-07)
        # COORD 12-08: paused jobs keep their memory, so a host whose paused jobs hold more than ~300 GB takes no new job either
        held = (s or {}).get("paused_mem_gb", 0) + (s or {}).get("other_paused_mem_gb", 0)
        high, low = c.get("paused_hold_gb", 300), c.get("paused_release_gb", 260)
        # R25: paused memory never falls on its own, so a hold older than hold_max_min lifts when the host has the release headroom free
        since = re.search(r" at (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)", mine.get(h, ""))
        old = bool(since) and time.time() - time.mktime(time.strptime(since.group(1), "%Y-%m-%d %H:%M:%S")) >= 60 * c.get("hold_max_min", 30)
        if off or (s and s["mem_avail_gb"] >= release and (held <= low or old)):
            mine.pop(h, None)
        elif s and (s["mem_avail_gb"] < hold or held > high) and h not in mine:
            mine[h] = "%s %s %d GB available, %d GB held by paused jobs at %s: no NEW job until %d GB available and paused <= %d GB (running jobs untouched; delete this line to release)" % (
                h, HOLD_TAG, s["mem_avail_gb"], held, time.strftime("%F %T"), release, low)
    return "".join(l + "\n" for l in keep + [mine[h] for h in sorted(mine)])


def hub():
    c = conf()
    summ, lines = {}, []
    for h in fleet():
        try:
            rc, o, _ = on_host(h, "status --json")
            summ[h] = json.loads(o) if not rc and o.strip() not in ("", "null") else None
        except (ValueError, subprocess.TimeoutExpired):
            summ[h] = None
        lines.append(status_line(h, summ[h]))
    old = rd(HELD)
    new = hold_lines(old, summ, c, off=os.path.exists(OFF))
    if new != old:
        os.makedirs(os.path.dirname(HELD), exist_ok=True)
        with open(HELD + ".tmp", "w") as f:
            f.write(new)
        os.replace(HELD + ".tmp", HELD)
    lines += [l for l in new.splitlines() if HOLD_TAG in l]
    out = os.path.join(HOME, "coord/lanes/FAIRSHARE-STATUS.txt")
    if os.path.isdir(os.path.dirname(out)):
        with open(out, "w") as f:
            f.write(time.strftime("%F %T %Z") + "  ot-fairshare (off switch: ot_fairshare.py off --fleet)\n" + "\n".join(lines) + "\n")
    print("\n".join(lines))


HUB_SVC = """[Unit]
Description=FAIRSHARE-1207 hub tick (status file, priority input, memory hold)
[Service]
Type=oneshot
ExecStart=/bin/sh -c 'f=/srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot_fairshare.py; [ -f $f ] || f=%h/.local/lib/ot-fairshare/ot_fairshare.py; /usr/bin/python3 -I $f push-done; exec /usr/bin/python3 -I $f hub'
TimeoutStartSec=900
"""
HUB_TMR = """[Unit]
Description=FAIRSHARE-1207 hub timer
[Timer]
OnBootSec=60
OnUnitInactiveSec=120
[Install]
WantedBy=timers.target
"""


def install_hub():
    ud = os.path.join(HOME, ".config/systemd/user")
    for n, t in (("ot-fairshare-hub.service", HUB_SVC), ("ot-fairshare-hub.timer", HUB_TMR)):
        with open(os.path.join(ud, n), "w") as f:
            f.write(t)
    sh("systemctl", "--user", "daemon-reload")
    print(sh("systemctl", "--user", "enable", "--now", "ot-fairshare-hub.timer"))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd")
    ap.add_argument("match", nargs="?")
    ap.add_argument("--who", default=os.environ.get("OT_LANE", ""))
    ap.add_argument("--reason", default="")
    ap.add_argument("name", nargs="?")
    for f in ("--once", "--dry-run", "--fleet", "--json"):
        ap.add_argument(f, action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "run":
        run(a.once, a.dry_run)
    elif a.cmd == "thaw":
        if keep_paused():
            print("ot-fairshare: restart requested, paused jobs stay paused")
        else:
            thaw_all("thaw requested")
    elif a.cmd in ("hold", "release"):
        if not a.match or (a.cmd == "hold" and not (a.who and a.reason)):
            ap.error("hold MATCH --who LANE --reason TEXT | release MATCH")
        set_hold(a.match, a.who, a.reason, release=a.cmd == "release")
        print("ot-fairshare:", a.cmd, a.match, "(takes effect within one tick)")
    elif a.cmd == "deadman":
        deadman()
    elif a.cmd == "is-paused":
        return 0 if paused_info(a.name)[0] else 1
    elif a.cmd == "status":
        if a.fleet:
            for h in fleet():
                rc, o, e = on_host(h, "status")
                print(o.strip().replace(os.uname().nodename + ":", h + ":") if not rc else "%s: UNREACHABLE %s" % (h, e.strip()[-100:]))
        else:
            s = load_state().get("summary")
            print(json.dumps(s) if a.json else status_line(os.uname().nodename, s))
    elif a.cmd in ("off", "on", "install"):
        if a.fleet:
            me = rd(os.path.abspath(__file__))
            for h in fleet():
                if a.cmd == "install":
                    c = "mkdir -p ~/.local/lib/ot-fairshare && cat > ~/.local/lib/ot-fairshare/ot_fairshare.py && python3 -I ~/.local/lib/ot-fairshare/ot_fairshare.py install"
                    r = subprocess.run(["bash", "-c", c] if h == "localhost" else ["ssh", "-o", "ConnectTimeout=60", h, c], input=me, capture_output=True, text=True, timeout=600)
                    print(h, r.returncode, (r.stdout + r.stderr).strip()[-200:])
                else:
                    rc, o, e = on_host(h, a.cmd)
                    print(h, rc, (o + e).strip()[-200:])
        elif a.cmd == "install":
            install()
        else:
            os.makedirs(CONF_DIR, exist_ok=True)
            if a.cmd == "off":
                open(OFF, "w").close()
                thaw_all("off switch")
            elif os.path.exists(OFF):
                os.unlink(OFF)
            print("ot-fairshare", a.cmd, "on", os.uname().nodename)
    elif a.cmd == "hub":
        hub()
    elif a.cmd == "install-hub":
        install_hub()
    elif a.cmd == "push-done":
        tally = rd(os.path.join(HOME, "coord/lanes/STAGE1-TALLY.tsv"))
        names = "\n".join(done_names(tally, rd(os.path.join(HOME, "coord/lanes/OLD-STACK.tsv")) or ""))
        every = "\n".join(unit_names(tally))
        for h in fleet():
            c = "mkdir -p ~/.local/state/ot-fairshare && cat > ~/.local/state/ot-fairshare/units.txt"
            subprocess.run(["bash", "-c", c] if h == "localhost" else ["ssh", "-o", "ConnectTimeout=30", h, c], input=every, text=True, capture_output=True, timeout=120)
        if not names:
            raise SystemExit("no stage-1 tally")
        for h in fleet():
            c = "mkdir -p ~/.local/state/ot-fairshare && cat > ~/.local/state/ot-fairshare/stage1_done.txt"
            r = subprocess.run(["bash", "-c", c] if h == "localhost" else ["ssh", "-o", "ConnectTimeout=30", h, c], input=names, text=True, capture_output=True, timeout=120)
            print(h, r.returncode, len(names.split()))
    else:
        ap.error("unknown command " + a.cmd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
