#!/usr/bin/env python3
"""Anchor-based edit of kv_static_programme.py (argv[1]): per-group PC group-bus depth. Works on main+8ba and on the image overlay."""
import sys, re
from pathlib import Path
p = Path(sys.argv[1]); s = p.read_text()

NEW = '''GROUP_SOURCES = frozenset(f'o_pc{q}' for q in range(4))
GROUP_PORTS = ('i_grp', 'i_grp_c', 'i_grp_f')


def plan_pc_group_depths(plan_path=None):
    """Return the group-bus relay depth of every deployed PC type.

    A type may declare its matched extra stage at the four SLG outputs or at
    the receiving logical or split PCC/PCF ports. An undeclared group has no
    extra stage. A plan with no physical instances, such as a unit-test plan,
    uses the supplied type records.
    """
    path = plan_path or os.environ.get('OT_KV_PLAN_JSON')
    if not path:
        return {}
    plan = json.loads(Path(path).read_text())
    types = plan.get('partition_types') or {}
    placed = plan.get('partitions')
    names = types if placed is None else {part['type'] for part in placed}
    result = {}
    for tn in sorted(n for n in names if n.startswith('kv3_pc')):
        if tn not in types:
            raise ValueError(f'{tn}: deployed PC type is missing its plan record')
        rows = types[tn].get('relay_depth') or []
        sources = [r for r in rows if r.get('inst') in ('slg', 'u_slg')
                   and r.get('side', 'source') == 'source' and r.get('port') in GROUP_SOURCES]
        sinks = [r for r in rows if r.get('side') == 'sink' and r.get('port') in GROUP_PORTS]
        if sources and (sinks or len(sources) != len(GROUP_SOURCES)
                        or {r['port'] for r in sources} != GROUP_SOURCES):
            raise ValueError(f'{tn}: expected exactly one source relay_depth row for each slg.o_pc bus')
        depths = [r['D'] for r in sources or sinks]
        if any(type(d) is not int or not 0 <= d <= 8 for d in depths):
            raise ValueError(f'{tn}: group-bus relay_depth D must be an integer 0..8')
        distinct = set(depths)
        if len(distinct) > 1:
            raise ValueError(f'{tn}: group-bus relay_depth rows carry different D {sorted(distinct)}')
        result[tn] = distinct.pop() if distinct else 0
    return result


PC_GROUP_NAME = re.compile(r'^pc_((?:WS|WN|ES|EN)_[0-7])$')


def plan_pc_group_pads(plan_path=None):
    """KV-BOOT-R5F 12-03: per calendar group (WS_0 .. EN_7), how many edges this group's controller programmes must start
    LATER so that every PC sees its commands at the absolute edge of a compile of its OWN depth: pad = max depth - depth.
    The one global controller go is early enough for the deepest group; a shallower group waits in its ROM programme.
    Returns only non-zero pads.  A uniform-depth plan (or no plan) returns {} (unchanged image)."""
    path = plan_path or os.environ.get('OT_KV_PLAN_JSON')
    by_type = plan_pc_group_depths(path)
    if len(set(by_type.values())) <= 1:
        return {}
    placed = json.loads(Path(path).read_text()).get('partitions')
    if placed is None:
        raise ValueError('mixed group-bus depths need placed PC instances to assign them to calendar groups')
    depth = {}
    for part in placed:
        if not part['type'].startswith('kv3_pc'):
            continue
        m = PC_GROUP_NAME.match(part.get('name', ''))
        if not m or m.group(1) in depth:
            raise ValueError(f'PC instance {part.get("name")!r}: expected one pc_<stack>_<group> instance per calendar group')
        depth[m.group(1)] = by_type[part['type']]
    if len(depth) != 32:
        raise ValueError(f'mixed group-bus depths need all 32 calendar groups, plan places {len(depth)}')
    top = max(depth.values())
    return {g: top - d for g, d in sorted(depth.items()) if d != top}


def plan_pc_group_extra(plan_path=None):
    """The group-bus depth the shared timing (global go, H0) is compiled at: the DEEPEST deployed group; shallower groups
    are padded in their own controller programmes (plan_pc_group_pads)."""
    return max(plan_pc_group_depths(plan_path).values(), default=0)


'''
a = s.find('GROUP_SOURCES = ')
if a < 0:
    a = s.find("GROUP_PORTS = (")
if a >= 0:
    b = s.index('def cal_pin_edges(pr):', a)
    s = s[:a] + NEW + s[b:]
else:                                   # image overlay: no group support yet
    b = s.index('def profile(kind, ages=None):')
    s = s[:b] + NEW + '''def cal_pin_edges(pr):
    """HBM calendar event pin edge age: CAL_PIN_EDGES + the plan's extra group-bus stages (profile 'die')"""
    return pr.get('cal_pin_edges', CAL_PIN_EDGES)


''' + s[b:]

def sub(old, new, count):
    global s
    if s.count(old) != count:
        raise SystemExit(f'anchor {old!r}: {s.count(old)} != {count}')
    s = s.replace(old, new)

if '\nimport re\n' not in s:
    sub('\nimport os\n', '\nimport os\nimport re\n', 1)
if 'cal_pin_edges=CAL_PIN_EDGES + plan_pc_group_extra()' in s:
    sub('cal_pin_edges=CAL_PIN_EDGES + plan_pc_group_extra()',
        'cal_pin_edges=CAL_PIN_EDGES + plan_pc_group_extra(), pc_group_pads=plan_pc_group_pads()', 1)
else:
    sub('landing_uncertainty=1 + plan_pc_landing_extra(),',
        'landing_uncertainty=1 + plan_pc_landing_extra(), cal_pin_edges=CAL_PIN_EDGES + plan_pc_group_extra(), pc_group_pads=plan_pc_group_pads(),', 1)
    sub('crossing_core(e_k + CAL_PIN_EDGES, pr)', 'crossing_core(e_k + cal_pin_edges(pr), pr)', 1)
    sub('h0_k = e_k + CAL_PIN_EDGES + ', 'h0_k = e_k + cal_pin_edges(pr) + ', 1)
    sub('h0_v = e_k + CAL_PIN_EDGES + ', 'h0_v = e_k + cal_pin_edges(pr) + ', 1)
sub('''    ctrl = {}
    for s in range(4):''', '''    ctrl = {}
    pads = pr.get('pc_group_pads') or {}
    pc_pad = {SKC.physical_pc(s, g, q): pads.get(f'{stn}_{g}', 0)
              for s, stn in enumerate(STACKS) for g in range(8) for q in range(4)}
    if set(pads) - {f'{stn}_{g}' for stn in STACKS for g in range(8)}:
        raise ValueError(f'PC group pads name unknown calendar groups {sorted(pads)}')
    for s in range(4):''', 1)
sub("kr = runs_from_edges(pl['k']['issue'], e_k - pl['k']['issue'][0], 1)",
    "kr = runs_from_edges(pl['k']['issue'], e_k + pc_pad[pc] - pl['k']['issue'][0], 1)", 1)
sub("vr = runs_from_edges(pl['v']['issue'], e_v - pl['v']['issue'][0], 1)",
    "vr = runs_from_edges(pl['v']['issue'], e_v + pc_pad[pc] - pl['v']['issue'][0], 1)", 1)
sub("want = {k0 + (e - pl['k']['issue'][0]) for e in pl['k']['issue']}", "want = {k0 + (e - pl['k']['issue'][0]) for e in pl['k']['issue']}", 1)
sub("ctrl[pc] = dict(runs=len(runs), k_first=k0, v_first=v0, words=lo + hi)",
    "ctrl[pc] = dict(runs=len(runs), k_first=k0, v_first=v0, pad=pc_pad[pc], words=lo + hi)", 1)
p.write_text(s)
print('patched', p)
