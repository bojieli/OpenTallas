#!/usr/bin/env python3
"""route_bind: tie the router's DRC record to the exact final database a sign-off signs (SIGNOFF-INTEG A 12-03).

The sign-off's DRC count is the router's own report.  A database edited after detail routing without a re-route kept the old count
(dsfd_node_NNfd 673d5d49: SIGNED with 3 real Lef58EolKeepOut markers).  signoff.py calls bind() for every sign-off; the result is
checks.drc of the record.  Order:

  1 seed = a routed checkpoint beside the signed database that is ANCHORED: the sha1 ORFS printed for the pre-hook router database
    (OT_PREHOOK_ODB, route_rule.py) or, only when every post-route hook merely reads, for 5_2_route.odb; or a router receipt whose
    report and log files still hash to what it states
  2 signed database byte-identical to the seed                                                -> BOUND-IDENTICAL
  3 a receipt (route_binding.json beside the database, or an earlier sign-off record of the kit) names the sha256 of the signed
    database and its evidence files verify and re-count (router and sign-off receipts only: a
    post-edit receipt carries no open check)                                                  -> BOUND-RECEIPT
  4 routed-geometry digest of seed and signed database equal (route_digest.py)                 -> BOUND-GEOMETRY
  5 else drt::check_drc on both (ADDED = final - seed, as a multiset), an open check of every signal net and check_antennas on the
    signed database: count = report count + added + open nets                                  -> RECHECKED
  6 no seed and no receipt, and the database belongs to the legacy set (route_rule.eligible): detailed_route -droute_end_iter 0 on
    it; a count > 0 fails, and it passes only when the iteration changed no geometry.  The only markers set aside: M1/M2 Metal
    Spacing at a CLOCK or non-default-rule net (database attributes) where the measured geometry keeps the default spacing
    (exempt()).  The result is re-used for the same database, image and binding code        -> RECHECKED-ROUTER-ITER0
  otherwise                                                                                    -> UNBOUND: the drc check is NOT RUN
Before route_rule.CUTOVER_UTC signoff.py records the binding without blocking on it, except a defect measured on the exact
database (added markers, opened nets); the whole binding then has one wall-time budget (30 min, OT_ROUTE_BIND_BUDGET_S; expiry =
UNBOUND "budget") and the legacy iteration is tried once.  OT_ROUTE_BIND=off: UNBOUND "off", no memory request; from the cutover
on that reads NOT RUN, never PASS.
(A bare check_drc is not comparable with zero: it marks same-net line ends on clean routes.)

MEMORY.  The sessions run after the timing corners, inside the memory the sign-off job was admitted with (their containers are
capped at it).  Nothing starts that is known not to fit, and an OOM kill is reported as one: the drc check is NOT RUN with
"re-check needs N GB", the record carries recheck_need_gb, and signoff_chain / autopilot / auto-resign / the wave chain run the
sign-off alone again at that size.  A clean kit needs only the geometry digest.
Measured 12-03 (peak container memory; wall times on loaded 96-128 thread hosts):
  6_final.odb   digest                 check_drc (per database)   router iteration 0
    4.5 MB      0.14 GB      8 s         1.0 GB      3 s            -
   14-20 MB        -                        -                      1.8-2.3 GB    60-110 s
     94 MB         -                        -                      11.5 GB       280 s
  112-117 MB    0.55 GB    318 s(*)     21 GB      125 s             -
    214 MB      0.89 GB    341 s(*)     18 GB      170 s             -
    957 MB      9.9 GB     1007 s(+)   22 GB     1315 s      20.8 GB      2410 s (**)
   1.99 GB     20.4 GB    2168 s     28 GB     3040 s             not yet measured: that column of the 2000 MB row of
                                                                  NEED is extrapolated (as is anything above 2000 MB)
  (*) with the open check of every signal net.  (+) equal digests, 2.5 million filler instances, no open check.
  (**) the layer variant that completed (M2-M9); the first variant ran 194 s at 10.7 GB without completing.
  That database passed: 75 markers, all clock/NDR-exempt, metal equal, 0 open nets; its before/after digest took 4.6 GB, 390 s.

CLI:  route_bind.py receipt --odb ROUTED.odb --drc-rpt RPT --log ROUTE.log --tool NAME     a tool that RE-ROUTED a database
      route_bind.py status --base RESULTS_BASE [--kit KIT]                                 which checkpoint is anchored"""
import argparse
import datetime
import fcntl
import glob
import hashlib
import itertools
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import post_edit_drc as PED  # noqa: E402
import route_geom as G  # noqa: E402
import route_prehook as RP  # noqa: E402
import route_rule as RULE  # noqa: E402

SCHEMA = RULE.SCHEMA
RECEIPT = "route_binding.json"
ROUTED_COPY = "5_2_route.odb.routed"          # where an editing tool keeps the router's own database when it replaces 5_2_route.odb
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
VERIFIED = RULE.VERIFIED
UNBOUND = "route DRC record not bound to the final database"
LOG_HASH = re.compile(r"^5_2_route\s+\.odb\s+\S+\s+\S+\s+([0-9a-f]{20})\s*$", re.M)
LOG_TAIL = 65536
DIGEST_FILES = ("route_digest.py", "route_geom.py")
# GB to admit each session with, by 6_final.odb size in MB (module doc: measured peaks with room; the rows above 300 MB rest on
# one database per size)
NEED = ((30, dict(digest=2, check_drc=4, iter0=6)), (100, dict(digest=2, check_drc=24, iter0=16)),
        (300, dict(digest=3, check_drc=28, iter0=32)), (1000, dict(digest=12, check_drc=32, iter0=64)),
        (2000, dict(digest=24, check_drc=64, iter0=128)))
ITER0_IMAGES = ("openroad/orfs:asap7lock-ot5", "openroad/orfs:latest")
TOOL_FILES = ("route_bind.py", "route_digest.py", "route_geom.py", "route_rule.py")      # a legacy result is re-used only by the same code
# highest layer any signal wire of the database uses (DEF NETS section), at least M3: the router iteration's top layer
TOP_AWK = ('/^NETS /{f=1} /^END NETS/{f=0} f{for(i=1;i<NF;i++)if(($i=="ROUTED"||$i=="NEW")&&$(i+1)~/^M[0-9]+$/)'
           '{n=substr($(i+1),2)+0;if(n>m)m=n}} END{if(m<3)m=3;print m}')
ITER0_TCL = """read_db /in/final.odb
set f [open /w/ndr.txt w]
foreach n [[ord::get_db_block] getNets] {
  set r [$n getNonDefaultRule]
  if {[$n getSigType] eq "CLOCK" || ($r ne "NULL" && $r ne "")} { puts $f [$n getName] }
}
close $f
set top @TOP@
if {$top eq "auto"} {
  write_def /w/top.def
  set top M[exec awk {@AWK@} /w/top.def]
  file delete /w/top.def
}
puts "OT_TOP_LAYER $top"
set_routing_layers -signal M2-$top -clock M2-$top
detailed_route -droute_end_iter 0 -output_drc /w/iter0.drc.rpt -verbose 1
if {[catch {check_antennas} n]} { puts "OT_ANT_ERROR $n" } else { puts "OT_ANT_NETS $n" }
write_db /w/after.odb
puts OT_ITER0_DONE
"""
_SERIAL = itertools.count()


# before the cutover the whole binding of one sign-off gets this much wall time (it only reports then); from the cutover on there is
# no such cap, only the per-session limits of timeout_s
REPORT_BUDGET_S = 1800


class Budget(RuntimeError):
    """the report-only binding used up its wall time"""


class Oom(RuntimeError):
    """the re-check does not fit the sign-off job's memory; need = GB to admit it with"""

    def __init__(self, text, need):
        super().__init__("re-check needs %d GB: %s" % (need, text))
        self.need = need


def need_gb(kind, odb_bytes):
    """GB a re-check session of this kind needs for a database of this size (table in the module doc)"""
    for limit, row in NEED:
        if odb_bytes <= limit * 1e6:
            return row[kind]
    return int(NEED[-1][1][kind] * odb_bytes / (NEED[-1][0] * 1e6) + 0.999)


def _hash(path, algo):
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sha256(path):
    return _hash(path, "sha256")


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def n_markers(text):
    return len(re.findall(r"violation type", text))


def route_log(base):
    """logs/.../base/5_2_route.log of a results base (<x>/results/<platform>/<design>/base), else None"""
    p = Path(base).resolve().parts
    for i in range(len(p) - 4, -1, -1):
        if p[i] == "results":
            q = Path(*p[:i], "logs", *p[i + 1:], "5_2_route.log")
            return q if q.is_file() else None
    return None


def log_text(base):
    lg = route_log(base)
    return None if lg is None else lg.read_text(errors="replace")


def logged_route_sha1(base):
    h = LOG_HASH.findall(log_text(base) or "")
    return h[-1] if h else None


# ---- post-route hooks ------------------------------------------------------------------------------------------------
def _host_path(p, kit):
    if not kit:
        return None
    if p.startswith("/work/"):
        return Path(kit) / p[len("/work/"):]
    if p.startswith("/src/"):
        return Path(kit) / "src" / p[len("/src/"):]
    return None


def audit_hook(path, kit, depth=0):
    """is this hook file one that only reads: listed by content, or nothing but `source` of such files"""
    f = _host_path(path, kit)
    if f is None or not f.is_file() or depth > 4:
        return False
    if RULE.sha256_file(f) in RULE.AUDIT_HOOKS:
        return True
    lines = [x.strip() for x in f.read_text(errors="replace").splitlines() if x.strip() and not x.strip().startswith("#")]
    return bool(lines) and all(len(x.split()) == 2 and x.split()[0] == "source" and audit_hook(x.split()[1], kit, depth + 1) for x in lines)


def post_route_hooks(base, kit):
    """POST_DETAIL_ROUTE hooks of the route that wrote this base: the files the route log sources after detailed_route, and the
    kit config's declaration -> [paths]"""
    out = []
    t = log_text(base) or ""
    m = re.search(r"^detailed_route ", t, re.M)
    if m:
        out += re.findall(r"^source (\S+\.tcl)\s*$", t[m.start():], re.M)
    if kit and (Path(kit) / "config.mk").is_file():
        decl = re.findall(r"^[ \t]*(?:override[ \t]+)?(?:export[ \t]+)?POST_DETAIL_ROUTE_TCL[ \t]*[:+?]?=[ \t]*(\S+)",
                          (Path(kit) / "config.mk").read_text(errors="replace"), re.M)
        last = decl[-1] if decl else None
        if last and os.path.basename(last) == RP.NAME:      # a kit wrapped after this route ran: what the route sourced is its original
            if not any(os.path.basename(x) == RP.NAME for x in out):
                last = RP.original_of(kit) or last
        if last and not any(os.path.basename(last) == os.path.basename(x) for x in out):
            out.append(last)
    return list(dict.fromkeys(out))


# ---- receipts --------------------------------------------------------------------------------------------------------
def receipts(base):
    try:
        d = json.loads((Path(base) / RECEIPT).read_text())
        return [e for e in d["entries"] if isinstance(e, dict)] if d.get("schema") == SCHEMA else []
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return []


def write_evidence(directory, odb_sha, rpt_text, log_path):
    """the DRC report and the router-log tail a receipt rests on, stored beside it -> evidence record"""
    directory = Path(directory)
    stem = "route_binding.%s" % odb_sha[:16]
    with open(log_path, "rb") as f:
        f.seek(max(0, os.path.getsize(log_path) - LOG_TAIL))
        tail = f.read()
    out = {}
    for key, name, data in (("rpt", stem + ".drc.rpt", rpt_text.encode()), ("log", stem + ".router.log", tail)):
        tmp = directory / (name + ".tmp%d" % os.getpid())
        tmp.write_bytes(data)
        os.replace(tmp, directory / name)          # a new file: never written through a hard link
        out[key], out[key + "_sha256"] = name, hashlib.sha256(data).hexdigest()
    return out


def evidence_count(directory, ev):
    """re-count a receipt's evidence -> DRC markers in its report, or None when a file is missing or changed"""
    try:
        for key in ("rpt", "log"):
            if os.path.basename(ev[key]) != ev[key] or sha256(Path(directory) / ev[key]) != ev[key + "_sha256"]:
                return None
        return n_markers((Path(directory) / ev["rpt"]).read_text(errors="replace"))
    except (OSError, KeyError, TypeError):
        return None


def verified_entry(directory, e):
    return isinstance(e.get("drc"), int) and e.get("odb_sha256") and evidence_count(directory, e.get("evidence")) == e["drc"]


def add_receipt(base, entry):
    """add one entry to <base>/route_binding.json: under a lock on the directory, fsynced, atomically replaced (never written
    through a hard link).  A file that is there but cannot be read is left alone (raises)."""
    base = Path(base)
    p = base / RECEIPT
    fd = os.open(str(base), os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        old = []
        if p.exists():
            d = json.loads(p.read_text())
            if d.get("schema") != SCHEMA or not isinstance(d.get("entries"), list):
                raise ValueError("%s is not a route binding file: left alone" % p)
            old = d["entries"]
        keep = [e for e in old if (e.get("odb_sha256"), e.get("kind")) != (entry.get("odb_sha256"), entry.get("kind"))]
        tmp = base / (RECEIPT + ".tmp%d" % os.getpid())
        with open(tmp, "w") as f:
            f.write(json.dumps(dict(schema=SCHEMA, entries=keep + [dict(entry, at=entry.get("at") or now())]), indent=1) + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, p)
        os.fsync(fd)
    finally:
        os.close(fd)
    return p


def router_receipt(odb, drc_rpt, tool, log, antenna=None, drc=None):
    """a tool that ran the router on `odb` (the exact bytes it wrote) names them, with the router's report and log"""
    odb = Path(odb)
    text = Path(drc_rpt).read_text(errors="replace")
    if drc is not None and int(drc) != n_markers(text):
        raise ValueError("route receipt: the tool counts %s violations, its report %s holds %d" % (drc, drc_rpt, n_markers(text)))
    s = sha256(odb)
    return add_receipt(odb.parent, dict(kind="router", odb=odb.name, odb_sha256=s, drc=n_markers(text), antenna=antenna, tool=tool,
                                        how="detailed route of exactly this database; count = its DRC report",
                                        evidence=write_evidence(odb.parent, s, text, log)))


# ---- seed ------------------------------------------------------------------------------------------------------------
def candidates(base):
    base = Path(base)
    names = ["5_2_route.odb", RULE.PREHOOK, ROUTED_COPY] + sorted(p.name for p in base.glob("5_2_route*odb*")) + ["5_route.odb"]
    return [base / n for n in dict.fromkeys(names) if (base / n).is_file()]


def find_seed(base, kit):
    """-> (seed dict or None, why not).  seed: path, sha256, anchor, receipt_drc, log"""
    text = log_text(base)
    pre = RULE.PREHOOK_LINE.findall(text or "")
    logged, why = None, []
    if pre:
        logged, label = pre[-1], "pre-hook router DB sha1 %s (5_2_route.log)" % pre[-1][:20]
    else:
        h = LOG_HASH.findall(text or "")
        if h:
            edit = [x for x in post_route_hooks(base, kit) if not audit_hook(x, kit)]
            if edit:
                why.append("post-route hook %s may have edited the database the log hash names and no pre-hook database was saved"
                           % ", ".join(os.path.basename(x) for x in edit))
            else:
                logged, label = h[-1], "router log sha1 %s (5_2_route.log)" % h[-1]
    router = {e["odb_sha256"]: e for e in receipts(base) if e.get("kind") == "router" and verified_entry(base, e)}
    seen = []
    for p in candidates(base):
        if logged and _hash(p, "sha1").startswith(logged):
            return dict(path=str(p), sha256=sha256(p), anchor=label, receipt_drc=None, log=str(route_log(base))), ""
        if router:
            s = sha256(p)
            if s in router:
                e = router[s]
                return dict(path=str(p), sha256=s, anchor="router receipt of %s" % e.get("tool"), receipt_drc=e["drc"],
                            log=str(Path(base) / e["evidence"]["log"])), ""
        seen.append(p.name)
    if seen:
        why.append("route checkpoint(s) %s present but not an anchored router output (sha1 / receipt mismatch)" % ", ".join(seen))
    else:
        why.append("no route checkpoint")
    return None, "; ".join(why)


def record_paths(base, kit):
    """earlier sign-off records that may carry a verified binding of this database"""
    out = []
    for d in [kit, Path(base)]:
        if d:
            out += glob.glob(os.path.join(glob.escape(str(d)), "signoff*", "signoff.json"))
    out += glob.glob(os.path.join(glob.escape(str(base)), "signoff.json"))
    return sorted(set(out))


def find_receipt(base, kit, odb_sha):
    """the verified binding of exactly these database bytes -> dict(path, kind, drc, added, antenna, how, rechecked) or None"""
    found = []

    def take(path, kind, e, state):
        found.append(dict(path=path, kind=kind, drc=e["drc"], added=int(e.get("added") or 0), antenna=e.get("antenna"), how=state,
                          rechecked=str(state).startswith("RECHECKED"), evidence=e["evidence"], dir=os.path.dirname(path)))
    for e in receipts(base):
        if e.get("odb_sha256") != odb_sha or not verified_entry(base, e):
            continue
        if e.get("kind") == "router":
            take(str(Path(base) / RECEIPT), "router", e, e.get("how"))
        elif e.get("kind") == "signoff" and e.get("state") in VERIFIED:      # post_edit entries hold no open check
            take(str(Path(base) / RECEIPT), e["kind"], e, e.get("rechecked_state") or e["state"])
    for p in record_paths(base, kit):
        try:
            b = json.loads(Path(p).read_text())["route"]["binding"]
            ok = b.get("schema") == SCHEMA and b.get("odb_sha256") == odb_sha and b.get("state") in VERIFIED and \
                isinstance(b.get("drc"), int) and evidence_count(os.path.dirname(p), b.get("evidence")) == b["drc"]
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
        if ok:
            take(p, "record", b, b.get("rechecked_state") or b["state"])
    return max(found, key=lambda x: (x["drc"], x["rechecked"])) if found else None


# ---- containers ------------------------------------------------------------------------------------------------------
def mem_cap_gb():
    """memory cap of a re-check container: the job's own admission (ot-heavy exports it), else its cgroup limit, else 64"""
    for k in ("OT_RECHECK_MEM_GB", "OT_HEAVY_MEM_GB"):
        v = re.match(r"\s*(\d+)", os.environ.get(k, ""))
        if v and int(v.group(1)) > 0:
            return int(v.group(1))
    try:
        cg = next(x.split(":", 2)[2].strip() for x in open("/proc/self/cgroup") if x.startswith("0:"))
        v = open("/sys/fs/cgroup%s/memory.max" % cg).read().strip()
        if v != "max":
            return max(1, int(v) >> 30)
    except (OSError, StopIteration, ValueError):
        pass
    return 64


def docker_cmd(docker, image, mounts, args, env=None, mem=None, name=None):
    cmd = shlex.split(docker) + ["run", "--rm", "--network", "none", "--user", "%d:%d" % (os.getuid(), os.getgid())]
    if name:
        cmd += ["--name", name]
    if mem:
        cmd += ["--memory", "%dg" % mem, "--memory-swap", "%dg" % mem]
    for h, g, ro in mounts:        # --mount where possible: -v silently creates a root-owned directory for a source that vanished
        h = str(h)
        if "," not in h:
            cmd += ["--mount", "type=bind,source=%s,target=%s%s" % (h, g, ",readonly" if ro else "")]
        elif os.path.exists(h) and ":" not in h:
            cmd += ["-v", "%s:%s%s" % (h, g, ":ro" if ro else "")]
        else:
            raise ValueError("cannot mount %r" % h)
    for k, v in (env or {}).items():
        cmd += ["-e", "%s=%s" % (k, v)]
    return cmd + [image, OPENROAD] + args


def timeout_s(odb_bytes):
    """time limit of one re-check session: 30 min plus 20 s per MB of database, at most 6 h (957 MB: iteration 0 took 40 min)"""
    return float(os.environ.get("OT_RECHECK_TIMEOUT_S") or min(6 * 3600, 1800 + 20 * odb_bytes / 1e6))


def run_logged(cmd, log, limit=None):
    """run a named container; whatever ends the wait (time limit, signal, error) the container goes with it"""
    limit = limit or timeout_s(10 ** 12)
    name = cmd[cmd.index("--name") + 1] if "--name" in cmd else None
    ok = False
    try:
        with open(log, "w") as f:
            rc = subprocess.call(cmd, stdout=f, stderr=subprocess.STDOUT, timeout=limit)
        ok = True
        return rc
    finally:
        if not ok and name:
            subprocess.call(cmd[:cmd.index("run")] + ["rm", "-f", name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class Session:
    def __init__(self, work, image, docker, runner, mem, deadline=None):
        self.work, self.image, self.docker, self.runner, self.mem = work, image, docker, runner, mem
        self.deadline = deadline                # time.monotonic() by which every session of a report-only binding must end

    def left(self, tag):
        """seconds of the budget that remain (None = no budget); raises Budget when none do"""
        if self.deadline is None:
            return None
        left = self.deadline - time.monotonic()
        if left <= 0:
            raise Budget("budget: the report-only route binding ran out of its wall time before / in the %s session" % tag)
        return left

    def fits(self, kind, odb):
        """refuse before starting a container that is known not to fit (no silent OOM kill)"""
        need = need_gb(kind, os.path.getsize(odb))
        if need > self.mem:
            raise Oom("the %s session of a %d MB database; the sign-off job was admitted with %d GB"
                      % (kind, os.path.getsize(odb) // 10 ** 6, self.mem), need)

    def run(self, tag, mounts, args, env=None, image=None, size=0, kind="check_drc"):
        name = "ot-rb-%d-%d-%s" % (os.getpid(), next(_SERIAL), tag)
        log = self.work / (tag + ".log")
        cmd = docker_cmd(self.docker, image or self.image, mounts + [(self.work, "/w", False)], args, env, self.mem, name)
        left = self.left(tag)
        if self.runner is run_logged:
            limit = timeout_s(size or 10 ** 12)
            try:
                rc = run_logged(cmd, log, limit if left is None else min(limit, left))
            except subprocess.TimeoutExpired:
                self.left(tag)                  # the budget's end is reported as such
                raise
        else:
            rc = self.runner(cmd, log)
            if rc:
                self.left(tag)
        text = log.read_text(errors="replace") if log.is_file() else ""
        if rc in (137, -9) or "std::bad_alloc" in text:
            raise Oom("re-check OOM at %d GB (%s session, rc %s)" % (self.mem, tag, rc), max(2 * self.mem, need_gb(kind, size)))
        return rc, text

    def digest(self, seed, final, seed_sha, opens="differ", tag="digest", metal=False, markers=None):
        self.fits("digest", final)
        for n in DIGEST_FILES:
            shutil.copyfile(HERE / n, self.work / n)
        out = self.work / (tag + ".json")
        out.unlink(missing_ok=True)
        env = dict(OT_RD_SEED="/in/seed.odb", OT_RD_FINAL="/in/final.odb", OT_RD_OUT="/w/%s.json" % tag, OT_RD_TMP="/w/tmp_%s" % tag,
                   OT_RD_OPENS=opens, **({"OT_RD_METAL": "1"} if metal else {}))
        if markers:
            (self.work / (tag + ".markers.json")).write_text(json.dumps(markers))
            env["OT_RD_MARKERS"] = "/w/%s.markers.json" % tag
        mounts = [(seed, "/in/seed.odb", True), (final, "/in/final.odb", True)]
        # seed-half cache: inside this sign-off's own work directory unless OT_ROUTE_CACHE names another one ("0" = none).  A
        # directory of its own is a mount of its own, which a sealed job refuses: any failure is retried without it.
        cache, extra = os.environ.get("OT_ROUTE_CACHE", ""), None
        plain = (list(mounts), dict(env))
        if cache == "":
            env.update(OT_RD_CACHE="/w/seed_cache", OT_RD_SEED_SHA=seed_sha)
            (self.work / "seed_cache").mkdir(exist_ok=True)
        elif cache != "0":
            try:
                os.makedirs(cache, exist_ok=True)
                extra = (cache, "/cache", False)
                mounts.append(extra)
                env.update(OT_RD_CACHE="/cache", OT_RD_SEED_SHA=seed_sha)
            except OSError:
                pass
        try:
            rc, _ = self.run(tag, mounts, ["-python", "-no_init", "-exit", "/w/route_digest.py"], env, size=os.path.getsize(final),
                             kind="digest")
            if rc and extra:
                out.unlink(missing_ok=True)
                rc, _ = self.run(tag, plain[0], ["-python", "-no_init", "-exit", "/w/route_digest.py"], plain[1],
                                 size=os.path.getsize(final), kind="digest")
        finally:
            shutil.rmtree(self.work / ("tmp_%s" % tag), ignore_errors=True)
        if rc or not out.is_file():
            raise RuntimeError("geometry digest did not run (rc %s, %s)" % (rc, self.work / (tag + ".log")))
        d = json.loads(out.read_text())
        if d.get("schema") != "opentallas.route_digest.v2" or not isinstance(d.get("equal"), bool):
            raise RuntimeError("geometry digest wrote no usable record (%s)" % out)
        return d

    def check_drc(self, odb, tag, antenna=False):
        """drt::check_drc of one database (and check_antennas) -> (report text, antenna violating nets or None)"""
        self.fits("check_drc", odb)
        rpt = self.work / (tag + ".drc.rpt")
        rpt.unlink(missing_ok=True)
        tcl = "read_db /in/%s.odb\ndrt::check_drc -output_file /w/%s.drc.rpt\nputs OT_CHECK_DRC_DONE\n" % (tag, tag)
        if antenna:
            tcl += 'if {[catch {check_antennas} n]} { puts "OT_ANT_ERROR $n" } else { puts "OT_ANT_NETS $n" }\n'
        (self.work / (tag + ".tcl")).write_text(tcl)
        rc, log = self.run(tag + ".drc", [(odb, "/in/%s.odb" % tag, True)],
                           ["-threads", str(min(8, os.cpu_count() or 8)), "-no_init", "-exit", "/w/%s.tcl" % tag], size=os.path.getsize(odb))
        if rc or not rpt.is_file() or "OT_CHECK_DRC_DONE" not in log:
            raise RuntimeError("drt::check_drc of the %s database did not run (rc %s, %s)" % (tag, rc, self.work / (tag + ".drc.log")))
        a = re.findall(r"^OT_ANT_NETS (\d+)\s*$", log, re.M)
        return rpt.read_text(errors="replace"), int(a[-1]) if a else None


def hidden_metal(d):
    """why a digest's final database cannot be judged at all, else """""
    u = d.get("unserialised") or {}
    if u.get("n"):
        return ("the final database holds %d wires of the wrong kind for their net (special-wire shapes on nets not flagged special, or "
                "a regular wire on a special net; first %s): metal that neither the router nor its check sees" % (u["n"], (u.get("first") or [""])[0]))
    return ""


def exempt(marker, info, special):
    """the legacy exemption: a re-check artefact seen on router-clean, never-edited builds is an M1/M2 Metal Spacing marker at the
    stacked access of a clock or non-default-rule net.  Exempt only when the database's own attributes make a source net such a net
    (special: sigType CLOCK or a non-default rule), an instance source is on that net, AND the measured geometry (route_geom.measure,
    info) shows no violation: two sources apart by at least the layer's default spacing, or (one source) no gap in that net's own
    metal at the box narrower than it"""
    m = G.parse_marker(marker)
    if not m or m["type"] != "Metal Spacing" or m["layer"] not in ("M1", "M2"):
        return False
    if not any(k == "net" and n in special for k, n in m["srcs"]):
        return False
    if info is None:
        return False
    if any(k == "inst" for k, _ in m["srcs"]) and not info.get("inst_on_net"):
        return False
    if len(m["srcs"]) == 1:
        return info.get("notch_clear") is True
    gap = info.get("gap")
    return len(m["srcs"]) == 2 and gap is not None and gap > 0 and info.get("spacing") is not None and gap >= info["spacing"]


def iter0(s, odb, odb_sha, kit, once=False):
    """detailed_route -droute_end_iter 0 on the final database -> dict(markers, exempt ..., antenna, digest, image, top_layer)"""
    tops = []
    if kit and (Path(kit) / "config.mk").is_file():
        tops = re.findall(r"^[ \t]*(?:override[ \t]+)?(?:export[ \t]+)?MAX_ROUTING_LAYER[ \t]*[:+?]?=[ \t]*(M\d+)",
                          (Path(kit) / "config.mk").read_text(errors="replace"), re.M)[-1:]
    tops = list(dict.fromkeys(["auto"] + tops + ["M7", "M9"]))          # auto = the highest layer the database is routed on
    images = list(dict.fromkeys((s.image,) + ITER0_IMAGES))
    if once:                                    # report only: the sign-off image and the database's own top layer, one attempt
        images, tops = images[:1], tops[:1]
    after, rpt = s.work / "after.odb", s.work / "iter0.drc.rpt"
    last = ""
    s.fits("iter0", odb)
    try:
        for image, top in itertools.product(images, tops):
            after.unlink(missing_ok=True)
            rpt.unlink(missing_ok=True)
            (s.work / "iter0.tcl").write_text(ITER0_TCL.replace("@TOP@", top).replace("@AWK@", TOP_AWK))
            rc, log = s.run("iter0", [(odb, "/in/final.odb", True)],
                            ["-threads", str(min(8, os.cpu_count() or 8)), "-no_init", "-exit", "/w/iter0.tcl"], image=image,
                            size=os.path.getsize(odb), kind="iter0")
            if rc == 0 and "OT_ITER0_DONE" in log and rpt.is_file() and after.is_file():
                break
            last = "%s %s rc %s: %s" % (image, top, rc, " ".join(re.findall(r"^\[ERROR[^\n]*", log, re.M)[:2])[:200])
        else:
            raise RuntimeError("router iteration 0 did not run (%s)" % last)
        used = re.findall(r"^OT_TOP_LAYER (M\d+)\s*$", log, re.M)
        special = {G.plain(x) for x in (s.work / "ndr.txt").read_text().split()}
        found = list(PED.drc_markers(rpt.read_text(errors="replace")).elements())
        ask = sorted({m for m in found if exempt(m, dict(inst_on_net=True, notch_clear=True, gap=10 ** 9, spacing=0), special)})
        d = s.digest(odb, after, odb_sha, opens="always", tag="iter0_digest", metal=True, markers=ask)
        gaps = d.pop("gaps", None) or {}
        free = [m for m in found if exempt(m, gaps.get(m), special)]
        left = [m for m in found if not exempt(m, gaps.get(m), special)]
        a = re.findall(r"^OT_ANT_NETS (\d+)\s*$", log, re.M)
        return dict(markers=len(left), first=sorted(left)[:20], total=len(found), exempt=len(free),
                    exempt_nets=sorted({n for m in free for k, n in G.parse_marker(m)["srcs"] if k == "net"}),
                    measured=[dict(marker=m, **gaps[m]) for m in sorted(gaps)[:20]],
                    antenna=int(a[-1]) if a else None, digest=d, image=image, top_layer=used[-1] if used else top)
    finally:
        after.unlink(missing_ok=True)


def tool_sha():
    h = hashlib.sha256()
    for n in TOOL_FILES:
        h.update((HERE / n).read_bytes())
    return h.hexdigest()[:16]


def legacy_time(base, odb_sha, here=HERE):
    """when the database of this results base was routed, for the legacy cutover -> (epoch seconds or None, what dates it).
    The route log's own time counts only when its sha1 line names the checkpoint that is there: a pass that routed again can keep
    an older log beside its new database.  Otherwise the newest of 5_2_route.odb / 5_2_route.json (and that log) counts."""
    base, lg = Path(base), route_log(base)
    routed = base / "5_2_route.odb"
    if lg is not None:
        text = log_text(base)
        names = LOG_HASH.findall(text)[-1:] + RULE.PREHOOK_LINE.findall(text)[-1:]
        there = [routed] if routed.is_file() else candidates(base)
        if any(_hash(p, "sha1").startswith(h) for p in there for h in names):
            return lg.stat().st_mtime, "route log naming the checkpoint beside it"
    j = None if lg is None else lg.with_suffix(".json")
    ts = [p.stat().st_mtime for p in (routed, j) if p is not None and p.is_file()]
    late = None if lg is None or RULE.before_cutover(datetime.datetime.fromtimestamp(lg.stat().st_mtime, datetime.timezone.utc)) \
        else lg.stat().st_mtime
    if not ts:
        return late, "route log at / after the cutover" if late else "nothing dates the route"
    if odb_sha in RULE.legacy_index(here) and late is None:
        return None, "listed"                                     # the snapshot proves its age; a copy's file times do not
    return max(ts + ([late] if late else [])), "newest of 5_2_route.odb / 5_2_route.json"


def previous_legacy(base, kit, odb_sha, image, tool):
    """an earlier sign-off's iteration-0 result for the same database, requested image and binding code, with its report and log
    still intact -> (record path, binding) or None"""
    for p in record_paths(base, kit):
        try:
            b = json.loads(Path(p).read_text())["route"]["binding"]
            lg = b["legacy"]
            if (b["schema"], b["state"], b["odb_sha256"], lg["requested_image"], lg["tool"]) == (SCHEMA, RULE.LEGACY, odb_sha, image, tool) \
                    and isinstance(b["drc"], int) and evidence_count(os.path.dirname(p), lg["evidence"]) == lg["markers_total"]:
                return p, b
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
    return None


# ---- the binding -----------------------------------------------------------------------------------------------------
def _digest_summary(d):
    return {k: d.get(k) for k in ("seed_digest", "final_digest", "equal", "added_fillers", "rejected", "rejected_why", "difference",
                                  "halo", "opens", "seed_cached", "metal_only", "unserialised", "untapered")}


def bind(odb, base, kit, report_drc, report_source, out, image, docker="sudo docker", runner=run_logged, consumed_sha=None,
         report_antenna=None, drc_rpt=None, here=HERE, enforced=True):
    """-> the route binding record of the signed database `odb` (never raises; a failure is UNBOUND).  consumed_sha = the sha256
    the timing sessions started from: a database that changes during the sign-off is not bound.  enforced=False (before the
    cutover): one wall-time budget for the whole call (OT_ROUTE_BIND_BUDGET_S) and one attempt of the legacy router iteration.
    OT_ROUTE_BIND=off: nothing is evaluated, UNBOUND."""
    b = dict(schema=SCHEMA, state="UNBOUND", odb=str(odb), odb_sha256=None, seed=None, digest=None, added=None, markers=None,
             receipt=None, legacy=None, report_drc=report_drc, report_source=report_source, drc=None, source=None, reason=None,
             antenna=report_antenna, antenna_source=None, evidence=None, rechecked_state=None, need_gb=None, at=now())

    def unbound(why):
        b.update(state="UNBOUND", drc=None, reason="%s (%s)" % (UNBOUND, why))
        return b

    def done(state, drc, how, added=None):
        if sha256(odb) != b["odb_sha256"]:
            return unbound("the database changed during the sign-off")
        b.update(state=state, drc=drc, added=added, source="%s; %s" % (b["report_source"], how))
        return b
    old = None
    if threading.current_thread() is threading.main_thread():
        def stop(num, frame):
            raise KeyboardInterrupt("signal %d" % num)
        old = signal.signal(signal.SIGTERM, stop)
    deadline = None
    try:
        if os.environ.get("OT_ROUTE_BIND", "").strip().lower() == "off":
            try:
                b["odb_sha256"] = sha256(odb)
            except OSError:
                pass
            return unbound("off: OT_ROUTE_BIND=off")
        if not enforced:
            b["budget_s"] = float(os.environ.get("OT_ROUTE_BIND_BUDGET_S") or REPORT_BUDGET_S)
            deadline = time.monotonic() + b["budget_s"]
        odb, base = Path(odb), Path(base)
        b["odb_sha256"] = sha256(odb)
        if consumed_sha and consumed_sha != b["odb_sha256"]:
            return unbound("the database changed during the sign-off")
        seed, why = find_seed(base, kit)
        if seed:
            b["seed"] = {k: seed[k] for k in ("path", "sha256", "anchor")}
        seed_count = None if report_drc is None else max(report_drc, (seed or {}).get("receipt_drc") or 0)
        if seed and seed["sha256"] == b["odb_sha256"]:
            _evidence(b, out, base, seed_count, drc_rpt, "", seed["log"])
            return done("BOUND-IDENTICAL", seed_count, "signed DB is byte-identical to the router DB (%s)" % seed["anchor"])
        r = find_receipt(base, kit, b["odb_sha256"])
        if r:
            b["receipt"] = r
            drc = r["drc"] if report_drc is None else max(report_drc, r["drc"])
            if report_drc is None:
                b["report_source"] = "receipt"
            if r["rechecked"] or r["antenna"] is not None:
                b["antenna"], b["antenna_source"] = r["antenna"], "receipt %s" % r["path"]
            if r["rechecked"]:
                b["rechecked_state"] = "RECHECKED"
            if drc == r["drc"]:               # the receipt's evidence travels with this record, so it can be re-used again
                try:
                    Path(out).mkdir(parents=True, exist_ok=True)
                    for k in ("rpt", "log"):
                        src, dst = Path(r["dir"]) / r["evidence"][k], Path(out) / r["evidence"][k]
                        if src.resolve() != dst.resolve():
                            shutil.copyfile(src, dst)
                    b["evidence"] = r["evidence"]
                except OSError:
                    pass
            return done("BOUND-RECEIPT", drc, "receipt for these DB bytes: %s %s" % (r["kind"], r["path"]), r["added"])
        work = (Path(out) / "route_binding").resolve()
        s = Session(work, image, docker, runner, mem_cap_gb(), deadline)
        if seed:
            work.mkdir(parents=True, exist_ok=True)
            d = s.digest(seed["path"], odb, seed["sha256"])
            b["digest"] = _digest_summary(d)
            if hidden_metal(d):
                return unbound(hidden_metal(d))
            if d["equal"]:
                _evidence(b, out, base, seed_count, drc_rpt, "", seed["log"])
                return done("BOUND-GEOMETRY", seed_count, "route DB geometry == final DB (%d post-route filler instances; %s)"
                            % (d.get("added_fillers") or 0, seed["anchor"]), 0)
            o = d.get("opens")
            if not o or o.get("unresolved"):
                return unbound("open check of the edited database incomplete: %s" % (o and o.get("first")))
            a, _ = s.check_drc(seed["path"], "seed")
            c, ant = s.check_drc(odb, "final", antenna=True)
            new = PED.drc_markers(c) - PED.drc_markers(a)
            n = sum(new.values())
            entries = "".join(PED.raw_entries(c, new))
            (work / "added_markers.rpt").write_text(entries)
            b["markers"] = dict(file=str(work / "added_markers.rpt"), seed=sum(PED.drc_markers(a).values()),
                                final=sum(PED.drc_markers(c).values()), added=sorted(new.elements())[:50])
            b["antenna"], b["antenna_source"] = ant, "check_antennas on the final database"
            count = None if seed_count is None else seed_count + n + o["open"]
            b["rechecked_state"] = "RECHECKED"
            _evidence(b, out, base, count, drc_rpt, entries + "".join("violation type: open net\n\t%s\n" % x for x in o["first"][:o["open"]]),
                      seed["log"])
            return done("RECHECKED", count, "final DB differs from the router DB (%s): check_drc added %d markers, %d open nets"
                        % (",".join(sorted(d.get("difference") or {})), n, o["open"]), n)
        when, dated = legacy_time(base, b["odb_sha256"], here)
        basis = RULE.eligible(b["odb_sha256"], when, here)
        if not basis:
            return unbound("%s, no binding receipt; not in the legacy set" % why)
        iso = None if when is None else datetime.datetime.fromtimestamp(when, datetime.timezone.utc).isoformat(timespec="seconds")
        tool = tool_sha()
        prior = previous_legacy(base, kit, b["odb_sha256"], image, tool)
        if prior:
            p, old_b = prior
            Path(out).mkdir(parents=True, exist_ok=True)
            for k in ("rpt", "log"):
                src, dst = Path(p).parent / old_b["legacy"]["evidence"][k], Path(out) / old_b["legacy"]["evidence"][k]
                if src.resolve() != dst.resolve():
                    shutil.copyfile(src, dst)
            b["digest"], b["antenna"], b["antenna_source"] = old_b["digest"], old_b["antenna"], old_b["antenna_source"]
            b["legacy"] = dict(old_b["legacy"], basis=basis, route_log_utc=iso, dated_by=dated, reused_from=p)
            if report_drc is None:
                b["report_source"] = "router iteration 0"
            bad = old_b["legacy"]["bad"]
            return done(RULE.LEGACY, max(bad, report_drc or 0), "router iteration 0 of these bytes reused from %s: %d findings; %s"
                        % (p, bad, basis))
        work.mkdir(parents=True, exist_ok=True)
        r = iter0(s, odb, b["odb_sha256"], kit, once=not enforced)
        d = r["digest"]
        o = d.get("opens") or {}
        b["digest"] = _digest_summary(d)
        if hidden_metal(d):
            return unbound(hidden_metal(d))
        bad = r["markers"] + (o.get("open") or 0)
        b["legacy"] = dict(basis=basis, why_no_seed=why, image=r["image"], requested_image=image, tool=tool, top_layer=r["top_layer"],
                           markers_total=r["total"], markers_exempt=r["exempt"], exempt_nets=r["exempt_nets"], first=r["first"],
                           measured=r["measured"], open_nets=o.get("open"), bad=bad, route_log_utc=iso, dated_by=dated, evidence=None)
        b["antenna"], b["antenna_source"] = r["antenna"], "check_antennas on the final database (iteration 0 session)"
        if report_drc is None:
            b["report_source"] = "router iteration 0"
        count = max(bad, report_drc or 0)
        how = "detailed_route -droute_end_iter 0 on the final DB (%s, M2-%s): %d markers (%d clock/NDR M1/M2 exempt), %s open nets; %s" \
            % (r["image"], r["top_layer"], r["markers"], r["exempt"], o.get("open"), basis)
        if count == 0 and (not d["equal"] or o.get("unresolved") or o.get("open") is None):
            return unbound("router iteration 0 %s: no silent repair is accepted" % (
                "changed the geometry (%s)" % ",".join(sorted(d["difference"])) if not d["equal"] else "left the open check incomplete"))
        if d["equal"] and not o.get("unresolved") and o.get("open") is not None:
            try:
                Path(out).mkdir(parents=True, exist_ok=True)
                b["legacy"]["evidence"] = write_evidence(out, b["odb_sha256"], (work / "iter0.drc.rpt").read_text(errors="replace"),
                                                         work / "iter0.log")
            except OSError:
                pass
        return done(RULE.LEGACY, count, how, None)
    except Budget as exc:
        return unbound(str(exc))
    except Oom as exc:
        b["need_gb"] = exc.need
        return unbound(str(exc))
    except BaseException as exc:  # noqa: B036 - fail closed; a stop signal still ends the process below
        if isinstance(exc, (KeyboardInterrupt, SystemExit)):
            raise
        return unbound("re-check failed: %s: %s" % (type(exc).__name__, str(exc)[:300]))
    finally:
        if old is not None:
            signal.signal(signal.SIGTERM, old)


def _evidence(b, out, base, count, drc_rpt, extra, log):
    """put the report and router-log tail of a bound count into the sign-off output, so that the record can be re-used"""
    if not isinstance(count, int):
        return
    try:
        text = Path(drc_rpt).read_text(errors="replace") if drc_rpt else ""
        text += extra
        if n_markers(text) != count:
            return                    # the count does not come from this report: this record is not re-usable as a receipt
        Path(out).mkdir(parents=True, exist_ok=True)
        b["evidence"] = write_evidence(out, b["odb_sha256"], text, log)
    except (OSError, TypeError):
        b["evidence"] = None


def receipt_dir(base):
    """where a sign-off may leave a receipt beside the database: a writable ORFS results base, never an export or record copy"""
    base = Path(base).resolve()
    if route_log(base) is None or not os.access(base, os.W_OK) or re.search(r"signed-(export|1114|store)", str(base)):
        return None
    return base


def remember(base, b, out):
    """a sign-off leaves its verified binding beside the database (when that is a kit's results base) for a later re-sign without
    the route checkpoint; the record in `out` carries the same and is all an export gets"""
    d = receipt_dir(base)
    if d is None or b.get("state") not in VERIFIED or b.get("state") == "BOUND-RECEIPT" or not b.get("evidence"):
        return None
    try:
        ev = b["evidence"]
        for k in ("rpt", "log"):
            tmp = d / (ev[k] + ".tmp%d" % os.getpid())
            shutil.copyfile(Path(out) / ev[k], tmp)
            os.replace(tmp, d / ev[k])
        return add_receipt(d, dict(kind="signoff", odb_sha256=b["odb_sha256"], state=b["state"], rechecked_state=b.get("rechecked_state"),
                                   drc=b["drc"], added=b.get("added") or 0, antenna=b.get("antenna"), evidence=ev, tool="signoff.py",
                                   how=b.get("source")))
    except (OSError, ValueError):
        return None


def keep_routed(src_base, dst_base, kit=None):
    """before a tool replaces (or leaves behind) the router's database: put the anchored checkpoint of src_base into dst_base as
    ROUTED_COPY, so the sign-off can compare the edited result with it.  -> path, or None when src_base has no anchored checkpoint"""
    dst = Path(dst_base) / ROUTED_COPY
    seed, _ = find_seed(src_base, kit)
    if not seed:
        return None
    if dst.exists():
        return dst if sha256(dst) == seed["sha256"] else None
    shutil.copy2(seed["path"], dst)
    if "receipt" in seed["anchor"]:
        e = next(e for e in receipts(src_base) if e.get("kind") == "router" and e.get("odb_sha256") == seed["sha256"])
        for k in ("rpt", "log"):
            if not (Path(dst_base) / e["evidence"][k]).exists():
                shutil.copy2(Path(src_base) / e["evidence"][k], Path(dst_base) / e["evidence"][k])
        add_receipt(dst_base, dict(e, odb=dst.name))
    return dst


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("receipt")
    r.add_argument("--odb", required=True)
    r.add_argument("--drc-rpt", required=True)
    r.add_argument("--log", required=True)
    r.add_argument("--tool", required=True)
    s = sub.add_parser("status")
    s.add_argument("--base", required=True, help="results base that holds the signed database")
    s.add_argument("--kit")
    a = ap.parse_args(argv)
    if a.cmd == "receipt":
        print(router_receipt(a.odb, a.drc_rpt, a.tool, a.log))
        return 0
    seed, why = find_seed(a.base, a.kit)
    print(json.dumps(dict(seed=seed, why=why, hooks=post_route_hooks(a.base, a.kit))))
    return 0 if seed else 1


if __name__ == "__main__":
    sys.exit(main())
