"""ot_job_preflight (TOOL-LIFECYCLE 12-04): every input of a sealed job exists where the job will start, checked BEFORE the job is queued.

Why: ot-job resolves a spec's inputs only after ot-run admitted the job on a host, i.e. after its queue wait.  A missing input
(HEAD-BANDS rc 78 x3: the snapshot lacked provenance_bind.json; a path-only input staged on one host; a fetch host that lost the
object) therefore failed after hours of waiting, three times in a row.  ot-run now asks, before placement, the question ot-job would
answer later, with the same resolution order as ot-job.resolve:

   an input / work seed is available on candidate host H when
     * its sha is in H's ot-store (objects/<sha[:2]>/<sha>), or
     * its path exists on H, or
     * its fetch host F (not H) holds the sha in its store or the path (ot-job fetches it over ssh), and
   every "need" file the spec names relative to a path-based input exists beside it (a path that exists but lacks the file the job
   reads: provenance_bind.json).

It reads only existence.  It never looks at load, memory or disk and is not an admission gate: hosts that cannot start the job are
dropped from the candidates, and when no candidate can, the job is NOT-RUN SETUP at once, naming the missing items, instead of a rc 99
after the queue.  OT_RUN_NO_JOB_PREFLIGHT=1 turns it off.  A host that does not answer proves nothing (ot-run's own placement drops a dead candidate, and a fetch host name may only
resolve on the candidates): only a host that answered and lacks the item counts as missing.  Stdlib only."""
import json
import os
import shlex
import subprocess

STORES = ("/srv/opentallas-scratch2/ot-store", "/srv/opentallas-scratch3/ot-store")


def spec_items(spec):
    """-> [{kind, sha, path, host, need}] of the inputs and the work seeds of an ot-job spec dict"""
    out = []
    for kind, rows in (("input", spec.get("inputs") or []), ("seed", ((spec.get("work") or {}).get("seed")) or [])):
        for i in rows:
            if not isinstance(i, dict) or not (i.get("sha") or i.get("path")):
                continue
            out.append({"kind": kind, "sha": i.get("sha"), "path": i.get("path"), "host": i.get("host"),
                        "need": [n for n in (i.get("need") or []) if isinstance(n, str) and n and not os.path.isabs(n) and ".." not in n.split("/")],
                        "at": i.get("at") or i.get("path")})
    return out


def keys_of(items):
    """the probe keys: P:<path> (exists), S:<sha> (in a store), N:<path>/<need>"""
    ks = []
    for it in items:
        if it["sha"]:
            ks.append("S:" + it["sha"])
        if it["path"]:
            ks.append("P:" + it["path"])
            ks += ["P:" + os.path.join(it["path"], n) for n in it["need"]]
    return list(dict.fromkeys(ks))


def probe_script(keys, stores=STORES):
    """the shell a host runs: one '1 key' / '0 key' line per key"""
    lines = []
    for k in keys:
        t, v = k[:1], k[2:]
        if t == "P":
            lines.append(f"if test -e {shlex.quote(v)}; then echo \"1 {k}\"; else echo \"0 {k}\"; fi")
        else:
            tests = " || ".join(f"test -f {shlex.quote(os.path.join(s, 'objects', v[:2], v))}" for s in stores)
            lines.append(f"if {tests}; then echo \"1 {k}\"; else echo \"0 {k}\"; fi")
    return "\n".join(lines)


def ssh_probe(host, keys, runner=None):
    """-> {key: bool}, or None when the host did not answer"""
    if not keys:
        return {}
    run = runner or (lambda argv, inp: subprocess.run(argv, input=inp, capture_output=True, text=True, timeout=120))
    try:
        r = run(["ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", host, "bash -s"], probe_script(keys))
    except Exception:
        return None
    got = {}
    for ln in (r.stdout or "").splitlines():
        if len(ln) > 2 and ln[0] in "01" and ln[1] == " ":
            got[ln[2:]] = ln[0] == "1"
    return got if got else None if r.returncode else {}


def _have(rows, key):
    return bool(rows and rows.get(key))


def check_item(it, h, rows):
    """-> '' (available when the job starts on h) or the reason it is not.  rows: {host: {key: bool} | None}"""
    where = []
    if it["sha"] and _have(rows.get(h), "S:" + it["sha"]):
        where.append((h, "store"))
    if it["path"] and _have(rows.get(h), "P:" + it["path"]):
        where.append((h, "path"))
    f = it["host"]
    fetch_bad = ""
    if not where and f and f != h:
        fr = rows.get(f)
        if fr is None:
            return ""          # the fetch host does not answer THIS client (an ssh alias such as "hub" may only exist on the candidates): unproven, not missing
        else:
            if it["sha"] and _have(fr, "S:" + it["sha"]):
                where.append((f, "store"))
            if it["path"] and _have(fr, "P:" + it["path"]):
                where.append((f, "path"))
            if not where:
                fetch_bad = f"fetch host {f} has neither " + " nor ".join(x for x in (it["sha"] and f"sha {it['sha'][:12]}", it["path"]) if x)
    if not where:
        what = it["path"] or ("sha " + str(it["sha"])[:12])
        return f"{it['kind']} {what}: not in the store or at the path on {h}" + (f"; {fetch_bad}" if fetch_bad else ", and the spec names no fetch host")
    for n in it["need"]:
        for w, how in where:
            if how == "path" and _have(rows.get(w), "P:" + os.path.join(it["path"], n)):
                break
        else:
            if any(how == "path" for _, how in where):
                return f"{it['kind']} {it['path']}: lacks {n} (the job reads it)"
    return ""


def preflight(spec, hosts, probe=None):
    """-> (kept hosts in order, {host: [reason]}).  A host that does not answer is kept (ot-run placement judges it).  Never raises:
    a spec that cannot be read / has no inputs keeps every host."""
    items = spec_items(spec) if isinstance(spec, dict) else []
    if not items or not hosts:
        return list(hosts), {}
    keys = keys_of(items)
    probe = probe or ssh_probe
    fetch_hosts = sorted({it["host"] for it in items if it["host"]} - set(hosts))
    rows = {}
    try:
        import concurrent.futures as cf
        todo = list(hosts) + fetch_hosts
        with cf.ThreadPoolExecutor(max(1, len(todo))) as ex:
            for h, r in zip(todo, ex.map(lambda x: probe(x, keys), todo)):
                rows[h] = r
    except Exception:
        return list(hosts), {}
    missing = {}
    for h in hosts:
        if rows.get(h) is None:
            continue
        why = [w for w in (check_item(it, h, rows) for it in items) if w]
        if why:
            missing[h] = why
    return [h for h in hosts if h not in missing], missing


def refusal(missing, kept_any=False):
    """the NOT-RUN text"""
    first = next(iter(missing.items()))
    more = f" (+{len(missing) - 1} more candidate host(s) the same way)" if len(missing) > 1 else ""
    return (f"NOT-RUN SETUP missing job input on every candidate host: {first[0]}: {'; '.join(first[1][:3])}"
            f"{' ...' if len(first[1]) > 3 else ''}{more}; stage the input (a seed or input on a host the spec names) or fix the spec, "
            f"or set OT_RUN_NO_JOB_PREFLIGHT=1")


def preflight_file(path, hosts, probe=None):
    try:
        with open(path) as f:
            spec = json.load(f)
    except (OSError, ValueError):
        return list(hosts), {}
    return preflight(spec, hosts, probe)
