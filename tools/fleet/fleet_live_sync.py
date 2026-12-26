#!/usr/bin/env python3
"""fleet_live_sync (hub, every 2 min; DELETE-SAFETY 12-06): makes "a running process protects the path" true ACROSS hosts and makes every delete auditable.

  1. ask every live host which /srv paths its ot-run clients and running containers name (the snippet below runs on the host's stock python3: no
     dependence on the host's runtime copy); a host that does not answer keeps its previous answer with NO expiry (older answers only over-protect; silence is never
     "nothing live"; retire a terminated host by removing hosts/<name>.txt); a partial answer (docker silent) is added to the previous one.  Each host is
     asked by its own detached --fetch process: the sync waits WAIT_S, a slower host lands in a later run and never delays the others;
     machines the hub cannot reach (the lane machine) push their own answer into STATE/hosts/<name>.txt.
  2. merge -> "# built <epoch>" + one path per line -> ~/.local/state/ot-delete-guard/fleet_live.txt on every host (ot_delete_guard.fleet_refusal reads it;
     a list older than 30 min makes the guard refuse fleet paths, so a dead hub stops deletes instead of blinding them).
  3. the shared-input list (ot_input_holder.build of kit_wave.json) -> ~/.local/state/ot-input-holder/paths.d/wave.txt on every host.
  4. pull each host's deletion-time liveness log into hub-coord/delete-liveness/<host>.jsonl (one place to ask "who deleted X, and what did it see").
usage: fleet_live_sync.py [--hosts a,b] [--kit-wave FILE] [--state DIR] [--no-push]      Stdlib only; never deletes anything."""
import argparse, concurrent.futures as cf, fcntl, inspect, json, os, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import approved_list as AL
import keep_dbs as KD
import ot_input_holder as H
from ot_delete_guard import HOST_ALIAS, cmd_targets

import ot_hub as HUBID
# COORD-MOVE 12-06 (OWNER: "move the coordination to localhost."): the hub was the literal "intel2", asked LOCALLY.  Run on a hub elsewhere that
# stored this machine's processes as intel2's answer: intel2's ~500 clients left the list and their dirs lost protection on every host.  The hub and
# the host list now come from ot_hub: every build host (intel2 included) is asked over ssh unless it IS the hub, and a hub that is not a build
# host is one more client machine in the list (its ot-run clients name dirs on the build hosts), asked locally and pushed to locally.
HOSTS = HUBID.client_hosts()
HUB = HUBID.name()
KW = os.path.expanduser("~/coord/autopilot/kit_wave.json")
STATE = os.path.expanduser("~/.local/state/ot-fleet-live")
LIVENESS_DST = os.path.join(os.path.realpath(os.path.expanduser("~/coord")), "delete-liveness")      # the hub's coord tree (intel2: .../hub-coord, as before)
DOCKER_TIMEOUT_S = 240      # epyc10 12-06 19:08: load 600+, `docker ps` 28-55 s
EXPORT_TIMEOUT_S = 600
WAIT_S = 90
PUSH_TIMEOUT_S = 180
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=90", "-o", "ControlPath=none"]
# DISK-RECLAIM-R2 12-15 (COORD): a bare lane dir in the list protects EVERY entry beneath it (ot_delete_guard.live_dir_above is ancestor-based).
# MERGED-DRC's queue passes `ot-run --dir <lane dir>` on every job, so all of out/ and rec/ (1.5 TB on intel3) stayed refused for as long as
# one job anywhere was queued.  Those clients also name their own per-job paths, absolute (--odb <lane>/rec/<job>/6_final.odb,
# --out <lane>/out/drc/<job>, --cores <lane>/core, --core-cache <lane>/out/cores), which keep protecting the in-flight jobs.  So for these lanes
# a bare lane dir named by an ot-run CLIENT is exported as "<lane dir>/.": the lane dir itself stays refused (ot_delete_guard.names_path matches
# it followed by "/"), its idle children do not; same convention as the legacy protected list.  A container mount of the lane dir and an
# ot-fleet-hold of it (a deliberate whole-tree hold) are exported bare, as before.  Every other lane keeps the whole-tree form.
DOT_LANES = tuple(x.strip() for x in os.environ.get("OT_FLEET_DOT_LANES", "MERGED-DRC").split(",") if x.strip())
EXPORT_PY = r'''
import glob, re, socket, subprocess, time
SRV = re.compile(r"/srv/opentallas-scratch[0-9]*/claude/[A-Za-z0-9._+/@=-]+")
LANE = re.compile(r"^/srv/opentallas-scratch[0-9]*/claude/([^/]+)$")
DOT = DOT_LANES_HERE
SHELL_RUN = re.compile(r"(^|&&|;|\|\||\|)\s*(\w+=\S*\s+)*(\S*/)?ot-run\s")      # `... && VAR= ot-run --x` inside one shell string


def is_client(c):
    """the program run IS ot-run: argv[0], or the script of an interpreter (python3 [-I] .../ot-run), or a command at the start of a shell
    string handed to ssh / sh -c.  A cmdline that only mentions it (grep ot-run <lane>, ot-run-follow, tail .../ot-run.log) is not a client."""
    a = [x for x in c.split("\n") if x]
    if not a:
        return False
    base = lambda x: x.rsplit("/", 1)[-1]
    if base(a[0]) == "ot-run":
        return True
    if base(a[0]).startswith("python"):
        script = next((x for x in a[1:] if not x.startswith("-")), "")
        return base(script) == "ot-run"
    if base(a[0]) in ("ssh", "sh", "bash"):
        return any(SHELL_RUN.search(x) for x in a[1:])
    return False


SHELL_DELETE = re.compile(r"(^|&&|;|\|\||\|)\s*(\w+=\S*\s+)*(\S*/)?ot-delete(\s|$)")
DELETERS = ("ot-delete", "ot_delete_guard.py")


def is_delete(c):
    """TOOLFIX 12-26: the program run is ot-delete.  A delete of ot-run.job.json paths mentions "ot-run", and listing its targets as
    live refused the very delete that asked.  A shell string that also names the ot-run tool itself stays counted."""
    a = [x for x in c.split("\n") if x]
    if not a:
        return False
    base = lambda x: x.rsplit("/", 1)[-1]
    if base(a[0]) in DELETERS:
        return True
    if base(a[0]).startswith("python"):
        return base(next((x for x in a[1:] if not x.startswith("-")), "")) in DELETERS
    if base(a[0]) in ("ssh", "sh", "bash"):
        return any(SHELL_DELETE.search(x) for x in a[1:]) and not any(re.search(r"ot-run(?![.\w])", x) for x in a[1:])
    return False


HOST_ALIAS = HOST_ALIAS_HERE
_SSH_OPTS_WITH_VALUE = set("bcDEeFIiJLlmOopQRSWw")
CMD_TARGETS_HERE


def scoped(c):
    """TOOLFIX 12-23: 'h1,h2' when this ot-run client is scoped (ot_delete_guard.cmd_targets, the SAME source text: --strict-host + one --hosts of known aliases), else '' (unclear: counts on every host)"""
    tg = cmd_targets([x for x in c.split("\n") if x])
    return ",".join(sorted(tg)) if tg else ""


def client_path(p):
    m = LANE.match(p)
    return p + "/." if m and m.group(1) in DOT else p


out = set()
for p in glob.glob("/proc/[0-9]*"):
    try:
        c = open(p + "/cmdline", "rb").read().decode("latin1").replace("\0", "\n")
    except OSError:
        continue
    if "ot-fleet-hold" in c:
        out.update(m.group(0).rstrip("/") for m in SRV.finditer(c))
    elif is_client(c):
        tg = scoped(c)
        out.update(("@" + tg + " " if tg else "") + client_path(m.group(0).rstrip("/")) for m in SRV.finditer(c))
    elif "ot-run" in c and not is_delete(c):
        out.update(m.group(0).rstrip("/") for m in SRV.finditer(c))         # ot-run-follow, spill tools ...: as before, never the lane-only form
dk = "none"
try:
    ps = subprocess.run(["docker", "ps", "-q"], capture_output=True, text=True, timeout=DOCKER_TIMEOUT)
    if ps.returncode != 0:
        raise RuntimeError("docker ps failed")
    ids = ps.stdout.split()
    if ids:
        r = subprocess.run(["docker", "inspect", "--format", "{{range .Mounts}}{{.Source}}{{println}}{{end}}"] + ids, capture_output=True, text=True, timeout=DOCKER_TIMEOUT)
        # TOOLFIX 12-23 (FLEET-FIX: a job's container on epyc7 made the SAME path undeletable on epyc9, 54 GB): a mount source is a path on THIS host's disk, so it
        # protects it here only; the "@<alias> " prefix is the host scope the guard already reads (fleet_text_here).  This host unknown: bare, counts everywhere.
        me = HOST_ALIAS.get(socket.gethostname()) or (socket.gethostname() if socket.gethostname() in HOST_ALIAS.values() else None)
        out.update((("@" + me + " ") if me else "") + m.group(0).rstrip("/") for m in SRV.finditer(r.stdout))
        if r.returncode != 0 and any("no such" not in x.lower() for x in r.stderr.splitlines() if x.strip()):
            raise RuntimeError("docker inspect failed")     # a container that just exited is fine; anything else is not an answer
    dk = "ok %d" % len(ids)
except FileNotFoundError:
    dk = "no-docker"
except Exception as e:
    dk = "no-answer"
print("# host %s %d docker=%s" % (socket.gethostname(), time.time(), dk))
print("\n".join(sorted(out)))
'''.replace("timeout=DOCKER_TIMEOUT)", "timeout=%d)" % DOCKER_TIMEOUT_S).replace("DOT_LANES_HERE", repr(DOT_LANES)).replace("HOST_ALIAS_HERE", repr(dict(HOST_ALIAS))).replace("CMD_TARGETS_HERE", inspect.getsource(cmd_targets))


def export_host(h, timeout=EXPORT_TIMEOUT_S):
    """-> text of the host's answer (header docker=no-answer: partial) or None"""
    cmd = ["python3", "-I", "-"] if h == HUB else SSH + [h, "python3 -I -"]
    try:
        r = subprocess.run(cmd, input=EXPORT_PY, capture_output=True, text=True, timeout=timeout)
    except Exception:  # noqa: BLE001
        return None
    if r.returncode != 0 or not r.stdout.startswith("# host "):
        return None
    return r.stdout


def store(host_dir, h, txt):
    """write <h>.txt.  No answer keeps the file; an answer without the container mounts only ADDS paths and keeps the previous header (age = last full answer)"""
    if not txt:
        return
    dst = os.path.join(host_dir, h + ".txt")
    if "docker=no-answer" in txt.split("\n", 1)[0] and os.path.exists(dst):
        old = open(dst, errors="replace").read().split("\n")
        txt = "\n".join([old[0]] + sorted({x for x in old[1:] + txt.split("\n")[1:] if x.startswith("/srv/") or x.startswith("@")})) + "\n"
    tmp = dst + ".tmp"
    open(tmp, "w").write(txt); os.replace(tmp, dst)


def fetch(host_dir, h):
    """ask one host and store its answer; at most one asker per host at a time"""
    with open(os.path.join(host_dir, h + ".lock"), "w") as lk:
        try:
            fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            return 0
        store(host_dir, h, export_host(h))
    return 0


def collect(hosts, state, wait_s=WAIT_S, cmd=None):
    """one detached fetcher per host; returns after wait_s at the latest, slow fetchers keep running"""
    cmd = cmd or (lambda h: [sys.executable, "-I", os.path.abspath(__file__), "--fetch", h, "--state", state])
    procs = [subprocess.Popen(cmd(h), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True) for h in hosts]
    end = time.time() + wait_s
    for p in procs:
        try:
            p.wait(max(0.0, end - time.time()))
        except subprocess.TimeoutExpired:
            pass


def answered(host_dir, h, since):
    try:
        with open(os.path.join(host_dir, h + ".txt"), errors="replace") as f:
            return int(f.readline().split()[3]) >= since - 30
    except (OSError, IndexError, ValueError):
        return False


def merge(host_dir, now=None):
    """-> (text, {host: age_s}) from every <host>.txt in host_dir, however old (silence is not "nothing live")"""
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
        ages[f[:-4]] = int(now - t)
        paths.update(x.strip() for x in lines[1:] if x.startswith("/srv/") or (x.startswith("@") and " /srv/" in x))
    head = "# built %d\n# hosts %s\n" % (now, " ".join("%s:%ds" % kv for kv in sorted(ages.items())))
    return head + "\n".join(sorted(paths)) + "\n", ages


def push_groups(files):
    """[(local, remote)] -> [[(local, remote)]], one login each: neighbours with the same local and remote folder and unchanged names go together (FLEET 12-26: 265
    approved lists at 2.5 s a login held every approved deletion for 11 minutes per host).  A table.tsv always goes alone and after its lists: it names them."""
    out, last, tables = [], None, [f for f in files if os.path.basename(f[0]) == "table.tsv"]
    for f in files:
        if f in tables:
            continue
        key = (os.path.dirname(f[0]), os.path.dirname(f[1])) if os.path.basename(f[0]) == os.path.basename(f[1]) and "\n" not in f[0] else None
        if key and key == last:
            out[-1].append(f)
        else:
            out.append([f])
        last = key
    return out + [[f] for f in tables]


def push(h, files):
    """files [(local, remote-under-home)] -> True when all landed (rsync writes a temp file and renames it: readers never see half a list).
    A table.tsv stays back when a list of its folder did not land: the host keeps its old table, which names only lists it has"""
    ok, bad = True, set()
    for g in push_groups(files):
        (src, dst), rdir = g[0], os.path.dirname(g[0][1])
        if os.path.basename(src) == "table.tsv" and rdir in bad:
            ok = False
            continue
        many, inp = len(g) > 1, None
        opts = ["rsync", "-a"] + (["--files-from=-"] if many else [])        # exactly the named files, never a folder: no *.tmp, no older list
        if many:
            inp = "".join(os.path.basename(a) + "\n" for a, _b in g)
            src, dst = os.path.dirname(src) + "/", rdir + "/"
        if h == HUB:
            cmd = opts + [src, os.path.expanduser("~/" + dst)]
            os.makedirs(os.path.expanduser("~/" + rdir), exist_ok=True)
        else:
            cmd = opts + ["--rsync-path", "mkdir -p ~/%s && rsync" % rdir, "-e", " ".join(SSH), src, "%s:%s" % (h, dst)]
        try:
            good = subprocess.run(cmd, capture_output=True, text=True, timeout=PUSH_TIMEOUT_S, input=inp).returncode == 0
        except Exception:  # noqa: BLE001
            good = False
        if not good:
            ok = False
            bad.add(rdir)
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
    ap.add_argument("--fetch", help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    hosts = [h for h in a.hosts.split(",") if h]
    hd = os.path.join(a.state, "hosts"); os.makedirs(hd, exist_ok=True)
    if a.fetch:
        return fetch(hd, a.fetch)
    t0 = time.time()
    collect(hosts, a.state)
    got = {h: answered(hd, h, t0) for h in hosts}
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
    try:                                              # KEEP-DBS 12-25: COUNT's keep list and releases; not rebuilt -> the hosts' copy ages and the guard refuses
        text_ = KD.build()
        kl = os.path.join(a.state, "keep_dbs.tsv")
        open(kl + ".tmp", "w").write(text_)
        os.replace(kl + ".tmp", kl)
        files.append((kl, ".local/state/ot-delete-guard/keep_dbs.tsv"))
        keep_rows = text_.count("\nkeep\t")
    except (OSError, ValueError) as e:
        keep_rows = None
        print("keep list not rebuilt: %s" % e, file=sys.stderr)
    try:                                              # APPROVED-LIST 12-25: not rebuilt -> the hosts' copy ages and approves nothing
        ad = os.path.join(a.state, "approved"); os.makedirs(ad, exist_ok=True)
        for name, text_ in AL.build():
            with open(os.path.join(ad, name + ".tmp"), "w") as f:
                f.write(text_)
            os.replace(os.path.join(ad, name + ".tmp"), os.path.join(ad, name))
            files.append((os.path.join(ad, name), ".local/state/ot-delete-guard/approved/" + name))
    except (OSError, ValueError) as e:
        print("approved lists not rebuilt: %s" % e, file=sys.stderr)
    pushed, pulled = {}, {}
    if not a.no_push:
        with cf.ThreadPoolExecutor(len(hosts) or 1) as ex:
            pushed = dict(zip(hosts, ex.map(lambda h: push(h, files), hosts)))
            pulled = dict(zip(hosts, ex.map(pull_liveness, hosts)))
    s = {"t": int(time.time()), "answered": sorted(h for h, v in got.items() if v), "silent": sorted(h for h, v in got.items() if not v), "ages_s": ages,
         "paths": text.count("\n") - 2, "holder_paths": None if want is None else len(want), "keep_rows": keep_rows,
         "push_failed": sorted(h for h, v in pushed.items() if not v), "liveness_pull_failed": sorted(h for h, v in pulled.items() if not v)}
    with open(os.path.join(a.state, "sync.jsonl"), "a") as f:
        f.write(json.dumps(s) + "\n")
    print(json.dumps(s))
    return 0 if not s["push_failed"] else 1


if __name__ == "__main__":
    sys.exit(main())
