#!/usr/bin/env python3
"""rows_kv_m9_grant.py IN OUT REPORT --types REGEX [--types REGEX ...] --guide DIE_CLOCK.guide
(HG-WIDEN-PLAN with PV-WIDEN 12-06)  Plan row: add every partition type matching a --types regex to die.layer_budget.type_m9_grant
(the ONE existing grant mechanism, m8_grant.py).  Types already listed stay (repeatable by several lanes); a grant that already
covers every type (no `types` list) is left alone.  --guide is the OpenROAD write_guides file of the DIE CLOCK route in the plan's
frame (relative paths: against the plan directory): m8_grant refuses an M9 grant without it, so this row does too."""
import json, re, sys
from pathlib import Path

KEY = "type_m9_grant"


def apply(raw, regexes, guide):
    if not regexes:
        raise SystemExit("m9_grant: at least one --types REGEX is required")
    if not guide:
        raise SystemExit("m9_grant: --guide (die clock route guides) is required; m8_grant refuses an M9 grant without it")
    placed = {p["type"] for p in raw["partitions"]}
    add = set()
    for rx in regexes:
        hit = {t for t in placed if re.search(rx, t)}
        if not hit:
            raise SystemExit(f"m9_grant: --types {rx} matches no placed type")
        add |= hit
    lb = raw["die"]["layer_budget"]
    old = lb.get(KEY)
    cfg = {} if old in (None, True, False) else dict(old)
    if old is True or (isinstance(old, dict) and old.get("enable", True) and old.get("types") is None):
        return {"added": [], "types": "all", "guide": cfg.get("guide")}
    if cfg.get("guide") and cfg["guide"] != guide:
        raise SystemExit(f"m9_grant: the plan already names guide {cfg['guide']}, not {guide}")
    have = set(cfg.get("types") or [])
    cfg.update(enable=True, types=sorted(have | add), guide=guide)
    lb[KEY] = cfg
    return {"added": sorted(add - have), "types": len(cfg["types"]), "guide": guide}


def main(argv):
    pin, pout, report = argv[:3]
    a = argv[3:]
    regexes = [a[i + 1] for i, v in enumerate(a) if v == "--types"]
    guide = a[a.index("--guide") + 1] if "--guide" in a else None
    raw = json.loads(Path(pin).read_text())
    rep = apply(raw, regexes, guide)
    gp = Path(guide) if Path(guide).is_absolute() else Path(pin).resolve().parent / guide
    rep["guide_found_beside_input_plan"] = gp.is_file()
    rep["violations"] = []
    Path(pout).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    print("KV_M9_GRANT", json.dumps({k: (len(v) if k == "added" else v) for k, v in rep.items()}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
