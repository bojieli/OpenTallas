#!/usr/bin/env python3
"""frame_pin_cycle.py -- S81-CALVIEW 12-03: a qbank pin cycle in the frame RTL must be in the frame calendar.

frame_band_plan.py --qb-pin-cycle adds one relay stage u_y_bs<n>_pc_<x0|x1|go|cfg> on a qbank's outputs and writes
`emission_delta` into its map.json.  Nothing reads that key.  No committed die plan or bind manifest uses the option; its
only calendar is a twin schedule extracted from a flat frame source carrying the same relays
(results/arch/s81_slice4_pincycles_1111/qbpc/).  Exactness condition, checked here and by
frame_return_plan.plan_phase: every pin-cycle relay present in the bound frame kit of a master must also be present in a
source the frame schedule was extracted from (its source_sha256 files).  A kit without these relays is never refused, and
a twin schedule used with its own twin (a bench) is not either.

usage: frame_pin_cycle.py --schedule S.json (--kit KIT.sv ... | --map MAP.json ...) [--repo DIR]     exit 1 if unaccounted
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RELAY = re.compile(r'\b(u_y_bs\d+_pc_(?:x0|x1|go|cfg))\s*\(')
LOGGED = re.compile(r'\+1 relay stage (u_y_bs\d+_pc_(?:x0|x1|go|cfg))\b')
KIT = 'rtl/dsrom_sys/s81_dv/frame_lp/plan/%s_l4_lp_plan_kit.sv'


def relays_in(text):
    return set(RELAY.findall(text))


def map_relays(mapped):
    """relays a frame_band_plan.py map.json declares; empty unless it has a non-zero emission_delta"""
    delta = mapped.get('emission_delta') or {}
    if not any(d.get('off') for d in delta.values()):
        return set()
    found = {m.group(1) for line in mapped.get('qb_pin_cycle', []) for m in [LOGGED.search(line)] if m}
    if not found:
        raise ValueError(f'map.json declares emission_delta {delta} without a recognised qbank pin-cycle edit list: '
                         'no calendar check exists for it')
    return found


def schedule_relays(schedule, root):
    out = set()
    for f in schedule.get('source_sha256', {}):
        p = Path(root) / f
        if f.endswith(('.sv', '.v')) and p.is_file():
            out |= relays_in(p.read_text(errors='replace'))
    return out


def require_accounted(relays, schedule, root, what):
    if not relays:
        return
    missing = sorted(relays - schedule_relays(schedule, root))
    if missing:
        raise ValueError(f'unaccounted qbank pin cycle: {what} has relay stage(s) {", ".join(missing)} (emission +1 on '
                         'their pair) that no source of this frame schedule contains; extract the schedule from a frame '
                         'source with the same relays (results/arch/s81_slice4_pincycles_1111/qbpc/mk_qbpc_spec.py then '
                         'tools/s81_dv/frame_schedule.py) or drop the pin cycle from the kit')


def gate(master, schedule, root):
    """the bound frame kit of `master` under root against the schedule about to be priced"""
    m = re.match(r'col_h(?:9|10)(?!\d)', master)
    if not m:
        return
    kit = Path(root) / (KIT % m.group(0))
    if kit.is_file():
        require_accounted(relays_in(kit.read_text()), schedule, root, str(kit))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--schedule', required=True)
    ap.add_argument('--kit', nargs='*', default=[])
    ap.add_argument('--map', nargs='*', default=[])
    ap.add_argument('--repo', default=str(ROOT))
    a = ap.parse_args(argv)
    if not (a.kit or a.map):
        ap.error('--kit or --map')
    schedule = json.loads(Path(a.schedule).read_text())
    try:
        for k in a.kit:
            require_accounted(relays_in(Path(k).read_text()), schedule, a.repo, k)
        for f in a.map:
            require_accounted(map_relays(json.loads(Path(f).read_text())), schedule, a.repo, f)
    except ValueError as e:
        print('FAIL S81-PIN-CYCLE', e)
        return 1
    print('PASS S81-PIN-CYCLE')
    return 0


if __name__ == '__main__':
    sys.exit(main())
