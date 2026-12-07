#!/usr/bin/env python3
"""fleet_live_sync (hub, every 2 min; DELETE-SAFETY 12-06): makes "a running process protects the path" true ACROSS hosts and makes every delete auditable.

  1. ask every live host which /srv paths its ot-run clients and running containers name (the snippet below runs on the host's stock python3: no
     dependence on the host's runtime copy); a host that does not answer keeps its previous answer (older answers only over-protect) for MAX_HOST_AGE_H;
     machines the hub cannot reach (the lane machine) push their own answer into STATE/hosts/<name>.txt.
  2. merge -> "# built <epoch>" + one path per line -> ~/.local/state/ot-delete-guard/fleet_live.txt on every host (ot_delete_guard.fleet_refusal reads it;
     a list older than 30 min makes the guard refuse fleet paths, so a dead hub stops deletes instead of blinding them).
  3. the shared-input list (ot_input_holder.build of kit_wave.json) -> ~/.local/state/ot-input-holder/paths.d/wave.txt on every host.
  4. pull each host's deletion-time liveness log into hub-coord/delete-liveness/<host>.jsonl (one place to ask "who deleted X, and what did it see").
usage: fleet_live_sync.py [--hosts a,b] [--kit-wave FILE] [--state DIR] [--no-push]      Stdlib only; never deletes anything."""
import argparse, concurrent.futures as cf, json, os, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_input_holder as H

HOSTS = ["intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13"]
HUB = "intel2"
KW = os.path.expanduser("~/coord/autopilot/kit_wave.json")
STATE = os.path.expanduser("~/.local/state/ot-fleet-live")
LIVENESS_DST = "/srv/opentallas-scratch2/claude/hub-coord/delete-liveness"
MAX_HOST_AGE_H = 6.0
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", "-o", "ControlPath=none"]
EXPORT_PY = r'''
import glob, re, socket, subprocess, time
SRV = re.compile(r"/srv/opentallas-scratch[0-9]*/claude/[A-Za-z0-9._+/@=-]+")
out = set()
for p in glob.glob("/proc/[0-9]*"):
    try:
        c = open(p + "/cmdline", "rb").read().decode("latin1").replace("\0", "\n")
    except OSError:
        continue
    if "ot-run" in c or "ot-fleet-hold" in c:
        out.update(m.group(0).rstrip("/") for m in SRV.finditer(c))
dk = "none"
try:
    ids = subprocess.run(["docker", "ps", "-q"], capture_output=True, text=True, timeout=40).stdout.split()
    if ids:
        r = subprocess.run(["docker", "inspect", "--format", "{{range .Mounts}}{{.Source}}{{println}}{{end}}"] + ids, capture_output=True, text=True, timeout=40)
        out.update(m.group(0).rstrip("/") for m in SRV.finditer(r.stdout))
    dk = "ok %d" % len(ids)
except FileNotFoundError:
    dk = "no-docker"
except Exception as e:
    dk = "no-answer"
print("# host %s %d docker=%s" % (socket.gethostname(), time.time(), dk))
print("\n".join(sorted(out)))
'''


def export_host(h, timeout=90):
    """-> text of the host's answer or None"""
    cmd = ["python3", "-I", "-"] if h == HUB else SSH + [h, "python3 -I -"]
    try:
        r = subprocess.run(cmd, input=EXPORT_PY, capture_output=True, text=True, timeout=timeout)
    except Exception:  # noqa: BLE001
        return None
    if r.returncode != 0 or not r.stdout.startswith("# host ") or "docker=no-answer" in r.stdout.split("\n", 1)[0]:
        return None                    # an answer without the container mounts is not an answer: keep the previous one
    return r.stdout


def merge(host_dir, now=None, max_age_h=MAX_HOST_AGE_H):
    """-> (text, {host: age_s}) from every <host>.txt in host_dir whose own header is younger than max_age_h"""
    now = now or time.time()
    paths, ages = set(), {}
    for f in sorted(os.listdir(host_dir)):
        if not f.endswith(".txt"):
            continue
        try:
            lines = open(os.path.join(host_dir, f), errors="replace").read().split("\n")
            t = int(lines[0].split()[3])
        except (OSError, IndexError, ValueError):
            continue
        if now - t > max_age_h * 3600:
            continue
        ages[f[:-4]] = int(now - t)
        paths.update(x.strip() for x in lines[1:] if x.startswith("/srv/"))
    head = "# built %d\n# hosts %s\n" % (now, " ".join("%s:%ds" % kv for kv in sorted(ages.items())))
    return head + "\n".join(sorted(paths)) + "\n", ages


def push(h, files):
    """files [(local, remote-under-home)] -> True when all landed (rsync writes a temp file and renames it: readers never see half a list)"""
    ok = True
    for src, dst in files:
        if h == HUB:
            cmd = ["rsync", "-a", src, os.path.expanduser("~/" + dst)]
            os.makedirs(os.path.dirname(os.path.expanduser("~/" + dst)), exist_ok=True)
        else:
            cmd = ["rsync", "-a", "--rsync-path", "mkdir -p ~/%s && rsync" % os.path.dirname(dst), "-e", " ".join(SSH), src, "%s:%s" % (h, dst)]
        try:
            ok = subprocess.run(cmd, capture_output=True, text=True, timeout=120).returncode == 0 and ok
        except Exception:  # noqa: BLE001
            ok = False
    return ok


def pull_liveness(h, dst=LIVENESS_DST):
    try:
        os.makedirs(dst, exist_ok=True)
        src = os.path.expanduser("~/.local/state/ot-liveness/log.jsonl") if h == HUB else "%s:.local/state/ot-liveness/log.jsonl" % h
        cmd = ["rsync", "-a"] + ([] if h == HUB else ["-e", " ".join(SSH)]) + [src, os.path.join(dst, h + ".jsonl")]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        return r.returncode == 0 or "No such file" in (r.stderr or "")        # a host that has deleted nothing yet has no log
    except Exception:  # noqa: BLE001
        return False


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--hosts", default=",".join(HOSTS))
    ap.add_argument("--kit-wave", default=KW)
    ap.add_argument("--state", default=STATE)
    ap.add_argument("--no-push", action="store_true")
    a = ap.parse_args(argv)
    hosts = [h for h in a.hosts.split(",") if h]
    hd = os.path.join(a.state, "hosts"); os.makedirs(hd, exist_ok=True)
    with cf.ThreadPoolExecutor(len(hosts) or 1) as ex:
        got = dict(zip(hosts, ex.map(export_host, hosts)))
    for h, txt in got.items():
        if txt:
            tmp = os.path.join(hd, h + ".txt.tmp")
            open(tmp, "w").write(txt); os.replace(tmp, os.path.join(hd, h + ".txt"))
    text, ages = merge(hd)
    fl = os.path.join(a.state, "fleet_live.txt"); open(fl + ".tmp", "w").write(text); os.replace(fl + ".tmp", fl)
    files = [(fl, ".local/state/ot-delete-guard/fleet_live.txt")]
    try:
        with open(a.kit_wave) as f:
            want = H.build(json.load(f))
        wl = os.path.join(a.state, "wave.txt")
        open(wl + ".tmp", "w").write("# shared inputs of the wave (fleet_live_sync.py %d)\n" % time.time() + "".join("%s\t%s\n" % kv for kv in sorted(want.items())))
        os.replace(wl + ".tmp", wl)
        files.append((wl, ".local/state/ot-input-holder/paths.d/wave.txt"))
    except Exception as e:  # noqa: BLE001
        want = None
        print("holder list not rebuilt: %s" % e, file=sys.stderr)
    pushed, pulled = {}, {}
    if not a.no_push:
        with cf.ThreadPoolExecutor(len(hosts) or 1) as ex:
            pushed = dict(zip(hosts, ex.map(lambda h: push(h, files), hosts)))
            pulled = dict(zip(hosts, ex.map(pull_liveness, hosts)))
    s = {"t": int(time.time()), "answered": sorted(h for h, v in got.items() if v), "silent": sorted(h for h, v in got.items() if not v), "ages_s": ages,
         "paths": text.count("\n") - 2, "holder_paths": None if want is None else len(want),
         "push_failed": sorted(h for h, v in pushed.items() if not v), "liveness_pull_failed": sorted(h for h, v in pulled.items() if not v)}
    with open(os.path.join(a.state, "sync.jsonl"), "a") as f:
        f.write(json.dumps(s) + "\n")
    print(json.dumps(s))
    return 0 if not s["push_failed"] else 1


if __name__ == "__main__":
    sys.exit(main())
