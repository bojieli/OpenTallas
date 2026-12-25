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
"""
import hashlib
import json
import sys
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
    """-> (relay_scan, why) of type tn from side file `side` for the plan with sha256 plan_sha; anything unusable is unchecked"""
    try:
        d = json.loads(Path(side).read_text())
        types = d["types"]
        if d.get("schema") != SCHEMA:
            return "unchecked", f"{side}: schema {d.get('schema')!r} is not {SCHEMA}"
        if not plan_sha or d.get("plan_sha256") != plan_sha:
            return "unchecked", f"{side} is for plan {str(d.get('plan_sha256'))[:12]}, the kit's plan is {str(plan_sha)[:12]}"
        if tn not in types:
            return "unchecked", f"{side} has no row for {tn}"
        state = types[tn].get("relay_scan")
        return (state, str(types[tn].get("why") or "")) if state in STATES else ("unchecked", f"{side}: relay_scan {state!r} is no known state")
    except OSError:
        return "unchecked", f"no side file {side}"
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        return "unchecked", f"{side} unreadable: {type(e).__name__}: {e}"


def write_kit(kd, die, plan_path, tn):
    """gen_phys hook: record the verdict in an S81 kit -> record, None for another die"""
    if die != "s81":
        return None
    sha = hashlib.sha256(Path(plan_path).read_bytes()).hexdigest() if plan_path and Path(plan_path).is_file() else None
    side = side_file(plan_path) if plan_path else "(no plan path)"
    state, why = verdict(side, sha, tn)
    rec = dict(schema="opentallas.kit_relay_scan.v1", type=tn, plan_sha256=sha, relay_scan=state, why=why, side_file=str(side))
    (Path(kd) / RECORD).write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def check(kd):
    f = Path(kd) / RECORD
    if not f.is_file():
        return 0, "RELAY-SCAN not gated (no relay_scan.json)"
    try:
        r = json.loads(f.read_text())
        state, tn, why = r["relay_scan"], r["type"], r.get("why", "")
    except (OSError, ValueError, KeyError, TypeError) as e:
        return STOP, f"RELAY-SCAN stop: {f} unreadable: {type(e).__name__}"
    if state in OK:
        return 0, f"RELAY-SCAN {tn} {state}: detailed route allowed"
    return STOP, (f"RELAY-SCAN stop: {tn} is {state}{': ' + why if why else ''}. No detailed route before relay_scan is clean; after a new scan: "
                  "relay_scan_gate.py refresh KIT SIDE.types.json, then resume at route")


def refresh(kd, side):
    f = Path(kd) / RECORD
    r = json.loads(f.read_text())
    r["relay_scan"], r["why"] = verdict(side, r.get("plan_sha256"), r["type"])
    r["side_file"] = str(side)
    f.write_text(json.dumps(r, indent=1) + "\n")
    return r


def main(argv):
    if len(argv) == 3 and argv[1] == "check":
        rc, line = check(argv[2])
        print(line)
        return rc
    if len(argv) == 4 and argv[1] == "refresh":
        r = refresh(argv[2], argv[3])
        print(f"RELAY-SCAN {r['type']} {r['relay_scan']} {r['why']}".rstrip())
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
