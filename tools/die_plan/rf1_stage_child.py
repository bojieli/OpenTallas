"""Regenerate a private RF1 child using the receiving floorplan and raw pins.

The parent's LEF includes the previous route's wire stacks. Importing it as the
child input turns those wires into fixed multiPORT geometry. Keep the parent's
placed frames and resource demand, and use the RF1 shape contract for the child.
After generation rf1_parent_budget checks the kit against the unmodified parent.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import rf1_parent_budget
import s81_xrt_access as xrt

SHAPES = {'M3': (0.018, 0.038), 'M4': (0.084, 0.024), 'M5': (0.024, 0.084), 'M6': (0.084, 0.032)}


def check_shapes(io, pins):
    """Check every placed BTerm, including dimensions and absence of extra shapes."""
    # clk: legal width; the parents built before 2026-12-25 carry the retired 0.048
    clk_w = 0.048 if '-layer M5' in io and '-pin_size {0.0480 0.4800}' in io else 0.024
    commands = []
    for p in pins:
        name, layer = p['name'], p['layer']
        w, h = (clk_w, 0.480) if name == 'clk' else SHAPES[layer]
        commands.append(f'place_pin -pin_name {{{name}}} -layer {layer} '
                        f'-location {{{p["x"]:.4f} {p["y"]:.4f}}} -pin_size {{{w:.4f} {h:.4f}}}')
    # Tcl continues backslash-newline even inside a comment. Only permit
    # printable ASCII in this generated format, split at physical LF.
    lines = io.removesuffix('\n').split('\n')
    if (any(not line.isascii() or not line.isprintable() or line.endswith('\\') for line in lines)
            or [line for line in lines if not line.startswith('#')] != commands):
        raise ValueError('expected exactly the RF1 raw pin shapes')


def stage(parent, plan_dir, digest, module, out):
    raw = parent.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError('parent plan SHA256 mismatch')
    plan = json.loads(raw)
    del raw
    if module not in xrt.MODULES or plan['die']['name'] != 's81':
        raise ValueError('expected an S81 RF1 module')
    name = f'{module}_rf1.json'
    table = xrt.corrected(json.loads((xrt.S81 / 'inputs/core_pins' / name).read_text()))
    if table['module'] != module or table['lef'] != f'physical/die_plan/s81/rf1/{module}_rf1_contract.lef':
        raise ValueError('invalid RF1 shape source')
    refs = [(tn, h) for tn, t in plan['partition_types'].items()
            for h in t.get('hard_cores', []) if h.get('module') == module]
    if not {tn for tn, _ in refs}.intersection(p['type'] for p in plan['partitions']):
        raise ValueError('no placed RF1 core')
    for tn, h in refs:
        source = Path(h['pins_file'])
        if (source.is_absolute() or '..' in source.parts or h['obs_max'] != 'M9'
                or h['outline_um'] != [207.36, 164.16]):
            raise ValueError(f'invalid parent contract in {tn}')
        pins = json.loads((plan_dir / source).read_text())
        if (pins['module'] != module or pins['lef'] != h['lef'] or pins['pins'] != table['pins']):
            raise ValueError(f'parent pin contract mismatch in {tn}')
        h.update(pins_file=str(out.resolve() / name), lef=table['lef'])
    recipes = json.loads(xrt.RECIPES.read_text())
    recipes[module]['rf1_access_m9'] = True
    out.mkdir(parents=True, exist_ok=False)
    (out / 'DO_NOT_COUNT').touch()
    (out / name).write_text(json.dumps(table, indent=1) + '\n')
    (out / 'recipes.json').write_text(json.dumps(recipes, indent=1) + '\n')
    with (out / 'child_plan.json').open('w') as f:
        json.dump(plan, f, indent=1, sort_keys=True)
        f.write('\n')
    return table['pins']


def build(parent, plan_dir, digest, module, out):
    out = out.resolve()
    pins = stage(parent, plan_dir, digest, module, out)
    kit = out / f'{module}_rf1'
    plan = out / 'child_plan.json'
    subprocess.run([sys.executable, str(xrt.GEN), '--module', module, '--recipes', str(out / 'recipes.json'),
                    '--plan', str(plan), '--out', str(out)], cwd=xrt.S81, check=True)
    (kit / 'DO_NOT_COUNT').touch()
    check_shapes((kit / 'io.tcl').read_bytes().decode('ascii'), pins)
    xrt.verify(kit)
    report = out / 'preflight.json'
    subprocess.run([sys.executable, str(xrt.ROOT / 'tools/die_plan/kit_preflight.py'), '--contract',
                    '--plan', str(plan), '--plan-dir', str(xrt.S81), '--out', str(report), str(kit)],
                   cwd=xrt.ROOT, check=True)
    record = json.loads(report.read_text())
    if not (record['verdict'] == 'PASS' and record['contract_binding']
            and record['checks']['layer_reservation']['verdict'] == 'PASS'):
        raise ValueError('RF1 child preflight failed')
    # Recompute the receiving plan's PG, clock and reset reservations independently.
    # This requires exact byte parity on all three files and the PDN Tcl suffix.
    rf1_parent_budget.attach(kit, parent, digest, plan_dir)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--parent', required=True, type=Path)
    p.add_argument('--plan-dir', required=True, type=Path)
    p.add_argument('--sha256', required=True)
    p.add_argument('--module', required=True, choices=xrt.MODULES)
    p.add_argument('--out', required=True, type=Path)
    a = p.parse_args()
    build(a.parent, a.plan_dir, a.sha256, a.module, a.out)
