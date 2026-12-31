#!/usr/bin/env python3
"""KV-BOOT-R5F golden check of a mixed-depth PC group calendar.

Golden: every calendar group of the mixed compile must put the same ABSOLUTE edges on its own PC pins and ring as a
compile in which ALL groups have that group's depth (the uniform compiler that is already tested).  Three compiles of
one build environment: the plan as bound (mixed), the plan with no group stage anywhere, the plan with the stage on
every PC type.  For each stage root and each group g of depth d:
  controller RD   ctrl_go + k_first/v_first + d        (cal go rides the group bus)
  ring puts       kgo + H0_front, kgo + H0_landing, vgo + H0_front, vgo + H0_landing
and the controller programme is otherwise identical (v_first - k_first, run count), all other landing words equal.
KV-LD-BOUND 12-25: this check compares the DECLARED calendar shift (go side) only.  Its uniform compiles use edited copies of the plan, for
which no bound-RTL depth table can exist, so it sets OT_KV_PC_GROUP_DEPTHS=legacy-declared itself and the landing LD in its images is
the declared one.  The bound LD is proven by test_pc_group_depth.py, not here.
Usage (cwd = build root, build environment exported):
  check_pc_group_mixed.py --root ROOT --plan PLAN --work DIR [--mutate no-pad] -- <kv_boot_v36.py compile args without --out>
"""
import argparse
import copy
import json
import os
import sys
from pathlib import Path


def variant(plan, depth):
    p = copy.deepcopy(plan)
    for name, t in p['partition_types'].items():
        if not name.startswith('kv3_pc'):
            continue
        rows = [r for r in t.get('relay_depth') or [] if not (r.get('inst') in ('slg', 'u_slg') and str(r.get('port', '')).startswith('o_pc'))
                and r.get('port') not in ('i_grp', 'i_grp_c', 'i_grp_f')]
        if depth:
            rows += [dict(inst='slg', port=f'o_pc{q}', D=depth) for q in range(4)]
        t['relay_depth'] = rows
    return p


def main():
    argv = sys.argv[1:]
    cut = argv.index('--')
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--plan', required=True)
    ap.add_argument('--work', required=True)
    ap.add_argument('--mutate', choices=['no-pad'])
    a = ap.parse_args(argv[:cut])
    root, work = Path(a.root).resolve(), Path(a.work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    sys.path[:0] = [str(root), str(root / 'tools/qwen_kv_die'), str(root / 'tools'), str(root / 'physical/die_plan/qwen_kvsys/boot_v36')]
    import kv_boot_v36 as T
    from tools.qwen_kv_die import kv_static_programme as P
    os.environ['OT_KV_PC_GROUP_DEPTHS'] = P.LEGACY_DEPTHS   # also over a caller's table: it belongs to the unedited plan only
    print('check_pc_group_mixed: OT_KV_PC_GROUP_DEPTHS=legacy-declared (declared depths; the bound landing LD is not checked here)', file=sys.stderr)
    got = {}
    real = P.compile_all

    def capture(*x, **k):
        got['r'] = real(*x, **k)
        return got['r']
    P.compile_all = capture
    plan = json.loads(Path(a.plan).read_text())
    depths = P.plan_pc_group_depths(a.plan)
    group_depth = {p['name'][3:]: depths[p['type']] for p in plan['partitions'] if p['type'].startswith('kv3_pc')}
    top, low = max(group_depth.values()), min(group_depth.values())

    def build(tag, path):
        os.environ['OT_KV_PLAN_JSON'] = str(path)
        sys.argv = ['kv_boot_v36.py', 'compile'] + argv[cut + 1:] + ['--out', str(work / tag)]
        try:
            T.main()
        except SystemExit as e:
            if e.code not in (0, None):
                raise
        return got.pop('r')

    uni = {}
    for d in sorted({low, top}):
        f = work / f'plan_d{d}.json'
        f.write_text(json.dumps(variant(plan, d)))
        uni[d] = build(f'uni{d}', f)
    if a.mutate == 'no-pad':
        P.plan_pc_group_pads = lambda *x, **k: {}
    mix = build('mixed', Path(a.plan).resolve())

    def roots(r):
        return [row['roots'] for row in r['layer']['rows']]
    fails, checked = [], 0
    for g, d in sorted(group_depth.items()):
        m, u = mix['groups'][g], uni[d]['groups'][g]
        for s, (rm, ru) in enumerate(zip(roots(mix), roots(uni[d]))):
            for pc in m['pcs']:
                cm, cu = mix['controller'][pc], uni[d]['controller'][pc]
                for key in ('k_first', 'v_first'):
                    am, au = rm['ctrl_go'] + cm[key] + d, ru['ctrl_go'] + cu[key] + d
                    checked += 1
                    if am != au:
                        fails.append((g, d, s + 1, pc, key, am - au))
            for go in ('kgo', 'vgo'):
                for h in ('H0_front', 'H0_landing'):
                    checked += 1
                    if rm[go] + m[h] != ru[go] + u[h]:
                        fails.append((g, d, s + 1, None, f'{go}+{h}', rm[go] + m[h] - ru[go] - u[h]))
        for pc in m['pcs']:
            cm, cu = mix['controller'][pc], uni[d]['controller'][pc]
            checked += 2
            if cm['v_first'] - cm['k_first'] != cu['v_first'] - cu['k_first'] or cm['runs'] != cu['runs']:
                fails.append((g, d, None, pc, 'programme shape', None))
        checked += 1
        strip = lambda w: [x for i, x in enumerate(w) if i != 2]      # word 2 = H0
        if strip(m['landing_words']) != strip(u['landing_words']) or strip(m['front_words']) != strip(u['front_words']):
            fails.append((g, d, None, None, 'group words', None))
    if mix['layer']['token_core_cycles'] != uni[top]['layer']['token_core_cycles']:
        fails.append(('token', top, None, None, 'token_core_cycles', None))
    rep = dict(verdict='FAIL' if fails else 'PASS', depth_source=P.LEGACY_DEPTHS, mutate=a.mutate, checked=checked, failures=len(fails), first=fails[:8],
               depth_by_group=group_depth, pads=mix['profile'].get('pc_group_pads'),
               token_core_cycles=mix['layer']['token_core_cycles'], kgo_event={'mixed': mix['leads']['kgo_event'], **{f'uniform{d}': r['leads']['kgo_event'] for d, r in uni.items()}},
               mu_frame={k: (mix.get('mu_frame') or {}).get(k) for k in ('F', 'H', 'T')},
               controller_words_changed_vs_uniform_top=sorted(pc for pc in mix['controller'] if mix['controller'][pc]['words'] != uni[top]['controller'][pc]['words']))
    print(json.dumps(rep, indent=1, default=str))
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
