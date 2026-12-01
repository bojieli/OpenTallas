#!/usr/bin/env python3
"""row_ft_core_detour.py -- C-FT-CROSSES-CORE (PROP-FTCROSS 11-28): the one per-die-agnostic row for row_gate / row_compose.

    python3 -I row_ft_core_detour.py IN OUT REPORT [--tools DIR] [--types a,b]
    row_gate.py gate ... --row 'script:/ABS/tools/die_plan/row_ft_core_detour.py::{in} {out} {report}'

Sets the plan flag ft_core_detour {"enable": 1} on IN and applies ft_core_detour.apply() (default tools = this directory): each type's
own hard-core boxes and ft_slots / internal_stations decide what moves, so the same row serves S81, HEAD, QC and KV.  Stations are
re-sited only (count, cycles, lanes, pins, cores, outlines unchanged): no producer / consumer / LATCHECK effect.  Put it LAST in a row
list, after every row that moves stations, cores or pins.  Chains still holding a non-clear hop are listed in REPORT as
needs_stage_or_pin (owner of the pin / street / latency).
"""
import json
import sys
from pathlib import Path


def run(inp, out, rep, tools=None, types=None):
    tools = Path(tools) if tools else Path(__file__).resolve().parent
    sys.path.insert(0, str(tools.resolve()))
    sys.path.insert(0, str(tools.resolve().parents[1]))
    import ft_core_detour as F
    raw = json.loads(Path(inp).read_text())
    had = F.FLAG in raw
    raw[F.FLAG] = {"enable": 1, **({"types": types} if types else {})}
    raw, ledger = F.apply(raw, types)
    Path(out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
    fixed = [x for x in ledger if x["bad_hops_after"] < x["bad_hops_before"]]
    left = [x for x in ledger if x["bad_hops_after"]]
    report = dict(tool=str(tools), flag_was_present=had, chains=len(ledger), resited=len(fixed),
                  types_changed=len({x["type"] for x in fixed}),
                  bad_hops_before=sum(x["bad_hops_before"] for x in ledger), bad_hops_after=sum(x["bad_hops_after"] for x in ledger),
                  needs_stage_or_pin=left)
    Path(rep).write_text(json.dumps(report, indent=1) + "\n")
    print(f"ft_core_detour row: {len(fixed)} chain(s) re-sited in {len({x['type'] for x in fixed})} type(s); {len(left)} chain(s) need stage/pin")
    return report


def main(argv):
    args = list(argv)
    tools = types = None
    if "--tools" in args:
        i = args.index("--tools"); tools = args[i + 1]; del args[i:i + 2]
    if "--types" in args:
        i = args.index("--types"); types = args[i + 1].split(","); del args[i:i + 2]
    run(args[0], args[1], args[2], tools, types)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
