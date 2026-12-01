#!/usr/bin/env python3
"""probe bootstrap_multisource: run the rt's real ADMISSION_BOOTSTRAP (tools/autopilot/autopilot.py, the standalone script every private
chain runs on its gen host before the physical runner) against a bundle held by the SECOND of two source hosts.

Catches P-DEATH-UNCLASSIFIED / df06818343d ("ADMISSION_TOOLS FAIL: name 'HH' is not defined": the bootstrap probed the source hosts
through a module it never imports; only chains with more than one bundle source host took that path) and every other way the
multi-source transport can break: the bundle is staged at DEST on args.hosts[1] only, DEST does not exist here, args.hosts[0] lacks
it, so the bootstrap must probe, pick hosts[1], fetch, verify the sha and print ADMISSION_TOOLS READY before it execs the chain.
The chain is exec'd with --help (argparse prints and exits): no physical runner starts.

  --args {"hosts": [MISSING_HOST, HOLDER_HOST], "dest_root": "/srv/opentallas-scratch2/claude/TOOL-RELEASE/qual/boot"}
"""
import argparse
import ast
import base64
import hashlib
import json
import os
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path


def emit(status, detail, **data):
    print(json.dumps({"status": status, "detail": detail[:600], "data": data}, sort_keys=True))
    return 0


def bootstrap_source(rt):
    """ADMISSION_BOOTSTRAP of the rt, read with ast (never imports autopilot.py)"""
    src = (Path(rt) / "tools/autopilot/autopilot.py").read_text()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "ADMISSION_BOOTSTRAP" for t in node.targets):
            if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                return node.value.value
    return None


def make_bundle(rt, d):
    """the files the bootstrap execs, from the rt; BUNDLE.json carries the content sha the bootstrap verifies"""
    d.mkdir(parents=True)
    (d / "die_plan").mkdir()
    pairs = (("tools/autopilot/signoff_chain.py", "signoff_chain.py"), ("tools/die_plan/kit_preflight.py", "die_plan/kit_preflight.py"),
             ("tools/die_plan/lec.py", "die_plan/lec.py"))
    h = hashlib.sha256()
    for a, b in pairs:
        s = Path(rt) / a
        if s.is_file():
            shutil.copyfile(s, d / b)
        else:
            (d / b).write_text("import sys\nsys.exit(0)\n")
        h.update(b.encode() + b"\0" + (d / b).read_bytes())
    sha = h.hexdigest()
    (d / "BUNDLE.json").write_text(json.dumps({"sha256": sha}) + "\n")
    return sha


def ssh(host, cmd, inp=None, timeout=120):
    return subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20", host, cmd],
                          input=inp, capture_output=True, timeout=timeout, **({} if inp is not None else {"stdin": subprocess.DEVNULL}))


def tidy(root):
    """remove only what this probe made: files with rm -f semantics, then the empty dirs (never a recursive delete)"""
    if not root.is_dir() or root.is_symlink():
        return
    for p in sorted(root.rglob("*"), key=lambda x: -len(x.parts)):
        try:
            if p.is_dir() and not p.is_symlink():
                p.rmdir()
            else:
                p.unlink()
        except OSError:
            pass
    try:
        root.rmdir()
    except OSError:
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rt", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--args", default="{}")
    a = ap.parse_args()
    args = json.loads(a.args)
    hosts = list(args.get("hosts") or [])
    if len(hosts) < 2:
        return emit("INFRA", "needs two source hosts: [missing, holder]")
    boot = bootstrap_source(a.rt)
    if not boot:
        return emit("FAIL", "ADMISSION_BOOTSTRAP not found in tools/autopilot/autopilot.py")
    if args.get("test_scratch_prefix") and os.environ.get("OT_RELEASE_PROBE_TEST") == "1":   # unit tests only: let the bootstrap accept a tmp dest
        boot = boot.replace('"/"+"srv/opentallas-scratch"', repr(args["test_scratch_prefix"])).replace('"/claude/" not in', '"" not in')
    stamp = f"{os.uname().nodename.split('.')[0]}-{os.getpid()}-{int(time.time())}"
    root = Path(args.get("dest_root") or "/srv/opentallas-scratch2/claude/TOOL-RELEASE/qual/boot") / stamp
    work = Path(a.work)
    work.mkdir(parents=True, exist_ok=True)
    src = work / f"bundle-{stamp}"
    try:
        sha = make_bundle(a.rt, src)
        dest = root / "bundle"
        if dest.exists():
            return emit("INFRA", f"dest {dest} exists here")
        tarball = subprocess.run(["tar", "-C", str(src), "-cf", "-", "."], capture_output=True, check=True).stdout
        try:                                                # staging is the probe's own transport: its failure is infrastructure
            put = ssh(hosts[1], f"mkdir -p {shlex.quote(str(dest))} && tar -C {shlex.quote(str(dest))} -xf -", inp=tarball)
            miss = ssh(hosts[0], f"test ! -e {shlex.quote(str(dest))}")
        except (OSError, subprocess.SubprocessError) as e:
            return emit("INFRA", f"could not reach the source hosts: {type(e).__name__}: {e}")
        if miss.returncode == 255:
            return emit("INFRA", f"{hosts[0]} unreachable")
        if put.returncode:
            return emit("INFRA", f"could not stage the bundle on {hosts[1]}: rc {put.returncode} {put.stderr.decode(errors='replace')[-200:]}")
        meta = {"dir": str(dest), "sha256": sha, "source_hosts": hosts[:-1], "source_host": hosts[-1]}
        enc = base64.b64encode(json.dumps(meta).encode()).decode()
        p = subprocess.run([sys.executable, "-c", boot, enc, "--help"], capture_output=True, text=True, timeout=int(args.get("timeout_s", 300)),
                           stdin=subprocess.DEVNULL)
        out = (p.stdout or "") + (p.stderr or "")
        lines = [l for l in out.splitlines() if "ADMISSION_TOOLS" in l]
        if any("ADMISSION_TOOLS FAIL" in l for l in lines):
            return emit("FAIL", next(l for l in lines if "ADMISSION_TOOLS FAIL" in l), rc=p.returncode, sources=hosts)
        if not any(l.startswith("ADMISSION_TOOLS READY " + sha) for l in lines):
            return emit("FAIL", f"no ADMISSION_TOOLS READY (rc {p.returncode}): {out.strip()[-300:]}", rc=p.returncode, sources=hosts)
        if not (dest / "BUNDLE.json").is_file():
            return emit("FAIL", "READY printed but the bundle was not installed here")
        return emit("PASS", f"multi-source bootstrap READY via {hosts[-1]} after probing {','.join(hosts[:-1])}", rc=p.returncode, sources=hosts)
    finally:
        tidy(src)
        tidy(root)
        try:
            ssh(hosts[1], f"cd / && find {shlex.quote(str(root))} -depth \\( -type f -o -type l \\) -delete 2>/dev/null; "
                          f"find {shlex.quote(str(root))} -depth -type d -empty -delete 2>/dev/null; true", timeout=60)
        except (OSError, subprocess.SubprocessError):
            pass


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                                  # noqa: BLE001 - the probe reports, the qualifier judges
        emit("FAIL", f"probe error: {type(e).__name__}: {e}")
        sys.exit(0)
