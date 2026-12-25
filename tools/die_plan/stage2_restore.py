#!/usr/bin/env python3
"""stage2_restore.py -- AUTO-CLOSE: bring an exported routed block back onto a build host as a kit stage 2 can run on, and queue it.

  stage2_restore.py --unit <die>/<unit> --dest DIR [--design NAME] [--kit-from SIBLING_KIT] [--no-queue]
                    [--source agidock|rtx|DIR] [--hub intel2]

The export unit (AGIdock /archive/opentallas-signed-1114/<die>/<unit>, bulk moved there by LOCAL-ARCHIVE) holds the routed database, SPEF,
SDC and netlist; records written after main (12-06) also hold stage2_kit.tar.gz, the kit inputs (signoff.py stage2_kit_capsule).
Result:  DEST/kit/{config.mk, constraint.sdc, macros/, ...}  +  DEST/kit/run/results/asap7/<design>/base/6_final.{odb,sdc,spef,v}
then  stage2_queue.sh DEST/kit  (holds the dir, yields to stage 1).  An older unit without a capsule needs --kit-from: the inputs of a
sibling kit of the same design (said so in DEST/RESTORE.json; the export's own constraint.sdc always wins).
The database sha256 is checked against the unit's MANIFEST.json / signoff.json before anything is queued.  Exit 0 queued / restored,
2 usage, 3 fetch or hash failure, 4 no kit inputs.
"""
import argparse
import hashlib
import json
import shlex
import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
AGI_ROOT = "/archive/opentallas-signed-1114"
RTX_ROOT = "/home/ubuntu/signed-export-1114"
AGI_SSH = "ssh -i ~/.ssh/agidock_ot -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 ubuntu@155.103.253.53"
BASE_FILES = ("6_final.odb", "6_final.sdc", "6_final.spef", "6_final.v")
SMALL = ("signoff.json", "constraint.sdc", "MANIFEST.json", "stage2_kit.tar.gz")
SKIP_KIT = ("run", "signoff*", "*review*", "*.odb", "*.log", "*.gds", "*.spef", "*.def", "*.rpt", "core_gds", "lec*", "s2close*", "stage1*", "eco*_*", "grt_policy")


def fetcher(source, hub):
    """-> fetch(unit, name, dst) -> bool.  agidock: through the hub (the only host with the key); rtx: the localhost export; DIR: a local tree"""
    def run(cmd, dst):
        with open(dst, "wb") as fh:
            rc = subprocess.run(cmd, shell=True, stdout=fh, stderr=subprocess.DEVNULL).returncode
        if rc == 3:      # DB-ZST: <name>.zst is there but does not decompress: loud, never "the unit has no such file"
            os.unlink(dst)
            raise RuntimeError("stored %s.zst is broken (zstd -dc failed)" % os.path.basename(dst))
        if rc != 0 or not os.path.getsize(dst):
            os.unlink(dst)
            return False
        return True

    def cat(path):
        """the remote command: <path> when it is there, else <path>.zst through zstd -dc (exit 3 when that fails), else exit 1"""
        q = shlex.quote(path)
        return "if [ -f %s ]; then cat -- %s; elif [ -f %s.zst ]; then zstd -dc -- %s.zst || exit 3; else exit 1; fi" % (q, q, q, q)
    if source == "agidock":
        return lambda unit, name, dst: run("ssh -o BatchMode=yes -o ConnectTimeout=60 %s %s" % (hub, subprocess.list2cmdline(["%s %s" % (AGI_SSH, shlex.quote(cat("%s/%s/%s" % (AGI_ROOT, unit, name))))])), dst)
    if source == "rtx":
        return lambda unit, name, dst: run("ssh -o BatchMode=yes -o ConnectTimeout=60 rtx-pro %s" % shlex.quote(cat("%s/%s/%s" % (RTX_ROOT, unit, name))), dst)

    def local(unit, name, dst):
        p = os.path.join(source, unit, name)
        if os.path.isfile(p):
            return bool(shutil.copyfile(p, dst))
        if os.path.isfile(p + ".zst"):
            return run("zstd -dc -- %s || exit 3" % shlex.quote(p + ".zst"), dst)
        return False
    return local


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def safe_extract(tar_path, dest):
    """extract a capsule: regular files and directories under dest only (no links, no absolute or .. names)"""
    dest = Path(dest).resolve()
    n = 0
    with tarfile.open(tar_path) as tf:
        for m in tf:
            t = (dest / m.name).resolve()
            if not (m.isfile() or m.isdir()) or os.path.isabs(m.name) or dest not in (t, *t.parents):
                raise ValueError("unsafe capsule member %r" % m.name)
            if m.isdir():
                t.mkdir(parents=True, exist_ok=True)
                continue
            t.parent.mkdir(parents=True, exist_ok=True)
            with tf.extractfile(m) as src, open(t, "wb") as out:
                shutil.copyfileobj(src, out)
            n += 1
    return n


def gds_placeholders(kit):
    """the timing sign-off's container preflight wants every ADDITIONAL_GDS file of config.mk to exist (first ec9 restore, 12-06), but stage 2
    reads no GDS and the capsule carries none: each missing one becomes an EMPTY file, listed in RESTORE.json.  A restored kit is for stage 2
    only; merged-GDS DRC (stage 3) must run on the original kit or the real core GDS."""
    import re
    made = []
    cfg = Path(kit) / "config.mk"
    txt = cfg.read_text(errors="replace").replace("\\\n", " ") if cfg.is_file() else ""
    for m in re.finditer(r"^[ \t]*(?:export[ \t]+)?ADDITIONAL_GDS[ \t]*[:+?]?=[ \t]*(.*)$", txt, re.M):
        for w in m.group(1).split():
            w = w.replace("$(KIT)", "/work").replace("${KIT}", "/work")
            if w.startswith("/work/") and not (Path(kit) / w[6:]).exists():
                p = Path(kit) / w[6:]
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(b"")
                made.append(w)
    return made


def restore(unit, dest, fetch, design=None, kit_from=None):
    """-> (code, info).  Lays the kit out under dest/kit; never queues."""
    dest = Path(dest)
    stage = dest / "fetch"
    stage.mkdir(parents=True, exist_ok=True)
    got = {n: fetch(unit, n, str(stage / n)) for n in BASE_FILES + SMALL}
    info = {"unit": unit, "fetched": sorted(n for n, ok in got.items() if ok)}
    if not got["6_final.odb"] or not got["signoff.json"]:
        return 3, dict(info, why="the unit has no 6_final.odb / signoff.json at this source")
    rec = json.loads((stage / "signoff.json").read_text())
    want = (rec.get("inputs") or {}).get("odb_sha256") or (rec.get("route") or {}).get("odb_sha256")
    have = sha256(stage / "6_final.odb")
    info.update(odb_sha256=have, record_odb_sha256=want)
    if want and want != have:
        return 3, dict(info, why="database sha256 differs from the record")
    design = design or (rec.get("inputs") or {}).get("design") or rec.get("name")
    if not design:
        return 2, dict(info, why="no design name in the record: pass --design")
    kit = dest / "kit"
    kit.mkdir(exist_ok=True)
    if got["stage2_kit.tar.gz"]:
        info["kit_inputs"] = "capsule (%d files)" % safe_extract(stage / "stage2_kit.tar.gz", kit)
    elif kit_from and (Path(kit_from) / "config.mk").is_file():
        cmd = ["rsync", "-a"] + ["--exclude=%s" % x for x in SKIP_KIT] + [str(kit_from).rstrip("/") + "/", str(kit) + "/"]
        if subprocess.run(cmd).returncode:
            return 3, dict(info, why="rsync of the sibling kit failed")
        info["kit_inputs"] = "SIBLING kit %s (the unit has no capsule)" % kit_from
    else:
        return 4, dict(info, why="the unit has no stage2_kit.tar.gz and no --kit-from sibling kit with config.mk was given")
    if got["constraint.sdc"]:
        shutil.copyfile(stage / "constraint.sdc", kit / "constraint.sdc")
    info["gds_placeholders"] = gds_placeholders(kit)
    base = kit / "run" / "results" / "asap7" / design / "base"
    base.mkdir(parents=True, exist_ok=True)
    for n in BASE_FILES:
        if got[n]:
            os.replace(stage / n, base / n)
    (dest / "export_record").mkdir(exist_ok=True)
    os.replace(stage / "signoff.json", dest / "export_record" / "signoff.json")
    info.update(kit=str(kit), base=str(base), design=design)
    (dest / "RESTORE.json").write_text(json.dumps(info, indent=1) + "\n")
    return 0, info


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--unit", required=True); ap.add_argument("--dest", required=True); ap.add_argument("--design")
    ap.add_argument("--kit-from"); ap.add_argument("--no-queue", action="store_true")
    ap.add_argument("--source", default="agidock"); ap.add_argument("--hub", default="intel2")
    a = ap.parse_args(argv)
    code, info = restore(a.unit, a.dest, fetcher(a.source, a.hub), a.design, a.kit_from)
    print("STAGE2-RESTORE", code, json.dumps(info))
    if code or a.no_queue:
        return code
    kit = info["kit"]
    log = open(os.path.join(kit, "s2close.queue.log"), "a")
    subprocess.Popen(["setsid", "bash", str(HERE / "stage2_queue.sh"), kit], stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, cwd=kit)
    print("STAGE2-RESTORE queued", kit)
    return 0


if __name__ == "__main__":
    sys.exit(main())
