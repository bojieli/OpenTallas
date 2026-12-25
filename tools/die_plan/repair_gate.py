#!/usr/bin/env python3
"""repair_gate: restore the wire types a reroute froze, and GATE-5 (net-count equality) on the repaired database.

SIGN-QC-HEAD-R2 / CLOSURE-DRC 12-19: the reroute re-encodes every clock-pattern net FIXED (ot_clk_fix_wire, so DRT cannot rip it)
and writes the database without the in-session restore.  A database counted at rt needs those wires back at ROUTED.

  repair_gate.py restore --base BASE.odb --in REPAIRED.odb --out OUT.odb [--image IMG]
      every net whose wire is typed FIXED (ot_clk_wire_types 64) in REPAIRED and ROUTED (96) in BASE is re-encoded ROUTED with the same
      opcode stream; nothing else changes (a net FIXED in the base stays FIXED).  Prints `OT_RESTORE restored N unchanged M failed K`.
      OUT is written only when K == 0.  exit 0 restored, 1 when K > 0 or no OUT, 2 when the restore did not run.
  repair_gate.py gate5 --base BASE.odb --db OUT.odb [--nets NETS.txt] [--route-log LOG] [--image IMG] [--out RECEIPT.json]
      prints a JSON receipt (base sha256, db sha256, image id, counts, verdict) and exits 0 PASS, 1 FAIL, 2 NOT_RUN.
      PASS needs ALL of: signal nets (non-special, non-PG, >= 2 connections) equal to the base; wired >= base wired; open == 0;
      every net of NETS.txt present and wired; 0 lines matching STA-0361|not found|no pins in LOG (when given).

Default image: openroad/orfs:asap7lock (repo convention, OT_ORFS_IMAGE overrides).  The fleet chains run asap7lock-ot6: pass
`--image openroad/orfs:asap7lock-ot6` there (the receipt records the image id actually used).  `restore --clk-freeze-tcl PATH` names a host
file sourced in place of /dp/clk_freeze.tcl (default unchanged).

GATE-5 fails closed: a verdict that did not look at anything is NOT_RUN (exit 2), never PASS and never FAIL: zero signal nets in either
database, a missing count key, or `--nets` given but empty / without its counts.

The database work runs in the OpenROAD image (docker, no network); the die_plan dir is mounted read-only at /dp.  A count that
cannot be taken is NOT_RUN, never a pass."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_IMAGE = os.environ.get("OT_ORFS_IMAGE", "openroad/orfs:asap7lock")
OR_BIN = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
LOG_BAD = re.compile(r"STA-0361|not found|no pins")
RESTORE_RE = re.compile(r"^OT_RESTORE restored (\d+) unchanged (\d+) failed (\d+)\s*$")


def docker_bin():
    try:
        if subprocess.run(["docker", "ps"], capture_output=True).returncode == 0:
            return ["docker"]
    except OSError:
        pass
    return ["sudo", "docker"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


class Mounts:
    """host directory -> /mN inside the container (several files from one directory share one mount); .rw marks writable dirs"""

    def __init__(self):
        self.dirs = {}

    def path(self, p, rw=False):
        p = Path(p).resolve()
        d = str(p.parent)
        if d not in self.dirs:
            self.dirs[d] = ["/m%d" % len(self.dirs), False]
        if rw:
            self.dirs[d][1] = True
        return "%s/%s" % (self.dirs[d][0], p.name)

    def argv(self):
        a = []
        for d, (m, rw) in self.dirs.items():
            a += ["-v", "%s:%s%s" % (d, m, "" if rw else ":ro")]
        return a


def docker_argv(mounts, env, cmd, image, mem_gb=64, cpus=2, dk=None, tool_dir=None):
    a = list(dk if dk is not None else ["docker"]) + ["run", "--rm", "--network", "none", "--cpus=%s" % cpus,
        "--memory=%sg" % mem_gb, "--memory-swap=%sg" % mem_gb, "-u", "%d:%d" % (os.getuid(), os.getgid()),
        "-v", "%s:/dp:ro" % Path(tool_dir or HERE).resolve()] + mounts.argv()
    for k, v in env.items():
        a += ["-e", "%s=%s" % (k, v)]
    return a + [image] + cmd


def image_id(image, runner=subprocess.run, dk=None):
    try:
        r = runner(list(dk if dk is not None else ["docker"]) + ["image", "inspect", "-f", "{{.Id}}", image], capture_output=True, text=True)
    except OSError:
        return None
    return r.stdout.strip()[-64:][:12] if r.returncode == 0 and r.stdout.strip() else None


def _or(script_args, mounts, env, image, runner, dk, tool_dir, mem_gb, cpus, python=False):
    cmd = [OR_BIN, "-no_init"] + (["-python"] if python else []) + ["-exit"] + script_args
    return runner(docker_argv(mounts, env, cmd, image, mem_gb, cpus, dk, tool_dir), capture_output=True, text=True)


def restore(base, repaired, out, image=DEFAULT_IMAGE, runner=subprocess.run, dk=None, tool_dir=None, mem_gb=64, cpus=2, clk_freeze=None):
    """-> dict(status RESTORED | FAILED | NOT_RUN, restored, unchanged, failed, ...).  OUT exists only on RESTORED."""
    base, repaired, out = Path(base), Path(repaired), Path(out)
    for p in (base, repaired):
        if not p.is_file():
            return dict(status="NOT_RUN", reason="database %s missing" % p)
    if out.exists():
        out.unlink()                            # a stale OUT must never answer for this restore
    dk = dk if dk is not None else docker_bin()
    types = out.with_name(out.name + ".base_types.txt")
    if types.exists():
        types.unlink()
    m = Mounts()
    extra = {"OT_CLK_FREEZE_TCL": m.path(clk_freeze)} if clk_freeze else {}
    r1 = _or(["/dp/repair_gate_types.tcl"], m, dict(OT_IN=m.path(base), OT_TYPES=m.path(types, rw=True), **extra), image, runner, dk, tool_dir, mem_gb, cpus)
    if r1.returncode != 0 or not types.is_file():
        return dict(status="NOT_RUN", reason="base wire-type dump failed rc %s" % r1.returncode, log=(r1.stdout or "")[-400:] + (r1.stderr or "")[-400:])
    m = Mounts()
    extra = {"OT_CLK_FREEZE_TCL": m.path(clk_freeze)} if clk_freeze else {}
    r2 = _or(["/dp/repair_gate_restore.tcl"], m, dict(OT_IN=m.path(repaired), OT_OUT=m.path(out, rw=True), OT_TYPES=m.path(types), **extra),
             image, runner, dk, tool_dir, mem_gb, cpus)
    lines = [ln for ln in (r2.stdout or "").splitlines() if ln.startswith("OT_RESTORE")]
    cnt = None
    for ln in lines:
        mm = RESTORE_RE.match(ln)
        if mm:
            cnt = tuple(int(x) for x in mm.groups())
    if cnt is None:
        return dict(status="NOT_RUN", reason="no OT_RESTORE count line, rc %s" % r2.returncode, log=(r2.stdout or "")[-400:] + (r2.stderr or "")[-400:])
    res = dict(restored=cnt[0], unchanged=cnt[1], failed=cnt[2], fails=[ln for ln in lines if ln.startswith("OT_RESTORE FAIL")][:20],
               base_sha256=sha256(base), in_sha256=sha256(repaired), image=image_id(image, runner, dk))
    if cnt[2] > 0 or not out.is_file():
        if out.exists():
            out.unlink()                        # K > 0 never leaves a database behind
        return dict(res, status="FAILED")
    return dict(res, status="RESTORED", out_sha256=sha256(out))


def count_nets(db, nets=None, image=DEFAULT_IMAGE, runner=subprocess.run, dk=None, tool_dir=None, mem_gb=64, cpus=2):
    m = Mounts()
    args = ["/dp/repair_gate_netcount.py", m.path(db)] + ([m.path(nets)] if nets else [])
    r = _or(args, m, {}, image, runner, dk, tool_dir, mem_gb, cpus, python=True)
    for ln in (r.stdout or "").splitlines():
        if ln.startswith("NETCOUNT "):
            try:
                return json.loads(ln[9:])
            except ValueError:
                break
    return None


class CannotCount(ValueError):
    """the counts do not allow a verdict (nothing was looked at): NOT_RUN, exit 2"""


def evaluate(base, out, log_hits=None, need_nets=False):
    """GATE-5 terms from the two NETCOUNT dicts (out carries the nets_* keys when a NETS list was given) -> (ok, {term: bool}).
    PASS needs every term.  Raises CannotCount when a count is absent or looked at nothing (0 signal nets, empty NETS list)."""
    for nm, d in (("base", base), ("db", out)):
        for k in ("signal_nets", "wired", "open"):
            if not isinstance(d.get(k), int) or isinstance(d.get(k), bool):
                raise CannotCount("%s count '%s' missing" % (nm, k))
        if d["signal_nets"] <= 0:
            raise CannotCount("%s has 0 signal nets: nothing was counted" % nm)
    if need_nets:
        for k in ("nets_listed", "nets_missing", "nets_unwired"):
            if not isinstance(out.get(k), int):
                raise CannotCount("NETS count '%s' missing" % k)
        if out["nets_listed"] <= 0:
            raise CannotCount("NETS list is empty: no net was checked")
    terms = {
        "signal_nets_equal": out["signal_nets"] == base["signal_nets"],
        "wired_not_below_base": out["wired"] >= base["wired"],
        "open_zero": out["open"] == 0,
        "listed_nets_present_and_wired": out.get("nets_missing", 0) == 0 and out.get("nets_unwired", 0) == 0,
        "route_log_clean": not log_hits,
    }
    ok = (terms["signal_nets_equal"] and terms["wired_not_below_base"] and terms["open_zero"]
          and terms["listed_nets_present_and_wired"] and terms["route_log_clean"])
    return ok, terms


def log_hits(path):
    return [ln.rstrip("\n")[:300] for ln in open(path, errors="replace") if LOG_BAD.search(ln)]


def gate5(base, db, nets=None, route_log=None, image=DEFAULT_IMAGE, runner=subprocess.run, dk=None, tool_dir=None, mem_gb=64, cpus=2):
    base, db = Path(base), Path(db)
    for p in [base, db] + ([Path(nets)] if nets else []) + ([Path(route_log)] if route_log else []):
        if not p.is_file():
            return dict(verdict="NOT_RUN", reason="%s missing" % p)
    dk = dk if dk is not None else docker_bin()
    nb = count_nets(base, None, image, runner, dk, tool_dir, mem_gb, cpus)
    no = count_nets(db, nets, image, runner, dk, tool_dir, mem_gb, cpus)
    if nb is None or no is None:
        return dict(verdict="NOT_RUN", reason="net count did not run on %s" % ("base" if nb is None else "db"))
    hits = log_hits(route_log) if route_log else []
    try:
        ok, terms = evaluate(nb, no, hits, need_nets=bool(nets))
    except CannotCount as e:
        return dict(verdict="NOT_RUN", reason=str(e), base=nb, out=no)
    return dict(verdict="PASS" if ok else "FAIL", terms=terms, base=nb, out=no, route_log_hits=len(hits), route_log_first=hits[:5],
                base_sha256=sha256(base), db_sha256=sha256(db), image=image_id(image, runner, dk))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("restore", "gate5"):
        p = sub.add_parser(name)
        p.add_argument("--base", required=True)
        p.add_argument("--image", default=DEFAULT_IMAGE)
        p.add_argument("--mem", type=int, default=64)
        p.add_argument("--cpus", type=int, default=2)
        if name == "restore":
            p.add_argument("--in", dest="inp", required=True)
            p.add_argument("--out", required=True)
            p.add_argument("--clk-freeze-tcl", help="host path of the clk_freeze.tcl to source (default /dp/clk_freeze.tcl)")
        else:
            p.add_argument("--db", required=True)
            p.add_argument("--nets")
            p.add_argument("--route-log")
            p.add_argument("--out", help="also write the receipt here")
    a = ap.parse_args(argv)
    if a.cmd == "restore":
        r = restore(a.base, a.inp, a.out, a.image, mem_gb=a.mem, cpus=a.cpus, clk_freeze=a.clk_freeze_tcl)
        if "restored" in r:
            print("OT_RESTORE restored %d unchanged %d failed %d" % (r["restored"], r["unchanged"], r["failed"]))
        print(json.dumps(r, sort_keys=True))
        return {"RESTORED": 0, "FAILED": 1}.get(r["status"], 2)
    r = gate5(a.base, a.db, a.nets, a.route_log, a.image, mem_gb=a.mem, cpus=a.cpus)
    txt = json.dumps(r, sort_keys=True, indent=1)
    print(txt)
    if a.out:
        Path(a.out).write_text(txt + "\n")
    return {"PASS": 0, "FAIL": 1}.get(r["verdict"], 2)


if __name__ == "__main__":
    sys.exit(main())
