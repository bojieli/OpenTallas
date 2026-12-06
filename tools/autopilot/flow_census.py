#!/usr/bin/env python3
"""flow_census (FLOW-RESUME 12-06): how many flow attempts died on a tool / infra cause, at which stage, and how many job-hours they ran.

  flow_census.py died COORD_DIR [--since YYYY-MM-DD]     the DIED posts of every ot-run job (lanes/posts-auto, lanes/posts): exit code, run time,
                                                         command, death class and cause as posted by ot_status; classified by flow_fail
  flow_census.py wave COORD_DIR                          the LAST attempt of every wave row (autopilot/kit_wave_state.json), counts only
  flow_census.py kits SCAN.json ...                      host scans (FLOW-RESUME hostscan: one record per dead kit dir): last good stage x cause

MEASURED = the run time of the job that died (ot_status "after N s") and the stage databases found on disk.  The time a from-scratch relaunch
spent to get back to the same stage is NOT in the posts: it is bounded below by the dead job's run time when the relaunch did not resume
(labelled ESTIMATE where printed).  A SIGTERM end (rc 143, make Error 241) with no recorded reason is listed apart: it is a cancel by a lane, a
watchdog or a host stop and the post does not say which.  Read-only, stdlib only."""
import collections
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flow_fail as F  # noqa: E402

DC = {"SSH-DROP": "infra", "OOM": "infra", "NOT-RUN": "infra", "INFRA-FAIL": "infra", "RAIL-KILL": "infra", "ADMIT": "infra", "TIMEOUT": "infra",
      "SETUP": "tool", "TOOL-TRACEBACK": "tool", "RUNTIME-INPUT-MISSING": "tool", "RESUME-REFUSED": "tool", "CRASH-SEGV": "tool",
      "CANCEL": "cancel", "DESIGN-FAIL": "design", "GEOM-FAIL": "design", "ROUTE-FAIL": "design", "VERDICT-FAIL": "design", "CHECKER-RC": "design",
      "PREFLIGHT-FAIL": "design", "BIND-FAIL": "design"}
SKIP = ("STATE-NOT-DEATH", "EXPECTED-FAIL", "TEST-FAIL", "PUSH-CONFLICT", "PUSH-GATE-TEST", "PUSH-REFUSED")
RX = re.compile(r"^- (\d{4}-\d\d-\d\d \d\d:\d\d) \S+ DIED \[([^\]]*)\] (\S+) (\S+) on (\S+): rc=(-?\d+) after (\d+) s,.*?log (\S+), cmd: (.*?)(?: \| class=(\S+) cause=(.*))?$")
SIGTERM = ("stopped", "rc-term")


def died_rows(coord, since=""):
    rows, seen = [], set()
    for f in glob.glob(os.path.join(coord, "lanes/posts-auto/*.md")) + glob.glob(os.path.join(coord, "lanes/posts/*.md")):
        for ln in open(f, errors="replace"):
            if " DIED [" not in ln:
                continue
            m = RX.match(ln.rstrip("\n"))
            if not m:
                continue
            t, lane, tool, unit, host, rc, secs, log, cmd, dcls, cause = m.groups()
            if (unit, t) in seen or tool != "ot-run" or t < since or (dcls or "") in SKIP:
                continue
            seen.add((unit, t))
            v = F.classify(cause or "", int(rc))
            origin, cls = v.origin, v.cls
            d0 = (dcls or "").split("-RC")[0]
            if origin == "unknown" and d0 in DC:
                origin, cls = DC[d0], "posted:" + d0
            elif cls == "gate" and DC.get(d0) in ("tool", "infra"):
                origin, cls = DC[d0], "posted:" + d0
            if cls in SIGTERM:
                origin = "sigterm"
            if origin == "unknown" and F.no_evidence(cause):
                origin, cls = "no-evidence", "no cause text / no log"
            rows.append(dict(t=t, lane=lane, host=host, rc=int(rc), secs=int(secs), origin=origin, cls=cls,
                             stage=F.stage_of((cause or "") + " " + ("" if log == "none" else os.path.basename(log)), cmd + " " + lane)))
    return rows


def table(rs, title, out=print):
    out(f"## {title}: {len(rs)} died ot-run jobs, {sum(r['secs'] for r in rs) / 3600:.0f} job-hours MEASURED (run time of the job that died)")
    by = collections.defaultdict(lambda: [0, 0])
    for r in rs:
        by[r["origin"]][0] += 1
        by[r["origin"]][1] += r["secs"]
    for o, (n, s) in sorted(by.items(), key=lambda kv: -kv[1][0]):
        out(f"  {o:8s} n {n:5d}  hours {s / 3600:8.1f}")
    for o in ("tool", "infra"):
        byc = collections.defaultdict(lambda: [0, 0])
        for r in rs:
            if r["origin"] == o:
                byc[r["cls"]][0] += 1
                byc[r["cls"]][1] += r["secs"]
        out(f"  {o} by class: " + "; ".join(f"{c} {n} ({s / 3600:.0f} h)" for c, (n, s) in sorted(byc.items(), key=lambda kv: -kv[1][0])))
    bys = collections.defaultdict(lambda: [0, 0])
    for r in rs:
        if r["origin"] in ("tool", "infra"):
            bys[r["stage"]][0] += 1
            bys[r["stage"]][1] += r["secs"]
    out("  tool+infra by stage (stage named by the cause line, log name, command or lane; 'setup' = none of them names one): "
        + "; ".join(f"{c} {n} ({s / 3600:.0f} h)" for c, (n, s) in sorted(bys.items(), key=lambda kv: -kv[1][1])))


def wave(coord, out=print):
    st = json.load(open(os.path.join(coord, "autopilot/kit_wave_state.json")))
    by, bst, n = collections.Counter(), collections.Counter(), 0
    for r in st["items"].values():
        reason = str(r.get("reason") or "")
        if r.get("status") not in ("FAIL", "CANCELLED", "RETRY-INFRA"):
            continue
        was = reason.split("was:", 1)[1] if "was:" in reason else ("" if r.get("class") in ("SUPERSEDED", "QUEUE-CANCELLED", "VOLUME", "COUNTED") else reason)
        if not was.strip():
            continue
        n += 1
        v = F.classify(was + " " + str(r.get("q_reason") or ""))
        by[(v.origin, v.cls)] += 1
        if v.origin in ("tool", "infra"):
            bst[str(r.get("stage") or "?")] += 1
    out(f"## wave state: {n} of {len(st['items'])} rows carry the failure text of their LAST attempt (counts only: the record has no failure time)")
    for (o, c), k in by.most_common():
        out(f"  {o:8s} {c:16s} n {k:4d}")
    out("  tool+infra by wave stage: " + "; ".join(f"{c} {k}" for c, k in bst.most_common()))


def kits(files, out=print):
    recs = []
    for f in files:
        for ln in open(f, errors="replace"):
            if ln.startswith("HOSTSCAN "):
                recs += json.loads(ln[9:])
    dead = [r for r in recs if not r["signed"]]
    out(f"## kit dirs on disk (touched in the scan window, not running): {len(recs)}; signed {len(recs) - len(dead)}; not signed {len(dead)}")
    by = collections.defaultdict(lambda: [0, 0.0])
    for r in dead:
        k = (r["origin"], r["cls"], r["last_good"] or "none", r["next"])
        by[k][0] += 1
        by[k][1] += r["built_h"]
    out("  origin   class            last good -> resume from      n   built hours on disk (first to last ORFS log, MEASURED)")
    for (o, c, lg, nx), (n, h) in sorted(by.items(), key=lambda kv: (kv[0][0], -kv[1][0])):
        out(f"  {o:8s} {c:16s} {lg:9s} -> {nx or '-':9s} {n:4d}   {h:8.1f}")
    res = [r for r in dead if r["origin"] in ("tool", "infra")]
    out(f"  resumable now (tool / infra cause): {len(res)} kits holding {sum(r['built_h'] for r in res):.0f} built hours; of them routed "
        f"{sum(1 for r in res if r['routed'])}, with a final database {sum(1 for r in res if r['final'])}, automatic {sum(1 for r in res if r['auto'])}")
    return recs


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["died"]:
        since = a[a.index("--since") + 1] if "--since" in a else ""
        rs = died_rows(a[1], since)
        table(rs, f"DIED posts {min(r['t'] for r in rs)} .. {max(r['t'] for r in rs)}")
        for d in sorted({r["t"][:10] for r in rs})[-2:-1]:
            table([r for r in rs if r["t"][:10] >= d], f"since {d}")
    elif a[:1] == ["wave"]:
        wave(a[1])
    elif a[:1] == ["kits"]:
        kits(a[1:])
    else:
        sys.exit(__doc__)
