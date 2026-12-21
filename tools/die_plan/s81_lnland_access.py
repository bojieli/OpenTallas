"""Generate a private H2 lnland child kit with M5 access clear of ck_k.

Run python3 tools/die_plan/s81_lnland_access.py --out /path/to/new/directory
with Yosys on PATH. Only the trial modifies the two data pin positions.
Add --repair-port-hold to include IO paths in the existing FF hold repair.
The original constraints and parent timing obligations remain in force.
The generated child still needs a routing stack, routing, extraction, signoff
and new views before any parent can adopt it.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import kit_contract

ROOT = Path(__file__).resolve().parents[2]
S81 = ROOT / 'physical/die_plan/s81'
MODULE = 'ot_s81_mu72_lnland_nst'
H2 = Path('cores/h2') / MODULE
PLAN = S81 / 'plan_h2_2249.json'
GEN = S81 / 'cores/legacy/gen_core_kit_legacy.py'
LEF = S81 / 'cores/views' / (MODULE + '_signed_1107') / (MODULE + '.lef')
LEF_SHA = '0c347e3a3d10684d1fadade88c57638c64b2d5ac2ff26572ebe48d639f94db24'
# Each MU72 data input goes to all four enabled slot registers. Declaring
# the form asks face_guard to prove every mux and its feedback path.
LAND_INPUTS = ('k_li_r', 'k_rxv', 'k_lo_v', 'k_lo_d', 'n_flt', 'n_lo_r', 'n_li_v', 'n_li_d')
LAND_SLOTS = {name: {'D': 4, 'form': 'hold_mux'} for name in LAND_INPUTS}
MOVES = {'k_li_d[276]': (56076, 56028), 'k_li_d[277]': (56268, 56316)}


def corrected(table):
    if table['module'] != MODULE or table['outline_um'] != [112.32, 112.32]:
        raise ValueError('unexpected H2 module or outline')
    pins = {p['name']: dict(p) for p in table['pins']}
    if len(pins) != len(table['pins']):
        raise ValueError('duplicate pin name')
    if len(pins) != 2232:
        raise ValueError('incomplete H2 pin table')
    for key, x, y in [('ck_k', 56.172, 0.240), *[(n, a / 1000, 0.042) for n, (a, _) in MOVES.items()]]:
        p = pins.get(key, {})
        if (p.get('layer'), p.get('x'), p.get('y')) != ('M5', x, y):
            raise ValueError(f'unexpected H2 geometry for {key}')
    for key, (_, x) in MOVES.items():
        pins[key]['x'] = x / 1000
    for name, p in pins.items():
        if name == 'ck_k' or p['layer'] != 'M5' or p['y'] > 0.594:
            continue
        x = round(p['x'] * 1000)
        if abs(x - 56172) - 24 - 12 < 72:
            raise ValueError(f'ck_k spacing to {name}')
        if p['y'] < 0.150 and any(abs(x - dest) < 48 and name != key for key, (_, dest) in MOVES.items()):
            raise ValueError(f'data track blocked by {name}')
    return dict(table, pins=list(pins.values()))


def stage(out):
    out.mkdir(parents=True, exist_ok=False)
    (out / 'DO_NOT_COUNT').touch()
    table = corrected(json.loads((S81 / H2 / 'pins.json').read_bytes()))
    pins = out / 'pins.json'
    pins.write_text(json.dumps(table, indent=1) + '\n')
    if hashlib.sha256(LEF.read_bytes()).hexdigest() != LEF_SHA:
        raise ValueError('unexpected signed H2 LEF')
    plan = json.loads(PLAN.read_bytes())
    refs = [h for t in plan['partition_types'].values() for h in t.get('hard_cores', []) if h['module'] == MODULE]
    if not refs:
        raise ValueError('missing H2 placements')
    for h in refs:
        if (h['pins_file'] != str(H2 / 'pins.json') or ROOT / h['lef'] != LEF
                or h['outline_um'] != table['outline_um']):
            raise ValueError('unexpected H2 placement contract')
        # gen_core_kit_legacy reads shapes and directions from LEF and locations from pins.json.
        h['pins_file'] = str(pins.resolve())
    (out / 'plan.json').write_text(json.dumps(plan) + '\n')
    recipe = json.loads((S81 / H2 / 'recipe.json').read_bytes())
    if recipe.get('land_slots', LAND_SLOTS) != LAND_SLOTS:
        raise ValueError('unexpected H2 landing slots')
    recipe['land_slots'] = LAND_SLOTS
    recipe['why_land_slots'] = 'Both ot_s81_mu72_land instances use ot_pl_land_local_kw with D=4.'
    (out / 'recipes.json').write_text(json.dumps({MODULE: recipe}) + '\n')


def verify(kit):
    if json.loads((kit / 'land_slots.json').read_bytes())['buses'] != LAND_SLOTS:
        raise ValueError('incorrect H2 hold mux declaration')
    for gate in (kit_contract.pins_canonical, kit_contract.clock_pin_geometry):
        errors, _ = gate(kit)
        if errors:
            raise ValueError(f'{gate.__name__} failed {errors}')
    lines = (kit / 'io.tcl').read_text().splitlines()
    expected = [('ck_k', 56.172, 0.240, '0.0480 0.4800')]
    expected += [(key, x / 1000, 0.042, '0.0240 0.0840') for key, (_, x) in MOVES.items()]
    for name, x, y, size in expected:
        start = f'place_pin -pin_name {{{name}}} '
        line = start + f'-layer M5 -location {{{x:.4f} {y:.4f}}} -pin_size {{{size}}}'
        if [s for s in lines if s.startswith(start)] != [line]:
            raise ValueError(f'unexpected H2 placement of {name}')


def enable_port_hold(kit):
    config = kit / 'config.mk'
    prior = config.read_text()
    modes = [line.split('#', 1)[0].strip() for line in prior.splitlines()
             if 'OT_HOLD_MM' in line.split('#', 1)[0]]
    if modes != ['override export OT_HOLD_MM = 1']:
        raise ValueError('expected H2 two-mode hold repair')
    if any(key in prior for key in ('OT_HOLD_REPAIR_SCOPE', 'OT_HOLD_SKIP_PORTS')):
        raise ValueError('H2 port hold scope already specified')
    with config.open('a') as f:
        f.write("""
# Include input and output paths in FF repair under unchanged original SDC.
export OT_HOLD_REPAIR_SCOPE = all
export OT_HOLD_SKIP_PORTS = 0
""")


def regenerate(out, *, repair_port_hold=False):
    out = out.resolve()
    stage(out)
    subprocess.run([sys.executable, GEN, '--module', MODULE, '--recipes', out / 'recipes.json',
                    '--plan', out / 'plan.json', '--out', out], cwd=S81, check=True)
    kit = out / (MODULE + '_h2')
    (kit / 'DO_NOT_COUNT').touch()
    if repair_port_hold:
        enable_port_hold(kit)
    verify(kit)
    report = out / 'preflight.json'
    subprocess.run([sys.executable, ROOT / 'tools/die_plan/kit_preflight.py', '--contract',
                    '--plan', out / 'plan.json', '--plan-dir', S81, '--out', report, kit], cwd=ROOT, check=True)
    result = json.loads(report.read_bytes())
    if result['verdict'] != 'PASS' or not result['contract_binding']:
        raise ValueError('failed H2 contract preflight')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--repair-port-hold', action='store_true',
                        help='Include IO paths in FF repair for this private kit')
    args = parser.parse_args()
    regenerate(args.out, repair_port_hold=args.repair_port_hold)
