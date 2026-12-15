#!/usr/bin/env python3
"""apply_type_m9_grant_override.py PLAN_IN OUT --types TYPE [--types TYPE ...] --guide GUIDE [--note NOTE]

KV-DENSITY-FAM 2026-12-15 (COORD d025af20454 qwen_kvsys auto_cong_m9=true; mirrors PR #9's scope exactly, applied
against the live, non-git-tracked plan of record instead of the git-tracked physical/die_plan/qwen_kvsys/.../plan_c.json,
because the live kit_wave pipeline reads a separately-published scratch snapshot that PR #9 never touched -- the
same "git plan vs. live plan" disconnect class flagged by REVIEW-R65-1214 (PR #7)).

Writes a new plan file, identical to PLAN_IN except for one addition: die.layer_budget.type_m9_grant, scoped to
exactly the given --types, pointing at an already-computed m9_provisional_guide.py GUIDE (absolute path, so it
resolves without needing to sit next to the plan; see m8_grant.kit_grant_inputs). Refuses (does not write anything)
if PLAN_IN already carries an ACTIVE type_m9_grant (never silently overwrites one; absent, false, or {enable: false}
is not active -- same definition m8_grant.grant_config and rows_kv_m9_grant.py use, so this tool does not block a
plan whose grant was only ever declared off), if OUT already exists (never clobbers), or if GUIDE is not an
absolute, existing file. Never touches PLAN_IN. Writes OUT plus OUT + ".receipt.json" (source/guide sha256, the
exact added value, --why, timestamp) so the live-plan change this script makes is traceable even though the target
file itself is not git-tracked.

This is a narrow, private --plan override for one lane's own build (kit_wave.py private-spec --plan OUT); it is not
a publish/adopt step for the die's live plan of record and does not change what any other lane's kit reads.
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def _grant_is_active(existing):
    """Mirror m8_grant.grant_config's own notion of "no active grant": absent, False, or a dict with enable: False
    are all inactive (rows_kv_m9_grant.py treats the same three forms as empty and merges into them); anything else
    (True, or a dict whose enable is absent/true) is an active grant."""
    if existing is None or existing is False:
        return False
    if isinstance(existing, dict) and existing.get("enable", True) is False:
        return False
    return True


def apply_override(plan, types, guide_path, note=None):
    """plan: the loaded plan dict. Returns a new dict (plan is not mutated) with die.layer_budget.type_m9_grant set.
    Raises ValueError if an ACTIVE type_m9_grant is already present (refuse to overwrite one; an absent, False, or
    enable:False grant is not active and is safely replaced, matching m8_grant.grant_config), or if types is empty."""
    if not types:
        raise ValueError("--types: at least one type name is required")
    die = plan.get("die")
    if not isinstance(die, dict):
        raise ValueError("plan has no 'die' object")
    lb = die.get("layer_budget")
    if not isinstance(lb, dict):
        raise ValueError("plan has no 'die.layer_budget' object")
    if _grant_is_active(lb.get("type_m9_grant")):
        raise ValueError("plan already carries an active die.layer_budget.type_m9_grant: refusing to overwrite an existing grant")
    new_plan = dict(plan)
    new_die = dict(die)
    new_lb = dict(lb)
    new_lb["type_m9_grant"] = {
        "enable": True,
        "types": sorted(set(types)),
        "guide": str(guide_path),
        "note": note or (
            f"KV-DENSITY-FAM {time.strftime('%Y-%m-%d')}: M9 grant for {', '.join(sorted(set(types)))} only "
            "(OVER-MACRO congestion fix, OWNER 2026-12-06 ruling, m9_provisional_guide.py; same narrow shape as PR #9, "
            "applied to the live plan of record since the live kit_wave pipeline does not read the git-tracked plan_c.json)"
        ),
    }
    new_die["layer_budget"] = new_lb
    new_plan["die"] = new_die
    return new_plan


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan_in")
    ap.add_argument("out")
    ap.add_argument("--types", action="append", required=True, metavar="TYPE",
                     help="exact partition type name (repeatable); not a regex, scope is literal")
    ap.add_argument("--guide", required=True, metavar="PATH",
                     help="absolute path to an m9_provisional_guide.py (or real die-clock) .guide file")
    ap.add_argument("--note", default=None)
    ap.add_argument("--why", default="", help="reason, recorded in the receipt (not in the plan itself)")
    a = ap.parse_args(argv)

    plan_in = Path(a.plan_in)
    out = Path(a.out)
    guide = Path(a.guide)
    if not guide.is_absolute():
        print(f"apply_type_m9_grant_override: --guide {guide} must be an absolute path "
              "(m8_grant resolves a relative guide name against the plan's own directory, not the override's)", file=sys.stderr)
        return 2
    if not guide.is_file():
        print(f"apply_type_m9_grant_override: --guide {guide} is not a file", file=sys.stderr)
        return 2
    if out.exists():
        print(f"apply_type_m9_grant_override: {out} already exists: refusing to overwrite", file=sys.stderr)
        return 2
    if not plan_in.is_file():
        print(f"apply_type_m9_grant_override: {plan_in} is not a file", file=sys.stderr)
        return 2

    src_sha = sha256_file(plan_in)
    with open(plan_in, "r") as f:
        plan = json.load(f)

    try:
        new_plan = apply_override(plan, a.types, guide, a.note)
    except ValueError as e:
        print(f"apply_type_m9_grant_override: {e}", file=sys.stderr)
        return 1

    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(out.suffix + ".tmp")
    with open(tmp, "w") as f:
        json.dump(new_plan, f, indent=1, sort_keys=False)
        f.write("\n")
    tmp.rename(out)  # atomic on the same filesystem: no reader ever sees a partial OUT

    out_sha = sha256_file(out)
    guide_sha = sha256_file(guide)
    receipt = {
        "schema": "opentallas.apply_type_m9_grant_override.v1",
        "tool": "apply_type_m9_grant_override.py",
        "lane": "KV-DENSITY-FAM",
        "utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
        "plan_in": str(plan_in.resolve()),
        "plan_in_sha256": src_sha,
        "out": str(out.resolve()),
        "out_sha256": out_sha,
        "guide": str(guide.resolve()),
        "guide_sha256": guide_sha,
        "added": new_plan["die"]["layer_budget"]["type_m9_grant"],
        "why": a.why,
    }
    with open(str(out) + ".receipt.json", "w") as f:
        json.dump(receipt, f, indent=1, sort_keys=False)
        f.write("\n")

    print(f"APPLY-TYPE-M9-GRANT-OVERRIDE OK types={sorted(set(a.types))} guide={guide} "
          f"plan_in_sha256={src_sha[:12]} out={out} out_sha256={out_sha[:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
