"""ot_image_gate: ORFS docker image presence at admission (FLEET-OPS-R5 1.24, P-ORFS-IMAGE-NOT-ON-ALL-HOSTS).

TOOL-ORPATCH builds openroad/orfs:asap7lock-otN per host; one host (epyc9, disk 97 %) never got ot3, so PILOT and ORPATCH disagreed on which hosts
could run it, and a kit whose orfs_image names a tag its host lacks died inside run_kit.sh.  ot-run now asks, before placement:

  find_images(cmd, d, spec)        the ORFS image tags a job names: the command text (repo:tag, OT_KIT_ORFS_IMAGE=tag), a --job spec (any string value),
                                   and an orfs_image file in the run dir / beside a script argument (the file gen_phys.write_orfs_image writes)
  host_images(host)                the host's `docker images` tag set, cached 5 min in ~/.local/state/ot_host_images.json (OT_IMAGE_CACHE),
                                   read through the host_health ssh gate when it is importable; None = host did not answer (proves nothing)
  filter_hosts(hosts, images)      -> (kept, {host: [missing image]}); a host that did not answer is kept
  refusal(missing, ...)            NOT-RUN SETUP text with the exact image and the fix command (tools/fleet/ot-image-sync HOST TAG --apply)

Presence is by TAG, not image id: TOOL-ORPATCH rebuilds each tag per host, so ids of asap7lock-ot1..3 differ per host by design.  The check never looks at
load, memory or disk; OT_RUN_NO_IMAGE_CHECK=1 turns it off.  Stdlib only."""
import json
import os
import re
import subprocess
import sys
import time

TTL_S = 300
LIST_CMD = "docker images --format '{{.Repository}}:{{.Tag}}'"
SYNC_TOOL = "tools/fleet/ot-image-sync"

# repo[:tag] of an ORFS image; not part of a longer path or identifier (/x/opentallas/orfs_image, openroad/orfs-foo)
_IMG = re.compile(r"(?<![\w./-])((?:openroad|opentallas)/orfs(?::[A-Za-z0-9_][A-Za-z0-9_.-]*)?)(?![\w/-])")
_ENVK = re.compile(r"\bOT_KIT_ORFS_IMAGE=['\"]?([A-Za-z0-9_./:-]+)")
_BARE = re.compile(r"asap7lock-ot[0-9a-z]+")


def norm(name):
    """a bare tag asap7lock-otN means openroad/orfs:<tag> (gen_phys.write_orfs_image); a repo without tag is :latest"""
    name = (name or "").strip().strip("'\"")
    if not name:
        return ""
    if _BARE.fullmatch(name):
        return "openroad/orfs:" + name
    if re.fullmatch(r"(?:openroad|opentallas)/orfs", name):
        return name + ":latest"
    return name


def _scan(text, out):
    for m in _ENVK.finditer(text):
        n = norm(m.group(1))
        if n and ("/" in n or ":" in n):
            out.add(n)
    for m in _IMG.finditer(text):
        out.add(norm(m.group(1)))


def _walk(o, out):
    if isinstance(o, str):
        _scan(o, out)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k in ("image", "orfs_image") and isinstance(v, str) and v.strip():
                n = norm(v)
                if "/" in n:
                    out.add(n)
            _walk(v, out)
    elif isinstance(o, (list, tuple)):
        for v in o:
            _walk(v, out)


def _file_image(path, out, read=None):
    read = read or (lambda p: open(p).read(4096))
    try:
        ln = read(path).strip().splitlines()[0]
    except (OSError, IndexError, ValueError):
        return
    n = norm(ln)
    if re.fullmatch(r"[\w.-]+/[\w.-]+:[\w.-]+", n or ""):
        out.add(n)


def find_images(cmd, d=None, spec_path=None, read=None, isfile=os.path.isfile):
    """-> sorted ORFS image names the job names (see module doc); files that are not readable here are skipped silently"""
    out = set()
    words = [str(w) for w in (cmd or [])]
    _scan(" ".join(words), out)
    if spec_path:
        try:
            _walk(json.load(open(spec_path)), out)
        except (OSError, ValueError):
            pass
    dirs = []
    if d:
        dirs.append(d)
    for w in words:
        if w.startswith("/") and "\n" not in w and len(w) < 400:
            dirs.append(os.path.dirname(w) if not os.path.isdir(w) else w)
    for dd in dict.fromkeys(dirs):
        p = os.path.join(dd, "orfs_image")
        if isfile(p):
            _file_image(p, out, read)
    return sorted(out)


# ---- per-host listing --------------------------------------------------------------------------------------------------------------------------
def cache_path():
    p = os.environ.get("OT_IMAGE_CACHE")
    if p:
        return p
    if "pytest" in sys.modules:
        return None
    return os.path.expanduser("~/.local/state/ot_host_images.json")


def _cache_load(path):
    try:
        return json.load(open(path)) if path else {}
    except (OSError, ValueError):
        return {}


def _cache_save(path, book):
    if not path:
        return
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = "%s.%d.tmp" % (path, os.getpid())
        with open(tmp, "w") as fh:
            json.dump(book, fh)
        os.replace(tmp, path)
    except OSError:
        pass


def _gate_run():
    """host_health.run (the one ssh gate: dead host skipped, ConnectTimeout clamped) when the autopilot tree is beside this file, else subprocess.run"""
    try:
        here = os.path.dirname(os.path.realpath(__file__))
        for p in (os.path.join(here, "..", "autopilot"), here):
            if p not in sys.path:
                sys.path.append(p)
        import host_health
        return host_health.run
    except Exception:
        return subprocess.run


def list_argv(host):
    if host in ("localhost", "", None):
        return ["bash", "-c", LIST_CMD]
    return ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", host, LIST_CMD]


def host_images(host, run=None, now=None, path=None, ttl=TTL_S, fresh=False):
    """-> set of 'repo:tag' on HOST, or None when the host did not answer.  A cached answer younger than ttl is used (never for fresh=True)."""
    now = time.time() if now is None else now
    path = cache_path() if path is None else path
    book = _cache_load(path)
    ent = book.get(host)
    if not fresh and isinstance(ent, dict) and now - float(ent.get("ts", 0)) < ttl and isinstance(ent.get("images"), list):
        return set(ent["images"])
    run = run or _gate_run()
    try:
        r = run(list_argv(host), capture_output=True, text=True, timeout=90)
    except Exception:
        return None
    if getattr(r, "returncode", 1) != 0:
        return None
    imgs = sorted({ln.strip() for ln in (r.stdout or "").splitlines() if ln.strip() and "<none>" not in ln})
    book = _cache_load(path)
    book[host] = {"ts": now, "images": imgs}
    _cache_save(path, book)
    return set(imgs)


def invalidate(host, path=None):
    path = cache_path() if path is None else path
    book = _cache_load(path)
    if book.pop(host, None) is not None:
        _cache_save(path, book)


def filter_hosts(hosts, images, lister=None):
    """-> (kept hosts, {host: [missing images]}).  A host whose listing did not answer is kept (unknown is not missing)."""
    lister = lister or host_images
    if not images:
        return hosts, {}
    miss = {}
    for h in hosts:
        have = lister(h)
        if have is None:
            continue
        m = [i for i in images if i not in have]
        if m:
            miss[h] = m
    if not miss:
        return hosts, {}
    return [h for h in hosts if h not in miss], miss


def refusal(missing):
    """NOT-RUN reason: every candidate host lacks an image; names each image, the hosts, and the fix command"""
    imgs = sorted({i for m in missing.values() for i in m})
    hosts = sorted(missing)
    fix = "; ".join("%s %s %s --apply" % (SYNC_TOOL, h, i) for h in hosts for i in missing[h])
    return ("SETUP image %s missing on %s (docker images has no such tag); fix: %s" % (", ".join(imgs), ", ".join(hosts), fix))
