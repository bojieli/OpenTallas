import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path


def read(path):
    with path.open() as stream:
        return json.load(stream)


def digest(path):
    if not path.is_file():
        return None
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def canonical_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def extract(src, bind):
    plan_path = src / 'physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-PUB-R5-F.json'
    plan = read(plan_path)
    plan_sha = digest(plan_path)
    if plan_sha != '11ede0580d2cb37da3675d34ddb1d874c3827c3a20de56690c6bad81f6335bb6':
        raise ValueError(f'Unexpected R5f plan {plan_sha}')
    target = 'kv3_hgi'
    topology_path = bind / 'native_topology.d/kv3_hgi.json'
    topology = read(topology_path)
    if topology['plan_sha256'] != plan_sha or not topology['final']:
        raise ValueError('Native topology did not finish on the selected plan')
    for name, expected in topology['files'].items():
        candidate = bind / 'rtl' / Path(name).name
        if digest(candidate) != expected:
            raise ValueError(f'Bound artifact mismatch: {candidate}')

    part_type = plan['partition_types'][target]
    parts = {row['name']: row for row in plan['partitions']}
    representatives = sorted(name for name, row in parts.items() if row['type'] == target)
    if representatives != ['hgi_ES_0', 'hgi_WS_0']:
        raise ValueError(f'Unexpected representative set {representatives}')
    endpoints = ('src', 'dst')
    ports = {row['id']: row for row in plan['ports']}
    boundary = []
    for lane in plan['lanes']:
        route = [ports[port] for port in lane['ports']]
        if any(row.get(end, {}).get('part') in representatives for row in route for end in endpoints):
            boundary.append((lane, route))
    lane_ids = {lane['id'] for lane, _ in boundary}
    lane_path = bind / 'bind_lane_asbuilt.json'
    measured = {}
    for item in read(lane_path)['lanes']:
        if item['lane'] in lane_ids:
            measured.setdefault(item['lane'], []).append(item)
    for lane_id in lane_ids:
        if not measured.get(lane_id) or any(observed['verdict'] != 'PASS' or observed['delta'] for observed in measured[lane_id]):
            raise ValueError(f'Lane closure missing for {lane_id}')
    latency_path = bind / 'bind_latency.json'
    terminals = {}
    for item in read(latency_path)['buses']:
        if item['lane'] in lane_ids:
            info = {k: item[k] for k in ('src', 'dst', 'bus_out', 'bus_in', 'width', 'param', 'leaves', 'source_bit_order', 'bound_stages')}
            terminals.setdefault(item['lane'], []).append(info)
    groups_path = bind / 'bus_groups.json'
    groups = read(groups_path)
    selected_groups = [
        group for group in groups['landing']
        if any(member.get('lane') in lane_ids for member in group['members'])
    ]
    groups_by_lane = {lane_id: set() for lane_id in lane_ids}
    for group in selected_groups:
        group_id = '{sink}:{src_part}→{sink_part}'.format(**group)
        for member in group['members']:
            lane_id = member.get('lane')
            if lane_id in groups_by_lane:
                groups_by_lane[lane_id].add(group_id)

    dataflow = []
    route_evidence = []
    for lane, route in boundary:
        lane_id = lane['id']
        native_endpoints = terminals.get(lane_id, ())
        if not native_endpoints:
            raise ValueError(f'Actual terminal missing for {lane_id}')
        for terminal_index, term in enumerate(native_endpoints):
            dataflow.append({
                'id': lane_id if len(native_endpoints) == 1 else f'{lane_id}.{terminal_index}',
                'from': f"{term['src']}.{term['bus_out']}",
                'to': f"{term['dst']}.{term['bus_in']}",
                'width': term['width'],
                'words': term['leaves'],
                'timing': f"fixed:{term['bound_stages']}",
                'consumer': 'r5f_frozen_latency_contract',
            })
        route_evidence.append({
            'id': lane_id,
            'plan_note': lane.get('note'),
            'route': [{k: row[k] for k in ('id', 'src', 'dst', 'kind', 'width', 'face', 'layers', 'order')} for row in route],
            'native_latency': measured[lane_id],
            'reconvergence_groups': sorted(groups_by_lane[lane_id]),
        })

    view_by_input = {}
    cores, instance_placement = {}, []
    for entry in part_type['hard_cores']:
        views = {}
        for kind, key in (('lef', 'lef'), ('lib_tt', 'lib')):
            path = src / entry[key]
            if not path.is_file():
                raise ValueError(f'Missing existing plan view {path}')
            view_by_input.setdefault(entry[key], digest(path))
            views[kind] = view_by_input[entry[key]]
        core_id = entry['module']
        spec = {'id': core_id, 'module': core_id, 'views': views}
        previous = cores.setdefault(core_id, spec)
        if previous != spec:
            raise ValueError(f'Same module with differing views: {core_id}')
        pins_path = plan_path.parent / entry['pins_file']
        pins_sha = digest(pins_path)
        if pins_sha is None:
            raise ValueError(f'Missing instance pin projection {pins_path}')
        instance_placement.append({
            'id': entry['inst'], 'core': core_id, 'origin_um': entry['origin_um'],
            'orient': entry['orient'], 'physical_inst': entry['physical_inst'],
            'pins': str(pins_path.relative_to(src)), 'pins_sha256': pins_sha,
        })
    slots = [
        {k: slot[k] for k in ('name', 'in_face', 'out_face', 'width', 'stations', 'regs_um')}
        for slot in part_type['ft_slots']
    ]
    freeze = {
        'schema': 'diecomp.input.v0', 'die': 'qwen_kvsys',
        'policy': {
            'period_ps': plan['die']['period_ps'], 'reach_um': plan['die']['reach_um'],
            'grid_um': plan['die']['grid_um'], 'signal_max': plan['die']['layer_budget']['partition_signal_max'],
        },
        'types': [{
            'id': target,
            'cores': sorted(cores.values(), key=lambda item: item['id']),
            'instances': [{k: row[k] for k in ('id', 'core')} for row in instance_placement],
        }],
        'instances': [
            {'id': name, 'type': parts[name]['type']}
            for name in sorted({term[k] for lanes in terminals.values() for term in lanes for k in endpoints})
        ],
        'dataflow': dataflow,
        'consumers': [{
            'id': 'r5f_frozen_latency_contract', 'kind': 'compiler',
            'basis': 'Strict native R5f bind. Preserve delivered cycles for this migration seed.',
        }],
    }
    if any(a['id'] in {'ft0', 'ft2', 'ft5', 'ft6'} for a in dataflow):
        raise ValueError('Physical feedthrough emitted as logical lane')
    if len({e['id'] for e in dataflow}) != len(dataflow):
        raise ValueError('Duplicated native logical lane ID')
    return {
        'schema': 'opentallas.diecomp.kv_r5f_migration_seed.v1',
        'status': 'frozen source evidence; replacement and physical assembly unqualified',
        'source': {
            'plan': str(plan_path), 'plan_sha256': plan_sha,
            'tree_seal': (src / '.src-manifest.sha256').read_text().split()[0],
            'native_topology_sha256': digest(topology_path), 'native_context_sha256': topology['context_sha256'],
            'bound_rtl': topology['files'],
            'bind_lane_asbuilt_sha256': digest(lane_path), 'bind_latency_sha256': digest(latency_path),
            'bus_groups_sha256': digest(groups_path), 'type_sha256': canonical_digest(part_type),
        },
        'input': freeze,
        'existing_geometry_hints': {
            'instances': [parts[name] for name in representatives],
            'type_outline_um': part_type['outline_um'], 'core_instances': instance_placement,
            'physical_feedthrough_slots': slots,
            'ft_payload_bit_cycles': sum(s['width'] * s['stations'] for s in slots),
            'internal_station_bundles': part_type['internal_stations'],
            'relay_sites': len(part_type['relay_sites']),
        },
        'boundary_evidence': route_evidence,
        'bound_reconvergence_groups': selected_groups,
        'views_selected_by_r5f_plan': view_by_input,
        'replacement_design': {
            'type': 'kv3_hgcol',
            'status': 'provisional proposal',
            'basis': 'FABLE-REVIEW-KV REDESIGN and REDESIGN-2',
            'proposed_tiles_per_hgi': 4,
            'proposed_signed_head_eighth_cores_per_tile': 4,
            'proposed_landing_strips_per_hgi': 2,
            'source_generator': None,
        },
        'qualification_pending': [
            'Resolve selected view hashes against current signed archive records, including FF liberty and canonical ODB.',
            'Extract same-type intra-core and core-to-core bound word/SCC graph before modifying any cycle.',
            'kv3_hgcol provisional four-eighth transport tile needs an implementation generator and both-corner seam evidence.',
            'Measure replacement fixed-latency and complete word bit mutations before claiming functional equivalence.',
            'Carried E6 kit evidence is distinct from this R5f bind seed.',
        ],
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Extract exact frozen KV R5f HGI migration inputs from adopted plan and bind')
    parser.add_argument('source', type=Path)
    parser.add_argument('bind', type=Path)
    args = parser.parse_args()
    print(json.dumps(extract(args.source, args.bind), indent=2, sort_keys=True))
