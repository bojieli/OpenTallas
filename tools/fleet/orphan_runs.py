#!/usr/bin/env python3
"""orphan_runs.py -- ORPHAN-RUNS (R78 / FLEET-FIX 12-17), REPORT ONLY: it never stops, signals, moves or deletes anything.

A build host's container can outlive the ot-run / ot-heavy unit that started it: the wrapper dies (epyc8 12-16 23:47: disk full, dockerd could not write the
container log, the scope ended while OpenROAD kept running), nothing harvests or exports the result, admission no longer tracks it, a watcher reads "DIED".
Hourly on the hub: for every build host, every running container that carries the ot.unit label whose unit (<unit>.scope / <unit>.service of the user manager)
is not active AND no process other than the container's own names that unit  =  ORPHAN: host, unit, container, age, last log write, writable mounts.
Containers WITHOUT the label are not ot-run managed (lanes docker-run them directly: outside admission by design); they are listed on their own
line, counted per host, never as orphans.  One post (lane ORPHAN-RUNS) when the set of orphans changed since the last post.

  python3 -I orphan_runs.py [--hosts h1,h2] [--post]
"""
import argparse
import json
import os
import subprocess
import sys

HOSTS = ["epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]
STATE = os.path.expanduser(os.environ.get("OT_ORPHAN_RUNS_STATE", "~/.local/state/orphan-runs.json"))
POST_SH = os.path.expanduser(os.environ.get("OT_ORPHAN_POST_SH", "~/coord/bin/post.sh"))

# runs ON the build host (bash -s); one tab-separated row per running container; read only
PROBE = r"""
now=$(date +%s)
for c in $(docker ps -q 2>/dev/null); do
  u=$(docker inspect -f '{{index .Config.Labels "ot.unit"}}' "$c" 2>/dev/null) || continue
  n=$(docker inspect -f '{{.Name}}' "$c" 2>/dev/null | sed 's#^/##') || continue
  st=$(docker inspect -f '{{.State.StartedAt}}' "$c" 2>/dev/null) || continue
  age=$(( (now - $(date -d "$st" +%s)) / 60 ))
  state=-; drv=0
  if [ -n "$u" ]; then
    state=$(systemctl --user show -p ActiveState --value "$u.scope" 2>/dev/null)
    [ "$state" = active ] || state=$(systemctl --user show -p ActiveState --value "$u.service" 2>/dev/null)
    [ -n "$state" ] || state=none
    drv=$(ps -eo args | grep -F -- "$u" | grep -v -E 'grep|docker run|ot.unit' | wc -l)
  fi
  mnt=$(docker inspect -f '{{range .Mounts}}{{if .RW}}{{.Source}} {{end}}{{end}}' "$c" 2>/dev/null | awk '{print $1}')
  lw=""; [ -n "$mnt" ] && lw=$(find "$mnt" -maxdepth 2 -type f -name '*.log' -printf '%TY-%Tm-%Td_%TH:%TM\n' 2>/dev/null | sort | tail -1)
  printf 'C\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$n" "$u" "$state" "$drv" "$age" "$lw" "$mnt"
done
"""


def probe(host, run=subprocess.run):
    """-> the host's probe output ('' when the host cannot be read: reported as unreadable, never as clean)"""
    try:
        r = run(["ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", "-o", "ControlPath=none", host, "bash", "-s"],
                input=PROBE, capture_output=True, text=True, timeout=120)
    except Exception:
        return None
    return r.stdout if r.returncode == 0 else None


def parse(host, text):
    """pure: -> (orphans, unlabeled_names).  orphan = labeled, unit not active, no driver process"""
    orphans, unlabeled = [], []
    for ln in (text or "").splitlines():
        f = ln.split("\t")
        if len(f) < 8 or f[0] != "C":
            continue
        _c, name, unit, state, drv, age, lw, mnt = f[:8]
        if not unit:
            unlabeled.append(name)
            continue
        try:
            drivers, age_min = int(drv), int(age)
        except ValueError:
            continue
        if state != "active" and drivers == 0:
            orphans.append({"host": host, "unit": unit, "container": name, "age_min": age_min, "last_log": lw or "none", "mount": mnt})
    return orphans, unlabeled


def render(orphans, unlabeled, unreadable):
    head = "ORPHAN-RUNS %d container(s) alive whose ot-run unit is inactive and has no driver (REPORT ONLY, nothing touched)" % len(orphans)
    lines = [head]
    for o in sorted(orphans, key=lambda o: (-o["age_min"], o["host"])):
        lines.append("- %s unit %s container %s age %.1f h last log write %s mount %s" % (
            o["host"], o["unit"], o["container"], o["age_min"] / 60.0, o["last_log"], (o["mount"] or "-")[:140]))
    if unlabeled:
        lines.append("unlabeled (no ot.unit, docker-run directly, outside admission): " + ", ".join("%s %d" % (h, len(v)) for h, v in sorted(unlabeled.items()) if v))
    if unreadable:
        lines.append("UNREADABLE hosts (not clean): " + " ".join(sorted(unreadable)))
    return "\n".join(lines)


def main(argv=None, probe_fn=probe, post_fn=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hosts", default=",".join(HOSTS))
    ap.add_argument("--post", action="store_true")
    a = ap.parse_args(argv)
    orphans, unlabeled, unreadable = [], {}, []
    for h in [x for x in a.hosts.split(",") if x]:
        out = probe_fn(h)
        if out is None:
            unreadable.append(h)
            continue
        o, u = parse(h, out)
        orphans += o
        unlabeled[h] = u
    text = render(orphans, unlabeled, unreadable)
    print(text)
    if a.post:
        keys = sorted("%s:%s" % (o["host"], o["container"]) for o in orphans) + ["unreadable:" + h for h in sorted(unreadable)]
        try:
            old = json.load(open(STATE))
        except (OSError, ValueError):
            old = None
        if keys != old and (keys or old):
            (post_fn or (lambda t: subprocess.run(["bash", POST_SH, "ORPHAN-RUNS", t], timeout=120)))(text)
        try:
            os.makedirs(os.path.dirname(STATE), exist_ok=True)
            json.dump(keys, open(STATE, "w"))
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
