"""KV-LD-BOUND: landing LD of the KV boot image from the bound RTL (pc_group_depth.py -> kv_static_programme.py)."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kv_static_programme as P  # noqa: E402
import pc_group_depth as D  # noqa: E402

# the 24 types as routed on 2026-12-25 (go / back per core, counted in the bound RTL of each counted database)
ROUTED = json.loads((HERE / 'pc_group_depth_routed_1225.json').read_text())['types']


def src(tmp_path, ldx=None, grp='qkd_g', edit=None):
    """asbuilt_sources.json of a small bind: wrapper -> group module -> landing calendar"""
    p = '' if ldx is None else f', .LDX({ldx})'
    t = (f'module qkd_kvs_grp_r2c (input wire ck);\n  qkd_kvs_grp u_core (.ck(ck));\nendmodule\n'
         f'module qkd_kvs_grp (input wire ck);\n  qkd_kv_landing_cal #(.SAME_CLOCK(1), .MUT(0){p}) u_lcal (.ck(ck));\nendmodule\n')
    if edit:
        assert t.count(edit[0]) == 1, edit
        t = t.replace(*edit)
    f = tmp_path / 'grp.sv'
    f.write_text(t)
    j = tmp_path / 'asbuilt_sources.json'
    j.write_text(json.dumps(dict(full=[], lib=[str(f)], sha256={str(f): hashlib.sha256(f.read_bytes()).hexdigest()})))
    return str(j)


def sv(go=(3, 3, 3, 3), back=(3, 3, 3, 3), edit=None, pcf='qkd_kvs_pcf'):
    t = 'module kv3_pc_x (input wire clk);\n'
    slg, body = [], ''
    for q in range(4):
        t += f'wire [3:0] op{q}_slg; wire [3:0] ip{q}_slg; wire [1:0] oc{q}_grp; wire [1:0] of{q}_grp;\n'
        slg += [f'.o_pc{q}(op{q}_slg)', f'.i_pc{q}(ip{q}_slg)']
        t += f'wire [3:0] ig{q}_grp; wire [3:0] og{q}_grp;\n'
        body += (f'ot_dp_dly #(.W(4), .D({go[q]})) u_g{q} (.clk(clk), .d(op{q}_slg), .q(ig{q}_grp));\n' if go[q] else f'assign ig{q}_grp = op{q}_slg;\n')
        body += f'assign og{q}_grp = {{of{q}_grp, oc{q}_grp}};\n'
        body += (f'ot_dp_dly #(.W(4), .D({back[q]})) u_b{q} (.clk(clk), .d(og{q}_grp), .q(ip{q}_slg));\n' if back[q] else f'assign ip{q}_slg = og{q}_grp;\n')
        body += f'qkd_c kvpc{q} (.i_grp_c(ig{q}_grp[1:0]), .o_grp_c(oc{q}_grp));\n{pcf} kvpc{q}_f (.i_grp_f(ig{q}_grp[3:2]), .o_grp_f(of{q}_grp));\n'
    t += f'qkd_kvs_grp_r2c slg ({", ".join(slg)});\n' + body + 'endmodule\n'
    if edit:
        assert t.count(edit[0]) == 1, edit
        t = t.replace(*edit)
    return t


def rd(tmp_path, ldx=None, **k):
    f = tmp_path / 'x_part.sv'
    f.write_text(sv(**k))
    return D.read(str(f), D.bind_modules(src(tmp_path, ldx)))


def placed(types):
    n = sorted(types)
    return [dict(name=f'pc_{s}_{g}', type=n[(8 * i + g) % len(n)]) for i, s in enumerate(P.STACKS) for g in range(8)]


def setup(tmp_path, monkeypatch, types, table=None, rows=None, parts=None, **over):
    plan = tmp_path / 'plan.json'
    plan.write_text(json.dumps(dict(partition_types={t: dict(relay_depth=rows or []) for t in types}, partitions=parts or placed(types))))
    tab = tmp_path / 'tab.json'
    tab.write_text(json.dumps(dict(dict(schema='opentallas.kv_pc_group_depth.v1', types=types if table is None else table,
                                        plan_sha256=hashlib.sha256(plan.read_bytes()).hexdigest()), **over)))
    monkeypatch.setenv('OT_KV_PLAN_JSON', str(plan))
    monkeypatch.setenv('OT_KV_PC_GROUP_DEPTHS', str(tab))
    return str(plan)


def ty(go, back, ld_max=8, core=4):
    return dict(core_edges=core, go=[go] * 4 if isinstance(go, int) else go, back=[back] * 4 if isinstance(back, int) else back, ld_max=ld_max)


# ---------------------------------------------------------------- reader
def test_reader_counts_both_directions(tmp_path):
    r = rd(tmp_path, go=(9, 5, 2, 0), back=(1, 6, 2, 3))
    assert r['errors'] == [] and r['go'] == [9, 5, 2, 0] and r['back'] == [1, 6, 2, 3] and r['sum'] == [10, 11, 4, 3]
    assert r['equal'] == dict(go=False, back=False, sum=False) and r['ld_max'] == 8


@pytest.mark.parametrize('ldx,want', [(None, 8), (0, 8), (1, 16)])
def test_reader_ld_range(tmp_path, ldx, want):
    assert rd(tmp_path, ldx=ldx)['ld_max'] == want


@pytest.mark.parametrize('edit', [
    ("assign og1_grp = {of1_grp, oc1_grp};", "assign og1_grp = {of1_grp, 1'b0, oc1_grp[0]};"),                 # constant bit
    ("ot_dp_dly #(.W(4), .D(3)) u_g2 (", "unknown_cell #(.W(4), .D(3)) u_g2 ("),                               # untraceable cell
    ("ot_dp_dly #(.W(4), .D(3)) u_g0 (.clk(clk), .d(op0_slg), .q(ig0_grp));",                                  # one bit shallower
     "ot_dp_dly #(.W(3), .D(3)) u_g0 (.clk(clk), .d(op0_slg[3:1]), .q(ig0_grp[3:1]));\n"
     "ot_dp_dly #(.W(1), .D(2)) u_g0b (.clk(clk), .d(op0_slg[0]), .q(ig0_grp[0]));"),
    ("qkd_kvs_pcf kvpc3_f (", "qkd_kvs_pcf other_f ("),                                                             # missing half
])
def test_reader_never_returns_a_guess(tmp_path, edit):
    r = rd(tmp_path, edit=edit)
    assert r['errors'] and 'sum' not in r


def test_table_cli(tmp_path):
    (tmp_path / 'a.sv').write_text(sv())
    plan = tmp_path / 'p.json'
    plan.write_text(json.dumps(dict(partitions=[dict(name='pc_WS_0', type='kv3_pc_a'), dict(name='hg', type='kv3_hg')])))

    def go(*rtl):
        a = [x for r in rtl for x in ('--rtl', r)]
        return subprocess.run([sys.executable, str(HERE / 'pc_group_depth.py'), 'table', '--plan', str(plan), '--out', str(tmp_path / 'o.json'), '--sources', src(tmp_path, 1), *a],
                              capture_output=True, text=True)
    r = go(f'kv3_pc_a={tmp_path}/a.sv')
    assert r.returncode == 0, r.stdout + r.stderr
    assert json.loads((tmp_path / 'o.json').read_text())['types']['kv3_pc_a'] == dict(
        go=[3] * 4, back=[3] * 4, core_edges=4, ld_max=16, rtl_sha256=hashlib.sha256((tmp_path / 'a.sv').read_bytes()).hexdigest())
    (tmp_path / 'o.json').unlink()
    assert go(f'kv3_pc_b={tmp_path}/a.sv').returncode == 1 and not (tmp_path / 'o.json').exists()
    (tmp_path / 'bad.sv').write_text(sv(edit=("qkd_kvs_pcf kvpc3_f (", "qkd_kvs_pcf other_f (")))
    r = go(f'kv3_pc_a={tmp_path}/bad.sv')
    assert r.returncode == 1 and 'ERROR kv3_pc_a' in r.stdout and not r.stderr and not (tmp_path / 'o.json').exists()


def test_core_edges_by_bound_module(tmp_path, monkeypatch):
    assert rd(tmp_path)['core_edges'] == 4 and rd(tmp_path, pcf='qkd_kvs_pcf_h_head_p')['core_edges'] == 4
    assert 'qkd_other_pcf' in rd(tmp_path, pcf='qkd_other_pcf')['errors'][0]                 # no source of that core
    f = tmp_path / 'u.sv'
    f.write_text(sv().replace(' kvpc', ' u_kvpc'))                                          # instance names of a real bind
    assert D.core_edges(str(f)) == 4
    f.write_text(sv().replace('qkd_kvs_pcf kvpc3_f', 'qkd_kvs_pcf other_f'))
    with pytest.raises(ValueError, match='four cores'):
        D.core_edges(str(f))
    f.write_text(sv().replace('qkd_kvs_pcf kvpc0_f', 'qkd_kvs_pcf_h_head_p kvpc0_f'))
    assert D.core_edges(str(f)) == 4
    monkeypatch.setattr(D, 'module_edges', lambda m: 3 if m.endswith('_p') else 4)
    with pytest.raises(ValueError, match='different return edges'):
        D.core_edges(str(f))


@pytest.mark.parametrize('name,old,new,want', [
    ('qkd_kvs_pcf', "ig_d2, 71'd0", "ig_d1, 71'd0", 3), ('qkd_kvs_pcf', 'ig_d2 <= ig_d1;', 'ig_d2 <= ig_d1 & x;', 'no plain'),
    ('qkd_kvs_pcf', 'expected_put = i_grp[94]', 'expected_put = i_grp[93]', 'known form'),
    (D.SLOTS, 'actual_valid<=slot;', 'actual_valid<=expected_put;', 3), (D.SLOTS, 'actual_valid<=slot;', '', 'no plain')])
def test_core_registers_are_counted(tmp_path, name, old, new, want):
    d = tmp_path / 'qkd_kvs_pcf'
    d.mkdir()
    for n in ('qkd_kvs_pcf', D.SLOTS):
        t = (D.CORE_RTL / 'qkd_kvs_pcf' / f'{n}.sv').read_text()
        if n == name:
            assert t.count(old) == 1
            t = t.replace(old, new)
        (d / f'{n}.sv').write_text(t)
    if isinstance(want, int):
        assert D.module_edges('qkd_kvs_pcf', tmp_path) == want
    else:
        with pytest.raises(ValueError, match=want):
            D.module_edges('qkd_kvs_pcf', tmp_path)


def test_reader_refuses_unknown_ldx(tmp_path):
    assert rd(tmp_path, ldx=2)['errors']


@pytest.mark.parametrize('edit,why', [
    (('  qkd_kv_landing_cal #(.SAME_CLOCK(1), .MUT(0)) u_lcal (.ck(ck));\n', ''), 'group modules below it'),
    (('  qkd_kvs_grp u_core', '  qkd_kvs_grp_x u_core'), 'no landing calendar below'),
    (('u_lcal (.ck(ck));\n', 'u_lcal (.ck(ck));\n  qkd_kv_landing_cal u_l2 (.ck(ck));\n'), '2 landing calendars')])
def test_calendar_must_be_found_once(tmp_path, edit, why):
    with pytest.raises(ValueError, match=why):
        D.ld_max('qkd_kvs_grp_r2c', D.bind_modules(src(tmp_path, edit=edit)))


def test_bind_sources_must_be_the_bound_ones(tmp_path):
    j = src(tmp_path, 1)
    d = json.loads(Path(j).read_text())
    Path(j).write_text(json.dumps(dict(d, lib=d['lib'] * 2)))
    with pytest.raises(ValueError, match='defined twice'):
        D.bind_modules(j)
    Path(j).write_text(json.dumps(d))
    (tmp_path / 'grp.sv').write_text((tmp_path / 'grp.sv').read_text().replace('LDX(1)', 'LDX(0)'))
    with pytest.raises(ValueError, match='changed since'):
        D.bind_modules(j)


# ---------------------------------------------------------------- compiler rule
def test_ld_is_core_plus_go_plus_back(tmp_path, monkeypatch):
    plan = setup(tmp_path, monkeypatch, dict(kv3_pc_a=ty(3, 3, 16), kv3_pc_b=ty(1, 2)))
    ld = P.plan_pc_group_ld(plan)
    assert len(ld) == 32 and set(ld.values()) == {10, 7}
    # the calendar go is delayed by the bound go depth, the shallower groups are padded
    assert P.plan_pc_group_extra(plan) == 3 and set(P.plan_pc_group_pads(plan).values()) == {2}


def test_ld_reaches_landing_word_3(tmp_path, monkeypatch):
    """the counted LD is what the boot image carries: landing word 3 = LD << 4 | RC of every one of the 32 groups"""
    try:
        ages = json.loads((P.ROOT / P.AGES).read_text())
    except FileNotFoundError as e:
        pytest.skip(f'compile inputs not checked out: {e}')
    setup(tmp_path, monkeypatch, dict(kv3_pc_a=ty(3, 3, 16), kv3_pc_b=ty(2, 1)))
    want = P.plan_pc_group_ld()
    assert set(want.values()) == {10, 7}
    pr = P.profile('die', ages)
    group = P.compile_all(pr, 0x0b0b, None)['groups']
    assert {g: v['landing_words'][3] for g, v in group.items()} == {g: (ld << 4) | pr['rc'] for g, ld in want.items()}


def test_declared_rows_do_not_set_the_depth(tmp_path, monkeypatch):
    rows = [dict(inst=f'kvpc{q}', port='i_grp', side='sink', D=2) for q in range(4)]
    plan = setup(tmp_path, monkeypatch, dict(kv3_pc_a=ty(3, 3, 16)), rows=rows)
    assert P.plan_pc_group_depths(plan) == dict(kv3_pc_a=3) and set(P.plan_pc_group_ld(plan).values()) == {10}


@pytest.mark.parametrize('bad,why', [
    (ty([3, 3, 3, 2], 3), 'different bound go'), (ty(3, [1, 2, 1, 2]), 'different bound back'),
    (ty([1, 2, 0, 3], [2, 1, 3, 0]), 'different bound go'),            # equal sum, unequal go
    (ty(3, 2), 'over the calendar range 8'), (ty(7, 6, 16), 'over the calendar range 16'),
    (ty(3, 3, 12), 'LD range'), (ty(1, 1, 8, None), 'no return edge count'), (dict(go=[1, 1, 1], back=[1] * 4, ld_max=8, core_edges=4), 'four integers'),
])
def test_refused(tmp_path, monkeypatch, bad, why):
    plan = setup(tmp_path, monkeypatch, dict(kv3_pc_a=bad))
    with pytest.raises(ValueError, match=why):
        P.plan_pc_group_ld(plan)


def test_wide_field_only_with_ldx(tmp_path, monkeypatch):
    assert set(P.plan_pc_group_ld(setup(tmp_path, monkeypatch, dict(kv3_pc_a=ty(6, 6, 16)))).values()) == {16}


def test_missing_table_or_type_stops(tmp_path, monkeypatch):
    plan = setup(tmp_path, monkeypatch, dict(kv3_pc_a=ty(2, 2)), table={})
    with pytest.raises(ValueError, match='no bound RTL depth'):
        P.plan_pc_group_ld(plan)
    monkeypatch.delenv('OT_KV_PC_GROUP_DEPTHS')
    for f in (P.plan_pc_group_ld, P.plan_pc_group_extra, P.plan_pc_group_pads):
        with pytest.raises(ValueError, match='is not set'):
            f(plan)


@pytest.mark.parametrize('over,why', [(dict(schema='other'), 'not a kv_pc_group_depth table'), (dict(plan_sha256='0' * 64), 'made for plan'),
                                      (dict(plan_sha256=None), 'made for plan')])
def test_foreign_table_stops(tmp_path, monkeypatch, over, why):
    plan = setup(tmp_path, monkeypatch, dict(kv3_pc_a=ty(2, 2)), **over)
    with pytest.raises(ValueError, match=why):
        P.plan_pc_group_ld(plan)


def test_every_calendar_group_exactly_once(tmp_path, monkeypatch):
    t = dict(kv3_pc_a=ty(2, 2))
    p = placed(t)
    for parts, why in ((p[:-1], 'all 32'), (p + [p[0]], 'expected one'), (p[:-1] + [dict(p[-1], name='pc_XX_9')], 'expected one')):
        with pytest.raises(ValueError, match=why):
            P.plan_pc_group_ld(setup(tmp_path, monkeypatch, t, parts=parts))


def test_red_control_all_24_routed_types(tmp_path, monkeypatch):
    assert len(ROUTED) == 24
    for t, r in ROUTED.items():
        with pytest.raises(ValueError, match='different bound'):
            P.plan_pc_group_ld(setup(tmp_path, monkeypatch, {t: r}))
