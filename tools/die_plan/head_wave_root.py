"""Build a separate HEAD wavefront plan for the sp3 asynchronous root.

Run with PLAN OUTPUT --spots-dir DIR. OUTPUT must be a new file next to
PLAN so relative views resolve identically. DIR is a private copy of the
die_spots directory containing s81_head/hd_spn.tsv for this exact floorplan.
Set OT_DIE_SPOTS_DIR to DIR when generating the two spine kits. Keep using
PLAN and the original spots to revert. Does not launch physical design.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path

import gen_phys
import reset_tree as rt

ROOT = 'hd_spn_root'
SPINE = 'hd_spn'
# Ordered reservations from the checked-in HEAD plan and the EI24 parent.
# The geometry depends on the parent run, so callers must select its table.
PLAN_SITES = {
    '39262b2488c21b73b525a1c1243f542551545c31e47b9b510eee2f447d37d81e': 436,
    'ab3a9953a5a065ca60da430dbb9acfc27e4859422e8c5af2149fdb324a5021eb': 401,
}
SPINE_TABLES = {
    436: '4edc13651e338996f5ec985dc8c9e46f63889ce37850dc5eecbc1f0d96dd81cb',
    401: 'b7aba7bf79e47aa6a89e45f1c7b619e4148f312d736141213743e9e38f26873c',
}
LEP = {
    6: ([725.76, 168.48], [635.04, 168.48]),
    14: ([743.04, 1222.56], [596.16, 1218.24]),
    17: ([4.32, 984.96], [8.64, 1080.0]),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def interface(plan):
    """All named wavefront connections, their physical endpoints and spine clocks."""
    coords = {}
    cache = {}
    bindings = []
    for function, pin in ((rt.wf_die_rtl, 'arst_n'), (rt.wf_die_start, 'start_i')):
        _, inputs, outputs = function(plan)
        require(len(inputs) == 326, 'incomplete HEAD wavefront')
        bindings.append((inputs, outputs))
        for inst in inputs:
            typ = plan.parts[inst]['type']
            if typ not in cache:
                cache[typ] = {k: (x, y) for k, x, y in
                              gen_phys.tap_pins(plan, typ) + gen_phys.reset_out_pins(plan, typ)}
            names = [pin, *outputs.get(inst, {})]
            if typ in (ROOT, SPINE):
                names.extend(k for k in cache[typ] if k.startswith('clk'))
            for name in names:
                # The root receives the two raw die pads, not a forwarded link.
                if inst == 'sp3' and name == pin:
                    continue
                coords[inst, name] = plan.to_die(inst, cache[typ][name])
    return bindings, coords


def normalize(doc):
    base = copy.deepcopy(doc)
    types = base['partition_types']
    require(base['die']['name'] == 's81_head' and ROOT not in types, 'expected unsplit HEAD')
    require(not any(t.get('module') == 'ot_s81hd_spn_root' for t in types.values()),
            'root module already used')
    require({p['name'] for p in base['partitions'] if p['type'] == SPINE} ==
            {'sp0', 'sp1', 'sp2', 'sp3', 'sp4'}, 'unexpected spine population')
    # The original three blocked LEP taps prevent even the reference wavefront
    # from being solved. Accept the reviewed correction as an input as well.
    taps = types['hd_lep0N']['reset']['local_taps_um']
    for i, (old, new) in LEP.items():
        require(taps[i] in (old, new), f'unrecognized LEP tap {i}')
        taps[i] = new.copy()
    return base


def build(doc, path):
    base = normalize(doc)
    before = rt.S.Plan(base, str(path))
    ref = rt.wf_plan(before)
    require(ref['root'] == 'sp3' and not ref['unreachable'], 'unexpected reset root or unreachable partition')

    result = copy.deepcopy(base)
    types = result['partition_types']
    for part in result['partitions']:
        if part['name'] == 'sp3':
            part['type'] = ROOT
    types[ROOT] = copy.deepcopy(types[SPINE])
    types[ROOT]['module'] = 'ot_s81hd_spn_root'
    # Non-root entries go from two sync stages to one timed input register.
    # Add one internal relay stage so each spine still contributes 12 cycles.
    for typ, depth in ((ROOT, 10), (SPINE, 11)):
        reset = types[typ]['reset']
        require('wavefront_min_depth' not in reset, 'existing spine depth constraint')
        reset['wavefront_min_depth'] = depth
    # gen_phys already includes the common reset synchronizer.
    files = types['hd_host']['sources']
    require(files.count('rtl/lib/ot_reset_sync.sv') == 1, 'unexpected host reset sources')
    files.remove('rtl/lib/ot_reset_sync.sv')

    after = rt.S.Plan(result, str(path))
    updated = rt.wf_plan(after)
    require(gen_phys.root_async_reset(after, ROOT) and gen_phys.root_async_start(after, ROOT)
            and not gen_phys.root_async_reset(after, SPINE)
            and not gen_phys.root_async_start(after, SPINE), 'wrong reset or START exception')
    require(updated['parts'].keys() == ref['parts'].keys(), 'changed partition set')
    for name, record in ref['parts'].items():
        expected = dict(record)
        if name == 'sp3':
            expected['type'] = ROOT
        elif record['type'] == SPINE:
            expected.update(entry_stages=1, depth_K=11)
        require(updated['parts'][name] == expected, f'changed wavefront at {name}')
    require(interface(before) == interface(after), 'changed connectivity or pin geometry')
    return result


def write(plan, output, spots_dir):
    require(plan.resolve().parent == output.parent.resolve(), 'keep the source plan directory')
    root_spots = spots_dir / 's81_head' / (ROOT + '.tsv')
    source = root_spots.with_name(SPINE + '.tsv')
    data = source.read_bytes()
    require(hashlib.sha256(data).hexdigest() == SPINE_TABLES.get(len(data.splitlines()) - 1),
            'unrecognized spine reservations')
    doc = json.loads(plan.read_text())
    canonical = json.dumps(normalize(doc), sort_keys=True, separators=(',', ':')).encode()
    require(PLAN_SITES.get(hashlib.sha256(canonical).hexdigest()) == len(data.splitlines()) - 1,
            'spine reservations do not match this plan')
    result = build(doc, plan.resolve())
    created = []
    try:
        with root_spots.open('xb') as f:
            created.append(root_spots)
            f.write(data)
        with output.open('x') as out:
            created.append(output)
            json.dump(result, out, indent=2)
            out.write('\n')
    except BaseException:
        for path in reversed(created):
            path.unlink(missing_ok=True)
        raise


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--spots-dir', type=Path, required=True)
    args = parser.parse_args()
    write(args.plan, args.output, args.spots_dir)
