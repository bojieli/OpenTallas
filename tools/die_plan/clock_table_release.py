#!/usr/bin/env python3
"""clock_table_release.py 12-26 (DIE-KV / COORD): a table of clock offsets holds only for the die clock it was measured on.

    clock_table_release.py TABLE --plan PLAN --for kit
    clock_table_release.py TABLE --plan PLAN --for die --delay-cells FILE

The table (per_port_ps per type and tap) lies beside its conditions file <table stem>.release.json:
  table        sha256 of the table
  plans        {"<plan sha256>": name}: plans whose blocks, taps and tap places were compared with the plan of the clock run
  spine        {"topology": ..., "feed": sha256, "region_map": sha256} the die clock was built with (clock.spine of the plan)
  delay_cells  sha256 of the file with the delay cells of the tree
--for kit: the table goes into the clock constraint of a block.  Table and plan must be the named ones; the die clock doesn't exist yet, so its four
conditions are printed as owed and not checked.  --for die: before the die clock is built or timed.  All four conditions must hold.
Exit 0 = may be used, 1 = refused, every reason in one line.  Anything that can't be read is a refusal."""
import argparse
import hashlib
import json
import sys
from pathlib import Path


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def check(table, plan, use, delay_cells=None):
    """-> ([refusals], [notes])"""
    bad, note = [], []
    cond = Path(table).with_suffix(".release.json")
    try:
        c = json.loads(cond.read_text())
        want = {k: c[k] for k in ("table", "plans", "delay_cells")}
        spine = {k: c["spine"][k] for k in ("topology", "feed", "region_map")}
        if not all(isinstance(x, str) and len(x) == 64 for x in (want["table"], want["delay_cells"], spine["feed"], spine["region_map"], *want["plans"])):
            return [f"{cond}: a condition is no full sha256"], []
        have, plan_sha = sha256(table), sha256(plan)
        if have != want["table"]:
            bad.append(f"table {table} has sha {have[:12]}, the conditions are for {want['table'][:12]}")
        if plan_sha not in want["plans"]:
            bad.append(f"plan {plan} ({plan_sha[:12]}) is not among the compared plans {', '.join(k[:12] for k in want['plans'])}")
        if use == "kit":
            note.append(f"owed by the die clock: {spine['topology']}, feed {spine['feed'][:12]}, region map {spine['region_map'][:12]}, delay cells {want['delay_cells'][:12]}")
            return bad, note
        s = (json.loads(Path(plan).read_text()).get("clock") or {}).get("spine") or {}
        if s.get("topology") != spine["topology"]:
            bad.append(f"clock.spine.topology is {s.get('topology')!r}, the table was measured on {spine['topology']!r}")
        for k in ("feed", "region_map"):
            x = (s.get(k) or {}).get("sha256")
            if x != spine[k]:
                bad.append(f"clock.spine.{k} is {str(x)[:12]}, the table was measured on {spine[k][:12]}")
        if delay_cells is None:
            bad.append("--delay-cells is not given")
        elif sha256(delay_cells) != want["delay_cells"]:
            bad.append(f"delay cells {delay_cells} have sha {sha256(delay_cells)[:12]}, the table was measured with {want['delay_cells'][:12]}")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        bad.append(f"can't be checked: {type(e).__name__}: {str(e)[:200]}")
    return bad, note


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("table")
    p.add_argument("--plan", required=True)
    p.add_argument("--for", dest="use", choices=("kit", "die"), required=True)
    p.add_argument("--delay-cells")
    a = p.parse_args(argv)
    bad, note = check(a.table, a.plan, a.use, a.delay_cells)
    for x in note:
        print(f"CLOCK-TABLE NOTE {x}")
    for x in bad:
        print(f"CLOCK-TABLE REFUSED {x}")
    print(f"CLOCK-TABLE {'REFUSED' if bad else 'OK'} for {a.use}: {a.table}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
