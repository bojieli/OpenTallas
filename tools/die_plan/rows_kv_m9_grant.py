#!/usr/bin/env python3
"""rows_kv_m9_grant.py IN OUT REPORT --types REGEX [--types REGEX ...] --guide DIE_CLOCK.guide
(HG-WIDEN-PLAN with PV-WIDEN 12-06)  Plan row: add every partition type matching a --types regex to die.layer_budget.type_m9_grant
(the ONE existing grant mechanism, m8_grant.py).  Types already listed stay (repeatable by several lanes); a grant that already
covers every type (no `types` list) is left alone.  --guide is the OpenROAD write_guides file of the DIE CLOCK route in the plan's
frame (relative paths: against the plan directory): m8_grant refuses an M9 grant without it, so this row does too.
--provisional-guide NAME --plan-dir DIR (OWNER 12-06 "1 yes": a block may use the spare M9 over its own area once the die plan first
reserves the M9 tracks the die power, clock and reset need there): the row itself writes DIR/NAME (+ NAME.json) with
m9_provisional_guide.py on the row INPUT plan for the same --types, names it as the guide and records the reservation in
die.layer_budget.type_m9_grant.note and in the report: PG = die.pg straps (m8_grant), clock + reset = PROVISIONAL until the real die
clock route confirms them (lock check in NAME.json).  DIR = the plan_of_record directory of the gate tree (relative: against cwd)."""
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
    prov = None
    if "--provisional-guide" in a:
        if guide or "--plan-dir" not in a:
            raise SystemExit("m9_grant: --provisional-guide NAME needs --plan-dir DIR and excludes --guide")
        guide = a[a.index("--provisional-guide") + 1]
        out = Path(a[a.index("--plan-dir") + 1]) / guide
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import m9_provisional_guide as PG
        targs = [x for rx in regexes for x in ("--types", rx)]
        # the row input lives in the gate work dir; the plan is read as a plan_of_record file of the tree the row runs in (cwd)
        PG.main([pin, str(out), "--repo-root", str(Path.cwd()), "--as-plan-path", str(out.parent / "_m9_grant_row_input.json")] + targs)
        prov = json.loads(Path(str(out) + ".json").read_text())
    rep = apply(raw, regexes, guide)
    if prov is not None:
        note = ("OWNER 12-06: types route M9 over their own area after the die reservation: PG = die.pg straps (m8_grant); clock = PROVISIONAL "
                f"guide {guide} ({prov['clock_nets']} tap nets); reset = {prov['reservation']['reset']['state']}; lock PENDING real die clock route")
        raw["die"]["layer_budget"][KEY]["note"] = note
        rep["reservation"] = dict(prov["reservation"], provisional=True, guide_sha256=prov["guide_sha256"], clock_nets=prov["clock_nets"],
                                  taps_unvalidated=sorted(prov["taps_unvalidated"]), lock=prov["lock"], note=note)
    gp = Path(guide) if Path(guide).is_absolute() else Path(pin).resolve().parent / guide
    rep["guide_found_beside_input_plan"] = gp.is_file()
    rep["guide_written"] = str(Path(a[a.index("--plan-dir") + 1]) / guide) if prov is not None else None
    rep["violations"] = []
    Path(pout).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    print("KV_M9_GRANT", json.dumps({k: (len(v) if k == "added" else v) for k, v in rep.items()}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
