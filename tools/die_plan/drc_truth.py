#!/usr/bin/env python3
"""drc_truth: an ABSOLUTE DRC count for a fresh routed database (DRC-TRUTH 12-08, STACK-TOOLS).

Standalone drt::check_drc is not the router's judgement: it marks (class A) the gap between two via pads of ONE net although the
net's own wire fills it, and (class B) a two-net M4 / M5 Metal Spacing measured on one 40 nm via pad although the merged shapes run
parallel far longer.  Every report marker is therefore split into

  class A          single-net marker lying entirely inside that net's own solid metal            (wave through)
  class B          two-net Metal Spacing whose marker run is one via pad (<= 43 nm) while the merged
                   shapes run parallel > 43 nm at >= the minimum gap                              (wave through)
  real candidates  EVERYTHING ELSE: Short, any marker with a pin / instance / obstruction source, Corner Spacing, Min Width,
                   cut layers, uncovered gaps ...  never waved through

COUNT RULE (COORD 12-08): router DRC 0 bound to this database by sha256 AND 0 real candidates.  count_rule() is that rule; the
three numbers (class A, class B, real) are recorded.

  drc_truth.py --odb X.odb [--image IMG] [--threads 8] [--mem 32] [--out result.json]
"""
import argparse
import collections
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OR = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
SCHEMA = "opentallas.drc_truth.v1"
PAD_RUN_NM = 43            # the run a single 40 nm via pad measures; the PRL table judges <= 43 at 25 nm
MIN_GAP_NM = 24
A_RULES = ("Metal Spacing", "Lef58EolKeepOut", "Lef58SpacingEndOfLine")      # the only rules a class A artifact is seen on (DRC-TRUTH)


def parse_report(text):
    """check_drc report -> [dict(rule, srcs, box nm, layer)]; an entry that cannot be read is KEPT as unreadable (counts as real)"""
    out = []
    for e in text.split("violation type: ")[1:]:
        b = re.search(r"bbox = \( *([-\d.]+), *([-\d.]+) *\) - \( *([-\d.]+), *([-\d.]+) *\) on Layer (\S+)", e)
        s = re.search(r"srcs:\s*(.*)", e)
        rule = e.split("\n")[0].strip()
        srcs = s.group(1).split() if s else []
        if not b:
            out.append(dict(rule=rule, srcs=srcs, box=None, layer=None))
            continue
        out.append(dict(rule=rule, srcs=srcs, box=[int(round(float(b.group(i)) * 1000)) for i in range(1, 5)], layer=b.group(5)))
    return out


def area_cov(box, rects):
    """fraction of `box` covered by the union of `rects`; a zero-width marker is a line: covered if every point lies in own metal"""
    x0, y0, x1, y1 = box
    if x1 == x0 or y1 == y0:
        horiz = y1 == y0
        lo, hi = (x0, x1) if horiz else (y0, y1)
        c = y0 if horiz else x0
        iv = sorted(((r[0], r[2]) if horiz else (r[1], r[3])) for r in rects if ((r[1] <= c <= r[3]) if horiz else (r[0] <= c <= r[2])))
        p = lo
        for a, b in iv:
            if a <= p:
                p = max(p, b)
        return 1.0 if p >= hi else 0.0
    xs = sorted({x0, x1} | {min(max(r[i], x0), x1) for r in rects for i in (0, 2)})
    ys = sorted({y0, y1} | {min(max(r[i], y0), y1) for r in rects for i in (1, 3)})
    cov = tot = 0
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            a = (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
            tot += a
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            if any(r[0] <= cx <= r[2] and r[1] <= cy <= r[3] for r in rects):
                cov += a
    return cov / tot if tot else 0


def merged_run(seed, rects, horiz):
    lo, hi = (seed[0], seed[2]) if horiz else (seed[1], seed[3])
    c = (seed[1], seed[3]) if horiz else (seed[0], seed[2])
    ch = True
    while ch:
        ch = False
        for r in rects:
            rc = (r[1], r[3]) if horiz else (r[0], r[2])
            a, b = (r[0], r[2]) if horiz else (r[1], r[3])
            if rc[0] <= c[0] and rc[1] >= c[1] and a <= hi and b >= lo and (a < lo or b > hi):
                lo, hi, ch = min(lo, a), max(hi, b), True
    return lo, hi


def judge(m, need=MIN_GAP_NM):
    """one marker with its `near` shapes ([{box, kind, owner}]) -> (verdict, why); verdict ARTIFACT-A | ARTIFACT-B | REAL-CANDIDATE"""
    if not m.get("box") or not m.get("layer"):
        return "REAL-CANDIDATE", "marker not readable"
    nets = [s[4:] for s in m["srcs"] if s.startswith("net:")]
    other = [s for s in m["srcs"] if not s.startswith("net:")]
    by = collections.defaultdict(list)
    for n in m.get("near", ()):
        o = n["owner"]
        o = o.split(" net=")[1] if " net=" in o else o
        by[o].append(n["box"])
    b = m["box"]
    if m["rule"] == "Short" or other:
        return "REAL-CANDIDATE", "short or non-net source"
    if len(nets) == 1 and (m["rule"] not in A_RULES or not str(m["layer"]).startswith("M")):
        return "REAL-CANDIDATE", "%s on %s is never waved through" % (m["rule"], m["layer"])        # Min Width, Corner Spacing, cut layers
    if len(nets) == 1:
        c = area_cov(b, by.get(nets[0], []))
        if c >= 0.999:
            return "ARTIFACT-A", "inside own solid metal"
        return "REAL-CANDIDATE", "own-metal cover %.2f" % c
    if len(nets) == 2 and m["rule"] == "Metal Spacing":
        horiz = (b[2] - b[0]) >= (b[3] - b[1])
        gap = (b[3] - b[1]) if horiz else (b[2] - b[0])
        runs = []
        for n in nets:
            if horiz:
                cand = [r for r in by.get(n, []) if (r[3] == b[1] or r[1] == b[3]) and r[0] <= b[2] and r[2] >= b[0]]
            else:
                cand = [r for r in by.get(n, []) if (r[2] == b[0] or r[0] == b[2]) and r[1] <= b[3] and r[3] >= b[1]]
            if cand:
                runs.append((min(merged_run(r, by[n], horiz)[0] for r in cand), max(merged_run(r, by[n], horiz)[1] for r in cand)))
        if len(runs) == 2:
            prl = min(runs[0][1], runs[1][1]) - max(runs[0][0], runs[1][0])
            mprl = (b[2] - b[0]) if horiz else (b[3] - b[1])
            if prl > PAD_RUN_NM and gap >= need and mprl <= PAD_RUN_NM:
                return "ARTIFACT-B", "gap %d nm, merged parallel run %d nm, marker run %d nm = via pad" % (gap, prl, mprl)
            return "REAL-CANDIDATE", "gap %d merged run %d" % (gap, prl)
        return "REAL-CANDIDATE", "bounding shapes not found"
    return "REAL-CANDIDATE", "two-net non-spacing"


def classify(marks, need=MIN_GAP_NM):
    """-> dict(report_markers, class_a, class_b, real_candidates, rows, by_rule); a missing geometry dump can never lower `real`"""
    rows, cnt = [], collections.Counter()
    for m in marks:
        v, why = judge(m, need)
        cnt[v] += 1
        rows.append(dict(verdict=v, rule=m["rule"], layer=m.get("layer"), box=m.get("box"), nets=[s[4:] for s in m["srcs"] if s.startswith("net:")], why=why))
    by_rule = collections.Counter("%s %s %s" % (r["verdict"], r["rule"], r["layer"]) for r in rows)
    return dict(report_markers=len(rows), class_a=cnt["ARTIFACT-A"], class_b=cnt["ARTIFACT-B"], real_candidates=cnt["REAL-CANDIDATE"],
                by_rule=dict(sorted(by_rule.items())), real_first=[r for r in rows if r["verdict"] == "REAL-CANDIDATE"][:20])


def count_rule(router_drc, router_sha, odb_sha, truth):
    """COORD 12-08 count rule -> (ok, reason).  router DRC 0 BOUND to this database (same sha256) and 0 real candidates"""
    if not isinstance(router_drc, int) or isinstance(router_drc, bool):
        return False, "router DRC count not recorded"
    if router_drc != 0:
        return False, "router DRC %d" % router_drc
    if not (isinstance(router_sha, str) and len(router_sha) == 64 and router_sha == odb_sha):
        return False, "router count not bound to this database by sha256"
    if isinstance(truth, dict) and truth.get("error"):
        return False, "NOT MEASURED (absolute DRC count did not run: %s)" % truth["error"]
    if not isinstance(truth, dict) or not isinstance(truth.get("real_candidates"), int) or isinstance(truth.get("real_candidates"), bool) or truth["real_candidates"] < 0:
        return False, "no absolute DRC count (drc_truth) recorded"
    if truth["real_candidates"] != 0:
        return False, "%d real DRC candidate(s) (class A %s, class B %s)" % (truth["real_candidates"], truth.get("class_a"), truth.get("class_b"))
    return True, "router 0 bound by sha, 0 real candidates (class A %s, class B %s)" % (truth.get("class_a"), truth.get("class_b"))


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


TIMEOUT_S = int(os.environ.get("OT_DRC_TRUTH_TIMEOUT", "5400"))      # bounded wait of each container step


def run(odb, image="openroad/orfs:asap7lock-ot6", threads=8, mem=32, docker=("docker",), halo=120, work=None, timeout=None):
    """check_drc + geometry dump + classification of one database.  -> result dict (schema, odb_sha256, the three numbers, tool shas)"""
    odb = Path(odb).resolve()
    sha = sha256_file(odb)
    ctx = tempfile.TemporaryDirectory(dir=work) if work else tempfile.TemporaryDirectory(dir=str(odb.parent))
    with ctx as d:
        d = Path(d)
        (d / "c.tcl").write_text("read_db /d/%s\ndrt::check_drc -output_file /w/c.rpt\n" % odb.name)
        (d / "drc_truth_geo.py").write_text((HERE / "drc_truth_geo.py").read_text())
        user = ["--user", "%d:%d" % (os.getuid(), os.getgid())]
        base = list(docker) + ["run", "--rm", "--network", "none", "--memory", "%sg" % mem] + user
        mounts = ["-v", "%s:/d:ro" % odb.parent, "-v", "%s:/w" % d]
        timeout = timeout or TIMEOUT_S
        subprocess.check_call(base + mounts + [image, OR, "-threads", str(threads), "-no_init", "-exit", "/w/c.tcl"], stdout=subprocess.DEVNULL, timeout=timeout)
        rpt = (d / "c.rpt").read_text()
        marks = parse_report(rpt)
        if marks:
            (d / "c.rpt").write_text(rpt)
            subprocess.check_call(base + mounts + ["-e", "ODB=/d/%s" % odb.name, "-e", "RPT=/w/c.rpt", "-e", "OUT=/w/geo.json", "-e", "HALO=%d" % halo,
                                                   image, OR, "-python", "-no_init", "-exit", "/w/drc_truth_geo.py"], stdout=subprocess.DEVNULL, timeout=timeout)
            marks = json.loads((d / "geo.json").read_text())
    res = classify(marks)
    res.update(schema=SCHEMA, odb_sha256=sha, tool_sha256=hashlib.sha256((HERE / "drc_truth.py").read_bytes()).hexdigest(),
               geo_sha256=hashlib.sha256((HERE / "drc_truth_geo.py").read_bytes()).hexdigest())
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--odb", required=True)
    ap.add_argument("--image", default="openroad/orfs:asap7lock-ot6")
    ap.add_argument("--threads", default="8")
    ap.add_argument("--mem", default="32")
    ap.add_argument("--docker", default="docker")
    ap.add_argument("--work", help="scratch directory (default: next to the database)")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    r = run(a.odb, a.image, a.threads, a.mem, tuple(a.docker.split()), work=a.work)
    if a.out:
        Path(a.out).write_text(json.dumps(r, indent=1) + "\n")
    print("DRC_TRUTH markers %d class_a %d class_b %d real %d odb %s" % (r["report_markers"], r["class_a"], r["class_b"], r["real_candidates"], r["odb_sha256"][:12]))
    return 0 if r["real_candidates"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
