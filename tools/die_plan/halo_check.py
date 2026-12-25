#!/usr/bin/env python3
"""halo_check.py PLAN.json [--halo-um 4.0] [--types REGEX]   (KV-AREA-HUB 12-11; moved into tools/die_plan as PRE class KVHALO)
Fails (rc 1) when clock.die_bays_macro_halo_um is missing or != HALO on any KV type that has a clock record AND a macro (hard_cores or
contents).  gen_phys reads that key per type (absent = 2.0 um default), so a plan without it builds kits with 2.0 um bays: G0, PRE and
bind did not look at it (varF2: 0 types at 4.0, 89 macro types missing).  Owner rule 12-09: 4.0 um for every KV type, pc included.
Types with a clock record but no macro are listed as notes (the key has no effect there).  One result line.
plan_gate_pre.check_kvhalo applies it to KV plans only (is_kv_plan); other dies are never checked."""
import json, re, sys
from pathlib import Path
KEY = "die_bays_macro_halo_um"
HALO_UM = 4.0
KV_DIES = ("qwen_kvsys",)


def is_kv_plan(plan, path=""):
    """KV die plan: top-level die (str or {name, ..}) / name is qwen_kvsys, else <...>/die_plan/qwen_kvsys/ in its path"""
    import die_name
    try:
        key = die_name.key_die(plan)
    except ValueError as e:      # a malformed die is an error naming the plan: never 'not KV' (that switched the KV halo gate off silently)
        raise ValueError(f"{path or '<plan>'}: {e}") from None
    return (key or str(plan.get("name") or "") or die_name.path_die(path)) in KV_DIES


def check(plan, halo=HALO_UM, rx=r"."):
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
        elif has_macro:
            bad.append((tn, v))
        else:
            note.append(tn)
    return ok, bad, note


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
    if len(rest) != 1: raise SystemExit("usage: halo_check.py PLAN.json [--halo-um U] [--types RE]")
    ok, bad, note = check(json.loads(Path(rest[0]).read_text()), halo, rx)
    print(line(ok, bad, note, halo))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
