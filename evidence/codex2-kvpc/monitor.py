import sys
import pathlib
import re
import subprocess
import time

root = pathlib.Path.cwd()
checks = root / "checks"
host = sys.argv[1] if len(sys.argv) > 1 else "epyc9"
scripts = root / (sys.argv[2] if len(sys.argv) > 2 else "wt/evidence/codex2-kvpc")
route_log = root / "router/route.receipt"
base = root / "router/run/results/asap7/dp_kv3_pc_v1__cl23f6a148/base"
metrics = root / "router/run/logs/asap7/dp_kv3_pc_v1__cl23f6a148/base/5_2_route.json"
jobs = {}
reported = set()
next_update = time.monotonic() + 1750

def tail(path):
    if not path.is_file():
        return ""
    with path.open("rb") as stream:
        stream.seek(max(path.stat().st_size - 5000, 0))
        return stream.read().decode(errors="replace")

def post(msg):
    # A single SSH command argument is shell-parsed on the remote.
    import shlex
    cmd = "bash ~/coord/bin/post.sh CODEX2-KVPC " + shlex.quote(msg)
    return subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=90", "intel2", cmd]).returncode == 0

while True:
    for name, ready, mem in [
        ("drc", metrics.is_file() and (base / "5_2_route.odb").is_file(), 48),
        ("shorts", metrics.is_file() and (base / "5_2_route.odb").is_file(), 96),
        ("sta", (base / "6_final.spef").is_file() and (base / "6_final.odb").is_file() and "ot-run: RAN" in tail(route_log), 64),
    ]:
        receipt = checks / (name + ".receipt")
        if ready and name not in jobs and not receipt.exists():
            with receipt.open("x") as out:
                jobs[name] = subprocess.Popen([str(pathlib.Path.home()/".local/bin/ot-run"), "--hosts", host, "--dir", str(checks), "--mem", str(mem), "--threads", "8", "--", "bash", str(scripts/"check_route.sh"), name], stdout=out, stderr=subprocess.STDOUT)
        if receipt.is_file() and name not in reported:
            with receipt.open() as stream:
                admission = re.search(r"admitted on \S+ as (oth-\S+)", stream.read(12000))
            if admission and post(f"RUN [CODEX2-KVPC -> KV-PC-HUB] {host} {admission[1]} {name} on the durable original-memory route, {receipt}."):
                reported.add(name)
    progress = tail(route_log).strip().splitlines()
    ended = any("ot-run: RAN" in line for line in progress)
    complete = ended and all(proc.poll() is not None for proc in jobs.values())
    if complete or time.monotonic() >= next_update:
        status = progress[-1][:250] if progress else "waiting for route log"
        with route_log.open() as stream:
            found = re.search(r"admitted on \S+ as (oth-\S+)", stream.read(12000))
        route_unit = found[1] if found else "awaiting admission"
        if post(f"STATUS [CODEX2-KVPC -> KV-PC-HUB] {host} route {route_unit}. Latest router line {status}. Checks with receipts {sorted(jobs)}. Durable directory {root}."):
            next_update = time.monotonic() + 1750
            if complete:
                break
    time.sleep(30)
