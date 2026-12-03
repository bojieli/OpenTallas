"""S81-CALVIEW: frame_station_depth_check -- one passing fixture, failing mutants (view / calendar / RTL / missing), controls on
the committed views, and the plan_gate_pre wiring."""
import json
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / 'tools/die_plan'))
import frame_station_depth_check as C  # noqa: E402
import station_depth as SD  # noqa: E402

M = 'ot_s81_sstn_base566'
TYPE = 'col_h9_r0_p4__t1__fixture'


def make_tree(tmp, depth=2, cal=2, rtl_mut=False):
    t = tmp / 'tree'
    for f in set(SD.RTL_FILES):
        (t / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / f, t / f)
    if rtl_mut:
        f = t / C.MASTER_RTL[M][0]
        f.write_text('`define OT_SSTN_BASE_DATA_1FLOP_MUT\n' + f.read_text())
    v = t / 'views' / M
    v.mkdir(parents=True)
    lib = v / (M + '_tt.lib')
    lib.write_text('library (fixture) { }\n')
    (v / C.SIDECAR).write_text(json.dumps(dict(
        schema=C.SIDECAR_SCHEMA, module=M, depth=dict(xa=depth, xb=depth, cc=depth), flops=1141, netlist_sha256='ab' * 32,
        view_lib_sha256={lib.name: C.sha(lib)})))
    s = t / C.SCHEDULE.format(frame='col_h9')
    s.parent.mkdir(parents=True)
    s.write_text(json.dumps(dict(station_depth={M: dict(xa=cal, xb=cal, cc=cal)})))
    plan = dict(partition_types={TYPE: dict(hard_cores=[dict(inst='u_r0.u_t0', module=M, lib='views/%s/%s' % (M, lib.name))])})
    (t / 'plan.json').write_text(json.dumps(plan))
    kit = t / 'col_h9_l4_lp_plan_kit.sv'
    kit.write_text('module x;\n  %s u_t0\n    (.ck(c));\n  // %s u_gone (.ck(c));\nendmodule\n' % (M, M))
    return t, plan, kit


def run(t, kit=None, capsys=None):
    argv = ['check', '--tree', str(t), '--plan', str(t / 'plan.json')]
    argv += ['--kit-sv', str(kit)] if kit else ['--plan-only']
    rc = C.main(argv)
    return rc, capsys.readouterr().out


def test_pass_fixture(tmp_path, capsys):
    t, _, kit = make_tree(tmp_path)
    rc, out = run(t, kit, capsys)
    assert rc == 0, out
    assert 'STNVIEWDEPTH PASS' in out and "{'OK': 3}" in out and 'u_gone' not in out


@pytest.mark.parametrize('kw', [dict(depth=1), dict(cal=1), dict(rtl_mut=True), dict(depth=3)])
def test_wrong_depth_is_detected(tmp_path, capsys, kw):
    t, _, kit = make_tree(tmp_path, **kw)
    rc, out = run(t, kit, capsys)
    assert rc == 1 and 'MISMATCH' in out and 'STNVIEWDEPTH FAIL' in out, out


def test_live_calendar_override_is_detected(tmp_path, capsys, monkeypatch):
    t, _, kit = make_tree(tmp_path)
    monkeypatch.setenv('OT_S81_STATION_DEPTH_OVERRIDE', json.dumps({M: 1}))
    rc, out = run(t, kit, capsys)
    assert rc == 1 and '2/1' in out, out


@pytest.mark.parametrize('what', ['view', 'sidecar', 'sidecar_stale', 'schedule', 'rtl', 'kit', 'yosys'])
def test_missing_never_passes(tmp_path, capsys, monkeypatch, what):
    t, _, kit = make_tree(tmp_path)
    v = t / 'views' / M
    if what == 'view':
        shutil.rmtree(v)
    elif what == 'sidecar':
        (v / C.SIDECAR).unlink()
    elif what == 'sidecar_stale':
        (v / (M + '_tt.lib')).write_text('library (other) { }\n')
    elif what == 'schedule':
        (t / C.SCHEDULE.format(frame='col_h9')).unlink()
    elif what == 'rtl':
        (t / C.MASTER_RTL[M][0]).unlink()
    elif what == 'kit':
        kit.unlink()
    else:
        def none():
            raise C.Missing('no yosys')
        monkeypatch.setattr(C, 'find_yosys', none)
    rc, out = run(t, kit, capsys)
    assert rc == 1 and ('MISSING' in out or 'UNCHECKED' in out) and 'STNVIEWDEPTH PASS' not in out, out


def test_empty_scope_is_not_a_pass(tmp_path, capsys):
    t, _, _ = make_tree(tmp_path)
    assert C.main(['check', '--tree', str(t), '--plan', str(t / 'plan.json'), '--types', 'nothing*']) == 1


def netlist(tmp, stages):
    body, prev = [], 'i'
    for k in range(stages):
        body += [' DFFHQNx1_ASAP7_75t_R \\r%d$_DFF_P_ (.CLK(ck), .D(%s), .QN(q%d));' % (k, prev, k),
                 ' INVx1_ASAP7_75t_R u%d (.A(q%d), .Y(n%d));' % (k, k, k)]
        prev = 'n%d' % k
    p = tmp / ('n%d.v' % stages)
    p.write_text('module dsfd_rstg (ck, i, o);\n input ck;\n input i;\n output o;\n' + '\n'.join(body) +
                 '\n BUFx2_ASAP7_75t_R b (.A(%s), .Y(o));\nendmodule\n' % prev)
    return p


@pytest.mark.parametrize('stages', [1, 2])
def test_netlist_trace(tmp_path, stages):
    assert C.netlist_depths(netlist(tmp_path, stages), 'dsfd_rstg') == ({'o': stages}, stages)


def test_rtl_depth_matches_calendar_for_every_station():
    for m, ports in C.PORTS.items():
        dep, flops = C.rtl_depths(ROOT, m)
        assert dep == {p: SD.step(m, p)[1] for p in ports} and flops > 0
        assert all(SD.step(m, p)[0] == i for p, i in ports.items())


def committed(path):
    if not (ROOT / path).is_file():
        pytest.skip('not in this sparse checkout: ' + path)
    return path


def test_control_restub_view_is_one_flop():
    lib = committed('physical/s81_die_views/frame_restub_1019/%s/%s_tt.lib' % (M, M))
    committed('physical/ref_tile/s81_sstn_base566/views/%s/%s_tt.lib' % (M, M))      # the directory its SOURCE.txt names
    rows = C.Evaluator(ROOT).rows('col_h9', 'u_t0', M, lib)
    assert [(r['view'], r['rtl'], r['calendar_schedule'], r['calendar_live'], r['status']) for r in rows] == \
        [(1, 2, 2, 2, 'MISMATCH')] * 3


@pytest.mark.parametrize('master,lib', [
    (M, 'physical/die_plan/s81/cores/views/e1_ot_s81_sstn_base566_1029/ot_s81_sstn_base566_tt.lib'),
    ('ot_s81_sstn_payload536', 'physical/die_plan/s81/cores/views/ot_s81_sstn_payload536/ot_s81_sstn_payload536_tt.lib'),
    (M, 'physical/die_plan/s81/cores/views/ot_s81_sstn_base566/ot_s81_sstn_base566_tt.lib'),
    ('dsfd_rstg', 'physical/die_plan/s81/cores/views/dsfd_rstg/dsfd_rstg_tt.lib')])
def test_control_two_flop_views_agree(master, lib):
    rows = C.Evaluator(ROOT).rows('col_h9', 'u_t0', master, committed(lib))
    assert {r['status'] for r in rows} == {'OK'}, rows


def test_plan_gate_wiring(tmp_path):
    import gate_policy as GP
    import plan_gate_pre as G
    assert 'STNVIEWDEPTH' in G.CLASSES and GP.token_class('STNVIEWDEPTH') is None and 'STNVIEWDEPTH' not in GP.SKIP_IN_BLOCK
    assert GP.token_class('STNVIEWDEPTH-UNCHECKED') is None
    t, plan, _ = make_tree(tmp_path, depth=1)
    out = G.stnviewdepth_findings(str(t), str(t / 'plan.json'))
    fails = [x for x in out if x.startswith('FAIL ')]
    assert len(fails) == 1 and fails[0].startswith('FAIL STNVIEWDEPTH %s: MISMATCH' % TYPE), out
    # a plan without a column-frame station gives no line
    (t / 'other.json').write_text(json.dumps(dict(partition_types=dict(hd_x=dict(hard_cores=[dict(module=M, lib='x')])))))
    assert G.stnviewdepth_findings(str(t), str(t / 'other.json')) == []
    # PRE-DIFF: an inherited line still blocks when the row touches that type, not otherwise
    touched = json.loads(json.dumps(plan))
    touched['partition_types'][TYPE]['note'] = 'moved'
    assert C.touched_inherited(fails, touched, plan) == fails
    assert C.touched_inherited(fails, plan, plan) == []
