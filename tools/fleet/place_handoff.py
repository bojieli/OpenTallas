#!/usr/bin/env python3
"""Archive and resume an approved, byte-identical kit-wave placement."""

import argparse
import ctypes
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_store as store
from live_workdir import WorkDirectoryUnavailable, hold_directory


@contextmanager
def working_at(path):
    previous = os.open(".", os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.chdir(path)
        yield
    finally:
        os.fchdir(previous)
        os.close(previous)


def layout(work, kit, odb):
    work, kit, odb = (Path(p) for p in (work, kit, odb))
    if not all(p.is_absolute() and ".." not in p.parts for p in (work, kit, odb)):
        raise ValueError("placements require absolute canonical paths")
    if kit.parent != work / "gen" or not odb.is_relative_to(kit / "run" / "results") or odb.name != "3_place.odb":
        raise ValueError("checkpoint is outside the selected generated kit")
    return work, kit, odb


def checkpoint_stat(odb):
    if odb.resolve(strict=True) != odb or not odb.is_file():
        raise ValueError("placement checkpoint is redirected or absent")
    st = odb.stat()
    return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns


def publish(work, kit, odb):
    work, kit, odb = layout(work, kit, odb)
    cas = store.default_store(work)
    with working_at(work):
        before = checkpoint_stat(odb)
        tmp_root = Path(cas) / "tmp"
        tmp_root.mkdir(parents=True, exist_ok=True)
        if shutil.disk_usage(tmp_root).free < 60 * 2**30:
            raise ValueError("placement handoff store has less than 60 GiB free")
        # Preserve mode, mtime and same-path links. ORFS uses prerequisite times
        # on resume, and wave plandir uses links to independently pinned inputs.
        with tempfile.TemporaryDirectory(prefix="place-handoff-", dir=tmp_root) as temporary:
            packed = Path(temporary) / "placement.tar.zst"
            subprocess.run(["tar", "--format=pax", "--pax-option=delete=atime,delete=ctime",
                            "-I", "zstd -1 -T1", "-cf", str(packed), "."], check=True, timeout=360)
            odb_sha = store.sha_file(odb)
            if checkpoint_stat(odb) != before:
                raise ValueError("placement checkpoint changed during archive")
            identity = {"work": str(work), "kit": str(kit), "odb": str(odb), "odb_sha256": odb_sha}
            record = store.publish(cas, packed, f"place-handoff/{kit.name}", producer=identity, link=True)
    return dict(identity, sha=record["sha"])


def restore(receipt):
    work, _, odb = layout(receipt["work"], receipt["kit"], receipt["odb"])
    if os.path.lexists(work):
        with working_at(work):
            checkpoint_stat(odb)
            if store.sha_file(odb) == receipt["odb_sha256"]:
                return "present"
        raise ValueError("existing placement differs from the sealed checkpoint")
    cas = store.default_store(work)
    work.parent.mkdir(parents=True, exist_ok=True)
    with working_at(work.parent), store.lock(cas):
        sha = receipt["sha"]
        packed = store.obj_path(cas, sha)
        if store.sha_file(packed) != sha:
            raise ValueError("placement archive digest differs from receipt")
        with tempfile.TemporaryDirectory(prefix=".place-handoff-", dir=work.parent) as temporary:
            staged = Path(temporary) / "work"
            staged.mkdir()
            subprocess.run(["tar", "--no-same-owner", "-xf", packed, "-C", staged], check=True, timeout=360)
            placed = staged / odb.relative_to(work)
            checkpoint_stat(placed)
            if store.sha_file(placed) != receipt["odb_sha256"]:
                raise ValueError("restored checkpoint differs from the sealed placement")
            # A new owner can make even an empty directory after our first check.
            libc = ctypes.CDLL(None, use_errno=True)
            rename = getattr(libc, "renameat2", None)
            if rename is None:
                raise ValueError("atomic no-replace rename unavailable")
            if rename(-100, os.fsencode(staged), -100, os.fsencode(work), 1):
                error = ctypes.get_errno()
                raise OSError(error, os.strerror(error), work)
    return "restored"


def run_route(host, receipt, argv):
    if not re.fullmatch(r"[A-Za-z0-9_.]+", host) or host.startswith("-"):
        raise ValueError("invalid handoff host")
    directory = receipt["work"]

    def connect(command):
        helper = (Path(__file__).absolute() if host == "localhost" else
                  Path("/srv/opentallas-scratch2/claude/rt/current/tools/fleet/place_handoff.py"))
        restore_command = shlex.join(["python3", "-I", str(helper), "restore", json.dumps(receipt)])
        protected = f"{restore_command} >&2 && {command}"
        if host == "localhost":
            return ["bash", "-c", protected]
        return ["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none",
                "-o", "ConnectTimeout=20", "-o", "ServerAliveInterval=15",
                "-o", "ServerAliveCountMax=2", host, protected]

    try:
        with hold_directory(connect, directory, ready_timeout=420):
            return subprocess.run(argv).returncode
    except WorkDirectoryUnavailable as exc:
        print(f"ot-run: NOT RUN: exact placement handoff unavailable: {exc}", file=sys.stderr)
        return 96


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("publish", "restore", "route"))
    parser.add_argument("args", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.action == "route":
        host, raw, *argv = args.args
        return run_route(host, json.loads(raw), argv)
    if args.action == "publish":
        result = publish(*args.args)
    else:
        result = {"status": restore(json.loads(args.args[0]))}
    print("AP_JSON " + json.dumps(result))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.SubprocessError, store.StoreError) as exc:
        print("AP_JSON " + json.dumps({"error": str(exc)}))
        sys.exit(1)
