"""Bind an RF1 access kit's port-start hold obligation to its receiving plan.

Run before signoff on a fresh private kit. The staged RF1 child synthesis plan
is not the parent plan. No timing verdict or qualification receipt is generated.
"""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile

import io_hold_qualification as hold
import s81_xrt_access as xrt


def read(path):
    return json.loads(path.read_bytes())


def budget(kit, path, sha256, plan_dir):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != sha256:
        raise ValueError('parent plan SHA256 mismatch')
    plan = json.loads(raw)
    del raw
    core = read(kit / 'core.json')
    module, parent = core['module'], core['plan_type']
    if module not in xrt.MODULES or plan['die']['name'] != 's81':
        raise ValueError('expected an S81 RF1 core')
    if len({p['name'] for p in plan['partitions']}) != len(plan['partitions']):
        raise ValueError('duplicate parent placement name')
    owners = {p['type'] for p in plan['partitions']}
    if parent not in owners:
        raise ValueError('declared parent is not placed')
    frozen = read(kit / 'freeze.json')
    staged = Path(frozen['pins_staged_file'])
    if (frozen.get('module') != module or frozen.get('plan_type') != parent
            or staged.parent != Path('declared_pin_contract') or staged.suffix != '.json'
            or hold.digest(kit / staged) != frozen.get('pins_staged_sha256')
            or frozen['pins_staged_sha256'] != frozen.get('pins_sha256')):
        raise ValueError('stale RF1 pin freeze or receiver identity')
    pins = read(kit / staged)
    if pins['module'] != module or not pins['pins']:
        raise ValueError('invalid RF1 pin contract')
    refs = [(t, h) for t in sorted(owners) for h in plan['partition_types'][t].get('hard_cores', [])
            if h.get('module') == module]
    if not any(t == parent for t, _ in refs):
        raise ValueError('declared parent has no matching RF1 core')
    if len({(t, h['inst']) for t, h in refs}) != len(refs):
        raise ValueError('duplicate RF1 instance')
    inputs = {kit / name for name in ('core.json', 'freeze.json', 'io.tcl', 'pdn.tcl', 'config.mk', 'make_tracks.tcl')}
    inputs.add(kit / staged)
    for t, h in refs:
        if h['obs_max'] != 'M9' or h['outline_um'] != [207.36, 164.16]:
            raise ValueError(f'wrong RF1 stack or outline in {t}')
        if Path(h['pins_file']).is_absolute() or '..' in Path(h['pins_file']).parts:
            raise ValueError('expected a parent-relative pin table')
        inputs.add(plan_dir / h['pins_file'])
        table = read(plan_dir / h['pins_file'])
        if table['module'] != module or table['pins'] != pins['pins'] or table['lef'] != h['lef']:
            raise ValueError(f'wrong RF1 parent pin contract in {t}')
    before = {p: hold.digest(p) for p in inputs}
    xrt.verify(kit)
    with tempfile.TemporaryDirectory() as tmp:
        commands = xrt.reserve_layers(Path(tmp), plan, module, plan_dir=plan_dir)
        for name in ('rf1_provisional.guide', 'rf1_M8_reservation.json', 'rf1_M9_reservation.json'):
            if (Path(tmp) / name).read_bytes() != (kit / name).read_bytes():
                raise ValueError(f'parent reservation mismatch for {name}')
        if not commands or not (kit / 'pdn.tcl').read_text().endswith(commands):
            raise ValueError('kit PDN lacks the matching RF1 reservations')
    if any(hold.digest(p) != digest for p, digest in before.items()):
        raise ValueError('RF1 inputs changed during verification')
    if hold.digest(path) != sha256:
        raise ValueError('parent plan changed while checking grants')
    result = hold.core_kit_budget(plan, module, parent)
    result['parent_types'] = sorted({t for t, _ in refs})
    return result


def attach(kit, path, sha256, plan_dir):
    if not (kit / 'DO_NOT_COUNT').is_file() or (kit / 'signoff').exists():
        raise ValueError('expected a private RF1 kit before signoff')
    data = budget(kit, path, sha256, plan_dir)
    if (kit / 'signoff').exists():
        raise ValueError('kit entered signoff during verification')
    with (kit / 'budget.json').open('x') as f:
        json.dump(data, f, indent=1)
        f.write('\n')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--kit', type=Path, required=True)
    p.add_argument('--plan', type=Path, required=True)
    p.add_argument('--plan-sha256', required=True)
    p.add_argument('--plan-dir', type=Path, required=True)
    args = p.parse_args()
    attach(args.kit, args.plan, args.plan_sha256, args.plan_dir)
