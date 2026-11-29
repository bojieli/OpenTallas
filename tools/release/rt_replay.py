#!/usr/bin/env python3
"""rt_replay: offline replay of past rt/current moves through the qualified-release gate (TOOL-RELEASE acceptance).

  rt_replay.py run --moves MOVES.txt --repo GITDIR --rt-root RT --scratch DIR --out REPORT.json [--suite S] [--only ID,..] [--jobs N]
  rt_replay.py table REPORT.json

MOVES.txt: one "<time> <sha12> <full sha>" line per rt/current move (from RT/history.log "hub current" lines), oldest first.
Each snapshot is RT/<sha12> when it still exists, else a minimal export of the files the probes read (git archive of
tools/autopilot/*.py, tools/die_plan/*.py) into SCRATCH/<sha12>.  Every probe check of the suite runs once per distinct content
(a sha256 of the files it reads), against the snapshot itself and, for differential parts, its predecessor.

Two views in the report:
  matrix    per move, the state of each check with ref = the immediately preceding move (which move introduced / cleared a defect)
  gated     the RT/current trajectory had the gate been live: ref = the last promoted snapshot; a move is promoted only when every
            check passes (die compat checks are judged in their own replay, see --die-pairs in the lane report)
"""
import argparse
import concurrent.futures as CF
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rt_qualify as Q  # noqa: E402

READS = {   # probe -> files of the snapshot it reads (content key)
    "bootstrap_multisource": ["tools/autopilot/autopilot.py", "tools/autopilot/signoff_chain.py"],
    "kit_rebase": ["tools/die_plan/bind.py"],
    "pvr_receipt": ["tools/autopilot/plan_visual_review.py"],
}
EXPORT = [":(glob)tools/autopilot/*.py", ":(glob)tools/die_plan/*.py"]


def snapshot(sha12, full, rt_root, scratch, repo):
    d = Path(rt_root) / sha12
    if (d / "tools/autopilot/autopilot.py").is_file():
        return d
    d = Path(scratch) / sha12
    if (d / "tools/autopilot/autopilot.py").is_file():
        return d
    d.mkdir(parents=True, exist_ok=True)
    arc = subprocess.run(["git", "-C", str(repo), "archive", "--format=tar", full, *EXPORT], capture_output=True, check=True).stdout
    subprocess.run(["tar", "-C", str(d), "-xf", "-"], input=arc, check=True)
    return d


def key(d, probe):
    h = hashlib.sha256()
    for rel in READS.get(probe, []):
        p = Path(d) / rel
        h.update(rel.encode() + b"\0" + (p.read_bytes() if p.is_file() else b"<missing>"))
    return h.hexdigest()


def run(a):
    suite = Q.load_suite(a.suite)
    checks = [c for c in Q.select(suite["checks"], "fast", [x for x in a.only.split(",") if x] or None) if c["kind"] == "probe"]
    moves = [l.split() for l in Path(a.moves).read_text().splitlines() if l.strip()]
    snaps = {}
    for t, s12, full in moves:
        snaps[s12] = snapshot(s12, full, a.rt_root, a.scratch, a.repo)
    cache = {}
    work = Path(a.scratch) / "work"

    def job(c, cand, ref):
        k = (c["id"], key(cand, c["probe"]), key(ref, c["probe"]) if (ref and "ref" in json.dumps(c.get("args", {}))) else "")
        if k in cache:
            return k, cache[k]
        r = Q.run_probe(c, str(cand), str(work / Path(cand).name / c["id"]), int(c.get("timeout_s", 300)), ref=str(ref) if ref else "")
        return k, r

    # matrix: every move against its predecessor; distinct content keys only
    todo = {}
    prev = None
    for t, s12, full in moves:
        for c in checks:
            ref = snaps[prev] if prev else None
            k = (c["id"], key(snaps[s12], c["probe"]), key(ref, c["probe"]) if (ref and "ref" in json.dumps(c.get("args", {}))) else "")
            todo.setdefault(k, (c, snaps[s12], ref))
        prev = s12
    with CF.ThreadPoolExecutor(max_workers=a.jobs) as ex:
        for k, r in ex.map(lambda v: job(*v), todo.values()):
            cache[k] = r
    matrix = []
    prev = None
    for t, s12, full in moves:
        row = {"time": t, "rt": s12, "full": full, "checks": {}}
        for c in checks:
            ref = snaps[prev] if prev else None
            k = (c["id"], key(snaps[s12], c["probe"]), key(ref, c["probe"]) if (ref and "ref" in json.dumps(c.get("args", {}))) else "")
            r = cache[k]
            row["checks"][c["id"]] = {"status": r["status"], "detail": r.get("detail", "")[:240]}
        matrix.append(row)
        prev = s12
    # gated trajectory: promoted only when every probe passes (golden probes do not depend on the ref beyond pvr EXACT)
    promoted, traj = moves[0][1], []
    for row in matrix:
        green = all(v["status"] == "PASS" for v in row["checks"].values())
        if green:
            promoted = row["rt"]
        traj.append({"time": row["time"], "rt": row["rt"], "verdict": "GREEN" if green else "RED", "current": promoted,
                     "red": [k for k, v in row["checks"].items() if v["status"] != "PASS"]})
    rep = {"moves": len(moves), "checks": [c["id"] for c in checks], "distinct_runs": len(cache), "matrix": matrix, "gated": traj}
    Path(a.out).write_text(json.dumps(rep, indent=1) + "\n")
    table(rep)


def table(rep):
    ids = rep["checks"]
    print("time                       rt            " + "  ".join(f"{i[:14]:14s}" for i in ids) + "  gated-current")
    last = None
    for row, g in zip(rep["matrix"], rep["gated"]):
        states = tuple(row["checks"][i]["status"] for i in ids)
        if states == last:
            continue                                       # print only the moves where some check changes state
        last = states
        print(f"{row['time'][:25]:26s} {row['rt']}  " + "  ".join(f"{s:14s}" for s in states) + f"  {g['current']}")
    reds = sum(1 for g in rep["gated"] if g["verdict"] == "RED")
    print(f"{rep['moves']} moves, {reds} rejected, {rep['moves'] - reds} promotable, {rep['distinct_runs']} distinct probe runs")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--moves", required=True)
    r.add_argument("--repo", required=True)
    r.add_argument("--rt-root", required=True)
    r.add_argument("--scratch", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--suite")
    r.add_argument("--only", default="")
    r.add_argument("--jobs", type=int, default=6)
    t = sub.add_parser("table")
    t.add_argument("report")
    a = ap.parse_args()
    if a.cmd == "table":
        return table(json.loads(Path(a.report).read_text()))
    return run(a)


if __name__ == "__main__":
    sys.exit(main())
