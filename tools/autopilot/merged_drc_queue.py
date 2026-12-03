#!/usr/bin/env python3
"""Run the full merged-layout DRC on exported sign-off records that need it and publish the verdicts (OWNER 11-30).

Runs on the signed-export machine (it holds the routed databases).  A record needs a run when merged_drc_gate.mgd_needed() and
no row of the hub's lanes/MERGED-DRC.tsv names its ODB or record sha.

  merged_drc_queue.py list                      what is waiting
  merged_drc_queue.py audit [--results-from HOST:DIR]... [--counted FILE] [--rows-out FILE] [--publish [--unproven]]
                                                read-only: which PASS rows judged exactly the databases the bound views were
                                                cut from; --publish appends a NONEXACT row per PASS proven to have judged
                                                another build (any date: pending, not counted; the PASS rows stay as written)
  merged_drc_queue.py run [--max N]             stage on the build host, run (ot-run), publish verdict rows
                          [--only ODBSHA]...    re-check exactly these records, whatever verdict they have (a new row is appended)
  merged_drc_queue.py publish --results DIR     publish verdict rows of record.json files already on the build host
  merged_drc_queue.py tool-files                the repo files the cron wrapper (merged_drc_cron.sh) must fetch

Core selection is by digest (SIGNOFF-INTEG 12-03): view_sources.py finds the database each consumed view was cut from (view
directories of the hub repository, resolved through the signed-export index) and only builds that could be it are offered;
merged_drc_record takes exactly that one or reports UNVERIFIABLE naming the sha256 it needs.

A FAIL also writes a mark-only KNOWN-DEFECT HOLD row to lanes/COUNT-DO-NOT-COUNT.tsv (nothing is deleted or overwritten).
UNVERIFIABLE / ERROR rows leave a new record pending (not counted).
"""
import argparse
import fcntl
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "fleet", HERE.parent / "die_plan"):
    sys.path.insert(0, str(p))
import merged_drc_gate as G  # noqa: E402


class _Lazy:
    """view_sources, imported on first use: `tool-files` must work in a runner copy that does not have it yet (the cron fetches
    what that command lists)"""

    def __getattr__(self, name):
        import view_sources
        return getattr(view_sources, name)


VS = _Lazy()

EXPORT = Path(os.environ.get("MDRC_EXPORT", "/home/ubuntu/signed-export-1114"))
HOST = os.environ.get("MDRC_HOST", "epyc2")
WORK = os.environ.get("MDRC_WORK", "/srv/opentallas-scratch3/claude/MERGED-DRC")
HUB = os.environ.get("MDRC_HUB", "intel2")
VIEW_REPO = os.environ.get("MDRC_VIEW_REPO", "/srv/opentallas-scratch2/git/OpenTallas.git")      # on HUB
VIEW_REV = os.environ.get("MDRC_VIEW_REV", "main")
VIEW_STORE = os.environ.get("MDRC_VIEW_STORE", "~/coord/signed-store")                            # on HUB; '' = not asked
# VIEWS-DRC 12-01: producer databases of bound views that are no signed export of their own (an unsigned child, or a view rebuilt after the
# child's export): <store>/<master>__<sha8>/6_final.odb (content decides, not the name), offered to merged_drc_record beside the exports (selected there by digest only)
CORE_STORE = Path(os.environ.get("MDRC_CORE_STORE", "/home/ubuntu/mdrc-core-store"))
STATE = Path(os.environ.get("MDRC_STATE", str(Path.home() / ".local/state/ot-merged-drc")))
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20"]
TOOLS = ("merged_drc_record.py", "mdrc_extract.py", "merged_gds_drc.py", "merged_gds_drc_pya.py", "abstract_exact.py",
         "abstract_detail.py", "kvpc_exact_m45.py", "merged_net_witness.py", "merged_net_witness_odb.py", "view_sources.py")


def sh(host, cmd, stdin=None, timeout=900):
    return subprocess.run(SSH + [host, cmd], input=stdin, capture_output=True, text=True, timeout=timeout, check=True).stdout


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
            continue
        m = re.search(r"(?:^|\s)([\w.-]+):(/\S+?)(?:signoff\.json)?(?:\s|$)", row.get("src") or "")
        out.append(dict(die=row["die"], element=row["element"], odb_sha=row["sha256"], record=row.get("record") or "",
                        signoff_sha=hashlib.sha256(raw).hexdigest(),     # older index rows leave `record` empty
                        dir=str(d), where="%s:%s" % (m.group(1), os.path.dirname(m.group(2) + "signoff.json")) if m else "-",
                        signoff=rec))
    return out


RETRYABLE = ("UNVERIFIABLE", "ERROR")


_REGISTRY = {}


def view_registry(masters, units):
    """view_sources entries of `masters`: the view directories of the hub repository (scanned there, with this copy of
    view_sources.py) plus any local registry files in MDRC_VIEW_SOURCES (':' list, e.g. a scan of host view dirs); child
    sign-off records resolved to database sha256 through the signed-export index"""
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


def wanted_cores(u, units):
    """-> {master: [sha256 of every database its consumed view could have been cut from]}"""
    macros = G.mgd_hard_macros(u["signoff"])
    reg = view_registry(macros, units)
    libs = VS.parent_libs(u["signoff"])
    return {m: VS.possible(m, reg, libs.get(m)) for m in macros}


def store_shas(store=None):
    """-> {sha256 of a stored 6_final.odb: its directory}; hashes are cached in STATE by path, size and mtime"""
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
            h = hashlib.sha256()
            with open(odb, "rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 22), b""):
                    h.update(chunk)
            known[key], new = h.hexdigest(), True
        out[known[key]] = str(d)
    if new:
        STATE.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(known))
    return out


def core_offer(wanted, units, store=None):
    """-> {<master>__<full sha256>: directory} of the wanted databases that exist here (core store by content, exports by sha256)"""
    have = {u["odb_sha"]: u["dir"] for u in units if os.path.isfile(os.path.join(u["dir"], "6_final.odb"))}
    if any(wanted.values()):
        have.update(store_shas(store))
    return {"%s__%s" % (m, d): have[d] for m, digests in wanted.items() for d in digests if d in have}


def run_offer(wanted, units):
    """the core directories a run is given: the databases the views can name, and in legacy mode also every export / stored
    build of the names (an unidentified view picks among those as before; an identified one takes only its own digest)"""
    out = core_offer(wanted, units)
    if VS.legacy():
        have = {os.path.realpath(d) for d in out.values()}
        for key, d in core_exports(units, set(wanted)).items():
            if os.path.realpath(d) not in have:
                out.setdefault(key, d)
    return out


def offered(u, units):
    """what a run of this record would be given: the cores and the databases its views name (a change of either retries)"""
    wanted = wanted_cores(u, units)
    return sorted(run_offer(wanted, units)) + sorted("%s=%s" % (m, d) for m, ds in wanted.items() for d in ds)


def retry_ready(u, rows, units):
    """COREGDS-R2: a record whose only rows are UNVERIFIABLE/ERROR is retried once what a run would be given changes (a core
    database the view names appeared, or a view gained its source digest); a record with no row at all is ready.  One whose
    last row is NONEXACT, or a PASS that stopped counting, is run once under these rules and then again only when what it
    would be given changes (a re-run that ends inexact again, or in an unpublished ERROR, must not repeat every cycle)."""
    mine = [r for r in rows if r[0] == u["odb_sha"] or (u["record"] and r[1] == u["record"])]
    if not mine:
        return True
    last = mine[-1]
    if last[5] == "NONEXACT" or (last[5] == "PASS" and last not in G.effective_rows(mine)):
        form, tried = read_tried(u)
        return form != 2 or offered(u, units) != tried          # form 1 was a run before these rules
    named = set()
    for r in mine:
        mm = re.search(r"no matching core layout for ([^:]+):", r[6] if len(r) > 6 else "")
        if mm:
            named |= {x.strip() for x in mm.group(1).split(",") if x.strip()}
        elif r[5] == "ERROR":
            return False                      # an ERROR is retried by hand (cause unknown), not by the loop
    if not named:
        return False
    form, tried = read_tried(u)
    if form == 1:                # an older runner remembered the exported / stored builds of the names: compare that set
        return sorted(core_exports(units, set(G.mgd_hard_macros(u["signoff"])))) != tried
    now = offered(u, units)
    if form is None:
        return any(c.split("=")[0].rsplit("__", 1)[0] in named and "=" not in c for c in now)
    return now != tried


def read_tried(u):
    """-> (2, offered()) as note_tried writes it, (1, [build names]) of an older runner's file, (None, None) without one"""
    try:
        t = json.loads((STATE / ("tried-" + u["odb_sha"][:16])).read_text())
    except (OSError, ValueError):
        return None, None
    if isinstance(t, dict):
        return 2, t.get("offered")
    return (1, t) if isinstance(t, list) else (None, None)


def note_tried(u, units):
    """remember what the last run was given, so an unchanged set is not re-run every cycle"""
    STATE.mkdir(parents=True, exist_ok=True)
    (STATE / ("tried-" + u["odb_sha"][:16])).write_text(json.dumps(dict(v=2, offered=offered(u, units))))


def pending(units, rows, since=G.SINCE):
    """units that need a merged DRC and have no deciding verdict row yet (a PASS that was not exact decides nothing, and puts
    even an older record back in the queue); one per ODB"""
    eff = G.effective_rows(rows)
    have = {x for r in eff if r[5] in ("PASS", "FAIL") for x in (r[0], r[1]) if x}
    voided = {x for r in rows if r[5] == "PASS" and r not in eff for x in (r[0],) if x}
    out, seen = [], set()
    for u in units:
        if not (G.mgd_needed(u["signoff"], since) or u["odb_sha"] in voided) or u["odb_sha"] in have or (u["record"] and u["record"] in have):
            continue
        if not retry_ready(u, rows, units):
            continue
        if u["odb_sha"] not in seen:
            seen.add(u["odb_sha"])
            out.append(u)
    return out


def name_of(u):
    return "%s__%s__%s" % (u["die"], u["element"], u["odb_sha"][:8])


def core_exports(units, masters, store=None):
    """every exported or stored build of the named masters (a listing; what is offered to a run is chosen by core_offer)"""
    out = {}
    store = Path(store or CORE_STORE)
    for d in sorted(store.glob("*__*")) if store.is_dir() else ():
        if d.name.rsplit("__", 1)[0] in masters and (d / "6_final.odb").is_file():
            out[d.name] = str(d)
    for u in units:
        base = re.split(r"__(?:ax|vec)", u["element"])[0]
        if base in masters and os.path.isfile(os.path.join(u["dir"], "6_final.odb")):
            out["%s__%s" % (base, u["odb_sha"][:8])] = u["dir"]
    return out


def tool_src(name):
    return HERE / name if (HERE / name).is_file() else HERE.parent / "die_plan" / name


def tool_files():
    """repo-relative (under tools/) files of one runner copy: the queue, its gate and every tool run_one ships"""
    return ["autopilot/merged_drc_queue.py", "autopilot/merged_drc_gate.py"] + ["die_plan/" + t for t in TOOLS]


def file_sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def push(src_dir, dst):
    sh(HOST, "mkdir -p %s" % shlex.quote(dst))
    for f in ("6_final.odb", "6_final.def.zst", "6_final.def", "signoff.json"):
        p = os.path.join(src_dir, f)
        if os.path.isfile(p):
            q = shlex.quote(dst + "/" + f)
            # a copy already there is kept only when it has exactly this content (a stale one would be UNVERIFIABLE forever)
            there = subprocess.run(SSH + [HOST, "test -s %s && sha256sum %s" % (q, q)], capture_output=True, text=True)
            if there.returncode == 0 and there.stdout.split()[:1] == [file_sha(p)]:
                continue
            z = subprocess.Popen(["nice", "zstd", "-1", "-q", "-c", p], stdout=subprocess.PIPE)
            # FLEET-R3 12-03: records that share a core push the same file at once; one temporary name per push, renamed into
            # place (cbn_q00: the second `mv core/.../6_final.odb.tmp` found nothing and the record's run died)
            t = shlex.quote(dst + "/" + f + ".tmp." + uuid.uuid4().hex)
            subprocess.run(SSH + [HOST, "zstd -d -q -f -o %s && mv -f %s %s || { rm -f %s; exit 1; }" % (t, t, q, t)],
                           stdin=z.stdout, check=True, timeout=3600)
            if z.wait():
                raise RuntimeError("zstd failed on %s" % p)


def exact_mark(record):
    """ledger column 10: did the run judge, for every hard core, exactly the database its view was cut from?"""
    if record.get("verdict") == "NA":
        return "exact:"
    static = record.get("static") or {}
    bad = sorted({m for m, s in static.items() if not (s.get("exact") and s.get("core_odb_sha256") == s.get("view_src_odb_sha256"))}
                 | set(record.get("missing_cores") or {}))
    if bad or not static:
        return "nonexact:" + ",".join(bad)
    return "exact:" + ";".join("%s=%s" % (m, s["core_odb_sha256"]) for m, s in sorted(static.items()))


def row_of(u, record, date):
    verdict = record.get("verdict")
    verdict = {"NA": "PASS", "STATIC": "ERROR"}.get(verdict, verdict)
    why = record.get("why") or ""
    if verdict == "PASS" and record.get("exact") is False:            # legacy mode: counted, and says so
        why = "exact: false, reason: %s" % record.get("reason")
    detail = re.sub(r"\s+", " ", str(why))[:4000]                      # carries the needed core sha256s
    tool = str(((record.get("mgd") or {}).get("tool_sha256")) or "")[:12]       # which merged_gds_drc.py judged it
    return [u["odb_sha"], u["record"], u["where"], u["die"], u["element"], verdict, detail, date, tool, exact_mark(record)]


def dnc_line(u, record, date):
    if record.get("verdict") != "FAIL":
        return None
    where = u["where"] if u["where"] != "-" else "INDEX:%s/%s" % (u["die"], u["element"])
    why = ("KNOWN-DEFECT[C-MERGED-DRC]: %s: full merged-layout DRC of its own DEF FAILS (%s; route DRC only saw the macro "
           "abstracts); MERGED-DRC %s" % (u["element"], re.sub(r"\s+", " ", str(record.get("why")))[:300], date))
    return "\t".join([where.rstrip("/") + "/", "HOLD", why, date])


HUB_PY = r'''
import fcntl, os, sys, json, subprocess
a = json.load(sys.stdin)
c = os.path.expanduser("~/coord")
lock = open(os.path.join(c, "lanes", ".merged-drc.lock"), "a")
fcntl.flock(lock, fcntl.LOCK_EX)
def read(rel):
    p = os.path.join(c, rel)
    return open(p).read() if os.path.exists(p) else ""
def add(rel, lines, header):
    p = os.path.join(c, rel)
    old = read(rel) if os.path.exists(p) else header
    new = [l for l in lines if l not in old.splitlines()]
    if new:
        with open(p, "a") as f:
            f.write(("" if os.path.exists(p) else header) + "".join(l + "\n" for l in new))
    return len(new)
files = ["lanes/MERGED-DRC.tsv"]
rows, skipped = [], 0
now = [l.split("\t") for l in read(files[0]).splitlines() if not l.startswith("#")]
for line in a["rows"]:
    odb = line.split("\t")[0]
    if odb in a["guard"]:
        deciding = [f for f in now if len(f) > 5 and f[0] == odb and f[5] in ("PASS", "FAIL")]
        if not deciding or "\t".join(deciding[-1]) != a["guard"][odb]:
            skipped += 1
            continue
    rows.append(line)
n = add(files[0], rows, "# odb_sha\trecord_sha\thost:signoff_dir\tdie\telement\tverdict\tdetail\tdate\n")
if a["dnc"]:
    files.append("lanes/COUNT-DO-NOT-COUNT.tsv"); add(files[1], a["dnc"], "")
print("added", n, len(a["dnc"]), "skipped-changed", skipped)
if n or a["dnc"]:
    print(subprocess.run([os.path.join(c, "bin/coord-commit.sh"), "MERGED-DRC verdicts: %d rows, %d holds" % (n, len(a["dnc"]))] + files,
                         capture_output=True, text=True).stdout.strip().splitlines()[-1])
'''


def utc_date(when=None):
    """the ledger's date column (UTC, like the record stamps G.SINCE and G.EXACT_SINCE are compared with)"""
    return time.strftime("%Y-%m-%d", time.gmtime(when))


def publish(results):
    """results = [(unit, record)]"""
    date = utc_date()
    rows = ["\t".join(row_of(u, r, date)) for u, r in results]
    dnc = [x for x in (dnc_line(u, r, date) for u, r in results) if x]
    return publish_lines(rows, dnc)


def publish_lines(rows, dnc, guard=None):
    """append under the hub lock; guard = {odb: the PASS line audited}: its NONEXACT row is dropped when a newer deciding row
    of that ODB arrived since (the audit must never void a PASS it did not see)"""
    payload = json.dumps(dict(rows=rows, dnc=dnc, guard=guard or {}))
    sh(HUB, "cat > /tmp/ot-mdrc-hub.py", HUB_PY)
    return sh(HUB, "python3 -I /tmp/ot-mdrc-hub.py", payload, timeout=900)


def hub_rows():
    text = sh(HUB, "cat ~/coord/lanes/MERGED-DRC.tsv 2>/dev/null || true")
    return [f for f in (l.split("\t") for l in text.splitlines() if not l.startswith("#")) if len(f) >= 6]


def run_one(u, units):
    name = name_of(u)
    missing = [t for t in TOOLS if not tool_src(t).is_file()]
    if missing:
        raise SystemExit("merged_drc_queue: runner copy lacks %s (fetch every `tool-files` entry)" % " ".join(missing))
    wanted = wanted_cores(u, units)
    push(u["dir"], "%s/rec/%s" % (WORK, name))
    sh(HOST, "cat > %s/rec/%s/view_sources.json" % (WORK, name),
       json.dumps(dict(schema=VS.SCHEMA, entries=view_registry(wanted, units))))
    for key, d in run_offer(wanted, units).items():
        push(d, "%s/core/%s" % (WORK, key))
    sh(HOST, "mkdir -p %s/{tool,out/cores,out/drc/%s,core}" % (WORK, name))
    for t in TOOLS:
        src = tool_src(t)
        dst = "%s/tool/%s" % (WORK, t)
        tmp = shlex.quote(dst + ".tmp." + uuid.uuid4().hex)          # a running record must never read a half-written tool
        sh(HOST, "cat > %s && mv -f %s %s" % (tmp, tmp, shlex.quote(dst)), src.read_text())
    base = "%s/rec/%s" % (WORK, name)
    dfile = "6_final.def.zst" if os.path.isfile(os.path.join(u["dir"], "6_final.def.zst")) else "6_final.def"
    cmd = ("cd / && ot-run --priority die --disk 8 --mem 70 --threads 8 --hosts %s --dir %s -- env OT_MDRC_NET_WITNESS=1 %s=%s python3 -I %s/tool/merged_drc_record.py --odb %s/6_final.odb "
           "--def %s/%s --cores %s/core --core-cache %s/out/cores --view-sources %s/view_sources.json --out %s/out/drc/%s"
           % (HOST, WORK, VS.UNIDENTIFIED_ENV, VS.unidentified_mode(), WORK, base, base, dfile, WORK, WORK, base, WORK, name))
    subprocess.run(SSH + [HUB, cmd], timeout=6 * 3600)
    note_tried(u, units)
    try:
        return json.loads(sh(HOST, "cat %s/out/drc/%s/record.json" % (WORK, name)))
    except (subprocess.CalledProcessError, ValueError):
        return None                       # not run: stays pending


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
        # the database judged: by content of the core directory the run was given (WORK/core/<name>), and only when that file
        # was written before the run's record (a core replaced since says nothing about what was judged)
        for s in static.values():
            odb = os.path.join(work, "core", str(s.get("core")), "6_final.odb")
            if s.get("core") and not s.get("core_odb_sha256") and os.path.isfile(odb) and os.path.getmtime(odb) <= os.path.getmtime(f):
                s["judged_odb_sha256"] = digest(odb)
        # which parent the run was of: the database sha256 it recorded (newer runs), else the DEF sha256 its DRC verdict bound
        print(json.dumps(dict(name=os.path.basename(d), verdict=rec.get("verdict"), static=static,
                              parent_odb_sha256=rec.get("odb_sha256"),
                              parent_def_sha256=(rec.get("mgd") or {}).get("parent_def_sha256"),
                              tool=str((rec.get("mgd") or {}).get("tool_sha256") or "")[:12],
                              date=time.strftime("%Y-%m-%d", time.gmtime(os.path.getmtime(f))),
                              geom={m: geom_of_view(v) for m, v in views.items() if m in static})))
'''


def judged_runs(location):
    """record.json (and the geometry the router saw, the judged databases and the parent) of every PASS / NA run under HOST:DIR"""
    host, _, root = location.partition(":")
    src = tool_src("view_sources.py").read_text().split('if __name__ == "__main__":')[0] + AUDIT_REMOTE
    return [json.loads(line) for line in sh(host, "python3 -I - %s" % shlex.quote(root),
                                            src + "\nimport sys\naudit_scan(sys.argv[1])\n", timeout=3600).splitlines()]


def named(units, prefixes):
    """the exported records whose ODB sha256 starts with one of the prefixes (an explicit re-check), one per ODB"""
    out = {}
    for u in units:
        if any(len(p) >= 8 and u["odb_sha"].startswith(p) for p in prefixes) and G.mgd_hard_macros(u["signoff"]):
            out.setdefault(u["odb_sha"], u)
    return list(out.values())


def export_def_sha(unit):
    """sha256 of the exported unit's routed DEF (streamed, nothing written; cached in STATE), or None when it exports none"""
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
    """the runs that can be the one behind a ledger row: of exactly its parent, written no later than the day after the row's
    date, by the tool the row names (when it names one).  The parent is known by content: the database sha256 the run
    recorded, else the DEF sha256 its verdict bound, equal to the exported unit's DEF."""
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
    """-> (EXACT|NONEXACT|UNPROVEN|NORECORD, {master: [class, judged sha prefix, needed sha or why]}) of one PASS record; runs =
    the run records that can be behind its row (several must agree).  A judged database is known only by content."""
    macros = G.mgd_hard_macros(u["signoff"])
    if not macros:
        return "EXACT", {}
    if not runs:
        return "NORECORD", {}
    libs, per = VS.parent_libs(u["signoff"]), {}
    for m in macros:
        seen = {(r["static"].get(m) or {}).get("core_odb_sha256") or (r["static"].get(m) or {}).get("judged_odb_sha256") for r in runs}
        s = runs[-1]["static"].get(m) or {}
        judged = seen.pop() if len(seen) == 1 else None
        geom = runs[-1].get("geom", {}).get(m) or s.get("view_geom")
        res = VS.resolve(m, registry, libs.get(m), geom)
        if not res["odb"]:
            per[m] = ["UNPROVEN", judged or "", res["why"]]
        elif not judged:
            per[m] = ["UNPROVEN", "", "the judged core database is not known by content (view: %s)" % res["odb"]]
        elif res["odb"] != judged and not geom:
            per[m] = ["UNPROVEN", judged, "the run stored no view geometry: Liberty bytes alone (naming %s) do not prove another build"
                      % res["odb"]]
        else:
            per[m] = ["EXACT" if res["odb"] == judged else "NONEXACT", judged, res["odb"]]
    kinds = {v[0] for v in per.values()}
    return next(k for k in ("NONEXACT", "UNPROVEN", "EXACT") if k in kinds), per


def audit(units, rows, locations, counted=None):
    """every ODB whose deciding ledger verdict is PASS -> dict(unit, row, cls, per, needs_pass, counted)"""
    by_odb = {}
    for u in units:
        by_odb.setdefault(u["odb_sha"], u)
    passes = [(by_odb.get(o), r) for o, r in G.latest_verdicts(rows).items() if r[5] == "PASS"]
    runs = [run for loc in locations for run in judged_runs(loc) if run["verdict"] in ("PASS", "NA")]
    registry = view_registry({m for u, _ in passes if u for m in G.mgd_hard_macros(u["signoff"])}, units)
    out = []
    for u, r in passes:
        if u is None:
            out.append(dict(unit=None, row=r, cls="NOEXPORT", per={}, needs_pass=False, counted=counted is not None and r[0] in counted))
            continue
        cls, per = ("EXACT", {}) if G.row_exact(r) else classify(u, run_of(r, runs, u), registry)
        out.append(dict(unit=u, row=r, cls=cls, per=per, needs_pass=G.mgd_needed(u["signoff"]),
                        counted=counted is None or r[0] in counted))
    return out


def audited(found, unproven=False):
    """{odb: the PASS line this audit judged} for the guarded append"""
    return {x["row"][0]: "\t".join(x["row"]) for x in found if voidable(x, unproven)}


def voidable(x, unproven=False):
    """does the audit void this PASS?  Proven NONEXACT: whatever the record's date (COORD 12-03).  Unproven / no run record: only
    when asked and only for records that count on the PASS alone; older records keep counting.  A FAIL is never audited."""
    if x["unit"] is None:
        return False
    return x["cls"] == "NONEXACT" or (unproven and x["cls"] in ("UNPROVEN", "NORECORD") and x["needs_pass"])


def nonexact_rows(found, date, unproven=False):
    out = []
    for x in found:
        if voidable(x, unproven):
            u = x["unit"]
            detail = "; ".join("%s: judged %s, %s %s" % (m, v[1] or "none", "view cut from" if v[0] == "NONEXACT" else "unproven:", v[2])
                               for m, v in sorted(x["per"].items()) if v[0] != "EXACT") or "no run record to check"
            out.append("\t".join([u["odb_sha"], u["record"], u["where"], u["die"], u["element"], "NONEXACT",
                                  "exact-core audit %s: %s" % (x["cls"], detail[:3800]), date, "", "nonexact:" + x["cls"]]))
    return out


def print_audit(found):
    tally = {}
    for x in found:
        die = x["unit"]["die"] if x["unit"] else x["row"][3]
        t = tally.setdefault(die, {})
        for key in [x["cls"]] + ([x["cls"] + " counted+needs-PASS"] if x["needs_pass"] and x["counted"] else []):
            t[key] = t.get(key, 0) + 1
        if x["cls"] != "EXACT":
            print(x["cls"], name_of(x["unit"]) if x["unit"] else x["row"][4], "needs-PASS" if x["needs_pass"] else "older",
                  "counted" if x["counted"] else "not-counted",
                  " ".join("%s:%s/%s" % (m, v[1][:8] or "-", v[2][:8] if v[0] == "NONEXACT" else v[0])
                           for m, v in sorted(x["per"].items()) if v[0] != "EXACT"))
    for die in sorted(tally):
        print("audit", die, json.dumps(tally[die], sort_keys=True))
    print("PASS records", len(found), "not exact", sum(x["cls"] != "EXACT" for x in found))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("list", "run", "publish", "tool-files", "audit"))
    ap.add_argument("--max", type=int, default=4)
    ap.add_argument("--only", action="append", help="list/run: these ODB sha256 prefixes (8+), re-checked whatever their verdict")
    ap.add_argument("--results", help="publish: build-host dir holding <die>__<element>__<sha8>/record.json")
    ap.add_argument("--results-from", action="append", help="audit: HOST:DIR of run records (repeat; default HOST:WORK/out/drc)")
    ap.add_argument("--counted", help="audit: json list of counted index rows (sha256) to mark which PASS records are counted")
    ap.add_argument("--publish", action="store_true", help="audit: append NONEXACT rows to the hub ledger")
    ap.add_argument("--unproven", action="store_true",
                    help="audit --publish: also void unproven PASS rows of records that count on the PASS alone")
    ap.add_argument("--rows-out", help="audit: write the rows --publish would append (nothing is published)")
    a = ap.parse_args(argv)
    if a.cmd == "tool-files":
        print("\n".join(tool_files()))
        return 0
    STATE.mkdir(parents=True, exist_ok=True)
    units = exports()
    if a.cmd == "audit":
        counted = None
        if a.counted:
            counted = {r["sha256"] for r in json.loads(Path(a.counted).read_text())}
        found = audit(units, hub_rows(), a.results_from or ["%s:%s/out/drc" % (HOST, WORK)], counted)
        print_audit(found)
        rows = nonexact_rows(found, utc_date(), a.unproven)
        if a.rows_out:                           # the dry run of --publish: exactly the lines it would append now
            Path(a.rows_out).write_text("".join(x + "\n" for x in rows))
            print("would append", len(rows), "rows ->", a.rows_out)
        if a.publish:
            print(publish_lines(rows, [], audited(found, a.unproven)))
        return 0
    if a.cmd == "publish":
        got = []
        by_name = {name_of(u): u for u in units}
        for line in sh(HOST, "cd %s && for f in */record.json; do [ -f $f ] || continue; printf '%%s\\t' \"${f%%/*}\"; python3 -I -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1]))))' $f; done"
                       % shlex.quote(a.results)).splitlines():
            name, _, doc = line.partition("\t")
            rec = json.loads(doc)
            if name in by_name and rec.get("verdict") not in ("STATIC", "ERROR"):
                got.append((by_name[name], rec))
        # every export of the same ODB shares the verdict (the same die views)
        same = [(v, r) for u, r in got for v in units if v["odb_sha"] == u["odb_sha"]]
        print(publish(same))
        return 0
    todo = named(units, a.only) if a.only else pending(units, hub_rows())
    if a.cmd == "list":
        for u in todo:
            print(name_of(u), " ".join(G.mgd_hard_macros(u["signoff"])))
        print("pending", len(todo))
        return 0
    run_pending(todo, units, a.max)
    return 0


def claim(name):
    """one lock file per record -> the open handle, or None while another run holds it"""
    lock = open(STATE / ("lock-" + name), "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        lock.close()
        return None
    return lock


def run_pending(todo, units, most, one=None, pub=None):
    """start up to `most` unclaimed records at once (ot-run admits them by memory); verdicts publish one at a time"""
    import threading
    one, pub, serial, threads = one or run_one, pub or publish, threading.Lock(), []

    def work(u, lock):
        with lock:
            rec = one(u, units)
            print(time.strftime("%H:%M"), name_of(u), rec and rec.get("verdict"), flush=True)
            if rec and rec.get("verdict") != "ERROR":
                with serial:
                    print(pub([(u, rec)]))
    for u in todo:
        if len(threads) >= most:
            break
        lock = claim(name_of(u))
        if lock:
            threads.append(threading.Thread(target=work, args=(u, lock)))
            threads[-1].start()
    for t in threads:
        t.join()
    return len(threads)


if __name__ == "__main__":
    sys.exit(main())
