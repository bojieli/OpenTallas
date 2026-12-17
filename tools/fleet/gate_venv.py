#!/usr/bin/env python3
"""gate_venv.py -- keep the merge-queue / push test venv (/srv/opentallas-scratch2/claude/mq-gate/venv, 15 MB, system-site-packages + pytest-xdist) on EVERY host
(FLEET-UTIL 12-06: ot-push-main / ot-gate-remote died on epyc9 and epyc13 where it did not exist: hosts were asymmetric).
  gate_venv.py [--hosts a,b,...] [--dry]   for each host without VENV/bin/python: copy the venv contents (tar over ssh) from a host that has it, verify `import pytest, xdist`.
Called from `ot-tools-sync catchup` so a new host gets it with the first promotion.  Prints one line per host that needed it.  Stdlib only."""
import argparse, shlex, subprocess, sys

HOSTS = ["epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3", "intel2"]
ROOT = "/srv/opentallas-scratch2/claude/mq-gate"
PY = ROOT + "/venv/bin/python"


def sh(host, cmd, timeout=300):
    return subprocess.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20", host, cmd], capture_output=True, text=True, timeout=timeout)


def local_sh(cmd, timeout=600):
    """Run `cmd` on THIS machine (the hub).  FLEET-FIX 12-17 (R78 C1): the copy used to run ON the donor and `ssh <target>` from there; the build
    hosts do not resolve the hub's host alias `intel3` ('Could not resolve hostname intel3', rc 255, 205 times a day), only the hub does."""
    return subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, timeout=timeout)


def has_venv(host, run=sh):
    return run(host, f"{shlex.quote(PY)} -c 'import pytest, xdist'").returncode == 0


def install_command(root=ROOT):
    """Receive verified venv contents and publish them atomically under the gate lock."""
    return f"""set -e
mkdir -p {shlex.quote(root)}
cd {shlex.quote(root)}
exec 9>venv.lock
flock 9
if venv/bin/python -c 'import pytest, xdist' >/dev/null 2>&1; then
    cat >/dev/null
    exit 0
fi
if test -e venv && ! test -L venv; then
    echo 'gate venv is a non-working directory; retained' >&2
    exit 2
fi
staged=$(mktemp -d .venv-runtime.XXXXXX)
tar -C "$staged" -xpf -
"$staged/bin/python" -c 'import pytest, xdist'
ln -s "$staged" "$staged/.publish"
mv -Tf "$staged/.publish" venv
"""


def ensure(hosts=HOSTS, dry=False, run=sh, log=print, relay=local_sh):
    ok = {h: has_venv(h, run) for h in hosts}
    donor = next((h for h, v in ok.items() if v), None)
    donor_dir = ROOT + "/venv"
    if donor is None:
        # The hub historically keeps the working seed outside mq-gate.
        donor_dir = "$HOME/merge-queue/venv"
        donor = next((h for h in hosts if run(h, f'"{donor_dir}/bin/python" -c \'import pytest, xdist\'').returncode == 0), None)
    out = []
    for h, v in ok.items():
        if v:
            continue
        if not donor:
            out.append((h, "NO-DONOR")); continue
        if dry:
            out.append((h, f"would copy from {donor}")); continue
        source = f'"{donor_dir}"' if donor_dir.startswith("$HOME") else shlex.quote(donor_dir)
        ssh = "ssh -o ConnectTimeout=20 -o BatchMode=yes -o ControlPath=none"
        pull = f"tar -C {source} -cf - ."
        # hub-relayed: this machine resolves every host alias, the donor does not
        cmd = (f"set -o pipefail; {ssh} {shlex.quote(donor)} {shlex.quote(pull)} | "
               f"{ssh} {shlex.quote(h)} {shlex.quote(install_command())}")
        r = relay(cmd, 600)
        out.append((h, f"copied from {donor}" if r.returncode == 0 and has_venv(h, run) else f"COPY-FAILED rc {r.returncode}"))
    for o in out:
        log("gate_venv: %s %s" % o)
    return out


def failed(results):
    """FLEET-FIX 12-17 (R78 C1): a copy that failed (or had no donor) is a failure of the caller, not a line in a journal that ends 'Finished'."""
    return [(h, note) for h, note in results if note.startswith("COPY-FAILED") or note == "NO-DONOR"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hosts", default=",".join(HOSTS)); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    return 1 if failed(ensure(a.hosts.split(","), a.dry)) else 0


if __name__ == "__main__":
    sys.exit(main())
