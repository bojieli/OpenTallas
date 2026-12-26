"""lep ri RIP table: RTL selectors, plan types, kit mismatch and the per-beat trace check (LEPFLF traces)."""
import json
import sys
from pathlib import Path

import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import lep_rip as L

ROOT = Path(__file__).resolve().parents[3]
T = ROOT / 'results/token_pass/s81_lep_rip_1124'


def rd(n):
    return [int(x) for x in (T / f'rit_{n}.txt').read_text().split()]


def test_rtl_selectors():
    sel, default = L.selectors()
    assert sel['OT_S81SL_LEP_RIP1'] == 1 and sel['OT_S81SL_LEP_RIP3'] == 3 and default == 0


def test_type_rip():
    assert L.lep_ri_rip([]) == 0
    assert L.lep_ri_rip(['OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_WREP5']) == 0
    assert L.lep_ri_rip(['OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_RIP3', 'OT_S81SL_LEP_ROS3']) == 3
    assert L.lep_ri_rip(['OT_S81SL_LEP_RIP=2']) == 2


def test_c8_table():
    plan = json.loads((T / 'c8_lep_types.json').read_text())
    assert L.table(plan) == json.loads((T / 'c8_lep_rip.json').read_text())


def test_kit_must_match_plan():
    assert L.check_kit(['OT_S81SL_LEP_RIP3'], ['OT_S81SL_LEP_RIP3', 'OT_S81SL_LEP_CRP2']) == 3
    with pytest.raises(ValueError):
        L.check_kit([], ['OT_S81SL_LEP_RIP3'])


@pytest.mark.parametrize('name,defines,rip', [
    ('rip1', ['OT_S81SL_LEP_RIP1'], 1), ('rip3', ['OT_S81SL_LEP_RIP3'], 3),
    ('kit_mu_LP_t2', ['OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_WREP5', 'OT_S81SL_LEP_RIP3', 'OT_S81SL_LEP_ROS3'], 3),
    ('crp2_wrep5_ros3', ['OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_WREP5', 'OT_S81SL_LEP_ROS3'], 0)])
def test_measured_traces_match_table(name, defines, rip):
    assert L.check_trace(rd('rip0'), rd(name), defines) == rip


@pytest.mark.parametrize('name,wrong', [('rip3', ['OT_S81SL_LEP_RIP1']), ('rip1', []), ('kit_mu_LP_t2', ['OT_S81SL_LEP_CRP2']),
                                        ('crp2_wrep5_ros3', ['OT_S81SL_LEP_RIP3'])])
def test_wrong_rip_fails(name, wrong):
    with pytest.raises(ValueError):
        L.check_trace(rd('rip0'), rd(name), wrong)


def test_kit_config_defines_and_dash_d(tmp_path):
    mk = tmp_path / 'config.mk'
    mk.write_text('export DESIGN_NAME = x\nexport VERILOG_DEFINES = -DSYNTHESIS -DOT_S81SL_LEP_CRP2 -DOT_S81SL_LEP_RIP3\n')
    kd = L.kit_config_defines(mk)
    assert kd == ['SYNTHESIS', 'OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_RIP3']
    assert L.lep_ri_rip(['-DOT_S81SL_LEP_RIP1']) == 1
    with pytest.raises(ValueError):
        L.check_kit(['OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_RIP1'], kd)      # J8 lepw_mus_LP t2: kit RIP 3, plan RIP 1


def test_repo_root_env_selects_the_bound_tree(tmp_path):
    import importlib, os, subprocess
    r = tmp_path / 'rtl/dsrom_sys/s81_dv/slice'
    r.mkdir(parents=True)
    r.joinpath('ot_s81sl_slice_lep.sv').write_text(L.RTL.read_text())
    out = subprocess.run([sys.executable, '-I', '-c', 'import sys; sys.path.insert(0, sys.argv[1]); '
                          'from layer_prog import lep_rip; print(lep_rip.RTL)', str(Path(L.__file__).parents[1])],
                         env=dict(os.environ, OT_REPO_ROOT=str(tmp_path)), capture_output=True, text=True, check=True)
    assert out.stdout.strip() == str(r / 'ot_s81sl_slice_lep.sv')


def test_ros_selectors_from_the_rtl():
    sel, default = L.selectors(knob='ROS')
    assert sel == {'OT_S81SL_LEP_ROS2': 2, 'OT_S81SL_LEP_ROS3': 3} and default == 0
    assert L.lep_ro_ros(['OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_RIP3', 'OT_S81SL_LEP_ROS3']) == 3
    assert L.lep_ro_ros(['-DOT_S81SL_LEP_ROS2']) == 2 and L.lep_ro_ros(['OT_S81SL_LEP_RIP1']) == 0
    assert L.lep_ri_rip(['OT_S81SL_LEP_ROS3']) == 0                  # the knobs do not leak into each other


def test_rxq1_moves_every_receive_output_by_one_edge(tmp_path):
    sys.path.insert(0, str(ROOT / 'tools/die_plan'))
    import lane_asbuilt_latency as A
    assert A.LEP_RXQ_BUSES == L.RXQ_OUT_BUSES
    d = ['OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_RIP3', 'OT_S81SL_LEP_RXQ1']
    assert L.lep_ri_rip(d) == 3 and L.lep_rx_rxq(d) == 1 and L.lep_rx_rxq(d[:2]) == 0
    t = dict(verilog_defines=d)
    assert A.lep_ri_cycles(t, 'lepk_o0') == 4
    assert [A.lep_ri_cycles(t, b) for b in ('ctrl_o0', 'ca_o0', 'cb_o0', 'ql_o0', 'tp_o0')] == [1] * 5
    assert A.lep_ri_cycles(t, 'coll_o0') is None and A.lep_ri_cycles(t, 'flt_o0') is None          # transmit side unchanged
    old = dict(verilog_defines=d[:2])
    assert A.lep_ri_cycles(old, 'lepk_o0') == 3 and A.lep_ri_cycles(old, 'ctrl_o0') is None        # without RXQ1: as before
    with pytest.raises(ValueError):
        L.lep_rx_rxq(['OT_S81SL_LEP_RXQ2'])
    old_rtl = tmp_path / 'lep.sv'
    old_rtl.write_text(L.RTL.read_text().replace('OT_S81SL_LEP_RXQ1', 'X'))
    with pytest.raises(ValueError):                                                                # define set, RTL ignores it
        L.lep_rx_rxq(d, old_rtl)


def test_txp_moves_the_link_lanes_only():
    sys.path.insert(0, str(ROOT / 'tools/die_plan'))
    import lane_asbuilt_latency as A
    t = dict(verilog_defines=['OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_RIP3', 'OT_S81SL_LEP_TXP3'])
    assert L.TXP_OUT_BUSES == ('coll_o',) and [L.lep_tx_txp([f'OT_S81SL_LEP_TXP{n}']) for n in (1, 2, 3, 4)] == [1, 2, 3, 4]
    assert A.lep_ri_cycles(t, 'coll_o3') == 3 and A.lep_ri_cycles(t, 'lepk_o0') == 3 and A.lep_ri_cycles(t, 'ctrl_o0') is None
    for bad in (['OT_S81SL_LEP_TXP5'], ['OT_S81SL_LEP_TXP1', 'OT_S81SL_LEP_TXP3']):
        with pytest.raises(ValueError):
            L.lep_tx_txp(bad)
