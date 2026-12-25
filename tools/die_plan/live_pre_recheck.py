#!/usr/bin/env python3
"""live_pre_recheck.py [--kit-wave kit_wave.json] [--dies a,b] [--json OUT]   (QC-R3-PREGAP 11-29)
Read-only re-judge of every live die plan of record with the CURRENT plan_gate_pre START-SETTLE class.  Why: a PRE class promoted WARN -> FAIL
only gates the NEXT bind/apply; the plan already live (QC 77f2: bound 11-27 04:29 UTC with WARN START-SETTLE, class made FAIL 18:00 UTC) is never
re-judged, so a failing live plan was found by a later lane by accident.  Run it at every WARN -> FAIL promotion (and from a cron); a plan that is not
on this host is UNCHECKED (named), never PASS.  Per die: plan = dies.<die>.plan, tree = dies.<die>.src, sidecar = the as-built's clock_landing_table
(as PRE resolves it), else <plan dir>/source_sidecar.json.  HBM has no landing sidecar and is skipped.  rc 1 when any die FAILs, 3 when any is UNCHECKED."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as G  # noqa: E402


def recheck_die(die, ent, check=None):
    """-> (verdict PASS|FAIL|UNCHECKED, [lines])"""
    check = check or G.check_startsettle
    plan, ab, tree = ent.get("plan"), (ent.get("kit_rtl") or {}).get("asbuilt"), ent.get("src")
    if not plan or not Path(plan).is_file():
        return "UNCHECKED", [f"UNCHECKED {die} plan not readable here: {plan}"]
    sc = None
    if not (ab and Path(ab).is_file() and G.startsettle_sidecar(tree or str(Path(plan).parent), None, ab)):
        alt = Path(plan).parent / "source_sidecar.json"
        sc = str(alt) if alt.is_file() else None
    try:
        lines = check(tree or str(Path(plan).parent), plan, sc, ab if ab and Path(ab).is_file() else None)
    except Exception as e:  # noqa: BLE001 - a crash names itself
        return "UNCHECKED", [f"UNCHECKED {die} {type(e).__name__}: {str(e)[:200]}"]
    # PRE-UNRESOLVED-FAIL-1216: START-SETTLE-UNCHECKED (no / unreadable sidecar) is a FAIL in PRE but this cron's contract is that a die
    # it cannot judge is UNCHECKED (rc 3), never FAIL
    if any(x.startswith("FAIL") and not x.split()[1:2] == ["START-SETTLE-UNCHECKED"] for x in lines):
        return "FAIL", [f"{die} {x}" for x in lines]
    if any(x.split()[1:2] == ["START-SETTLE-UNCHECKED"] for x in lines):
        return "UNCHECKED", [f"{die} {x}" for x in lines]
    if any(x.startswith("WARN") for x in lines) or not lines:
        return "UNCHECKED", [f"{die} {x}" for x in lines] or [f"UNCHECKED {die} no START-SETTLE verdict"]
    return "PASS", [f"{die} {x}" for x in lines]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--kit-wave", default="/home/ubuntu/coord/autopilot/kit_wave.json")
    ap.add_argument("--dies")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    dies = json.loads(Path(a.kit_wave).read_text())["dies"]
    want = set(a.dies.split(",")) if a.dies else None
    res = {}
    for die, ent in sorted(dies.items()):
        if die == "hbm" or (want and die not in want):
            continue
        v, lines = recheck_die(die, ent)
        res[die] = {"verdict": v, "plan": ent.get("plan"), "lines": lines}
        print(f"{v} {die}")
        for x in lines:
            print("   " + x)
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=1) + "\n")
    return 1 if any(r["verdict"] == "FAIL" for r in res.values()) else 3 if any(r["verdict"] == "UNCHECKED" for r in res.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
