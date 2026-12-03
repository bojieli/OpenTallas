#!/usr/bin/env python3
"""post_edit_drc: router DRC of a routed database that was EDITED after detail routing (S81-NNCORE 12-03).

The sign-off takes its DRC count from the router's own report (5_2_route.json / 5_route_drc.rpt).  A tool that edits wires or pins in the
routed database afterwards (patch stubs, tip trim, pin-box removal) leaves that report describing the OLD geometry, so the sign-off can
read DRC 0 over real new markers (dsfd_node_NNfd 673d5d49: SIGNED with 3 Lef58EolKeepOut markers).  A standalone drt::check_drc cannot be
compared with zero: it marks same-net line ends on solid merged metal that the router's session does not (NNfd: 15 on a clean route, also
right after detailed_route in the same session).  So the seed and the edited database are both checked and the ADDED markers are written
into the run's route record, which the sign-off then fails on.

Since SIGNOFF-INTEG A (12-03) the sign-off runs the same comparison by itself on every database it signs (route_bind.py), so no
editing tool has to call this; it remains for checking an edit early.  With a router-anchored seed it also leaves a receipt, kept as
evidence only: it holds no open check, so the sign-off does not bind on it (route_bind.find_receipt).

  python3 -I post_edit_drc.py --seed SEED.odb --edited EDITED.odb --run-dir KIT/run [--image IMG] [--threads 8] [--mem 32]
exit 0 = no added marker, 1 = added markers (written into KIT/run), other = the check did not run."""
import argparse, collections, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

OR = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"


def drc_markers(text):
    """TritonRoute check_drc report -> Counter of one-line markers (type | srcs | bbox)"""
    return collections.Counter(" | ".join(x.strip() for x in e.strip().split("\n")) for e in text.split("violation type: ")[1:])


def raw_entries(text, added):
    """report entries (verbatim) of the added markers"""
    left, out = collections.Counter(added), []
    for e in text.split("violation type: ")[1:]:
        k = " | ".join(x.strip() for x in e.strip().split("\n"))
        if left[k] > 0:
            left[k] -= 1
            out.append("violation type: " + e.rstrip("\n") + "\n")
    return out


def record(run, entries):
    """add the entries to the run's route DRC report and count; nothing is ever removed or lowered"""
    n = len(entries)
    rpts = list(Path(run).glob("reports/asap7/*/base/5_route_drc.rpt"))
    logs = list(Path(run).glob("logs/asap7/*/base/5_2_route.json"))
    if not rpts:
        raise SystemExit("post_edit_drc: no 5_route_drc.rpt under %s" % run)
    for p in rpts:
        old = p.read_text()
        p.unlink()                       # never write through a hard link into the seed kit
        p.write_text(old + "".join(entries))
    for p in logs:
        m = json.loads(p.read_text())
        m["detailedroute__route__drc_errors"] = int(m.get("detailedroute__route__drc_errors", 0)) + n
        m["post_edit_drc__added"] = n
        p.unlink()
        p.write_text(json.dumps(m, indent=2) + "\n")


def receipt(seed, edited, run, added):
    """when SEED is the router's own checkpoint and RUN is the run that routed it, name the edited bytes beside them for the
    sign-off, with the recorded report as evidence.  Anything unclear: no receipt (the sign-off judges the edited DB itself)."""
    import route_bind as RB

    def no(why):
        print("POST_EDIT_DRC no receipt: " + why)
        return None
    sb = os.path.dirname(os.path.abspath(seed))
    s, why = RB.find_seed(sb, None)
    if not s or s["sha256"] != RB.sha256(seed):
        return no("the seed is not an anchored router checkpoint (%s)" % why)
    logs = list(Path(run).glob("logs/asap7/*/base/5_2_route.json"))
    rpts = list(Path(run).glob("reports/asap7/*/base/5_route_drc.rpt"))
    if len(logs) != 1 or len(rpts) != 1:
        return no("%s does not hold exactly one route record and report" % run)
    lg = logs[0].with_name("5_2_route.log")
    h = RB.LOG_HASH.findall(lg.read_text(errors="replace")) if lg.is_file() else []
    if not h or not RB._hash(seed, "sha1").startswith(h[-1]):
        return no("the route log of %s does not name the seed: the record is not this seed's run" % run)
    m = json.loads(logs[0].read_text())
    if "detailedroute__route__drc_errors" not in m:
        return no("the route record holds no DRC count")
    drc = int(m["detailedroute__route__drc_errors"])             # record() has added the new markers
    text = rpts[0].read_text(errors="replace")
    if RB.n_markers(text) != drc:
        return no("the route record counts %d, its report holds %d" % (drc, RB.n_markers(text)))
    base = os.path.dirname(os.path.abspath(edited))
    es = RB.sha256(edited)
    return RB.add_receipt(base, dict(kind="post_edit", odb=os.path.basename(edited), odb_sha256=es, state="RECHECKED", drc=drc,
                                     added=added, antenna=None, tool="post_edit_drc.py", evidence=RB.write_evidence(base, es, text, lg),
                                     how="check_drc seed %s vs edited: %d added" % (s["sha256"][:12], added)))


def check(odb, image, threads, mem):
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(odb))) as d:
        (Path(d) / "c.tcl").write_text("read_db /d/%s\ndrt::check_drc -output_file /w/c.rpt\n" % os.path.basename(odb))
        subprocess.check_call(["docker", "run", "--rm", "--network", "none", "--memory", "%sg" % mem, "--user", "%d:%d" % (os.getuid(), os.getgid()),
                               "-v", "%s:/d:ro" % os.path.dirname(os.path.abspath(odb)), "-v", "%s:/w" % d, image, OR, "-threads", str(threads),
                               "-no_init", "-exit", "/w/c.tcl"], stdout=subprocess.DEVNULL)
        return (Path(d) / "c.rpt").read_text()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", required=True)
    ap.add_argument("--edited", required=True)
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--image", default="openroad/orfs:asap7lock")
    ap.add_argument("--threads", default="8")
    ap.add_argument("--mem", default="32")
    a = ap.parse_args(argv)
    seed, new = check(a.seed, a.image, a.threads, a.mem), check(a.edited, a.image, a.threads, a.mem)
    added = drc_markers(new) - drc_markers(seed)
    n = sum(added.values())
    print("POST_EDIT_DRC seed", sum(drc_markers(seed).values()), "edited", sum(drc_markers(new).values()), "added", n)
    if n:
        record(a.run_dir, raw_entries(new, added))
    receipt(a.seed, a.edited, a.run_dir, n)
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main())
