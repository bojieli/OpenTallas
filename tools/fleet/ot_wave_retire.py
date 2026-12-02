#!/usr/bin/env python3
"""ot_wave_retire: hourly retirement of finished kit-wave item / private-kit dirs under */runs/*/kit-wave/<die>/<plan>/{items/<item>, private/<fam>/<unit>}
(DISK-R2, OWNER standing rule: aggressive cleanup automatic on every build host).  Dry unless --apply.  Every deletion goes through ot-delete (guard:
protected / live kit_wave records / live processes / leases) after its own dry run; a SKIP there is final.

An item is KEPT when: HBM; a .keep; named in a hub lane file touched in the last 24 h (--refs); any signoff*.json says SIGNED / LOCAL_PASS* (or has no
readable verdict) and its sha256 is not in the AGIdock INDEX record set (--index; a missing/empty index keeps every signed item: fail closed);
younger than its age limit.  Age is measured on the newest-meaningful output: the first signoff json, else logs/, else the dir.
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
    """-> (decision, reason): decision 'delete-candidate' or 'keep'"""
    rel = d[d.index("kw43-wave"):] if "kw43-wave" in d else d
    if "/hbm/" in d or "/kit-wave/hbm/" in d:
        return "keep", "hbm"
    if os.path.exists(os.path.join(d, ".keep")):
        return "keep", "keep"
    if any(rel == r or rel.endswith("/" + r) or d.endswith("/" + r) for r in refs):
        return "keep", "hubref"
    sos = signoffs(d)
    signed = False
    for f in sos:
        v = verdict_of(f)
        if v is None or str(v).startswith(SIGNED_V):
            signed = True
            if not index or sha(f) not in index:
                return "keep", "signed-noindex"
    private = "/private/" in d
    hours = 48 if private else (168 if signed else 72)
    ref = sos[0] if sos else (os.path.join(d, "logs") if os.path.isdir(os.path.join(d, "logs")) else d)
    try:
        age_h = (now - os.stat(ref).st_mtime) / 3600
    except OSError:
        return "keep", "stat"
    if age_h < hours:
        return "keep", "young"
    return "delete-candidate", "signed-indexed" if signed else "unsigned"


def load_set(p):
    try:
        with open(p) as f:
            return {l.strip() for l in f if l.strip()}
    except OSError:
        return set()


def du_mb(d):
    try:
        return int(subprocess.run(["du", "-sxm", d], capture_output=True, text=True, timeout=600).stdout.split()[0])
    except Exception:  # noqa: BLE001
        return 0


def ot_delete(cmd, d, dry):
    a = [sys.executable, "-I", cmd] + (["--dry"] if dry else []) + [d]
    r = subprocess.run(a, capture_output=True, text=True, timeout=3600)
    return ("SKIP" not in (r.stdout + r.stderr)) and r.returncode == 0


def run(args):
    index = load_set(args.index)
    refs = load_set(args.refs)
    if not refs and not args.allow_no_refs:
        print("no hub reference list: nothing done (fail closed)", file=sys.stderr)
        return 3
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
    ap.add_argument("--roots", required=True)
    ap.add_argument("--index", default="")
    ap.add_argument("--refs", default="")
    ap.add_argument("--ot-delete", required=True)
    ap.add_argument("--log", default="")
    ap.add_argument("--max-seconds", type=int, default=3000)
    ap.add_argument("--allow-no-refs", action="store_true")
    ap.add_argument("--apply", action="store_true")
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
