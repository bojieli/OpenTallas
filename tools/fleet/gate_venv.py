#!/usr/bin/env python3
"""gate_venv.py -- keep the merge-queue / push test venv (/srv/opentallas-scratch2/claude/mq-gate/venv, 15 MB, system-site-packages + pytest-xdist) on EVERY host
(FLEET-UTIL 12-06: ot-push-main / ot-gate-remote died on epyc9 and epyc13 where it did not exist: hosts were asymmetric).
  gate_venv.py [--hosts a,b,...] [--dry]   for each host without VENV/bin/python: copy the venv (tar over ssh) from a host that has it, verify `import pytest, xdist`.
Called from `ot-tools-sync catchup` so a new host gets it with the first promotion.  Prints one line per host that needed it.  Stdlib only."""
import argparse, shlex, subprocess, sys

HOSTS = ["epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3", "intel2"]
ROOT = "/srv/opentallas-scratch2/claude/mq-gate"
PY = ROOT + "/venv/bin/python"


def sh(host, cmd, timeout=300):
    return subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", host, cmd], capture_output=True, text=True, timeout=timeout)


def has_venv(host, run=sh):
    return run(host, f"{shlex.quote(PY)} -c 'import pytest, xdist'").returncode == 0


def ensure(hosts=HOSTS, dry=False, run=sh, log=print):
    ok = {h: has_venv(h, run) for h in hosts}
    donor = next((h for h, v in ok.items() if v), None)
    out = []
    for h, v in ok.items():
        if v:
            continue
        if not donor:
            out.append((h, "NO-DONOR")); continue
        if dry:
            out.append((h, f"would copy from {donor}")); continue
        rx = f"mkdir -p {shlex.quote(ROOT)} && tar -C {shlex.quote(ROOT)} -xpf -"
        r = run(donor, f"set -o pipefail; tar -C {shlex.quote(ROOT)} -cf - venv | ssh -o BatchMode=yes -o ControlPath=none {h} {shlex.quote(rx)}", 600)
        out.append((h, f"copied from {donor}" if r.returncode == 0 and has_venv(h, run) else f"COPY-FAILED rc {r.returncode}"))
    for o in out:
        log("gate_venv: %s %s" % o)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hosts", default=",".join(HOSTS)); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    ensure(a.hosts.split(","), a.dry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
