#!/usr/bin/env python3
"""RELAY-SCAN-GATE 12-25 (COORD, DIE-S81): an S81 kit gets a detailed route only when its type's relay rows were scanned clean.

S81 gunit__t1 was routed and counted with g_d one cycle behind g_v (relay_depth rows on some ports of one word only).  The scan
result per type is in the side file next to the plan, <plan stem>.types.json (schema opentallas.s81.type_release.v1):
    {"schema": ..., "plan_sha256": SHA, "types": {TYPE: {"relay_scan": "clean" | "hit" | "unchecked" | "no_rows", ...}}}
gen_phys.py records the type's verdict in the kit (relay_scan.json) for the S81 die; run_kit.sh runs `check` after the global
route and before the detailed route.  Allowed: clean, no_rows.  Everything else stops the kit, also a missing side file, a side
file of another plan or a type that is not in it (all `unchecked`).  Synthesis, placement, CTS and GRT are never stopped.  A kit
without relay_scan.json (another die, or generated before this gate) is not gated.

    relay_scan_gate.py check KIT                       exit 0 allowed, 7 stopped (reason on stdout)
    relay_scan_gate.py refresh KIT SIDE.types.json     a scan result that came after the kit: same plan sha and type as the kit's
    relay_scan_gate.py side PLAN [--scan SCAN.tsv] [--reasons WHY.json] [--out FILE]    write <plan stem>.types.json for any plan (S81 trial
                                                       copies and restamped plans have their own sha and need their own side file)
    relay_scan_gate.py key PLAN [TYPE_RE]              TYPE<TAB>scan key, for the scan's TSV
SCAN.tsv, one line per type: TYPE<TAB>clean|hit|unchecked<TAB>KEY<TAB>note.  KEY (type_key) hashes what was scanned: the relay_depth rows and the
contents and hard-core modules of the type.  A verdict holds for another plan only while the key is equal; a different or missing key
makes `clean` unchecked (a `hit` without a key stays a hit).  Placement and pin changes that leave the rows alone keep the key.
WHY.json: [{"types": REGEX, "why": TEXT}] blocks of the die plan that are not relay rows (count_bind / detailed_route "blocked").
"""
import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

SCHEMA = "opentallas.s81.type_release.v1"
OK = ("clean", "no_rows")
STATES = OK + ("hit", "unchecked")
RECORD = "relay_scan.json"
STOP = 7


def side_file(plan_path):
    p = Path(plan_path)
    return p.with_name(p.stem + ".types.json")


def verdict(side, plan_sha, tn):
    """-> dict(relay_scan, detailed_route, why) of type tn from side file `side` for the plan with sha256 plan_sha; anything unusable is
    unchecked.  detailed_route carries the blocks of the die plan that are no relay rows (torn words, trial streets)."""
    def no(why):
        return dict(relay_scan="unchecked", detailed_route=None, why=why)
    try:
        d = json.loads(Path(side).read_text())
        types = d["types"]
        if d.get("schema") != SCHEMA:
            return no(f"{side}: schema {d.get('schema')!r} is not {SCHEMA}")
        if not plan_sha or d.get("plan_sha256") != plan_sha:
            return no(f"{side} is for plan {str(d.get('plan_sha256'))[:12]}, the kit's plan is {str(plan_sha)[:12]}")
        if tn not in types:
            return no(f"{side} has no row for {tn}")
        state = types[tn].get("relay_scan")
        if state not in STATES:
            return no(f"{side}: relay_scan {state!r} is no known state")
        return dict(relay_scan=state, detailed_route=types[tn].get("detailed_route"), why=str(types[tn].get("why") or ""))
    except OSError:
        return no(f"no side file {side}")
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        return no(f"{side} unreadable: {type(e).__name__}: {e}")


def write_kit(kd, die, plan_path, tn):
    """gen_phys hook: record the verdict in an S81 kit -> record, None for another die"""
    if die != "s81":
        return None
    sha = hashlib.sha256(Path(plan_path).read_bytes()).hexdigest() if plan_path and Path(plan_path).is_file() else None
    side = side_file(plan_path) if plan_path else "(no plan path)"
    rec = dict(schema="opentallas.kit_relay_scan.v1", type=tn, plan_sha256=sha, **verdict(side, sha, tn), side_file=str(side))
    (Path(kd) / RECORD).write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def type_key(t):
    """hash of what a relay scan reads in the plan: the rows and the modules they sit between"""
    rows = sorted(([r.get("inst"), r.get("port"), r.get("bits"), r.get("side"), r.get("D")] for r in t.get("relay_depth") or []), key=str)
    mods = [sorted(([x.get("inst"), x.get("module"), x.get("params")] for x in t.get(k) or [] if isinstance(x, dict)), key=str)
            for k in ("contents", "hard_cores")]
    return hashlib.sha256(json.dumps([rows, mods], separators=(",", ":"), sort_keys=True).encode()).hexdigest()[:16]


def read_scan(path):
    scan = {}
    for n, line in enumerate(Path(path).read_text().splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        f = line.split("\t") + ["", ""]
        if f[1] not in ("clean", "hit", "unchecked") or f[0] in scan:
            raise ValueError(f"{path}:{n}: want TYPE, clean|hit|unchecked, KEY, note once per type: {line[:120]!r}")
        scan[f[0]] = (f[1], f[2].strip(), f[3].strip())
    return scan


def side_types(plan, scan, reasons=()):
    out = {}
    for tn, t in plan["partition_types"].items():
        state, why, key = "unchecked" if t.get("relay_depth") else "no_rows", [], type_key(t)
        if tn in scan:
            verdict_, k, note = scan[tn]
            if verdict_ == "unchecked":
                state = "unchecked"
                why.append("relay scan open: " + note)
            elif k == key or (verdict_ == "hit" and not k):
                state = verdict_
            else:
                state = "unchecked"
                why.append(f"scan verdict {verdict_} is for key {k or 'missing'}, this plan has {key}")
            if state == "hit":
                why.append("relay rows: " + note)
        blocks = [r["why"] for r in reasons if re.search(r["types"], tn)]
        why += blocks
        bad = state == "hit" or bool(blocks)
        out[tn] = dict(relay_scan=state, key=key, count_bind="blocked" if bad else "ok",
                       detailed_route="blocked" if bad else "ok" if state in OK else "after relay_scan clean", why="; ".join(why))
    return out


def write_side(plan_path, scan=None, reasons=None, out=None):
    raw = Path(plan_path).read_bytes()
    types = side_types(json.loads(raw), read_scan(scan) if scan else {}, json.loads(Path(reasons).read_text()) if reasons else ())
    out = Path(out) if out else side_file(plan_path)
    out.write_text(json.dumps(dict(schema=SCHEMA, plan_sha256=hashlib.sha256(raw).hexdigest(), types=types), indent=1) + "\n")
    return out, types


def check(kd):
    f = Path(kd) / RECORD
    if not f.is_file():
        return 0, "RELAY-SCAN not gated (no relay_scan.json)"
    try:
        r = json.loads(f.read_text())
        state, tn, why, route = r["relay_scan"], r["type"], r.get("why", ""), r.get("detailed_route")
    except (OSError, ValueError, KeyError, TypeError) as e:
        return STOP, f"RELAY-SCAN stop: {f} unreadable: {type(e).__name__}"
    if state in OK and route in (None, "ok"):       # None: a side file that states relay_scan only
        return 0, f"RELAY-SCAN {tn} {state}: detailed route allowed"
    what = f"relay_scan {state}" + (f", detailed_route {route}" if route not in (None, "ok") else "")
    return STOP, (f"RELAY-SCAN stop: {tn}: {what}{': ' + why if why else ''}. No detailed route before that is cleared; with a new side file: "
                  "relay_scan_gate.py refresh KIT SIDE.types.json, then resume at route")


def refresh(kd, side):
    f = Path(kd) / RECORD
    r = json.loads(f.read_text())
    r.update(verdict(side, r.get("plan_sha256"), r["type"]), side_file=str(side))
    f.write_text(json.dumps(r, indent=1) + "\n")
    return r


def main(argv):
    if len(argv) == 3 and argv[1] == "check":
        rc, line = check(argv[2])
        print(line)
        return rc
    if len(argv) == 4 and argv[1] == "refresh":
        r = refresh(argv[2], argv[3])
        print(f"RELAY-SCAN {r['type']} {r['relay_scan']}, detailed_route {r['detailed_route']} {r['why']}".rstrip())
        return 0
    if len(argv) >= 3 and argv[1] == "key":
        for tn, t in sorted(json.loads(Path(argv[2]).read_text())["partition_types"].items()):
            if len(argv) < 4 or re.search(argv[3], tn):
                print(f"{tn}\t{type_key(t)}")
        return 0
    if len(argv) >= 3 and argv[1] == "side":
        ap = argparse.ArgumentParser(prog="relay_scan_gate.py side")
        for a in ("plan", "--scan", "--reasons", "--out"):
            ap.add_argument(a)
        a = ap.parse_args(argv[2:])
        out, types = write_side(a.plan, a.scan, a.reasons, a.out)
        print(out, dict(Counter(v["relay_scan"] for v in types.values())))
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
