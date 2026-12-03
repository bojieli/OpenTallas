#!/usr/bin/env python3
"""route_bind: tie the router's DRC record to the exact final database a sign-off signs (SIGNOFF-INTEG A 12-03).

The sign-off's DRC count is the router's own report.  A database edited after detail routing without a re-route kept the old count
(dsfd_node_NNfd 673d5d49: SIGNED with 3 real Lef58EolKeepOut markers).  signoff.py calls bind() for every sign-off; the result is
checks.drc of the record.  Order:

  1 seed = a routed checkpoint beside the signed database that is ANCHORED to the router run: its sha1 is the one ORFS printed for
    5_2_route.odb in logs/.../5_2_route.log, or a router receipt names its sha256.  A checkpoint that was replaced later is not a seed.
  2 signed database byte-identical to the seed                                                -> BOUND-IDENTICAL
  3 a receipt (route_binding.json beside the database, or an earlier sign-off record of the kit) names the sha256 of the signed
    database                                                                                   -> BOUND-RECEIPT
  4 routed-geometry digest of seed and signed database equal (route_digest.py)                 -> BOUND-GEOMETRY
  5 else drt::check_drc on both: ADDED = final - seed (multiset); count = report count + added -> RECHECKED
    (a bare check_drc is not comparable with zero: it marks same-net line ends on clean routes)
  otherwise                                                                                    -> UNBOUND: the drc check is NOT RUN

CLI:  route_bind.py receipt --odb ROUTED.odb --drc-rpt RPT --tool NAME    a tool that RE-ROUTED a database names it
      route_bind.py status --run-dir KIT/run                              which checkpoint is anchored (no OpenROAD)"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import post_edit_drc as PED  # noqa: E402

SCHEMA = "opentallas.route_binding.v1"
RECEIPT = "route_binding.json"
ROUTED_COPY = "5_2_route.odb.routed"          # where an editing tool keeps the router's own database when it replaces 5_2_route.odb
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
VERIFIED = ("BOUND-IDENTICAL", "BOUND-GEOMETRY", "BOUND-RECEIPT", "RECHECKED")
UNBOUND = "route DRC record not bound to the final database"
LOG_HASH = re.compile(r"^5_2_route\s+\.odb\s+\S+\s+\S+\s+([0-9a-f]{20})\s*$", re.M)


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


def route_log(base):
    """logs/.../base/5_2_route.log of a results base (<x>/results/<platform>/<design>/base), else None"""
    p = Path(base).resolve().parts
    for i in range(len(p) - 4, -1, -1):
        if p[i] == "results":
            q = Path(*p[:i], "logs", *p[i + 1:], "5_2_route.log")
            return q if q.is_file() else None
    return None


def logged_route_sha1(base):
    lg = route_log(base)
    if lg is None:
        return None
    h = LOG_HASH.findall(lg.read_text(errors="replace"))
    return h[-1] if h else None


def receipts(base):
    try:
        d = json.loads((Path(base) / RECEIPT).read_text())
        return [e for e in d["entries"] if isinstance(e, dict)] if d.get("schema") == SCHEMA else []
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return []


def add_receipt(base, entry):
    """append one entry to <base>/route_binding.json (atomic replace: never written through a hard link)"""
    base = Path(base)
    keep = [e for e in receipts(base) if (e.get("odb_sha256"), e.get("kind")) != (entry.get("odb_sha256"), entry.get("kind"))]
    p = base / RECEIPT
    tmp = base / (RECEIPT + ".tmp%d" % os.getpid())
    tmp.write_text(json.dumps(dict(schema=SCHEMA, entries=keep + [dict(entry, at=entry.get("at") or now())]), indent=1) + "\n")
    os.replace(tmp, p)
    return p


def router_receipt(odb, drc_rpt, tool, drc=None):
    """a tool that ran the router on `odb` (the exact bytes it wrote) names them with the router's own DRC count"""
    if drc is None:
        drc = len(re.findall(r"violation type", Path(drc_rpt).read_text(errors="replace")))
    return add_receipt(Path(odb).parent, dict(kind="router", odb=Path(odb).name, odb_sha256=sha256(odb), drc=int(drc),
                                              tool=tool, how="detailed route of exactly this database; count = its DRC report"))


def candidates(base, final):
    base = Path(base)
    names = ["5_2_route.odb", ROUTED_COPY] + sorted(p.name for p in base.glob("5_2_route*odb*")) + ["5_route.odb"]
    out = []
    for n in dict.fromkeys(names):
        p = base / n
        if p.is_file():
            out.append(p)
    return out


def find_seed(base, final):
    """-> (seed dict or None, [names of checkpoints present but not anchored]).  seed: path, sha256, anchor, receipt_drc"""
    logged = logged_route_sha1(base)
    router = {e.get("odb_sha256"): e for e in receipts(base) if e.get("kind") == "router"}
    unanchored = []
    for p in candidates(base, final):
        if logged and _hash(p, "sha1").startswith(logged):
            return dict(path=str(p), sha256=sha256(p), anchor="router log sha1 %s (5_2_route.log)" % logged, receipt_drc=None), unanchored
        if router:
            s = sha256(p)
            if s in router:
                e = router[s]
                return dict(path=str(p), sha256=s, anchor="router receipt of %s" % e.get("tool"), receipt_drc=e.get("drc")), unanchored
        unanchored.append(p.name)
    return None, unanchored


def record_paths(base, kit):
    """earlier sign-off records that may carry a verified binding of this database"""
    out = []
    for d in [kit, Path(base)]:
        if d:
            out += glob.glob(os.path.join(glob.escape(str(d)), "signoff*", "signoff.json"))
    out += glob.glob(os.path.join(glob.escape(str(base)), "signoff.json"))
    return sorted(set(out))


def find_receipt(base, kit, odb_sha):
    """the verified binding of exactly these database bytes -> dict(path, kind, drc, added) or None"""
    found = []
    for e in receipts(base):
        if e.get("odb_sha256") != odb_sha or not isinstance(e.get("drc"), int):
            continue
        if e.get("kind") == "router" or (e.get("kind") in ("signoff", "post_edit") and e.get("state") in VERIFIED):
            found.append(dict(path=str(Path(base) / RECEIPT), kind=e["kind"], drc=e["drc"], added=int(e.get("added") or 0),
                              how=e.get("how")))
    for p in record_paths(base, kit):
        try:
            b = json.loads(Path(p).read_text())["route"]["binding"]
        except (OSError, ValueError, KeyError, TypeError):
            continue
        if isinstance(b, dict) and b.get("schema") == SCHEMA and b.get("odb_sha256") == odb_sha and b.get("state") in VERIFIED \
                and isinstance(b.get("drc"), int):
            found.append(dict(path=p, kind="record", drc=b["drc"], added=int(b.get("added") or 0), how=b.get("state")))
    return max(found, key=lambda x: x["drc"]) if found else None


def docker_cmd(docker, image, mounts, args, env=None):
    cmd = shlex.split(docker) + ["run", "--rm", "--network", "none", "--user", "%d:%d" % (os.getuid(), os.getgid())]
    for h, g, ro in mounts:        # --mount, not -v: -v silently creates a root-owned directory for a source that has vanished
        cmd += ["--mount", "type=bind,source=%s,target=%s%s" % (h, g, ",readonly" if ro else "")]
    for k, v in (env or {}).items():
        cmd += ["-e", "%s=%s" % (k, v)]
    return cmd + [image, OPENROAD] + args


def run_logged(cmd, log):
    with open(log, "w") as f:
        return subprocess.call(cmd, stdout=f, stderr=subprocess.STDOUT)


def geometry_digest(seed, final, work, image, docker, runner):
    shutil.copyfile(HERE / "route_digest.py", work / "route_digest.py")
    out = work / "digest.json"
    out.unlink(missing_ok=True)
    cmd = docker_cmd(docker, image, [(seed, "/in/seed.odb", True), (final, "/in/final.odb", True), (work, "/w", False)],
                     ["-python", "-no_init", "-exit", "/w/route_digest.py"],
                     dict(OT_RD_SEED="/in/seed.odb", OT_RD_FINAL="/in/final.odb", OT_RD_OUT="/w/digest.json", OT_RD_TMP="/w/tmp"))
    rc = runner(cmd, work / "digest.log")
    if rc or not out.is_file():
        raise RuntimeError("geometry digest did not run (rc %s, %s)" % (rc, work / "digest.log"))
    d = json.loads(out.read_text())
    if d.get("schema") != "opentallas.route_digest.v1" or not isinstance(d.get("equal"), bool):
        raise RuntimeError("geometry digest wrote no usable record (%s)" % out)
    return d


def check_drc(odb, tag, work, image, docker, runner):
    """drt::check_drc of one database -> report text"""
    rpt = work / (tag + ".drc.rpt")
    rpt.unlink(missing_ok=True)
    (work / (tag + ".tcl")).write_text("read_db /in/%s.odb\ndrt::check_drc -output_file /w/%s.drc.rpt\nputs OT_CHECK_DRC_DONE\n" % (tag, tag))
    log = work / (tag + ".drc.log")
    rc = runner(docker_cmd(docker, image, [(odb, "/in/%s.odb" % tag, True), (work, "/w", False)],
                           ["-threads", str(min(8, os.cpu_count() or 8)), "-no_init", "-exit", "/w/%s.tcl" % tag]), log)
    if rc or not rpt.is_file() or "OT_CHECK_DRC_DONE" not in log.read_text(errors="replace"):
        raise RuntimeError("drt::check_drc of the %s database did not run (rc %s, %s)" % (tag, rc, log))
    return rpt.read_text(errors="replace")


def bind(odb, base, kit, report_drc, report_source, out, image, docker="sudo docker", runner=run_logged):
    """-> the route binding record of the signed database `odb` (never raises; a failure is UNBOUND)"""
    b = dict(schema=SCHEMA, state="UNBOUND", odb=str(odb), odb_sha256=None, seed=None, digest=None, added=None, markers=None,
             receipt=None, report_drc=report_drc, report_source=report_source, drc=None, source=None, reason=None, at=now())
    try:
        odb, base = Path(odb), Path(base)
        b["odb_sha256"] = sha256(odb)
        seed, unanchored = find_seed(base, odb)
        if seed:
            b["seed"] = {k: seed[k] for k in ("path", "sha256", "anchor")}
        seed_count = None if report_drc is None else max(report_drc, (seed or {}).get("receipt_drc") or 0)

        def done(state, drc, how, added=None):
            b.update(state=state, drc=drc, added=added, source="%s; %s" % (report_source, how))
            return b

        if seed and seed["sha256"] == b["odb_sha256"]:
            return done("BOUND-IDENTICAL", seed_count, "signed DB is byte-identical to the router DB (%s)" % seed["anchor"])
        r = find_receipt(base, kit, b["odb_sha256"])
        if r:
            b["receipt"] = r
            drc = r["drc"] if report_drc is None else max(report_drc, r["drc"])
            if report_drc is None:
                b["report_source"] = "receipt"
            return done("BOUND-RECEIPT", drc, "receipt for these DB bytes: %s %s" % (r["kind"], r["path"]), r["added"])
        if not seed:
            b["reason"] = "%s (%s)" % (UNBOUND, "route checkpoint(s) %s present but not the router's own output (sha1 / receipt mismatch), "
                                       "no binding receipt" % ", ".join(unanchored) if unanchored else
                                       "no route checkpoint, no binding receipt")
            return b
        work = (Path(out) / "route_binding").resolve()
        work.mkdir(parents=True, exist_ok=True)
        b["digest"] = geometry_digest(seed["path"], odb, work, image, docker, runner)
        if b["digest"]["equal"]:
            return done("BOUND-GEOMETRY", seed_count, "route DB geometry == final DB (%d post-route filler instances; %s)"
                        % (b["digest"].get("added_fillers") or 0, seed["anchor"]), 0)
        a = check_drc(seed["path"], "seed", work, image, docker, runner)
        c = check_drc(odb, "final", work, image, docker, runner)
        new = PED.drc_markers(c) - PED.drc_markers(a)
        n = sum(new.values())
        entries = PED.raw_entries(c, new)
        (work / "added_markers.rpt").write_text("".join(entries))
        b["markers"] = dict(file=str(work / "added_markers.rpt"), seed=sum(PED.drc_markers(a).values()),
                            final=sum(PED.drc_markers(c).values()), added=sorted(new.elements())[:50])
        return done("RECHECKED", None if seed_count is None else seed_count + n,
                    "final DB differs from the router DB (%s): check_drc added %d markers" %
                    (",".join(sorted(b["digest"].get("difference") or {})), n), n)
    except Exception as exc:  # noqa: BLE001 - fail closed: the drc check is NOT RUN
        b["state"], b["drc"] = "UNBOUND", None
        b["reason"] = "%s (re-check failed: %s: %s)" % (UNBOUND, type(exc).__name__, str(exc)[:300])
        return b


def remember(base, b):
    """a sign-off leaves its verified binding beside the database for a later re-sign without the route checkpoint"""
    if b.get("state") not in VERIFIED or b.get("state") == "BOUND-RECEIPT" or not isinstance(b.get("drc"), int):
        return None
    try:
        return add_receipt(base, dict(kind="signoff", odb_sha256=b["odb_sha256"], state=b["state"], drc=b["drc"], added=b.get("added") or 0,
                                      tool="signoff.py", how=b.get("source")))
    except OSError:
        return None


def keep_routed(src_base, dst_base):
    """before a tool replaces (or leaves behind) the router's database: put the anchored checkpoint of src_base into dst_base as
    ROUTED_COPY, so the sign-off can compare the edited result with it.  -> path or None"""
    seed, _ = find_seed(src_base, None)
    dst = Path(dst_base) / ROUTED_COPY
    if not seed or dst.exists():
        return None
    shutil.copy2(seed["path"], dst)
    if "receipt" in seed["anchor"]:
        add_receipt(dst_base, dict(kind="router", odb=dst.name, odb_sha256=seed["sha256"], drc=int(seed["receipt_drc"] or 0),
                                   tool="copied checkpoint", how=seed["anchor"]))
    return dst


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("receipt")
    r.add_argument("--odb", required=True)
    r.add_argument("--drc-rpt", required=True)
    r.add_argument("--tool", required=True)
    s = sub.add_parser("status")
    s.add_argument("--base", required=True, help="results base that holds the signed database")
    a = ap.parse_args(argv)
    if a.cmd == "receipt":
        print(router_receipt(a.odb, a.drc_rpt, a.tool))
        return 0
    seed, unanchored = find_seed(a.base, None)
    print(json.dumps(dict(seed=seed, unanchored=unanchored, logged_sha1=logged_route_sha1(a.base))))
    return 0 if seed else 1


if __name__ == "__main__":
    sys.exit(main())
