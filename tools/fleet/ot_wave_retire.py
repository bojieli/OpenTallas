#!/usr/bin/env python3
"""ot_wave_retire: hourly retirement of finished kit-wave item / private-kit dirs under */runs/*/kit-wave/<die>/<plan>/{items/<item>, private/<fam>/<unit>}
(DISK-R2, OWNER standing rule: aggressive cleanup automatic on every build host).  Dry unless --apply.  Every deletion goes through ot-delete (guard:
protected / live kit_wave records / live processes / leases) after its own dry run; a SKIP there is final.

TOOLFIX 12-23 (COORD, second incident: 17 folders / 237 GB on epyc14 deleted with .keep markers): a folder is KEPT when a `.keep*` file is in it, in any
parent up to the kwNN-wave-* lane root, or anywhere below it; every *.odb sha256 is written (fsynced) to the manifest BEFORE the removal; a COUNTED unit
(a signoff json with verdict SIGNED / LOCAL_PASS) goes only when every one of its *.odb sha256 is in the archive sha list (--archive-shas), size never counts.
Any read error, empty list, missing odb, unwritable manifest = kept.
Older text: An item is KEPT when: HBM; a .keep; named in a hub lane file touched in the last 24 h (--refs); (OWNER 12-06: signed-not-indexed no longer keeps; archive is best-effort and never gates a delete);
younger than its age limit.  Age is measured on the newest-meaningful output: the first signoff json, else logs/, else the dir.
Refs: --emit-refs HUB-COORD prints only EXACT item references from lane posts / handoff / private_specs of the last 24 h (census tables and files naming >200 paths never protect).
Age limits (hours): private-kit unit 48 (signed+INDEXed, or NOT SIGNED / SMELL-MIDSTAGE / no signoff); items: no signed signoff 72, signed+INDEXed 168.
usage: ot_wave_retire.py --roots /srv/..../runs,... --index records.txt --refs refs.txt --ot-delete PATH --log LOG.jsonl [--max-seconds 3000] [--apply]"""
import argparse, glob, hashlib, json, os, re, subprocess, sys, time

SIGNED_V = ("SIGNED", "LOCAL_PASS")
ITEM_RX = re.compile(r"/kit-wave/[^/]+/[^/]+/(items/[^/]+|private/[^/]+/[^/]+)$")


def candidates(roots):
    out = []
    for r in roots:
        for dp, dn, _ in os.walk(r):
            rel = dp[len(r):]
            if ITEM_RX.search(rel):
                out.append(dp)
                dn[:] = []
            elif rel.count("/") > 8:
                dn[:] = []
    return sorted(out)


def verdict_of(path):
    try:
        with open(path) as f:
            return json.load(f).get("verdict")
    except Exception:  # noqa: BLE001
        return None


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def signoffs(d):
    out = []
    for dp, dn, fn in os.walk(d):
        for f in fn:
            if f.startswith("signoff") and f.endswith(".json"):
                out.append(os.path.join(dp, f))
    return sorted(out)


def classify(d, index, refs, now):
    """OWNER 12-06 (COORD relay): no hold-back rule.  Every item / private-kit dir is a delete candidate; only a RUNNING process / container
    that uses it protects it, and that is checked by ot-delete (guard) after this.  Archive is best-effort elsewhere and never gates a delete.
    -> (decision, reason)"""
    return "delete-candidate", "running-only"


REF_RX = re.compile(r"kw[0-9]+-wave-[0-9a-z]+/runs/[A-Za-z0-9_./-]+")
ITEM_PREFIX_RX = re.compile(r"^(.*/items/[^/]+|.*/private/[^/]+/[^/]+)")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # RETIRE-FIX 12-06: python3 -I drops the script dir; the import below failed on every host
import generated_tables as _GT      # OWNER 12-05: generated audit / census / listing tables never protect
CENSUS_RX = re.compile(r"(TYPE-STATUS|OWNERS|SIGN-RATE|COUNT-|PLACE-CAUSES|CLASSES|CENSUS|CLOSED|closed-list|STATUS\.tsv|\.tsv$)", re.I)
MAX_PATHS_PER_FILE = 200


def emit_refs(hc, now=None, hours=24):
    """Item paths that protect from retirement: named EXACTLY (item / private unit level) in a lane post, handoff file or private_spec whose mtime is within
    `hours`; blanket census / status tables (CENSUS_RX names) and any file listing more than MAX_PATHS_PER_FILE distinct paths never count (COORD 12-02)."""
    now = now or time.time()
    out = set()
    pats = ["lanes/posts/*", "lanes/handoff/*", "autopilot/private_specs/*", "autopilot/private_specs/*/*"]
    for pat in pats:
        for f in glob.glob(os.path.join(hc, pat)):
            if not os.path.isfile(f) or CENSUS_RX.search(os.path.basename(f)) or _GT.is_generated(os.path.relpath(f, hc)):
                continue
            try:
                if now - os.stat(f).st_mtime > hours * 3600:
                    continue
                with open(f, errors="replace") as fh:
                    txt = fh.read()
            except OSError:
                continue
            paths = set()
            for m in REF_RX.findall(txt):
                k = ITEM_PREFIX_RX.match(m)
                if k:
                    paths.add(k.group(1))
            if len(paths) > MAX_PATHS_PER_FILE:
                continue
            out |= paths
    return sorted(out)


def load_set(p):
    try:
        with open(p) as f:
            return {l.strip() for l in f if l.strip()}
    except OSError:
        return set()


KEEP_PREFIX = ".keep"
WAVE_RX = re.compile(r"^(.*?/kw[0-9]+-wave-[^/]+)(/|$)")


def keep_marker(d):
    """First .keep* marker found in d, in a parent up to the kwNN-wave-* lane root (no such component: every parent), or below d; else None.
    A read error while looking counts as a marker (any doubt keeps)."""
    try:
        m = WAVE_RX.match(d)
        stop = m.group(1) if m else "/"
        p = os.path.dirname(d)
        while True:
            for f in os.listdir(p):
                if f.startswith(KEEP_PREFIX):      # a file, a directory or a dangling symlink: any entry named .keep* keeps
                    return os.path.join(p, f)
            if p == stop or p == os.path.dirname(p):
                break
            p = os.path.dirname(p)
        errs = []
        for dp, dn, fn in os.walk(d, onerror=errs.append):
            for f in list(fn) + list(dn):
                if f.startswith(KEEP_PREFIX):
                    return os.path.join(dp, f)
        if errs:
            return "unreadable:" + str(errs[0])
    except OSError as e:
        return "unreadable:" + str(e)
    return None


ROUTED_ODB_NAMES = ("5_route.odb", "6_1_fill.odb", "6_final.odb")      # COORD 12-23: a routed/repaired database is never released on the cleaner's own


def routed_unarchived(shas, archive_shas):
    """Relative paths of routed/repaired databases (ROUTED_ODB_NAMES) whose sha is not in archive_shas, sorted."""
    return sorted(r for r, h in shas.items() if os.path.basename(r) in ROUTED_ODB_NAMES and h not in archive_shas)


def odb_shas(d):
    """{relative path: sha256} of every *.odb below d (symlinks not followed); raises OSError when one cannot be read."""
    out = {}
    errs = []
    for dp, dn, fn in os.walk(d, onerror=errs.append):
        for f in fn:
            if f.endswith(".odb"):
                full = os.path.join(dp, f)
                out[os.path.relpath(full, d)] = sha(full)
    if errs:
        raise errs[0]
    return out


def signoff_files(d):
    """every signoff*.json below d, name matched case-insensitively (SIGNOFF.json too)"""
    out = []
    for dp, dn, fn in os.walk(d):
        for f in fn:
            if f.lower().startswith("signoff") and f.lower().endswith(".json"):
                out.append(os.path.join(dp, f))
    return sorted(out)


def counted_state(d):
    """-> (counted, problem): counted when a signoff json has verdict SIGNED / LOCAL_PASS; problem is set when any signoff file cannot be read,
    is not a json object or has no string verdict (truncated / corrupt file): the unit is then neither counted nor deletable (any doubt keeps)."""
    counted, problem = False, ""
    for f in signoff_files(d):
        try:
            with open(f) as fh:
                v = json.load(fh).get("verdict")
        except Exception as e:  # noqa: BLE001
            return False, "signoff-unreadable:%s:%s" % (f, type(e).__name__)
        if not isinstance(v, str):
            return False, "signoff-no-verdict:" + f
        counted = counted or v in SIGNED_V      # every file is read: the first one does not decide
    return counted, problem


def is_counted(d):
    return counted_state(d)[0]


def write_manifest(path, d, shas):
    """One json line, flushed and fsynced; the caller deletes only after this returns."""
    with open(path, "a") as f:
        f.write(json.dumps({"t": int(time.time()), "path": d, "odb_sha256": shas}, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())


def pre_delete(d, manifest, archive_shas):
    """-> (ok, reason, shas): the three COORD 12-23 checks, in order; ok False = keep the folder."""
    mk = keep_marker(d)
    if mk:
        return False, "keep:" + mk, {}
    try:
        shas = odb_shas(d)
    except OSError as e:
        return False, "odb-unreadable:" + str(e), {}
    counted, problem = counted_state(d)
    if problem:
        return False, problem, shas
    routed = routed_unarchived(shas, archive_shas)
    if routed:       # counted or not: kept, and the log line {"kept": "routed-odb-no-archive-copy:..."} is the list for the folder's owner
        return False, "routed-odb-no-archive-copy:" + routed[0], shas
    if counted:
        if not shas:
            return False, "counted-no-odb", shas
        missing = sorted(r for r, h in shas.items() if h not in archive_shas)
        if missing:
            return False, "counted-sha-not-in-archive:" + missing[0], shas
    try:
        if manifest:
            write_manifest(manifest, d, shas)
    except OSError as e:
        return False, "manifest-unwritable:" + str(e), shas
    return True, "ok", shas


def du_mb(d):
    try:
        return int(subprocess.run(["du", "-sxm", d], capture_output=True, text=True, timeout=600).stdout.split()[0])
    except Exception:  # noqa: BLE001
        return 0


def ot_delete(cmd, d, dry):
    a = [sys.executable, "-I", cmd] + (["--dry"] if dry else []) + [d]
    r = subprocess.run(a, capture_output=True, text=True, timeout=3600, env=dict(os.environ, OT_DELETE_CALLER="ot-wave-retire"))
    return ("SKIP" not in (r.stdout + r.stderr)) and r.returncode == 0


def run(args):
    index = load_set(args.index)
    refs = load_set(args.refs)
    archive_shas = {l.split()[0] for l in load_set(args.archive_shas) if l.split()} if args.archive_shas else set()
    manifest = args.manifest or ((args.log + ".manifest.jsonl") if args.log else "")
    if args.apply and not manifest:
        print("--apply needs --manifest (or --log): nothing done", file=sys.stderr)
        return 2
    now = time.time()
    t0 = time.time()
    tot = {"delete": 0, "mb": 0}
    kept = {}
    log = open(args.log, "a") if args.log else None
    for d in candidates([r for r in args.roots.split(",") if r]):
        if time.time() - t0 > args.max_seconds:
            kept["time-budget"] = kept.get("time-budget", 0) + 1
            break
        dec, why = classify(d, index, refs, now)
        if dec == "keep":
            kept[why] = kept.get(why, 0) + 1
            continue
        if not ot_delete(args.ot_delete, d, True):
            kept["guard"] = kept.get("guard", 0) + 1
            continue
        good, why2, _ = pre_delete(d, manifest if args.apply else "", archive_shas)
        if not good:
            kept[why2.split(":")[0]] = kept.get(why2.split(":")[0], 0) + 1
            if log:
                log.write(json.dumps({"t": int(time.time()), "path": d, "kept": why2}) + "\n")
            continue
        mb = du_mb(d)
        ok = ot_delete(args.ot_delete, d, False) if args.apply else True
        if ok:
            tot["delete"] += 1
            tot["mb"] += mb
            if log:
                log.write(json.dumps({"t": int(time.time()), "path": d, "mb": mb, "why": why, "applied": bool(args.apply)}) + "\n")
    summ = {"t": int(time.time()), "summary": True, "deleted": tot["delete"], "gb": round(tot["mb"] / 1024, 2), "kept": kept, "applied": bool(args.apply)}
    if log:
        log.write(json.dumps(summ) + "\n")
    print(json.dumps(summ))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit-refs", default="", help="hub-coord dir: print the exact-reference list and exit")
    ap.add_argument("--roots", default="")
    ap.add_argument("--index", default="")
    ap.add_argument("--refs", default="")
    ap.add_argument("--ot-delete", default="")
    ap.add_argument("--log", default="")
    ap.add_argument("--max-seconds", type=int, default=3000)
    ap.add_argument("--allow-no-refs", action="store_true")
    ap.add_argument("--manifest", default="", help="jsonl of {path, odb_sha256} written before each removal (default LOG.manifest.jsonl)")
    ap.add_argument("--archive-shas", default="", help="file, first word of each line = sha256 of an archived odb; a counted unit needs all of its odb shas here")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(argv)
    if a.emit_refs:
        print("\n".join(emit_refs(a.emit_refs)))
        return 0
    if not a.roots or not a.ot_delete:
        ap.error("--roots and --ot-delete are required")
    return run(a)


if __name__ == "__main__":
    sys.exit(main())
