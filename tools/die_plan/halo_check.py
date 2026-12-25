#!/usr/bin/env python3
"""halo_check.py PLAN.json [--halo-um 4.0] [--types REGEX]   (KV-AREA-HUB 12-11; moved into tools/die_plan as PRE class KVHALO)
Fails (rc 1) when clock.die_bays_macro_halo_um is missing or != HALO on any KV type that has a clock record AND a macro (hard_cores or
contents).  gen_phys reads that key per type (absent = 2.0 um default), so a plan without it builds kits with 2.0 um bays: G0, PRE and
bind did not look at it (varF2: 0 types at 4.0, 89 macro types missing).  Owner rule 12-09: 4.0 um for every KV type, pc included.
Types with a clock record but no macro are listed as notes (the key has no effect there).  One result line.
plan_gate_pre.check_kvhalo applies it to KV plans only (is_kv_plan); other dies are never checked."""
import json, os, re, sys
from pathlib import Path
KEY = "die_bays_macro_halo_um"
HALO_UM = 4.0
KV_DIES = ("qwen_kvsys",)

# KVHALO-EXEMPT (COORD 12-24): the plan records what was BUILT.  Exemption only by exact type + counted db sha + measured value;
# a changed counted sha voids it, every new build still needs HALO_UM.  Evidence: DIE-KV h21/halo/out/<type>.json (openroad, min gap macro bbox ->
# nearest movable cell 2.04..2.094 um, fixed tap 2.01 um; built with the gen_phys default 2.0 um bays).
EXEMPT = {
    "kv3_hgi_v1__cl141fc26e": dict(db_sha256="0f4e2d8f26d0a3215c8d70b42c02ba21058738e3a5451c5de4ccb93cfc3bc355", halo_um=2.0),
    "kv3_hgi_v1__cl42bc8b12": dict(db_sha256="d0e1a09935f7cd02424bb070dc23d0e19c0df913a0a0973d367ed7ef4ff68840", halo_um=2.0),
    "kv3_hgi_v8": dict(db_sha256="ffb770b4c9835a66c2dfda58f69c2655d157cd8769cdf5a4f2c5c780a527f97e", halo_um=2.0),
    "kv3_hub_Ei": dict(db_sha256="19bb0b151d7ffaced6a10ee20239e6a8ce2559b0ac6500ce457de97d85c68aac", halo_um=2.0),
}


def is_kv_plan(plan, path=""):
    """KV die plan: top-level die (str or {name, ..}) / name is qwen_kvsys, else <...>/die_plan/qwen_kvsys/ in its path"""
    import die_name
    try:
        key = die_name.key_die(plan)
    except ValueError as e:      # a malformed die is an error naming the plan: never 'not KV' (that switched the KV halo gate off silently)
        raise ValueError(f"{path or '<plan>'}: {e}") from None
    return (key or str(plan.get("name") or "") or die_name.path_die(path)) in KV_DIES


def exempt_ok(tn, v, built, exempt):
    e = (exempt or {}).get(tn)
    return bool(e) and v is not None and abs(float(v) - e["halo_um"]) < 1e-9 and (built or {}).get(tn) == e["db_sha256"]


def check(plan, halo=HALO_UM, rx=r".", built=None, exempt=EXEMPT):
    pat = re.compile(rx)
    bad, note, ok = [], [], 0
    for tn, t in sorted((plan.get("partition_types") or {}).items()):
        ck = t.get("clock")
        if not pat.search(tn) or ck is None:
            continue
        has_macro = bool(t.get("hard_cores")) or bool(t.get("contents"))
        v = ck.get(KEY)
        if v is not None and abs(float(v) - halo) < 1e-9:
            ok += 1
        elif exempt_ok(tn, v, built, exempt):
            ok += 1
        elif has_macro:
            bad.append((tn, v))
        else:
            note.append(tn)
    return ok, bad, note


def load_built(path):
    """type -> odb sha256 of the db actually being placed on the die (file written by write_built from the kit core inputs); None = no file / unreadable"""
    if not path: return None
    try:
        d = json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return None
    return {str(k): str(v) for k, v in d.items()} if isinstance(d, dict) else None


def write_built(out, pairs):
    """pairs: [(type, odb path)]: hash every db (streamed), write {type: sha256} to out"""
    import hashlib
    rec = {}
    for tn, odb in pairs:
        h = hashlib.sha256()
        with open(odb, "rb") as f:
            for blk in iter(lambda: f.read(1 << 24), b""): h.update(blk)
        rec[tn] = h.hexdigest()
    Path(out).write_text(json.dumps(rec, indent=1, sort_keys=True))
    return rec


def line(ok, bad, note, halo=HALO_UM):
    return ("HALO-CHECK %s: %d type(s) at %.1f um, %d macro type(s) MISSING/WRONG %s, %d clock-only type(s) without key (no effect)"
            % ("FAIL" if bad else "PASS", ok, halo, len(bad), [f"{t}={v}" for t, v in bad[:8]], len(note)))


def main(argv):
    halo, rx, rest = HALO_UM, r".", []
    it = iter(argv)
    for a in it:
        if a == "--halo-um": halo = float(next(it))
        elif a == "--types": rx = next(it)
        else: rest.append(a)
    if rest and rest[0] == "--write-built":
        if len(rest) < 3: raise SystemExit("usage: halo_check.py --write-built OUT.json TYPE=ODB ...")
        write_built(rest[1], [a.split("=", 1) for a in rest[2:]]); return 0
    if len(rest) != 1: raise SystemExit("usage: halo_check.py PLAN.json [--halo-um U] [--types RE] | --write-built OUT.json TYPE=ODB ...")
    ok, bad, note = check(json.loads(Path(rest[0]).read_text()), halo, rx, built=load_built(os.environ.get("OT_KVHALO_BUILT")))
    print(line(ok, bad, note, halo))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
