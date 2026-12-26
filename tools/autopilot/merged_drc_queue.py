#!/usr/bin/env python3
"""Run the full merged-layout DRC on exported sign-off records that need it and publish the verdicts (OWNER 11-30).

Runs on the signed-export machine (it holds the routed databases).  A record needs a run when merged_drc_gate.mgd_needed() and
no row of the hub's lanes/MERGED-DRC.tsv names its ODB or record sha.

  merged_drc_queue.py list                      what is waiting
  merged_drc_queue.py run [--max N]             stage on the build host, run (ot-run), publish verdict rows
  merged_drc_queue.py publish --results DIR     publish verdict rows of record.json files already on the build host
  merged_drc_queue.py tool-files                the repo files the cron wrapper (merged_drc_cron.sh) must fetch

A FAIL also writes a mark-only KNOWN-DEFECT HOLD row to lanes/COUNT-DO-NOT-COUNT.tsv (nothing is deleted or overwritten).
UNVERIFIABLE / ERROR rows leave a new record pending (not counted).
"""
import argparse
import contextlib
import fcntl
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import threading
import time
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "fleet", HERE.parent / "die_plan"):
    sys.path.insert(0, str(p))
import merged_drc_gate as G  # noqa: E402


class _Lazy:
    """view_sources, imported on first use: a runner copy without it still runs, only without flags and exact picks"""

    def __getattr__(self, name):
        import view_sources
        return getattr(view_sources, name)


VS = _Lazy()
VIEW_REPO = os.environ.get("MDRC_VIEW_REPO", "/srv/opentallas-scratch2/git/OpenTallas.git")      # on HUB; '' = not asked
VIEW_REV = os.environ.get("MDRC_VIEW_REV", "main")
VIEW_STORE = os.environ.get("MDRC_VIEW_STORE", "~/coord/signed-store")                            # on HUB; '' = not asked

EXPORT = Path(os.environ.get("MDRC_EXPORT", "/home/ubuntu/signed-export-1114"))
HOST = os.environ.get("MDRC_HOST", "epyc7")
WORK = os.environ.get("MDRC_WORK", "/srv/opentallas-scratch3/claude/MERGED-DRC")
HUB = os.environ.get("MDRC_HUB", "intel2")
# TERMINATED-HOST-GUARD 12-14 (code review follow-up on PR #5): never ssh to a host the provider removed, whatever a
# stale `where` names.  tools/fleet/host_caps.TERMINATED_HOSTS is canonical; duplicated here the same way
# auto_export.py already does, since this runner copy does not ship tools/fleet to the build host.
TERMINATED_HOSTS = ("epyc1", "epyc2", "epyc3", "epyc4", "epyc5", "epyc6", "epyc11", "epyc12", "intel1")
# VIEWS-DRC 12-01: producer databases of bound views that are no signed export of their own (an unsigned child, or a view rebuilt after the
# child's export): <store>/<master>__<sha8>/6_final.odb, offered to merged_drc_record beside the exports (it still picks by pin / PG match)
CORE_STORE = Path(os.environ.get("MDRC_CORE_STORE", "/home/ubuntu/mdrc-core-store"))
STATE = Path(os.environ.get("MDRC_STATE", str(Path.home() / ".local/state/ot-merged-drc")))
# PIN-CUT-PLACES 12-26: the accepted pin cuts change several times a day; the hub's live table (lane S81-LINT) goes to the build host when it is here,
# else the copy of the repository
PIN_CUT_LIVE = Path(os.environ.get("MDRC_PIN_CUT_TABLE", str(Path.home() / "coord/lanes/evidence/S81-LINT/PIN-CUT-GAPS.tsv")))
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20"]
TOOLS = ("merged_drc_record.py", "mdrc_extract.py", "merged_gds_drc.py", "merged_gds_drc_pya.py", "abstract_exact.py",
         "abstract_detail.py", "kvpc_exact_m45.py", "merged_net_witness.py", "merged_net_witness_odb.py", "view_sources.py", "abstract_gapfill.py",
         "merged_landing_check.py", "PIN-CUT-GAPS.tsv", "stack13.lydrc", "stack13.lyt", "stack13.lef",
         "stack14.lydrc", "stack14.lyt", "stack14.lef")


# MDRC-CORES 12-07: localhost keeps tiny records only (OWNER 12-06), so routed databases and DEFs of exports, parents AND cores,
# live on the archive.  MDRC_ARCHIVE="user@host:/root" (+ MDRC_ARCHIVE_SSH extra ssh arguments) names the mirror of MDRC_EXPORT; a
# file that is not here is streamed from there to the build host.  Unset: only local files, as before.
ARCHIVE = os.environ.get("MDRC_ARCHIVE", "")
ARCHIVE_SSH = shlex.split(os.environ.get("MDRC_ARCHIVE_SSH", ""))
_ARCHIVED = []


def archive_cmd(cmd):
    return SSH + ARCHIVE_SSH + [ARCHIVE.partition(":")[0], cmd]


def archived():
    """relative paths of the run inputs the archive holds (asked once per run; unreachable = none)"""
    if not _ARCHIVED:
        got = set()
        if ARCHIVE:
            cmd = ("cd %s && find . -mindepth 2 -maxdepth 4 -type f \\( -name 6_final.odb -o -name 6_final.odb.zst -o -name 6_final.def -o -name 6_final.def.zst "
                   "-o -name signoff.json \\) -printf '%%P\\n'" % shlex.quote(ARCHIVE.partition(":")[2]))
            try:
                got = set(subprocess.run(archive_cmd(cmd), capture_output=True, text=True, timeout=900, check=True).stdout.split("\n"))
            except (subprocess.SubprocessError, OSError) as e:
                print("MDRC archive not listed: %s" % type(e).__name__, flush=True)
        _ARCHIVED.append(got)
    return _ARCHIVED[0]


def archive_rel(d, f):
    """the archive path of <export dir>/<f>, or None.  DB-ZST 12-24: a database stored only as 6_final.odb.zst answers for 6_final.odb with the .zst path
    (_push sends its bytes as they are; the build host unpacks them to 6_final.odb).  The plain file wins when both are there."""
    rel = os.path.relpath(os.path.join(d, f), str(EXPORT))
    if not ARCHIVE or rel.startswith(".."):
        return None
    if rel in archived():
        return rel
    return rel + ".zst" if f == "6_final.odb" and rel + ".zst" in archived() else None


def present(d, f, u=None):
    return os.path.isfile(os.path.join(d, f)) or archive_rel(d, f) is not None or (u is not None and live_rel(u, f) is not None)


def sh(host, cmd, stdin=None, timeout=900):
    return subprocess.run(SSH + [host, cmd], input=stdin, capture_output=True, text=True, timeout=timeout, check=True).stdout


# BUG-2 12-14: MDRC_EXPORT (signed-export-1114) had its ODB/DEF swept to reclaim disk -- only 3 real 6_final.odb files
# remained across the whole 2554-row INDEX.tsv -- so a unit whose export dir (or ARCHIVE mirror) lost its database was
# silently skipped (has_def()/present() both false).  Its own routed database still lives on its ORIGINAL build host, at
# the live ORFS results path <kit>/run/results/asap7/dp_<element>/base/ (<kit> is the directory one level above its
# "signoff*" dir, e.g. "<lane>/gen/<element>").  `where` ("host:signoff_dir", built in exports() from the INDEX.tsv `src`
# field) already names that host and kit, so no extra bookkeeping is needed to find it.
_LIVE = {}


def live_base(u):
    """-> (host, live base dir) of the unit's own routed database on its original build host, or None when `where` is
    not a usable host:signoff-dir pair (export without a host dir, a terminated host, or a signoff dir that is not
    literally "signoff*").  A terminated host is refused here, before any caller can reach sh()/ssh for it."""
    host, sep, path = (u.get("where") or "").partition(":")
    path = path.rstrip("/")
    if not sep or not host or not path or host in TERMINATED_HOSTS or not os.path.basename(path).startswith("signoff"):
        return None
    return host, "%s/run/results/asap7/dp_%s/base" % (os.path.dirname(path), u["element"])


def live_listing(host, d):
    """file names present in host:d (asked once per directory, lazily if live_prefetch() did not already cover it;
    unreachable host or missing dir = none)"""
    key = (host, d)
    if key not in _LIVE:
        try:
            _LIVE[key] = set(sh(host, "ls -A %s 2>/dev/null" % shlex.quote(d)).split())
        except (subprocess.SubprocessError, OSError) as e:
            print("MDRC live build host not listed for %s:%s: %s" % (host, d, type(e).__name__), flush=True)
            _LIVE[key] = set()
    return _LIVE[key]


def live_prefetch(units):
    """SCALE 12-14 (code review follow-up on PR #5): pending()/core_exports()/exact_offer() between them call
    live_rel() for nearly every indexed unit (2551 of 2554 12-14) -- one `ls` per unit is hundreds of serial ssh
    round trips a cron pass.  archived() avoids this for the ARCHIVE mirror with a single `find` over its one shared
    root; a live base has no shared root (each unit's kit lives under its own lane), so this groups by HOST instead
    and lists every directory that host still needs in ONE ssh round trip (a small server-side loop, one `ls` per
    directory but zero extra ssh connects).  Call once with the full units list before any of them scan for real;
    live_listing() still answers correctly, just one ssh call at a time, for anything this did not cover."""
    need = {}
    for u in units:
        loc = live_base(u)
        if loc and loc not in _LIVE:
            need.setdefault(loc[0], set()).add(loc[1])
    for host, dirs in need.items():
        dirs = sorted(d for d in dirs if (host, d) not in _LIVE)
        if not dirs:
            continue
        script = "; ".join("printf 'MDRC-DIR\\t%s\\n'; ls -A -- %s 2>/dev/null; printf 'MDRC-END\\n'" % (shlex.quote(d), shlex.quote(d))
                            for d in dirs)
        try:
            out = sh(host, script)
        except (subprocess.SubprocessError, OSError) as e:
            print("MDRC live build host not listed for %s (%d dirs): %s" % (host, len(dirs), type(e).__name__), flush=True)
            out = ""
        cur = None
        for line in out.split("\n"):
            if line.startswith("MDRC-DIR\t"):
                cur = line[len("MDRC-DIR\t"):]
                _LIVE[(host, cur)] = set()
            elif line == "MDRC-END":
                cur = None
            elif cur is not None and line:
                _LIVE[(host, cur)].add(line)
        for d in dirs:                           # a host that failed, or died mid-script, still gets a definite answer
            _LIVE.setdefault((host, d), set())


def live_rel(u, f):
    """-> (host, path) of <f> on the unit's own live build host when it is there, else None"""
    loc = live_base(u)
    if not loc:
        return None
    host, d = loc
    return (host, d + "/" + f) if f in live_listing(host, d) else None


def exports(export=EXPORT):
    """-> exported units of INDEX.tsv with their sign-off record"""
    out = []
    lines = (Path(export) / "INDEX.tsv").read_text().splitlines()
    head = lines[0].split("\t")
    for line in lines[1:]:
        row = dict(zip(head, line.split("\t")))
        d = Path(os.path.dirname(row.get("rtx_db") or "/nonexistent/x"))
        try:
            raw = (d / "signoff.json").read_bytes()
            rec = json.loads(raw)
        except (OSError, ValueError):
            # a STREAMED unit (ARCHIVED-STREAM, empty rtx_db, no local copy): the dir is <EXPORT>/<die>/<unit>, its signoff.json is read on the archive
            parts = (row.get("db") or "").split("/")
            if row.get("status") != "ARCHIVED-STREAM" or not ARCHIVE or len(parts) < 3:
                continue
            d = Path(export) / parts[-3] / parts[-2]
            rel = os.path.relpath(str(d / "signoff.json"), str(export))
            try:
                if rel not in archived():
                    continue
                raw = subprocess.run(archive_cmd("cat %s/%s" % (shlex.quote(ARCHIVE.partition(":")[2]), shlex.quote(rel))), capture_output=True, timeout=300, check=True).stdout
                rec = json.loads(raw)
            except (OSError, ValueError, subprocess.SubprocessError):
                continue
        m = re.search(r"(?:^|\s)([\w.-]+):(/\S+?)(?:signoff\.json)?(?:\s|$)", row.get("src") or "")
        out.append(dict(die=row["die"], element=row["element"], odb_sha=row["sha256"], record=row.get("record") or "",
                        signoff_sha=hashlib.sha256(raw).hexdigest(),     # older index rows leave record empty
                        dir=str(d), where="%s:%s" % (m.group(1), os.path.dirname(m.group(2) + "signoff.json")) if m else "-",
                        signoff=rec))
    return out


RETRYABLE = ("UNVERIFIABLE", "ERROR")


def retry_ready(u, rows, units):
    """COREGDS-R2: a record whose only rows are UNVERIFIABLE/ERROR is retried once a core candidate exists for a master the row
    named missing (the core store / exports gained it); a record with no row at all is always ready."""
    mine = [r for r in rows if r[0] == u["odb_sha"] or (u["record"] and r[1] == u["record"])]
    if not mine:
        return True
    named = set()
    for r in mine:
        mm = re.search(r"no matching core layout for ([^:]+):", r[6] if len(r) > 6 else "")
        if mm:
            named |= {x.strip() for x in mm.group(1).split(",") if x.strip()}
        elif r[5] == "ERROR":
            return False                      # an ERROR is retried by hand (cause unknown), not by the loop
    if not named:
        return False
    cands = sorted(core_exports(units, set(G.mgd_hard_macros(u["signoff"])) | named))
    try:
        tried = json.loads((STATE / ("tried-" + u["odb_sha"][:16])).read_text())
    except (OSError, ValueError):
        tried = None
    if tried is None:
        return any(c.rsplit("__", 1)[0] in named for c in cands)
    return cands != tried                          # the candidate set changed since the last attempt


def wanted_masters(u):
    """the record's hard macros plus every master an earlier row named missing (logic macros nested inside a core)"""
    return set(G.mgd_hard_macros(u["signoff"])) | set(u.get("nested") or ())


def named_missing(rows):
    out = set()
    for r in rows:
        mm = re.search(r"no matching core layout for ([^:]+):", r[6] if len(r) > 6 else "")
        if mm:
            out |= {x.strip() for x in mm.group(1).split(",") if x.strip()}
    return out


def note_tried(u, units):
    """remember which core candidates the last run saw, so an unchanged set is not re-run every cycle"""
    STATE.mkdir(parents=True, exist_ok=True)
    (STATE / ("tried-" + u["odb_sha"][:16])).write_text(json.dumps(sorted(core_exports(units, wanted_masters(u)))))


def tried_unchanged(u, units):
    try:
        tried = json.loads((STATE / ("tried-" + u["odb_sha"][:16])).read_text())
    except (OSError, ValueError):
        return False
    return tried == sorted(core_exports(units, wanted_masters(u)))


def held(u, text):
    """True when lanes/COUNT-DO-NOT-COUNT.tsv holds this unit's database as a known defect (by sign-off directory, or by its ODB sha beside the
    design name): its merged DRC can never make it count.  Pending-check holds are not known defects and stay queued."""
    for line in text.splitlines():
        f = line.split("\t")
        if len(f) < 3 or f[1] != "HOLD" or not f[2].startswith("KNOWN-DEFECT") or f[2].startswith(G.LOGIC_EMPTY_HOLD):
            continue                          # a logic-empty hold is missing evidence: only a new run can end it
        if u["where"] != "-" and (u["where"].rstrip("/") + "/").startswith(f[0].rstrip("/") + "/"):
            return True
        if u["odb_sha"][:8] in f[2] and u["element"] in line:
            return True
    return False


def hub_holds():
    return sh(HUB, "cat ~/coord/lanes/COUNT-DO-NOT-COUNT.tsv 2>/dev/null || true")


def held(u, text):
    """True when lanes/COUNT-DO-NOT-COUNT.tsv holds this unit's database as a known defect (by sign-off directory, or by its ODB sha beside the
    design name): its merged DRC can never make it count.  Pending-check holds are not known defects and stay queued."""
    for line in text.splitlines():
        f = line.split("\t")
        if len(f) < 3 or f[1] != "HOLD" or not f[2].startswith("KNOWN-DEFECT") or f[2].startswith(G.LOGIC_EMPTY_HOLD):
            continue                          # a logic-empty hold is missing evidence: only a new run can end it
        if u["where"] != "-" and (u["where"].rstrip("/") + "/").startswith(f[0].rstrip("/") + "/"):
            return True
        if u["odb_sha"][:8] in f[2] and u["element"] in line:
            return True
    return False


def hub_holds():
    return sh(HUB, "cat ~/coord/lanes/COUNT-DO-NOT-COUNT.tsv 2>/dev/null || true")


def has_def(d, u=None):
    return not os.path.isdir(d) or any(present(d, f, u) for f in ("6_final.def.zst", "6_final.def"))


def reopened(text):
    """record id prefixes under a logic-empty hold: their old unmarked PASS rows decide nothing for the queue"""
    return {k for line in text.splitlines() for f in [line.split("\t")] if len(f) > 2 and f[1] == "HOLD" and f[2].startswith(G.LOGIC_EMPTY_HOLD)
            for k in re.findall(r"\brecord ([0-9a-f]{12,64})\b", f[2])}


def pending(units, rows, since=G.SINCE, reopen=frozenset(), allow=None, ruled=None):
    """units that need a merged DRC and have no verdict row yet; one per ODB.  A WAIVED row is a verdict only when it is in force (COORD-allowlisted, record-pinned, the latest of its
    database: merged_drc_gate.waived_in_force); any other WAIVED row decides nothing, so the database is still measured and a later FAIL can end a waiver.  allow = the parsed allowlist"""
    inforce = {id(f) for f in G.waived_in_force(rows, allow or {}, None, ruled)}      # ruled=None skips the closed-list test (callers without the hub file)
    rows = [r for r in rows if r[5] != G.WAIVED or id(r) in inforce]
    have = {x for r in rows if r[5] not in RETRYABLE for x in (r[0], r[1]) if x}
    out, seen = [], set()
    for u in units:
        again = bool(u["record"]) and any(u["record"].startswith(k) for k in reopen)
        known = have if not again else {x for r in rows if r[5] not in RETRYABLE and not (
            r[5] == "PASS" and G.FILLED_MARK not in "\t".join(r[6:])) for x in (r[0], r[1]) if x}
        if not G.mgd_needed(u["signoff"], since) or u["odb_sha"] in known or (u["record"] and u["record"] in known):
            continue
        if again and tried_unchanged(u, units):
            continue
        if not retry_ready(u, [r for r in rows if not (again and r[5] == "PASS" and G.FILLED_MARK not in "\t".join(r[6:]))], units):
            continue
        if u.get("dir") and not has_def(u["dir"], u) and not present(u["dir"], "6_final.odb", u):
            # FLEET-HEALTH 12-05: five exports without a DEF were re-submitted every run, died NOT-RUN "missing input 6_final.def" and wrote no row
            print("MDRC not queued, export has no 6_final.def[.zst]: %s %s %s" % (u["die"], u["element"], u["dir"]), file=sys.stderr)
            continue
        if u["odb_sha"] not in seen:
            u["nested"] = sorted(named_missing([r for r in rows if r[0] == u["odb_sha"]]))
            seen.add(u["odb_sha"])
            out.append(u)
    return out


def name_of(u):
    return "%s__%s__%s" % (u["die"], u["element"], u["odb_sha"][:8])


def core_exports(units, masters, store=None):
    """every exported or stored build of the named masters (candidates; merged_drc_record picks by pin match)"""
    out = {}
    store = Path(store or CORE_STORE)
    for d in sorted(store.glob("*__*")) if store.is_dir() else ():
        if d.name.rsplit("__", 1)[0] in masters and (d / "6_final.odb").is_file():
            out[d.name] = str(d)
    for u in units:
        base = re.split(r"__(?:ax|vec)", u["element"])[0]
        key = "%s__%s" % (base, u["odb_sha"][:8])
        local = os.path.isfile(os.path.join(u["dir"], "6_final.odb"))
        if base in masters and (local or (key not in out and present(u["dir"], "6_final.odb", u))):
            out[key] = u["dir"]
    return out


def tool_src(name):
    if name == "PIN-CUT-GAPS.tsv" and PIN_CUT_LIVE.is_file():
        return PIN_CUT_LIVE
    if (HERE / name).is_file():
        return HERE / name
    if name.startswith("stack1"):
        return HERE.parents[1] / "physical" / "common_flow" / name.split(".")[0] / name
    return HERE.parent / "die_plan" / name


def tool_files():
    """repo-relative (under tools/) files of one runner copy: the queue, its gate and every tool run_one ships"""
    return ["autopilot/merged_drc_queue.py", "autopilot/merged_drc_gate.py", "fleet/ot-fleet-hold"] + [
        "../physical/common_flow/%s/%s" % (t.split(".")[0], t) if t.startswith("stack1") else "die_plan/" + t for t in TOOLS]


_BULK = threading.Lock()


@contextlib.contextmanager
def bulk_copy():
    """FLEET-HEALTH 12-05: one large ODB copy at a time from this machine (threads and overlapping cron runs): 15-17 concurrent copies filled
    epyc13's write queue until container starts took minutes"""
    path = os.environ.get("OT_BULK_COPY_LOCK", os.path.join(os.path.expanduser("~"), ".local", "state", "ot-bulk-copy.lock"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with _BULK, open(path, "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def push(src_dir, dst, u=None):
    with bulk_copy():
        _push(src_dir, dst, u)


def _push(src_dir, dst, u=None):
    sh(HOST, "mkdir -p %s" % shlex.quote(dst))
    for f in ("6_final.odb", "6_final.def.zst", "6_final.def", "signoff.json"):
        p = os.path.join(src_dir, f)
        local = os.path.isfile(p)
        rel = None if local else archive_rel(src_dir, f)
        live = None if (local or rel) else (live_rel(u, f) if u else None)      # BUG-2 12-14: unit's own build host
        if local or rel or live:
            q = shlex.quote(dst + "/" + f)
            if subprocess.run(SSH + [HOST, "test -s " + q]).returncode == 0:
                continue
            if local:
                a = None
                z = subprocess.Popen(["nice", "zstd", "-1", "-q", "-c", p], stdout=subprocess.PIPE)
            else:
                if rel:
                    path = shlex.quote(ARCHIVE.partition(":")[2] + "/" + rel)
                    cat, where = archive_cmd("cat " + path), "archive:" + rel
                else:
                    live_host, live_path = live
                    cat, where = SSH + [live_host, "cat %s" % shlex.quote(live_path)], "%s:%s" % (live_host, live_path)
                a = subprocess.Popen(cat, stdout=subprocess.PIPE)
                if rel and rel.endswith(".zst") and not f.endswith(".zst"):
                    z = None                      # stored compressed: the archive's own frame goes to the build host, which unpacks it to <f>
                else:
                    z = subprocess.Popen(["nice", "zstd", "-1", "-q", "-c"], stdin=a.stdout, stdout=subprocess.PIPE)
                    a.stdout.close()
            # FLEET-R3 12-03: records that share a core push the same file at once; one temporary name per push, renamed into
            # place (cbn_q00: the second `mv core/.../6_final.odb.tmp` found nothing and the record's run died)
            t = shlex.quote(dst + "/" + f + ".tmp." + uuid.uuid4().hex)
            subprocess.run(SSH + [HOST, "zstd -d -q -f -o %s && mv -f %s %s || { rm -f %s; exit 1; }" % (t, t, q, t)],
                           stdin=(z or a).stdout, check=True, timeout=3600)
            if z is not None and z.wait():
                raise RuntimeError("zstd failed on %s" % p)
            if a is not None and a.wait():
                sh(HOST, "rm -f " + q)
                raise RuntimeError("read failed: %s" % where)


_REGISTRY = {}


def view_registry(masters, units):
    """view_sources entries of `masters`: the view directories of the hub repository and signed-record store (scanned there)
    plus MDRC_VIEW_SOURCES files; child sign-off records resolved to database sha256 through the signed-export index"""
    want = sorted(set(masters))
    todo = [m for m in want if m not in _REGISTRY]
    if todo:
        found = []
        if VIEW_REPO:
            cmd = "python3 -I - scan --git %s --rev %s --masters %s" % (shlex.quote(VIEW_REPO), shlex.quote(VIEW_REV),
                                                                         shlex.quote(",".join(todo)))
            if VIEW_STORE:
                cmd += " --store %s" % shlex.quote(VIEW_STORE)
            found = json.loads(sh(HUB, cmd, tool_src("view_sources.py").read_text()))["entries"]
        for extra in filter(None, os.environ.get("MDRC_VIEW_SOURCES", "").split(":")):
            found += [e for e in VS.load(extra) if e["master"] in todo]
        record_odb = {u["signoff_sha"]: u["odb_sha"] for u in units if u.get("signoff_sha")}
        record_odb.update((u["record"], u["odb_sha"]) for u in units if u.get("record"))
        VS.resolve_index(found, record_odb)
        for m in todo:
            _REGISTRY[m] = [e for e in found if e["master"] == m]
    return [e for m in want for e in _REGISTRY[m]]


def file_sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def store_shas(store=None):
    """-> {sha256 of a stored 6_final.odb: its directory}; hashes are kept in STATE by path, size and mtime"""
    store = Path(store or CORE_STORE)
    cache = STATE / "store-sha.json"
    try:
        known = json.loads(cache.read_text())
    except (OSError, ValueError):
        known = {}
    out, new = {}, False
    for d in sorted(store.glob("*__*")) if store.is_dir() else ():
        odb = d / "6_final.odb"
        if not odb.is_file():
            continue
        st = odb.stat()
        key = "%s:%d:%d" % (odb, st.st_size, st.st_mtime_ns)
        if key not in known:
            known[key], new = file_sha(odb), True
        out[known[key]] = str(d)
    if new:
        try:
            STATE.mkdir(parents=True, exist_ok=True)
            cache.write_text(json.dumps(known))
        except OSError:
            pass
    return out


def exact_offer(u, units, store=None):
    """what the run is given beside the usual builds, so a view that names its database can take it: -> (view registry,
    {<master>__<sha256>: directory} of the databases the views can name that are exported or stored here).  Any failure
    offers nothing: the run then is exactly the usual one, flagged unknown"""
    try:
        macros = G.mgd_hard_macros(u["signoff"])
        reg = view_registry(macros, units)
        libs = VS.parent_libs(u["signoff"])
        wanted = {m: VS.possible(m, reg, libs.get(m)) for m in macros}
        held_at = {x["odb_sha"]: x["dir"] for x in units if present(x["dir"], "6_final.odb", x)}
        if any(wanted.values()):
            held_at.update(store_shas(store))
        return reg, {"%s__%s" % (m, d): held_at[d] for m, ds in wanted.items() for d in ds if d in held_at}
    except Exception as e:  # noqa: BLE001 - never a gate
        print("MDRC exact builds not offered for %s: %s: %s" % (u.get("element"), type(e).__name__, e), flush=True)
        return [], {}


def exact_mark(record):
    """ledger column 10, informative only: exact=<true|false|unknown>;<master>=<database the view names>:<database judged>"""
    static = record.get("static") or {}
    if not static:
        return "exact=unknown"
    mark = "exact=%s;%s" % (record.get("exact") or "unknown", ";".join(
        "%s=%s:%s" % (m, s.get("view_src_odb_sha256") or "-", s.get("core_odb_sha256") or s.get("judged_odb_sha256") or "-") for m, s in sorted(static.items())))
    if record.get("exact_reason"):
        mark += ";reason=" + re.sub(r"\s+", " ", str(record["exact_reason"]))[:300]
    return mark


NO_HARD_MACRO_MARK = "macro list read from DEF sha256 "


def pass_core_defect(record):
    """MDRC-CORE 12-24 (COORD): a PASS row must say WHICH cores it judged.  -> "" when it does, else the reason it may not be written as a PASS:
      every master of record["static"] carries a JUDGED database sha (core_odb_sha256 / judged_odb_sha256), and there is at least one master; or
      NO master at all AND the record says so from the parent DEF: mgd.parent_def_sha256 (64 hex) and the 'no macro instances' statement in why.
    Anything else (no cores and no DEF proof, a core named without a sha) would read as "no macros" or "unknown core" later: the writer refuses it."""
    static = record.get("static") or {}
    hexs = lambda v: bool(re.fullmatch(r"[0-9a-f]{64}", str(v or "")))
    if static:
        bare = sorted(m for m, s in static.items() if not hexs((s or {}).get("core_odb_sha256") or (s or {}).get("judged_odb_sha256")))
        return ("core(s) judged without a database sha: " + ", ".join(bare[:6])) if bare else ""
    if hexs((record.get("mgd") or {}).get("parent_def_sha256")) and "no macro instances" in str(record.get("why") or ""):
        return ""
    return "the row names no core and no 'no hard macro' proof from the parent DEF sha"


PIN_CUT_MARK = "PIN-CUTS "


def pin_cut_mark(res):
    """-> the state of the accepted pin cuts for the ledger row: a run that could not look never reads like one that found nothing"""
    if not isinstance(res, dict) or "counts" not in res:
        return PIN_CUT_MARK + "NOT LOOKED AT: this run has no pin cut lookup"
    n, warn, nested = res["counts"], res.get("warnings") or [], res.get("nested_not_looked_at") or []
    seen = {r["core"]: 0 for r in res.get("other_versions") or []}       # by name: a parent further out reads here that its inner core was looked at (0 = no accepted cut in this version)
    for p in res.get("places") or []:
        seen[p["core"]] = seen.get(p["core"], 0) + (p["status"] == "place clean")
    names = ": " + ", ".join("%s %d" % x for x in sorted(seen.items())) if seen else ""
    part = ["%d places clean" % n["place clean"] + names] if n["place clean"] else []
    if n["marker here"]:
        part.insert(0, "MARKER at %d places" % n["marker here"])
    if warn:
        part.append("NOT LOOKED AT: " + re.sub(r"\s+", " ", warn[0])[:200] + (" (+%d more)" % (len(warn) - 1) if len(warn) > 1 else ""))
    if nested:
        part.append("NOT LOOKED AT inside another core: " + ", ".join((res.get("nested_why") or nested)[:6]))
    if not part:
        part = ["none listed for these cores" + names]
    if res.get("nested_by_parent"):
        part.append("in the direct parent: " + ", ".join(res["nested_by_parent"]))
    return PIN_CUT_MARK + "; ".join(part) + " [table %s]" % str(res.get("table_sha256") or "missing")[:12]


# COORD 12-26, for rows written from this change on: a marker at an accepted pin cut blocks (FAIL); pin cuts that were NOT looked at make the row wait, neither PASS nor FAIL.
# No reader knows this verdict word, so none of them decides on it (an older row of the database keeps its say), the run's scratch is kept (ot_mdrc_retire) and
# `merged_gds_drc.py pin-cuts` can finish the check on it.  A FAIL for any other reason stays a FAIL.
PIN_CUT_WAIT = "PIN-CUT-WAIT"


def pin_cut_verdict(verdict, why, res):
    n = (res or {}).get("counts") or {}
    if n.get("marker here"):
        return "FAIL" if verdict == "PASS" else verdict
    looked = bool(n) and not res.get("warnings") and not res.get("nested_not_looked_at") and res.get("table_sha256")
    return PIN_CUT_WAIT if not looked and (verdict == "PASS" or verdict == "FAIL" and G.deck_only(why)) else verdict


def later_pin_cuts(record, later):
    """the record with the result of a later `merged_gds_drc.py pin-cuts` on the same run (same parent DEF sha).  A marker that the run itself found stays"""
    mgd = record.get("mgd") or {}
    old = mgd.get("pin_cut_places") or {}
    if not isinstance(later, dict) or "counts" not in later or not later.get("parent_def_sha256") or later["parent_def_sha256"] != mgd.get("parent_def_sha256") \
            or (old.get("counts") or {}).get("marker here"):
        return record
    return dict(record, mgd=dict(mgd, pin_cut_places=later))


def settle_nested(record, rows):
    """COORD 12-26: a listed core INSIDE another core does not hold the outer parent back when the merged DRC of its direct parent looked at the places by name, and that row
    belongs to exactly the database used here (full sha).  No row, another sha, a marker or a direct parent that is itself waiting: the outer row waits and names it"""
    places = (record.get("mgd") or {}).get("pin_cut_places")
    if not isinstance(places, dict) or not places.get("nested_not_looked_at"):
        return record
    parents, ok, open_, why = {r["core"]: r.get("direct_parents") for r in places.get("nested") or []}, [], [], []
    for core in places["nested_not_looked_at"]:
        bad = [] if parents.get(core) else ["direct parent not known"]
        good = []
        for p in parents.get(core) or ():
            sha = str(p.get("core_db_sha256") or "")
            name = "%s in %s@%s" % (core, p["core"], sha[:12] or "unknown")
            last = next((f for f in reversed(rows) if len(sha) == 64 and f[0] == sha and f[5] in ("PASS", "FAIL", "LANDING-FAIL", PIN_CUT_WAIT)), None)
            if last is None:
                bad.append(name + " has no merged DRC row")
            elif core not in (G.pin_cut_cores(last[6]) or ()):
                bad.append(name + ": its row does not say that these places are clean")
            else:
                good.append(name)
        if bad:
            open_.append(core)
            why += [b if b.startswith(core) else core + ": " + b for b in bad]
        else:
            ok += good
    return dict(record, mgd=dict(record["mgd"], pin_cut_places=dict(places, nested_not_looked_at=open_, nested_why=why, nested_by_parent=ok)))


def row_of(u, record, date):
    verdict = record.get("verdict")
    verdict = {"NA": "PASS", "STATIC": "ERROR"}.get(verdict, verdict)
    detail = re.sub(r"\s+", " ", str(record.get("why") or ""))[:500]
    if verdict == "PASS":
        defect = pass_core_defect(record)
        if defect:      # never a PASS (an ERROR row decides nothing; the old reader sees a run that must be redone with the cores named)
            verdict, detail = "ERROR", "PASS REFUSED (" + defect + "): " + detail
        elif not (record.get("static") or {}):
            detail = (detail + " " if detail else "") + NO_HARD_MACRO_MARK + str(record["mgd"]["parent_def_sha256"])
    mgd = record.get("mgd") or {}
    if verdict == "PASS" and mgd.get("nested_logic_checked") and not mgd.get("nested_logic_empty"):
        detail = (detail + " " if detail else "") + G.FILLED_MARK
    if mgd and record.get("static") and verdict in ("PASS", "FAIL"):      # hard cores were judged: say what became of their accepted pin cuts
        verdict = pin_cut_verdict(verdict, detail, mgd.get("pin_cut_places"))
        detail = (detail + " " if detail else "") + pin_cut_mark(mgd.get("pin_cut_places"))
    tool = str(mgd.get("tool_sha256") or "")[:12]       # which merged_gds_drc.py judged it
    return [u["odb_sha"], u["record"], u["where"], u["die"], u["element"], verdict, detail, date, tool, exact_mark(record)]


def dnc_line(u, record, date):
    row = row_of(u, record, date)
    if row[5] not in ("FAIL", "LANDING-FAIL"):
        return None
    where = u["where"] if u["where"] != "-" else "INDEX:%s/%s" % (u["die"], u["element"])
    if record.get("verdict") not in ("FAIL", "LANDING-FAIL"):       # a PASS turned by a marker at an accepted pin cut
        record = dict(record, verdict="FAIL", why=row[6])
    what = ("full merged-layout DRC of its own DEF FAILS" if record.get("verdict") == "FAIL" else       # DECK-MARK 12-15: deck not called FAIL
            "landing check of its own DEF finds a short / open macro pin (merged deck %s)" % (record.get("deck") or "not run"))
    why = ("KNOWN-DEFECT[C-MERGED-DRC]: %s: %s (%s; route DRC only saw the macro "
           "abstracts); MERGED-DRC %s" % (u["element"], what, re.sub(r"\s+", " ", str(record.get("why")))[:300], date))
    return "\t".join([where.rstrip("/") + "/", "HOLD", why, date])


HUB_PY = r'''
import os, sys, json, subprocess
a = json.load(sys.stdin)
c = os.path.expanduser("~/coord")
def add(rel, lines, header):
    p = os.path.join(c, rel)
    old = open(p).read() if os.path.exists(p) else header
    new = [l for l in lines if l not in old.splitlines()]
    if new:
        with open(p, "a") as f:
            f.write(("" if os.path.exists(p) else header) + "".join(l + "\n" for l in new))
    return len(new)
files = ["lanes/MERGED-DRC.tsv"]
n = add(files[0], a["rows"], "# odb_sha\trecord_sha\thost:signoff_dir\tdie\telement\tverdict\tdetail\tdate\n")
if a["dnc"]:
    files.append("lanes/COUNT-DO-NOT-COUNT.tsv"); add(files[1], a["dnc"], "")
print("added", n, len(a["dnc"]))
if n or a["dnc"]:
    print(subprocess.run([os.path.join(c, "bin/coord-commit.sh"), "MERGED-DRC verdicts: %d rows, %d holds" % (n, len(a["dnc"]))] + files,
                         capture_output=True, text=True).stdout.strip().splitlines()[-1])
'''


def current_deck(record):
    """a PASS counts only when the deck that judged it is the current one (REVIEW R23: decks pinned in long runs and private
    tool copies published M3-M7 passes after the rules had been extended)"""
    mgd = record.get("mgd") or {}
    if record.get("verdict") != "PASS" or not mgd:
        return True
    sys.path.append(str(tool_src("merged_gds_drc.py").parent))
    import merged_gds_drc as M
    return mgd.get("deck_sha256") in M.DECK_PINS


def publish(results):
    """results = [(unit, record)]"""
    for u, r in results:
        if not current_deck(r):
            print("MDRC NOT published, PASS from a superseded deck: %s %s" % (u["die"], u["element"]), flush=True)
    results = [(u, r) for u, r in results if current_deck(r)]
    if not results:
        return "nothing to publish"
    if any(((r.get("mgd") or {}).get("pin_cut_places") or {}).get("nested_not_looked_at") for _, r in results):
        have = hub_rows()
        results = [(u, settle_nested(r, have)) for u, r in results]
    date = time.strftime("%Y-%m-%d")
    rows = ["\t".join(row_of(u, r, date)) for u, r in results]
    dnc = [x for x in (dnc_line(u, r, date) for u, r in results) if x]
    payload = json.dumps(dict(rows=rows, dnc=dnc))
    sh(HUB, "cat > /tmp/ot-mdrc-hub.py", HUB_PY)
    return sh(HUB, "python3 -I /tmp/ot-mdrc-hub.py", payload, timeout=900)


def hub_rows():
    text = sh(HUB, "cat ~/coord/lanes/MERGED-DRC.tsv 2>/dev/null || true")
    return [f for f in (l.split("\t") for l in text.splitlines() if not l.startswith("#")) if len(f) >= 6]


def hub_waiver_ruled():
    """the hub's CLOSED list of ruled databases (lanes/MDRC-WAIVER-RULED.tsv), parsed; absent = empty = no waiver is a verdict"""
    return G.parse_waiver_ruled(sh(HUB, "cat ~/coord/lanes/MDRC-WAIVER-RULED.tsv 2>/dev/null || true").splitlines())


def hub_waiver_allow():
    """the hub's COORD-issued waiver allowlist, parsed (empty when absent): which WAIVED rows count as a verdict for the queue"""
    return G.parse_waiver_allow(sh(HUB, "cat ~/coord/lanes/MDRC-WAIVER-ALLOW.tsv 2>/dev/null || true").splitlines())


AUDIT_REMOTE = r'''
def audit_scan(root):
    import glob, hashlib, json, os, time
    done = {}

    def digest(path):
        if path not in done:                      # the same core serves many records
            h = hashlib.sha256()
            with open(path, "rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 22), b""):
                    h.update(chunk)
            done[path] = h.hexdigest()
        return done[path]
    for f in sorted(glob.glob(os.path.join(root, "*", "record.json"))):
        d = os.path.dirname(f)
        try:
            rec = json.load(open(f))
        except (OSError, ValueError):
            continue
        if rec.get("verdict") not in ("PASS", "NA"):
            continue
        try:
            views = json.load(open(os.path.join(d, "p", "views.json")))["views"]
        except (OSError, ValueError, KeyError):
            views = {}
        static = rec.get("static") or {}
        work = os.path.join(root, "..", "..")
        # the database judged: by content of the core directory the run was given, and only when that file was written before
        # the run's record (a core replaced since says nothing about what was judged)
        for s in static.values():
            odb = os.path.join(work, "core", str(s.get("core")), "6_final.odb")
            if s.get("core") and not s.get("core_odb_sha256") and os.path.isfile(odb) and os.path.getmtime(odb) <= os.path.getmtime(f):
                s["judged_odb_sha256"] = digest(odb)
        print(json.dumps(dict(name=os.path.basename(d), static=static, parent_odb_sha256=rec.get("odb_sha256"),
                              parent_def_sha256=(rec.get("mgd") or {}).get("parent_def_sha256"),
                              tool=str((rec.get("mgd") or {}).get("tool_sha256") or "")[:12],
                              date=time.strftime("%Y-%m-%d", time.gmtime(os.path.getmtime(f))),
                              geom={m: geom_of_view(v) for m, v in views.items() if m in static})))
'''


def judged_runs(location):
    # record.json (geometry the router saw, judged databases, parent) of every PASS / NA run under HOST:DIR; reads only
    host, _, root = location.partition(":")
    src = tool_src("view_sources.py").read_text().split('if __name__ == "__main__":')[0] + AUDIT_REMOTE
    return [json.loads(line) for line in sh(host, "python3 -I - %s" % shlex.quote(root),
                                            src + "\nimport sys\naudit_scan(sys.argv[1])\n", timeout=3600).splitlines()]


def export_def_sha(unit):
    # sha256 of the exported unit's routed DEF (streamed; cached in STATE), or None when it exports none
    d = unit.get("dir") or ""
    path = next((os.path.join(d, f) for f in ("6_final.def.zst", "6_final.def") if os.path.isfile(os.path.join(d, f))), None)
    if path is None:
        return None
    cache = STATE / ("defsha-" + unit["odb_sha"][:16])
    try:
        return cache.read_text()
    except OSError:
        pass
    if path.endswith(".zst"):
        h = hashlib.sha256()
        z = subprocess.Popen(["nice", "zstd", "-dc", "-q", path], stdout=subprocess.PIPE)
        for chunk in iter(lambda: z.stdout.read(1 << 22), b""):
            h.update(chunk)
        if z.wait():
            return None
        got = h.hexdigest()
    else:
        got = file_sha(path)
    STATE.mkdir(parents=True, exist_ok=True)
    cache.write_text(got)
    return got


def run_of(row, runs, unit=None):
    # the runs that can be the one behind a ledger row: of exactly its parent (database sha256, else the DEF its verdict
    # bound), written no later than the day after the row's date, by the tool the row names
    out = []
    for r in runs:
        if r.get("parent_odb_sha256"):
            if r["parent_odb_sha256"] != row[0]:
                continue
        elif not (unit is not None and r.get("parent_def_sha256") and r["name"].rsplit("__", 1)[-1] == row[0][:8]
                  and export_def_sha(unit) == r["parent_def_sha256"]):
            continue
        if len(row) > 8 and row[8] and r.get("tool") != row[8]:
            continue
        try:
            late = time.mktime(time.strptime(r["date"], "%Y-%m-%d")) - time.mktime(time.strptime(row[7], "%Y-%m-%d"))
        except (ValueError, KeyError, IndexError):
            continue
        if late <= 86400 * 1.5:
            out.append(r)
    return out


def classify(u, runs, registry):
    # -> (true|false|unknown, {master: "view database : judged database [why]"}) of one PASS record
    macros = G.mgd_hard_macros(u["signoff"])
    if not runs:
        return "unknown", {m: "no run record" for m in macros}
    libs, per, flags = VS.parent_libs(u["signoff"]), {}, set()
    for m in macros:
        seen = {(r["static"].get(m) or {}).get("core_odb_sha256") or (r["static"].get(m) or {}).get("judged_odb_sha256") for r in runs}
        s = runs[-1]["static"].get(m) or {}
        judged = seen.pop() if len(seen) == 1 else None
        geom = runs[-1].get("geom", {}).get(m) or s.get("view_geom")
        res = VS.resolve(m, registry, libs.get(m), geom)
        # without the geometry the router saw, Liberty bytes alone do not prove another build
        flag = "unknown" if not res["odb"] or not judged or (judged != res["odb"] and not geom) else "true" if judged == res["odb"] else "false"
        flags.add(flag)
        if flag != "true":
            per[m] = "%s:%s:%s%s" % (flag, res["odb"] or "-", judged or "-", "" if res["odb"] else " (%s)" % res["why"])
    return ("false" if "false" in flags else "unknown" if "unknown" in flags else "true"), per


def audit(units, rows, locations):
    # READ ONLY: for every PASS row, did the run judge the databases the bound views were cut from?  -> report lines
    runs = [r for loc in locations for r in judged_runs(loc)]
    by_odb = {u["odb_sha"]: u for u in units}
    passes = [(by_odb.get(o), r) for o, r in G.latest_verdicts(rows).items() if r[5] == "PASS"]
    registry = view_registry({m for u, _ in passes if u for m in G.mgd_hard_macros(u["signoff"])}, units)
    out = []
    for u, r in sorted(passes, key=lambda x: (x[1][3], x[1][4], x[1][0])):
        flag, per = classify(u, run_of(r, runs, u), registry) if u else ("unknown", {"*": "record not in the export index"})
        out.append("\t".join([r[0], r[3], r[4], r[7] if len(r) > 7 else "", flag,
                              ";".join("%s=%s" % (m, v) for m, v in sorted(per.items()))]))
    return out


POLL_S = 300


def live_run(name):
    """-> the host that still shows a process of this record's run (the hub's ot-run client, or the job on the build host), else None.
    Raises when a host cannot be asked: an unknown state never starts a second run."""
    pat = re.compile(r"/out/drc/%s(?![\w.-])" % re.escape(name))
    for host in (HUB, HOST):
        if pat.search(sh(host, "ps -eww -o args=", timeout=120)):
            return host
    return None


def wait_run(name, poll=None):
    """block until no process of this record's run is left; a host that does not answer counts as still running"""
    while True:
        try:
            if live_run(name) is None:
                return
        except (subprocess.SubprocessError, OSError) as e:
            print("MDRC cannot check the run of %s, still waiting: %s" % (name, type(e).__name__), flush=True)
        time.sleep(POLL_S if poll is None else poll)


def read_record(name):
    try:
        return json.loads(sh(HOST, "cat %s/out/drc/%s/record.json" % (WORK, name)))
    except (subprocess.CalledProcessError, ValueError):
        return None                       # not run: stays pending


FINISHED_VERDICTS = ("PASS", "FAIL", "LANDING-FAIL")


def rec_is_this_runs_result(u, name, rec, started):
    """True when `rec` is a finished verdict (FINISHED_VERDICTS) that THIS run produced: it names the staged database sha, or (no sha in it) its file is newer than `started`"""
    if not isinstance(rec, dict) or rec.get("verdict") not in FINISHED_VERDICTS:
        return False
    if rec.get("odb_sha256"):
        return rec["odb_sha256"] == u.get("odb_sha")
    try:
        mtime = float(sh(HOST, "stat -c %%Y %s/out/drc/%s/record.json" % (WORK, name)).strip())
    except (subprocess.CalledProcessError, ValueError):
        return False
    return started is not None and mtime >= started


KEPT_LIST = "staged-kept.tsv"             # WORK/staged-kept.tsv on HOST: time (UTC), record, path, bytes, sha256 (measured when listed)


def keep_staged(path, name):
    """12-25: list every database (*.odb, *.odb.zst) under `path` on HOST in WORK/staged-kept.tsv for a later clean-up that compares the shas; deletes nothing.
    -> the listed rows; a failure is printed and leaves the files as they are"""
    cmd = ("[ -d %s ] || exit 0; set -o pipefail; find %s -type f '(' -name '*.odb' -o -name '*.odb.zst' ')' -print0 | while IFS= read -r -d '' f; do "
           "printf '%%s\\t%%s\\t%%s\\t%%s\\t%%s\\n' \"$(date -u +%%FT%%TZ)\" %s \"$f\" \"$(stat -c %%s \"$f\")\" \"$(sha256sum < \"$f\" | cut -d' ' -f1)\"; "
           "done | tee -a %s" % (shlex.quote(path), shlex.quote(path), shlex.quote(name), shlex.quote("%s/%s" % (WORK, KEPT_LIST))))
    try:
        rows = [r for r in (sh(HOST, "bash -c " + shlex.quote(cmd), timeout=3600) or "").splitlines() if r]
    except Exception as e:  # noqa: BLE001
        print("MDRC staged databases of %s not listed (they stay): %s" % (name, e), flush=True)
        return None
    print("MDRC kept %d staged database(s) of %s, listed in %s/%s" % (len(rows), name, WORK, KEPT_LIST), flush=True)
    return rows


def finish(u, units, name, offered, started=None):
    """the run has ended: drop its exact offer, remember the candidates, read its record, list its staged database"""
    if offered:
        drop_exact_offer(name)
    try:                                  # the per-record links (core-run/<record>): links only, the core builds stay
        sh(HOST, "rm -rf %s" % shlex.quote("%s/core-run/%s" % (WORK, name)))
    except Exception as e:  # noqa: BLE001
        print("MDRC core-run not removed for %s: %s" % (name, e), flush=True)
    note_tried(u, units)
    rec = read_record(name)
    if rec_is_this_runs_result(u, name, rec, started):
        # FLEET-FIX 12-23 freed the unpacked copy (6_final.odb / .def, 1.4-3.4 GB per unit) here with rm -rf.  12-25: the staged database is a copy of a COUNTED
        # database, and nobody deletes one of those without comparing its full sha256 with COUNT's keep list first.  So it stays and is only listed.
        keep_staged("%s/rec/%s" % (WORK, name), name)
    return rec


# DISK-RECLAIM-R2 12-16 (COORD review of PR #24): the queue stages a run's inputs (rec/<name>, core/, core-exact/<name>, tool/) on HOST BEFORE its ot-run
# client exists, and rsync keeps the source mtimes, so nothing named them and the guard's recent-write window did not see them: once the fleet list
# writes the bare lane dir as "<lane>/." (fleet_live_sync.DOT_LANES) they were deletable one file at a time.  An ot-fleet-hold on THIS machine names them
# from before the first push until the run has ended (its command line is exported to the fleet list like an ot-run client's), and the push waits
# until HOST's copy of the list shows the hold.
HOLD_WAIT_S = 600
HOLD_POLL_S = 15
FLEET_LIST_ON_HOST = "~/.local/state/ot-delete-guard/fleet_live.txt"


def hold_tool():
    for c in (HERE.parent / "fleet" / "ot-fleet-hold", HERE / "ot-fleet-hold",
              Path("/srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot-fleet-hold")):
        if c.is_file():
            return str(c)
    raise SystemExit("merged_drc_queue: no ot-fleet-hold next to the runner copy or in rt/current: inputs cannot be held while staged")


def hold_dirs(name, keys=None):
    """TOOLFIX 12-23 (COORD, 130 GB on epyc13): the run's own folders and ONLY the core builds it reads (core/<key> for each key), not the whole core/ tree.
    keys=None (a caller that does not know them) keeps the old whole-core/ hold: a hold is never narrower than what the caller can prove."""
    cores = ["%s/core/%s" % (WORK, k) for k in sorted(keys)] if keys is not None else ["%s/core" % WORK]
    return ["%s/rec/%s" % (WORK, name), "%s/core-exact/%s" % (WORK, name), "%s/out/drc/%s" % (WORK, name), "%s/core-run/%s" % (WORK, name)] + cores + ["%s/tool" % WORK]


class HoldNotVisible(RuntimeError):
    """the staging hold never showed in HOST's fleet list (or its holder died): nothing is pushed, the record stays pending for the next pass"""


def stage_hold(name, wait_s=None, poll_s=None, required=True, keys=None):
    """start the hold and wait (at most HOLD_WAIT_S) until HOST's fleet list names rec/<name>; -> the holder process (release with release_hold).
    COORD review 12-16: staging unprotected is never the fallback.  required: a holder that dies or a list that never shows it raises
    HoldNotVisible (the holder is released first); not required (re-attach to a run that already lives): a distinct warning, the hold stays up."""
    argv = [sys.executable, "-I", hold_tool()]
    for d in hold_dirs(name, keys):
        argv += ["--dir", d]
    argv += ["--while-pid", str(os.getpid())]
    p = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    end = time.time() + (HOLD_WAIT_S if wait_s is None else wait_s)
    probe = "grep -Fqx %s %s && echo held || true" % (shlex.quote(hold_dirs(name)[0]), FLEET_LIST_ON_HOST)
    last = "no probe answered"
    while True:
        if p.poll() is not None:
            last = "holder exited rc %s" % p.returncode
            break
        try:
            if "held" in sh(HOST, probe, timeout=120):
                return p
            last = "%s's fleet list does not name it yet" % HOST
        except (subprocess.SubprocessError, OSError) as e:
            last = "probe of %s failed: %s: %s" % (HOST, type(e).__name__, str(e)[:200])
        if time.time() >= end:
            break
        time.sleep(HOLD_POLL_S if poll_s is None else poll_s)
    if required:
        release_hold(p)
        raise HoldNotVisible("MDRC HOLD-NOT-VISIBLE %s: not staged, retried next pass (%s)" % (name, last))
    print("MDRC HOLD-NOT-VISIBLE %s: re-attached run continues, the hold stays up (%s)" % (name, last), flush=True)
    return p


def release_hold(p):
    if p is not None and p.poll() is None:
        p.terminate()
        try:
            p.wait(30)
        except subprocess.TimeoutExpired:
            p.kill()


def run_core_keys(u, units):
    """the core builds (core/<key>) this record reads: what stage_and_run pushes and --cores must see"""
    return sorted(core_exports(units, wanted_masters(u)))


def attached_keys(name):
    """the core keys a LIVE run reads = the links in core-run/<record> on HOST (not recomputed from today's units: a core build with a new sha may have appeared since the
    run started).  None (no such folder: a run started before core-run existed) = hold the whole core/ tree as before"""
    out = sh(HOST, "d=%s/core-run/%s; if [ -d \"$d\" ]; then echo DIR; ls -1 \"$d\"; fi" % (WORK, shlex.quote(name)), timeout=120)
    lines = [x.strip() for x in out.splitlines() if x.strip()]
    if not lines or lines[0] != "DIR":
        return None
    return sorted(lines[1:])


def run_one(u, units):
    name = name_of(u)
    # MDRC-FIX 12-06: a run that outlived its starter (ssh drop, the 12 h cron limit) is waited for, never started a second time in
    # the same --out; its inputs are not touched while it lives
    host = live_run(name)
    if host:
        print(time.strftime("%H:%M"), name, "already running (seen on %s): re-attached, no second run" % host, flush=True)
        held = stage_hold(name, required=False, keys=attached_keys(name))   # COORD review 12-16: a run that outlived its starter keeps its inputs held too
        try:
            wait_run(name)
        finally:
            release_hold(held)
        return finish(u, units, name, True)
    # view_sources.py only adds flags and exact picks: a runner copy without it runs as before (older cron hand list)
    missing = [t for t in TOOLS if t != "view_sources.py" and not tool_src(t).is_file()]
    if missing:
        raise SystemExit("merged_drc_queue: runner copy lacks %s (fetch every `tool-files` entry)" % " ".join(missing))
    held = stage_hold(name, keys=run_core_keys(u, units))             # before the first push: nothing else names the staged inputs until the client starts
    try:
        return stage_and_run(u, units, name)
    finally:
        release_hold(held)


def stage_and_run(u, units, name):
    started = time.time() - 5            # the host's clock may differ by seconds from this one
    macros = wanted_masters(u)
    push(u["dir"], "%s/rec/%s" % (WORK, name), u)
    exports = core_exports(units, macros)
    for key, d in exports.items():
        push(d, "%s/core/%s" % (WORK, key))
    sh(HOST, "mkdir -p %s/{tool,out/cores,out/drc/%s,core}" % (WORK, name))
    # TOOLFIX 12-23: --cores names a per-record folder of links to ONLY this record's core builds (merged_drc_record reads <root>/<master>__*/6_final.odb through
    # a link), so the command line and the ot-run --dir no longer name the whole core/ tree or the whole lane; the hold names core/<key> itself
    sh(HOST, "rm -rf %s/core-run/%s && mkdir -p %s/core-run/%s && cd %s/core-run/%s && %s"
       % (WORK, name, WORK, name, WORK, name, " && ".join("ln -s ../../core/%s %s" % (shlex.quote(k), shlex.quote(k)) for k in sorted(exports)) or "true"))
    for t in TOOLS:
        src = tool_src(t)
        if not src.is_file():
            continue
        dst = "%s/tool/%s" % (WORK, t)
        tmp = shlex.quote(dst + ".tmp." + uuid.uuid4().hex)          # a running record must never read a half-written tool
        sh(HOST, "cat > %s && mv -f %s %s" % (tmp, tmp, shlex.quote(dst)), src.read_text())
    base = "%s/rec/%s" % (WORK, name)
    dfile = "6_final.def.zst" if present(u["dir"], "6_final.def.zst", u) else "6_final.def"
    reg, extra = exact_offer(u, units)
    exact = ""
    if extra or reg:
        try:
            offer = "%s/core-exact/%s" % (WORK, name)                # this record's own; removed after its run
            for key, d in extra.items():
                push(d, "%s/%s" % (offer, key))
            sh(HOST, "mkdir -p %s && cat > %s/view_sources.json" % (offer, base), json.dumps(dict(schema=VS.SCHEMA, entries=reg)))
            exact = " --exact-cores %s --view-sources %s/view_sources.json" % (offer, base)
        except Exception as e:  # noqa: BLE001 - never a gate
            print("MDRC exact builds not staged for %s: %s: %s" % (u["element"], type(e).__name__, e), flush=True)
    # MDRC-FIX 12-06: merged DRC is stage 3 and must not compete with stage-1 routes: normal ot-run priority (the empty
    # OT_RUN_PRIO_ENV also stops ot-run from classing it die-level by name).  OWNER 12-08: stage 2 / 3 runs get the same CPU
    # shares as builds: OT_HEAVY_STAGE=1 keeps ot-heavy-docker from lowering them to 128
    # PR-REVIEW #850: the guard's text match does not follow links, and the hold ends with the starter (a run outlives it): the JOB's own command line names core/<key> too
    # (OT_MDRC_CORES, unused by the record tool; every path is matched separately, the comma is not a path character)
    cores_env = ",".join("%s/core/%s" % (WORK, k) for k in sorted(exports))
    cmd = ("cd / && OT_RUN_PRIO_ENV= ot-run --disk 8 --mem 70 --threads 8 --hosts %s --dir %s/out/drc/%s -- env OT_HEAVY_STAGE=1 OT_MDRC_NET_WITNESS=1 OT_MDRC_CORES=%s "
           "python3 -I %s/tool/merged_drc_record.py --need-all-cores --landing-check --odb %s/6_final.odb %s--cores %s/core-run/%s --core-cache %s/out/cores --out %s/out/drc/%s%s"
           % (HOST, WORK, name, cores_env, WORK, base, "--def %s/%s " % (base, dfile) if present(u["dir"], dfile, u) else "", WORK, name, WORK, WORK, name, exact))
    # no deadline on the run: dropping the ssh would leave the job running and release the claim
    subprocess.run(SSH + ["-o", "ServerAliveInterval=60", "-o", "ServerAliveCountMax=10", HUB, cmd])
    wait_run(name)                        # the ssh can end while the job goes on
    return finish(u, units, name, bool(reg or extra), started)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("list", "run", "publish", "tool-files", "audit"))
    ap.add_argument("--results-from", action="append", help="audit: HOST:DIR of run records (repeat; default HOST:WORK/out/drc)")
    ap.add_argument("--report", help="audit: write the listing to this file (nothing is published)")
    ap.add_argument("--only", action="append", help="list/run: these ODB sha256 prefixes (8+), re-checked whatever their verdict")
    ap.add_argument("--max", type=int, default=4)
    ap.add_argument("--results", help="publish: build-host dir holding <die>__<element>__<sha8>/record.json")
    a = ap.parse_args(argv)
    if a.cmd == "tool-files":
        print("\n".join(tool_files()))
        return 0
    STATE.mkdir(parents=True, exist_ok=True)
    units = exports()
    if a.cmd == "publish":
        got = []
        by_name = {name_of(u): u for u in units}
        for line in sh(HOST, "cd %s && for f in */record.json; do [ -f $f ] || continue; printf '%%s\\t' \"${f%%/*}\"; python3 -I -c 'import json,os,sys; f=sys.argv[1]; p=os.path.join(os.path.dirname(f),\"mgd\",\"pin_cut_places.json\"); print(json.dumps([json.load(open(f)), json.load(open(p)) if os.path.isfile(p) else None]))' $f; done"
                       % shlex.quote(a.results)).splitlines():
            name, _, doc = line.partition("\t")
            rec = later_pin_cuts(*json.loads(doc))
            if name in by_name and rec.get("verdict") not in ("STATIC", "ERROR"):
                got.append((by_name[name], rec))
        # every export of the same ODB shares the verdict (the same die views)
        same = [(v, r) for u, r in got for v in units if v["odb_sha"] == u["odb_sha"]]
        print(publish(same))
        return 0
    if a.cmd == "audit":
        lines = audit(units, hub_rows(), a.results_from or ["%s:%s/out/drc" % (HOST, WORK)])
        head = "# odb_sha\tdie\telement\trow_date\texact\tmaster=flag:view_db:judged_db (read-only report; changes no count)\n"
        if a.report:
            Path(a.report).write_text(head + "".join(x + "\n" for x in lines))
        else:
            print(head + "\n".join(lines))
        tally = {}
        for x in lines:
            tally[x.split("\t")[4]] = tally.get(x.split("\t")[4], 0) + 1
        print("PASS records", len(lines), json.dumps(tally, sort_keys=True))
        return 0
    live_prefetch(units)                  # one ssh round trip per host, ahead of the per-unit present()/has_def() scans below
    holds = hub_holds()
    todo = named(units, a.only) if a.only else pending(units, hub_rows(), reopen=reopened(holds), allow=hub_waiver_allow(), ruled=hub_waiver_ruled())
    skip = os.environ.get("MDRC_SKIP")       # records another lane judges and publishes itself (regex on <die>__<element>__<sha8>)
    if skip:
        todo = [u for u in todo if not re.search(skip, name_of(u))]
    for u in [u for u in todo if held(u, holds)]:
        print("held, not queued:", name_of(u))
        todo.remove(u)
    if a.cmd == "list":
        for u in todo:
            print(name_of(u), " ".join(G.mgd_hard_macros(u["signoff"])))
        print("pending", len(todo))
        return 0
    run_pending(todo, units, a.max)
    return 0


def named(units, prefixes):
    """the exported records whose ODB sha256 starts with one of the prefixes (an explicit re-check), one per ODB.
    BUG-1 12-14: a blind record (no corners/macro_libs, mgd_hard_macros()==[]) is not known to be macro-free, so it is
    still a candidate here too -- only a record that POSITIVELY shows zero hard macros is excluded."""
    out = {}
    for u in units:
        if any(len(p) >= 8 and u["odb_sha"].startswith(p) for p in prefixes) and (
                G.mgd_hard_macros(u["signoff"]) or G.mgd_blind(u["signoff"])):
            out.setdefault(u["odb_sha"], u)
    return list(out.values())


def drop_exact_offer(name):
    """remove the exact builds copied for one record (WORK/core-exact/<record>); a failure only leaves the copies.  12-25: a copy that holds a database is
    not removed but listed (keep_staged)"""
    path = "%s/core-exact/%s" % (WORK, name)
    rows = keep_staged(path, name)
    if rows is None or rows:
        return
    try:
        sh(HOST, "python3 -I -c 'import shutil,sys; shutil.rmtree(sys.argv[1], ignore_errors=True)' %s" % shlex.quote(path))
    except Exception as e:  # noqa: BLE001
        print("MDRC exact offer not removed for %s: %s" % (name, e), flush=True)


def claim(name):
    """one lock file per record -> the open handle, or None while another run holds it"""
    lock = open(STATE / ("lock-" + name), "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        lock.close()
        return None
    return lock


MIN_FREE_GB = int(os.environ.get("MDRC_MIN_FREE_GB", "150"))     # the build host's scratch limit (ot-run's own default for new job folders)
UNIT_GB = 8                                                      # what one unit may leave: its staged database and DEF, merged layouts, reports


def free_gb():
    """free GB of WORK's disk on HOST, or None when it cannot be read"""
    try:
        return int(re.sub(r"\D", "", sh(HOST, "df -BG --output=avail %s | tail -n 1" % shlex.quote(WORK), timeout=60)))
    except (subprocess.SubprocessError, OSError, ValueError):
        return None


def room_for(n):
    """True when HOST keeps MIN_FREE_GB after `n` more units (12-25: every finished unit leaves its database there); an unreadable disk is no room"""
    free = free_gb()
    ok = free is not None and free - n * UNIT_GB >= MIN_FREE_GB
    if not ok:
        print("%s WAIT disk: %s has %s GB free under %s, %d more unit(s) need %d GB above the limit of %d GB; not started, the next run tries again or use another MDRC_HOST"
              % (time.strftime("%H:%M"), HOST, "unreadable" if free is None else free, WORK, n, n * UNIT_GB, MIN_FREE_GB), flush=True)
    return ok


def run_pending(todo, units, most, one=None, pub=None):
    """start up to `most` unclaimed records at once (ot-run admits them by memory); verdicts publish one at a time.  Each new start needs disk room on HOST
    (room_for); a run that is already going is re-attached whatever the disk says"""
    import threading
    one, pub, serial, threads = one or run_one, pub or publish, threading.Lock(), []

    def work(u, lock):
        with lock:
            try:
                rec = one(u, units)
            except HoldNotVisible as e:
                print(time.strftime("%H:%M"), e, flush=True)
                return
            print(time.strftime("%H:%M"), name_of(u), rec and rec.get("verdict"), flush=True)
            if rec and rec.get("verdict") != "ERROR":
                with serial:
                    print(pub([(u, rec)]))
    for u in todo:
        if len(threads) >= most:
            break
        lock = claim(name_of(u))
        if lock and not room_for(len(threads) + 1) and not live_run(name_of(u)):
            lock.close()
            continue
        if lock:
            threads.append(threading.Thread(target=work, args=(u, lock)))
            threads[-1].start()
    for t in threads:
        t.join()
    return len(threads)


if __name__ == "__main__":
    sys.exit(main())
