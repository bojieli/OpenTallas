#!/usr/bin/env python3
"""routed_ckpt.py -- routed-checkpoint store for post-route ECO (TOOL-ECO 2026-11-29, FABLE-INFRA-GAPS G5 item 1).

AUTO-ECO 11-29 00:28: 38 of 139 candidates were SKIP RETIRED-HOST: the routed DB lived only on a host that is gone.
Every routed kit (signed or not) can push its ECO seed into the per-host content store (tools/fleet/ot_store.py) with
one replica on a second live host, so a candidate is never host-bound:

  ECO seed tree = the kit's small files (config.mk, hooks, signoff.py bundle, nomcap libs, ...; files <= SMALL_MB,
  never run/, eco_*/, signoff_eco_*/) + run/results/asap7/<nick>/base/{6_final.odb, 6_final.spef, 5_2_route.odb,
  *.sdc} + run/reports/.../5_route_drc.rpt + run/logs/.../5_2_route.json + signoff/signoff.json + signoff/tt/sdcdir.

The tree is published by hardlink on the kit's own filesystem (no extra disk there), pinned by a ref
`pin-routed-<name>` (ot_store gc keeps it while pinned), and copied to the replica host's store (ot_store push).
Each host keeps an index <store>/routed-ckpt/index.jsonl (name, die, type, tree sha, kit path, host, replicas, signoff
verdict / tt / ff / drc, time).  Retention: the newest KEEP per name stay pinned; `put` unpins older ones.

  routed_ckpt.py put KIT [--name N] [--die D] [--replica HOST] [--keep 2]      push + pin (+ replica)
  routed_ckpt.py get NAME|SHA DEST [--from HOST]                               stage a kit-shaped ECO seed at DEST
  routed_ckpt.py list [--name N]                                               this host's index
  routed_ckpt.py find NAME [--hosts h1,h2]                                     index rows on every live host (ssh)
  routed_ckpt.py index-add ROW_JSON                                            (put, on the replica host)
Read-only on KIT.  Heavy only in bytes (ssh/rsync of the replica); run it where the kit is.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "fleet"))
SCHEMA = "opentallas.routed_ckpt.v1"
SMALL_MB = 32
REMOTE_OT_STORE = "/srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot_store.py"
REMOTE_SELF = "/srv/opentallas-scratch2/claude/rt/current/tools/die_plan/eco2/routed_ckpt.py"
LIVE_HOSTS = ("intel1", "intel2", "epyc2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3")
BASE_FILES = ("6_final.odb", "6_final.spef", "5_2_route.odb", "6_final.sdc", "6_1_fill.sdc", "5_route.sdc", "4_cts.sdc",
              "5_1_grt.sdc", "6_final.v", "6_final.def.gz",
              "route_binding.json", "5_2_route.odb.routed", "5_2_route.prehook.odb")   # route binding (SIGNOFF-INTEG A)
SKIP_TOP = ("run", "__pycache__")
SKIP_PREFIX = ("eco_", "eco2_", "signoff_eco_", "lec_routed_", "eco_retry_")


def _store():
    import ot_store
    return ot_store


def kit_base(kit):
    bs = sorted((Path(kit) / "run" / "results" / "asap7").glob("*/base"))
    if not bs:
        raise SystemExit(f"routed_ckpt: {kit} has no run/results/asap7/*/base")
    return bs[0]


def seed_files(kit):
    """-> list of (relative path, absolute path) of the ECO seed tree of KIT"""
    kit = Path(kit).resolve()
    out = []
    for p in sorted(kit.iterdir()):
        if p.name in SKIP_TOP or p.name.startswith(SKIP_PREFIX) or p.is_symlink():
            continue
        if p.is_file():
            if p.stat().st_size <= SMALL_MB << 20:
                out.append((p.name, p))
        elif p.is_dir():
            for q in sorted(p.rglob("*")):
                if q.is_file() and not q.is_symlink() and q.stat().st_size <= SMALL_MB << 20 and "__pycache__" not in q.parts:
                    out.append((str(q.relative_to(kit)), q))
    base = kit_base(kit)
    rb = base.relative_to(kit)
    have = [f for f in BASE_FILES if (base / f).is_file()]
    if "6_final.odb" not in have or "6_final.spef" not in have:
        raise SystemExit(f"routed_ckpt: {base} lacks 6_final.odb / 6_final.spef: not a routed checkpoint")
    out += [(str(rb / f), base / f) for f in have]
    out += [(str(rb / f.name), f) for f in sorted(base.glob("route_binding.*")) if f.name != "route_binding.json" and f.is_file()]
    nick = base.parent.name
    for rel in (f"run/reports/asap7/{nick}/base/5_route_drc.rpt", f"run/logs/asap7/{nick}/base/5_2_route.json",
                f"run/logs/asap7/{nick}/base/6_report.json",
                f"run/logs/asap7/{nick}/base/5_2_route.log"):             # carries the router DB's sha1 (route binding anchor)
        if (kit / rel).is_file():
            out.append((rel, kit / rel))
    return out


def stage_tree(kit, tmp):
    """hardlink (same fs) or copy the seed files into tmp, -> file count"""
    n = 0
    for rel, src in seed_files(kit):
        dst = Path(tmp) / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        try:
            os.link(src, dst)
        except OSError:
            shutil.copy2(src, dst)
        n += 1
    return n


def signoff_summary(kit):
    p = Path(kit) / "signoff" / "signoff.json"
    try:
        d = json.loads(p.read_text())
    except (OSError, ValueError):
        return {}
    c = d.get("checks") or {}
    return dict(verdict=d.get("verdict"), tt=(c.get("setup_tt") or {}).get("wns_ps"), ff=(c.get("hold_ff") or {}).get("wns_ps"),
                drc=(c.get("drc") or {}).get("count"), name=d.get("name"))


def index_path(store):
    return Path(store) / "routed-ckpt" / "index.jsonl"


def read_index(store):
    p = index_path(store)
    rows = []
    if p.is_file():
        for ln in p.read_text().splitlines():
            try:
                rows.append(json.loads(ln))
            except ValueError:
                pass
    return rows


def append_index(store, row):
    p = index_path(store)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a") as fh:
        fh.write(json.dumps(row, sort_keys=True) + "\n")


def ref_name(name, sha):
    return f"pin-routed-{name}-{sha[:12]}"


def put(kit, name=None, die=None, replica=None, keep=2, run=subprocess.run):
    S = _store()
    kit = Path(kit).resolve()
    store = S.default_store(near=str(kit))
    so = signoff_summary(kit)
    name = name or so.get("name") or kit.name
    import tempfile
    tmp = Path(tempfile.mkdtemp(prefix=".routed-ckpt-", dir=str(Path(store).parent)))
    try:
        n = stage_tree(kit, tmp)
        # link=False: the store gets its own read-only copy; a kit file never shares an inode with a store object
        rec = S.publish(store, str(tmp), f"routed-{name}", producer=dict(tool="routed_ckpt.py", kit=str(kit)), link=False)
    finally:
        for f in sorted(tmp.rglob("*"), reverse=True):   # own temp tree of hardlinks only: unlink links, rmdir dirs
            (f.rmdir() if f.is_dir() and not f.is_symlink() else f.unlink())
        tmp.rmdir()
    sha = rec["sha"]
    S.ref(store, ref_name(name, sha), [sha], note=f"routed ECO seed of {kit}")
    reps = []
    if replica:
        try:
            S.push(store, sha, replica)
            r = run(["ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", "-n", "-o", "ControlPath=none", replica, f"python3 -I {REMOTE_OT_STORE} ref {ref_name(name, sha)} {sha}"])
            if r.returncode == 0:
                reps.append(replica)
        except Exception as e:   # the local copy stands; the row records no replica
            print(f"routed_ckpt: replica push to {replica} failed: {e}", file=sys.stderr)
    row = dict(schema=SCHEMA, name=name, die=die, tree=sha, files=n, kit=str(kit), host=os.uname().nodename,
               store=store, replicas=reps, signoff=so, t=int(time.time()))
    append_index(store, row)
    for h in reps:   # the replica host's index names the tree too, so `get NAME` works there without --from
        import shlex
        run(["ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", "-n", "-o", "ControlPath=none", h,
             f"python3 -I {REMOTE_SELF} index-add {shlex.quote(json.dumps(dict(row, replica_of=row['host'])))}"])
    # retention: newest KEEP trees per name stay pinned
    rows = [x for x in read_index(store) if x.get("name") == name]
    old = sorted({x["tree"] for x in rows} - {x["tree"] for x in sorted(rows, key=lambda x: -x["t"])[:keep]})
    for o in old:
        S.unref(store, ref_name(name, o))
    return row


def get(key, dest, src_host=None, run=subprocess.run):
    S = _store()
    store = S.default_store(near=str(Path(dest).resolve().parent))
    sha = key
    if not all(c in "0123456789abcdef" for c in key) or len(key) < 40:
        rows = [x for x in read_index(store) if x.get("name") == key]
        if not rows and not src_host:
            raise SystemExit(f"routed_ckpt: no index row for {key} on this host (use --from HOST)")
        if rows:
            sha = max(rows, key=lambda x: x["t"])["tree"]
        else:
            out = run(["ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", "-n", "-o", "ControlPath=none", src_host, f"python3 -I {REMOTE_SELF} list --name {key}"],
                      capture_output=True, text=True)
            rr = [json.loads(ln) for ln in out.stdout.splitlines() if ln.startswith("{")]
            if not rr:
                raise SystemExit(f"routed_ckpt: no index row for {key} on {src_host}")
            sha = max(rr, key=lambda x: x["t"])["tree"]
    if src_host:
        S.fetch(store, sha, src_host)
    if Path(dest).exists():
        raise SystemExit(f"routed_ckpt: {dest} exists (never stage into an existing dir)")
    # a COPY: the ECO writes new results beside the seed and must never write through a store hardlink
    S.stage(store, sha, str(dest), copy=True)
    return sha


def main(argv=None):
    ap = argparse.ArgumentParser(prog="routed_ckpt.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("op", choices=("put", "get", "list", "find", "files", "index-add"))
    ap.add_argument("args", nargs="*")
    ap.add_argument("--name"); ap.add_argument("--die"); ap.add_argument("--replica"); ap.add_argument("--keep", type=int, default=2)
    ap.add_argument("--from", dest="src_host"); ap.add_argument("--hosts", default=",".join(LIVE_HOSTS))
    a = ap.parse_args(argv)
    if a.op == "files":
        for rel, src in seed_files(a.args[0]):
            print(rel)
        return 0
    if a.op == "index-add":
        row = json.loads(a.args[0])
        if row.get("schema") != SCHEMA or not row.get("tree") or not row.get("name"):
            raise SystemExit("routed_ckpt index-add: not a routed_ckpt row")
        S = _store()
        st = S.default_store()
        if not S.have(st, row["tree"]):
            raise SystemExit(f"routed_ckpt index-add: tree {row['tree']} not in {st}")
        append_index(st, row)
        return 0
    if a.op == "put":
        print(json.dumps(put(a.args[0], a.name, a.die, a.replica, a.keep)))
        return 0
    if a.op == "get":
        print(get(a.args[0], a.args[1], a.src_host))
        return 0
    if a.op == "list":
        S = _store()
        for st in S.SCRATCH_STORES:
            for r in read_index(st):
                if not a.name or r.get("name") == a.name:
                    print(json.dumps(r))
        return 0
    if a.op == "find":
        for h in a.hosts.split(","):
            out = subprocess.run(["timeout", "60", "ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", "-n", "-o", "ControlPath=none", h,
                                  f"python3 -I {REMOTE_SELF} list" + (f" --name {a.args[0]}" if a.args else "")],
                                 capture_output=True, text=True)
            for ln in out.stdout.splitlines():
                if ln.startswith("{"):
                    print(h, ln)
        return 0


if __name__ == "__main__":
    sys.exit(main())
