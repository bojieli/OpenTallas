"""Generate a private H2 lnland child kit with M5 access clear of ck_k.

Run python3 tools/die_plan/s81_lnland_access.py --out /path/to/new/directory
with Yosys on PATH. By default only the NST trial's two K data pins move.
Use --both-faces to move the corresponding N pair in the same trial.
Add --module ot_s81_mu72_lnland for the variant with status bits.
Neither the child nor any parent inherits qualification from a prior run.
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

import io_hold_qualification
import kit_contract

ROOT = Path(__file__).resolve().parents[2]
S81 = ROOT / 'physical/die_plan/s81'
MODULE = 'ot_s81_mu72_lnland_nst'
STATUS_MODULE = 'ot_s81_mu72_lnland'
H2 = Path('cores/h2') / MODULE
PLAN = S81 / 'plan_h2_2249.json'
GEN = S81 / 'cores/legacy/gen_core_kit_legacy.py'
LEF_SHA = '0c347e3a3d10684d1fadade88c57638c64b2d5ac2ff26572ebe48d639f94db24'
STATUS_LEF_SHA = 'ffda109aeb2993191617082565305d816c021fb4093ea6a3bb99d1e6e3e3a325'
# Each MU72 data input goes to all four enabled slot registers. Declaring
# the form asks face_guard to prove every mux and its feedback path.
LAND_INPUTS = ('k_li_r', 'k_rxv', 'k_lo_v', 'k_lo_d', 'n_flt', 'n_lo_r', 'n_li_v', 'n_li_d')
LAND_SLOTS = {name: {'D': 4, 'form': 'hold_mux'} for name in LAND_INPUTS}
MOVES_NM = {276: (56076, 56028), 277: (56268, 56316)}


def faces(both_faces):
    yield 'ck_k', 'k_li_d', 240, 42
    if both_faces:
        yield 'ck_n', 'n_lo_d', 112080, 112278


def landing_slots(module):
    if module == STATUS_MODULE:
        return dict(LAND_SLOTS, n_st={'D': 4, 'form': 'hold_mux'})
    return LAND_SLOTS


def corrected(table, *, module=MODULE, both_faces=False):
    if module not in (MODULE, STATUS_MODULE) or (module == STATUS_MODULE and not both_faces):
        raise ValueError('status variant requires both H2 faces')
    if table['module'] != module or table['outline_um'] != [112.32, 112.32]:
        raise ValueError('unexpected H2 module or outline')
    pins = {p['name']: dict(p) for p in table['pins']}
    if len(pins) != len(table['pins']):
        raise ValueError('duplicate pin name')
    if len(pins) != (2236 if module == STATUS_MODULE else 2232):
        raise ValueError('incomplete H2 pin table')
    for clock, bus, cy, dy in faces(both_faces):
        moves = {f'{bus}[{bit}]': pair for bit, pair in MOVES_NM.items()}
        expected = [(clock, 56172, cy)] + [(key, x, dy) for key, (x, _) in moves.items()]
        for key, x, y in expected:
            pin = pins.get(key, {})
            if (pin.get('layer') != 'M5' or pin.get('x') != x / 1000 or
                    not abs(pin.get('y', -1) * 1000 - y) <= 1e-6):
                raise ValueError(f'unexpected H2 geometry for {key}')
        for key, (_, x) in moves.items():
            pins[key]['x'] = x / 1000
        for name, pin in pins.items():
            if name == clock or pin['layer'] != 'M5' or abs(pin['y'] * 1000 - dy) > 552:
                continue
            x = round(pin['x'] * 1000)
            if abs(x - 56172) - 24 - 12 < 72:
                raise ValueError(f'{clock} spacing to {name}')
            if abs(pin['y'] * 1000 - dy) < 108 and any(
                    abs(x - dest) < 48 and name != key for key, (_, dest) in moves.items()):
                raise ValueError(f'data track blocked by {name}')
    return dict(table, pins=list(pins.values()))


def stage(out, *, module=MODULE, both_faces=False):
    out.mkdir(parents=True, exist_ok=False)
    (out / 'DO_NOT_COUNT').touch()
    if module not in (MODULE, STATUS_MODULE):
        raise ValueError('unexpected H2 module')
    h2 = Path('cores/h2') / module
    lef = S81 / 'cores/views' / (module + '_signed_1107') / (module + '.lef')
    table = corrected(json.loads((S81 / h2 / 'pins.json').read_bytes()), module=module, both_faces=both_faces)
    pins = out / 'pins.json'
    pins.write_text(json.dumps(table, indent=1) + '\n')
    if hashlib.sha256(lef.read_bytes()).hexdigest() != (LEF_SHA if module == MODULE else STATUS_LEF_SHA):
        raise ValueError('unexpected signed H2 LEF')
    plan = json.loads(PLAN.read_bytes())
    refs = [h for t in plan['partition_types'].values() for h in t.get('hard_cores', []) if h['module'] == module]
    if len(refs) != (12 if module == MODULE else 2):
        raise ValueError('unexpected H2 placement count')
    for h in refs:
        if (h['pins_file'] != str(h2 / 'pins.json') or ROOT / h['lef'] != lef
                or h['outline_um'] != table['outline_um']):
            raise ValueError('unexpected H2 placement contract')
        # gen_core_kit_legacy reads shapes and directions from LEF and locations from pins.json.
        h['pins_file'] = str(pins.resolve())
    (out / 'plan.json').write_text(json.dumps(plan) + '\n')
    recipe = json.loads((S81 / h2 / 'recipe.json').read_bytes())
    slots = landing_slots(module)
    if recipe.get('land_slots', slots) != slots:
        raise ValueError('unexpected H2 landing slots')
    recipe['land_slots'] = slots
    recipe['why_land_slots'] = 'Both ot_s81_mu72_land instances use ot_pl_land_local_kw with D=4.'
    (out / 'recipes.json').write_text(json.dumps({module: recipe}) + '\n')


def verify(kit, *, module=MODULE, both_faces=False):
    if json.loads((kit / 'land_slots.json').read_bytes())['buses'] != landing_slots(module):
        raise ValueError('incorrect H2 hold mux declaration')
    for gate in (kit_contract.pins_canonical, kit_contract.clock_pin_geometry):
        errors, _ = gate(kit)
        if errors:
            raise ValueError(f'{gate.__name__} failed {errors}')
    lines = (kit / 'io.tcl').read_text().splitlines()
    expected = []
    for clock, bus, cy, dy in faces(both_faces):
        # 0.024 is the legal width; kits generated before 2026-12-25 carry the retired 0.048 and stay readable
        expected.append((clock, 56.172, cy / 1000, ('0.0240 0.4800', '0.0480 0.4800')))
        expected.extend((f'{bus}[{bit}]', x / 1000, dy / 1000, ('0.0240 0.0840',))
                        for bit, (_, x) in MOVES_NM.items())
    for name, x, y, sizes in expected:
        start = f'place_pin -pin_name {{{name}}} '
        allowed = [start + f'-layer M5 -location {{{x:.4f} {y:.4f}}} -pin_size {{{size}}}' for size in sizes]
        found = [s for s in lines if s.startswith(start)]
        if len(found) != 1 or found[0] not in allowed:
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


def check_hold_scope(kit, plan, module):
    """A private child must retain a fresh sender_min obligation to its actual parent."""
    core = json.loads((kit / 'core.json').read_bytes())
    budget = json.loads((kit / 'budget.json').read_bytes())
    parent = core['plan_type']
    refs = plan['partition_types'][parent]['hard_cores']
    if core['module'] != module or not any(h['module'] == module for h in refs):
        raise ValueError('unexpected H2 parent binding')
    if budget != io_hold_qualification.core_kit_budget(plan, module, parent):
        raise ValueError('missing or stale H2 parent hold obligation')


def regenerate(out, *, module=MODULE, both_faces=False, repair_port_hold=False):
    out = out.resolve()
    stage(out, module=module, both_faces=both_faces)
    subprocess.run([sys.executable, GEN, '--module', module, '--recipes', out / 'recipes.json',
                    '--plan', out / 'plan.json', '--out', out], cwd=S81, check=True)
    kit = out / (module + '_h2')
    (kit / 'DO_NOT_COUNT').touch()
    if repair_port_hold:
        enable_port_hold(kit)
    verify(kit, module=module, both_faces=both_faces)
    if both_faces:
        check_hold_scope(kit, json.loads((out / 'plan.json').read_bytes()), module)
    report = out / 'preflight.json'
    subprocess.run([sys.executable, ROOT / 'tools/die_plan/kit_preflight.py', '--contract',
                    '--plan', out / 'plan.json', '--plan-dir', S81, '--out', report, kit], cwd=ROOT, check=True)
    result = json.loads(report.read_bytes())
    if result['verdict'] != 'PASS' or not result['contract_binding']:
        raise ValueError('failed H2 contract preflight')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--module', choices=(MODULE, STATUS_MODULE), default=MODULE)
    parser.add_argument('--both-faces', action='store_true', help='Shift both K and N data pairs one M5 pitch.')
    parser.add_argument('--repair-port-hold', action='store_true',
                        help='Include IO paths in FF repair for this private kit')
    args = parser.parse_args()
    regenerate(args.out, module=args.module, both_faces=args.both_faces, repair_port_hold=args.repair_port_hold)
