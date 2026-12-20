#!/usr/bin/env python3
"""Regenerate private RF1 XRT1 and XRT3 kits with M5 access clear of clk.

Run with a current Yosys on PATH
    python3 tools/die_plan/s81_xrt_access.py --out /absolute/new/directory

Uses the checked-in RF1 trial plan and recipes. Both generated child kits must
be routed, audited, timed and exported before rebuilding parents from the new
views. The trial plan is for the child generator only. It has no routed views.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import kit_contract

ROOT = Path(__file__).resolve().parents[2]
S81 = ROOT / 'physical/die_plan/s81'
RF1 = S81 / 'rf1'
PLAN = RF1 / 'plan_h2_2249_rfb_xrt.json.gz'
RECIPES = RF1 / 'recipes_rfb_xrt.json'
GEN = S81 / 'cores/legacy/gen_core_kit_legacy.py'
MODULES = ('ot_s81sl_xrt1', 'ot_s81sl_xrt3')
DATA = 'dl_w[835]'


def corrected(table):
    """Keep the 48 × 480 nm GEOM-21 clock. Move just the adjacent data pin."""
    pins = table['pins']
    by_name = {p['name']: p for p in pins}
    if len(pins) != len(by_name):
        raise ValueError('duplicate pin name')
    for name, x, y in [('clk', 103.644, 163.92), (DATA, 103.740, 164.118)]:
        pin = by_name.get(name, {})
        if (pin.get('layer'), pin.get('x'), pin.get('y')) != ('M5', x, y):
            raise ValueError(f'unexpected RF1 {name} geometry')
    # North-face data pins are 24 × 84 nm. Original gaps were 108 and 60
    # nm. One 48 nm M5 pitch east gives 108 nm clearance on both sides.
    moved = [dict(p, x=103.788) if p['name'] == DATA else p for p in pins]
    for p in moved:
        if p['name'] == 'clk' or p['layer'] != 'M5' or p['y'] < 163.638:
            continue
        x = round(p['x'] * 1000)
        if abs(x - 103644) - 24 - 12 < 72:
            raise ValueError(f"clock spacing to {p['name']}")
        if p['name'] != DATA and abs(x - 103788) < 48 and abs(round(p['y'] * 1000) - 164118) < 108:
            raise ValueError(f"data track blocked by {p['name']}")
    digest = hashlib.sha256(json.dumps(moved, sort_keys=True).encode()).hexdigest()
    return dict(table, pins=moved, pinhash=digest[:12],
                source=table['source'] + ' | RF1 M5 access trial, dl_w[835] one pitch east')


def stage(out):
    out.mkdir(parents=True, exist_ok=False)
    (out / 'DO_NOT_COUNT').touch()
    with gzip.open(PLAN) as f:
        plan = json.load(f)
    for module in MODULES:
        rel = Path(f'inputs/core_pins/{module}_rf1.json')
        table = json.loads((S81 / rel).read_text())
        if table['module'] != module:
            raise ValueError(f'wrong pin table for {module}')
        trial = out / rel.name
        refs = [h for t in plan['partition_types'].values()
                for h in t.get('hard_cores', []) if h['module'] == module]
        if not refs:
            raise ValueError(f'no placements of {module}')
        for h in refs:
            if (h['pins_file'] != str(rel) or h['lef'] != table['lef']
                    or h['outline_um'] != [207.36, 164.16]):
                raise ValueError(f'unexpected RF1 contract for {module}')
            h['pins_file'] = str(trial.resolve())
        trial.write_text(json.dumps(corrected(table), indent=1) + '\n')
    staged = out / 'child_plan.json'
    staged.write_text(json.dumps(plan, indent=1) + '\n')
    return staged


def verify(kit):
    for gate in (kit_contract.pins_canonical, kit_contract.clock_pin_geometry):
        errors, _ = gate(kit)
        if errors:
            raise ValueError(f'{kit.name} {gate.__name__} failed {errors}')
    verify_access((kit / 'io.tcl').read_text().splitlines())


def verify_access(lines):
    for name, position, size in [('clk', '103.6440 163.9200', '0.0480 0.4800'),
                                 (DATA, '103.7880 164.1180', '0.0240 0.0840')]:
        prefix = f'place_pin -pin_name {{{name}}} '
        expected = prefix + f'-layer M5 -location {{{position}}} -pin_size {{{size}}}'
        if [s for s in lines if s.startswith(prefix)] != [expected]:
            raise ValueError(f'unexpected RF1 placement of {name}')


def regenerate(out):
    out = out.absolute()
    plan = stage(out)
    for mod in MODULES:
        subprocess.run([sys.executable, str(GEN), '--module', mod, '--recipes',
                        str(RECIPES), '--plan', str(plan), '--out', str(out)],
                       cwd=S81, check=True)
        kit = out / f'{mod}_rf1'
        (kit / 'DO_NOT_COUNT').touch()
        verify(kit)
        report = out / f'{mod}_preflight.json'
        subprocess.run([sys.executable, str(ROOT / 'tools/die_plan/kit_preflight.py'),
                        '--contract', '--plan', str(plan), '--plan-dir', str(S81),
                        '--out', str(report), str(kit)], cwd=ROOT, check=True)
        result = json.loads(report.read_text())
        if result['verdict'] != 'PASS' or not result['contract_binding']:
            raise ValueError(f'failed contract preflight for {mod}')
        print(f'{mod} RF1 pin and clock geometry passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    regenerate(parser.parse_args().out)
