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
import fcntl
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

EXPORT = Path(os.environ.get("MDRC_EXPORT", "/home/ubuntu/signed-export-1114"))
HOST = os.environ.get("MDRC_HOST", "epyc2")
WORK = os.environ.get("MDRC_WORK", "/srv/opentallas-scratch3/claude/MERGED-DRC")
HUB = os.environ.get("MDRC_HUB", "intel2")
# VIEWS-DRC 12-01: producer databases of bound views that are no signed export of their own (an unsigned child, or a view rebuilt after the
# child's export): <store>/<master>__<sha8>/6_final.odb, offered to merged_drc_record beside the exports (it still picks by pin / PG match)
CORE_STORE = Path(os.environ.get("MDRC_CORE_STORE", "/home/ubuntu/mdrc-core-store"))
STATE = Path(os.environ.get("MDRC_STATE", str(Path.home() / ".local/state/ot-merged-drc")))
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20"]
TOOLS = ("merged_drc_record.py", "mdrc_extract.py", "merged_gds_drc.py", "merged_gds_drc_pya.py", "abstract_exact.py",
         "abstract_detail.py", "kvpc_exact_m45.py", "merged_net_witness.py", "merged_net_witness_odb.py")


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
            rec = json.loads((d / "signoff.json").read_text())
        except (OSError, ValueError):
            continue
        m = re.search(r"(?:^|\s)([\w.-]+):(/\S+?)(?:signoff\.json)?(?:\s|$)", row.get("src") or "")
        out.append(dict(die=row["die"], element=row["element"], odb_sha=row["sha256"], record=row.get("record") or "",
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
    cands = sorted(core_exports(units, set(G.mgd_hard_macros(u["signoff"]))))
    try:
        tried = json.loads((STATE / ("tried-" + u["odb_sha"][:16])).read_text())
    except (OSError, ValueError):
        tried = None
    if tried is None:
        return any(c.rsplit("__", 1)[0] in named for c in cands)
    return cands != tried                          # the candidate set changed since the last attempt


def note_tried(u, units):
    """remember which core candidates the last run saw, so an unchanged set is not re-run every cycle"""
    STATE.mkdir(parents=True, exist_ok=True)
    (STATE / ("tried-" + u["odb_sha"][:16])).write_text(json.dumps(sorted(core_exports(units, set(G.mgd_hard_macros(u["signoff"]))))))


def pending(units, rows, since=G.SINCE):
    """units that need a merged DRC and have no verdict row yet; one per ODB"""
    have = {x for r in rows if r[5] not in RETRYABLE for x in (r[0], r[1]) if x}
    out, seen = [], set()
    for u in units:
        if not G.mgd_needed(u["signoff"], since) or u["odb_sha"] in have or (u["record"] and u["record"] in have):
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
    """every exported or stored build of the named masters (candidates; merged_drc_record picks by pin match)"""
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


def push(src_dir, dst):
    sh(HOST, "mkdir -p %s" % shlex.quote(dst))
    for f in ("6_final.odb", "6_final.def.zst", "6_final.def", "signoff.json"):
        p = os.path.join(src_dir, f)
        if os.path.isfile(p):
            q = shlex.quote(dst + "/" + f)
            if subprocess.run(SSH + [HOST, "test -s " + q]).returncode == 0:
                continue
            z = subprocess.Popen(["nice", "zstd", "-1", "-q", "-c", p], stdout=subprocess.PIPE)
            # FLEET-R3 12-03: records that share a core push the same file at once; one temporary name per push, renamed into
            # place (cbn_q00: the second `mv core/.../6_final.odb.tmp` found nothing and the record's run died)
            t = shlex.quote(dst + "/" + f + ".tmp." + uuid.uuid4().hex)
            subprocess.run(SSH + [HOST, "zstd -d -q -f -o %s && mv -f %s %s || { rm -f %s; exit 1; }" % (t, t, q, t)],
                           stdin=z.stdout, check=True, timeout=3600)
            if z.wait():
                raise RuntimeError("zstd failed on %s" % p)


def row_of(u, record, date):
    verdict = record.get("verdict")
    verdict = {"NA": "PASS", "STATIC": "ERROR"}.get(verdict, verdict)
    detail = re.sub(r"\s+", " ", str(record.get("why") or ""))[:500]
    tool = str(((record.get("mgd") or {}).get("tool_sha256")) or "")[:12]       # which merged_gds_drc.py judged it
    return [u["odb_sha"], u["record"], u["where"], u["die"], u["element"], verdict, detail, date, tool]


def dnc_line(u, record, date):
    if record.get("verdict") != "FAIL":
        return None
    where = u["where"] if u["where"] != "-" else "INDEX:%s/%s" % (u["die"], u["element"])
    why = ("KNOWN-DEFECT[C-MERGED-DRC]: %s: full merged-layout DRC of its own DEF FAILS (%s; route DRC only saw the macro "
           "abstracts); MERGED-DRC %s" % (u["element"], re.sub(r"\s+", " ", str(record.get("why")))[:300], date))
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


def publish(results):
    """results = [(unit, record)]"""
    date = time.strftime("%Y-%m-%d")
    rows = ["\t".join(row_of(u, r, date)) for u, r in results]
    dnc = [x for x in (dnc_line(u, r, date) for u, r in results) if x]
    payload = json.dumps(dict(rows=rows, dnc=dnc))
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
    macros = set(G.mgd_hard_macros(u["signoff"]))
    push(u["dir"], "%s/rec/%s" % (WORK, name))
    for key, d in core_exports(units, macros).items():
        push(d, "%s/core/%s" % (WORK, key))
    sh(HOST, "mkdir -p %s/{tool,out/cores,out/drc/%s,core}" % (WORK, name))
    for t in TOOLS:
        src = tool_src(t)
        dst = "%s/tool/%s" % (WORK, t)
        tmp = shlex.quote(dst + ".tmp." + uuid.uuid4().hex)          # a running record must never read a half-written tool
        sh(HOST, "cat > %s && mv -f %s %s" % (tmp, tmp, shlex.quote(dst)), src.read_text())
    base = "%s/rec/%s" % (WORK, name)
    dfile = "6_final.def.zst" if os.path.isfile(os.path.join(u["dir"], "6_final.def.zst")) else "6_final.def"
    cmd = ("cd / && ot-run --priority die --disk 8 --mem 70 --threads 8 --hosts %s --dir %s -- env OT_MDRC_NET_WITNESS=1 python3 -I %s/tool/merged_drc_record.py --odb %s/6_final.odb "
           "--def %s/%s --cores %s/core --core-cache %s/out/cores --out %s/out/drc/%s"
           % (HOST, WORK, WORK, base, base, dfile, WORK, WORK, WORK, name))
    subprocess.run(SSH + [HUB, cmd], timeout=6 * 3600)
    note_tried(u, units)
    try:
        return json.loads(sh(HOST, "cat %s/out/drc/%s/record.json" % (WORK, name)))
    except (subprocess.CalledProcessError, ValueError):
        return None                       # not run: stays pending


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("list", "run", "publish", "tool-files"))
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
    todo = pending(units, hub_rows())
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
