import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spine_build as S

KINDS = S.load_kinds()


def test_every_kind_resolves_and_has_a_member():
    for k, e in KINDS.items():
        assert S.resolve_kind(KINDS, k) == k
        assert S.representative(e) in e['members']
    assert S.resolve_kind(KINDS, 'h10r2l2') == 'ot_s81_spine_h10r2l2'
    assert set(KINDS) >= {'ot_s81_spine_h9r2', 'ot_s81_spine_h9r1', 'ot_s81_spine_h9r0a', 'ot_s81_spine_h9r0b1', 'ot_s81_spine_h9r0b2', 'ot_s81_spine_h9r0c', 'ot_s81_spine_h10r2'}


def test_edge_taps_match_the_built_kits():
    assert S.edge_taps(['fclk_in_cland_dn_0']) == [('fclk_in_cland_dn_0', 432.0, 216.0)]
    assert [x for _, x, _ in S.edge_taps(['fclk_in_cland_dn_2', 'fclk_in_cland_dn_0', 'fclk_in_cland_dn_1'])] == [360.0, 432.0, 504.0]
    assert S.edge_taps([]) == []


def test_forwarded_clock_detection():
    t = "wire i_fclk_in_cland_dn_0 = i_misc_in[2:2];\n    wire i_fclk_in_cland_dn_1 = i_misc_in[3:3];\nwire i_other = x;"
    assert S.forwarded_clocks(t) == ['fclk_in_cland_dn_0', 'fclk_in_cland_dn_1']


def test_commands_and_launch():
    c = S.commands('ot_s81_spine_h10r2l3', 'm', '/r', '/r/tmpl', ['fclk_in_cland_dn_0', 'fclk_in_cland_dn_1', 'fclk_in_cland_dn_2'])
    assert c['cut'][-3:] == ['ot_s81_spine_h10r2', '/r/kinds', 'm']          # landing kinds are cut with the h10r2 layout
    assert c['kit'][c['kit'].index('--tmpl-kind') + 1] == 'ot_s81_spine_h10r2'
    assert c['kit'].count('--edge-clock') == 3 and 'fclk_in_cland_dn_0=360,216' in c['kit']
    assert '--types ot_s81_spine_h10r2l3__t1' in c['gen'][-1] and 'genenv.sh' in c['gen'][-1] and 'spine_posthook.py' in c['gen'][-1]
    d = S.commands('ot_s81_spine_h9r1', 'm', '/r', '/r/tmpl')
    assert d['kit'][d['kit'].index('--tmpl-kind') + 1] == 'ot_s81_spine_h9r2' and '--edge-clock' not in d['kit']
    ln = S.launch_line('/r', 'ot_s81_spine_h9r1')
    assert '--hosts' not in ln and 'chain_spine.sh /r/kit/gen ot_s81_spine_h9r1__t1' in ln


def test_proof_gate(tmp_path):
    w = tmp_path / 'proof'; w.mkdir()
    assert not S.proof_ok(str(tmp_path))
    (w / 'cut-equivalence.json').write_text(json.dumps({'cells': 5, 'terminal_bits': 9, 'recomposed_terminal_bits': 9, 'rejected_mutation': 'x'}))
    assert S.proof_ok(str(tmp_path))
    (w / 'cut-equivalence.json').write_text(json.dumps({'cells': 5, 'terminal_bits': 9, 'recomposed_terminal_bits': 8, 'rejected_mutation': 'x'}))
    assert not S.proof_ok(str(tmp_path))


def test_flex_floorplan_for_a_kind_with_more_cores():
    import spine_tile_kit as K
    mk = lambda i, m, o: dict(inst=i, module=m, outline_um=o, origin_um=[0, 0], physical_inst='u_bound.' + i)
    tm = [mk('u_r2.u_n23', 'dsfd_node_NNfd', [43.2, 77.76]), mk('u_r2.u_t6', 'ot_s81_sstn_base566', [84.24, 30.24]), mk('u_r2.u_t6__payload', 'ot_s81_sstn_payload536', [86.4, 25.92])]
    new = {'u_r2.u_n5': 'dsfd_node_NNfd', 'u_r2.u_n6': 'dsfd_node_NNfd', 'u_r2.u_n7': 'dsfd_node_NNfd', 'u_r2.u_t2': 'ot_s81_sstn_base566',
           'u_r2.u_t2__payload': 'ot_s81_sstn_payload536', 'u_r2.u_t3': 'ot_s81_sstn_base566', 'u_r2.u_t3__payload': 'ot_s81_sstn_payload536'}
    mp, extras, dropped = K.map_cores_flex(tm, new)
    assert mp == {'u_r2.u_n23': 'u_r2.u_n5', 'u_r2.u_t6': 'u_r2.u_t2', 'u_r2.u_t6__payload': 'u_r2.u_t2__payload'} and dropped == []
    assert sorted(i for i, _ in extras) == ['u_r2.u_n6', 'u_r2.u_n7', 'u_r2.u_t3', 'u_r2.u_t3__payload']
    # after jt the mapped template entries carry the new names
    t = dict(hard_cores=[dict(h, inst=mp[h['inst']]) for h in tm], clock=dict(taps=[dict(name='u_r2.u_n5', kind='core', xy=[0, 0])]))
    t = K.relayout(t, extras, dropped)
    names = [h['inst'] for h in t['hard_cores']]
    assert len(names) == 7 and len(set(names)) == 7
    nodes = {h['inst']: h['origin_um'] for h in t['hard_cores'] if h['module'].startswith('dsfd_node_')}
    assert nodes['u_r2.u_n5'] == [777.6, 8.64] and nodes['u_r2.u_n6'] == [777.6, 414.72] and nodes['u_r2.u_n7'] == [717.12, 8.64]
    e = next(h for h in t['hard_cores'] if h['inst'] == 'u_r2.u_t3__payload')
    assert e['physical_inst'] == 'u_bound.u_u_t3_payload' and e['origin_um'][1] != next(h for h in t['hard_cores'] if h['inst'] == 'u_r2.u_t2__payload')['origin_um'][1]
    assert {tp['name'] for tp in t['clock']['taps']} >= {'u_r2.u_n5', 'u_r2.u_n6', 'u_r2.u_n7'}


def test_rtl_closure_adds_the_landing_modules(tmp_path):
    kit = tmp_path / 'rtlkit'; kit.mkdir(); (tmp_path / 'rtl' / 'common').mkdir(parents=True)
    (kit / 'top.sv').write_text('module top (input clk);\n  ot_dp_clk_landing #(.W(1)) u_l (.clk(clk));\n  dsfd_node_NNfd u_n (.clk(clk));\nendmodule\n')
    (kit / 'files.f').write_text(str(kit / 'top.sv') + '\n')
    (tmp_path / 'rtl' / 'common' / 'ot_dp_clk_landing.sv').write_text('module ot_dp_clk_landing #(parameter W=1) (input clk);\n  ot_meso_fifo u_f (.clk(clk));\nendmodule\nmodule ot_dp_landing_collect (input clk);\nendmodule\n')
    (tmp_path / 'rtl' / 'common' / 'ot_meso_fifo.sv').write_text('module ot_meso_fifo (input clk);\nendmodule\n')
    got = S.rtl_closure(str(kit), str(tmp_path / 'rtl'))
    assert sorted(got) == ['ot_dp_clk_landing.sv', 'ot_meso_fifo.sv']       # the macro master is skipped
    assert (kit / 'ot_meso_fifo.sv').exists() and 'ot_dp_clk_landing.sv' in (kit / 'files.f').read_text()
    assert S.rtl_closure(str(kit), str(tmp_path / 'rtl')) == []


def test_forwarded_clocks_come_from_the_cut_bus_map(tmp_path):
    (tmp_path / 'spine_rtl').mkdir()
    (tmp_path / 'spine_rtl' / 'bus_map.json').write_text(json.dumps({'input_misc_in': {'nets': [['i_fclk_in_cland_dn_0', 0, 1], ['i_cland_dn_ready_0', 1, 1], ['i_fclk_in_ft1_i', 2, 1]]}}))
    assert S.cut_clocks(str(tmp_path)) == ['fclk_in_cland_dn_0', 'fclk_in_ft1_i']
    assert S.cut_clocks(str(tmp_path / 'none')) == []


def test_rtl_closure_finds_the_cut_helper_module(tmp_path):
    kit = tmp_path / 'rtlkit'; kit.mkdir(); (tmp_path / 'rtl').mkdir(); wk = tmp_path / 'kitrtl'; wk.mkdir()
    (kit / 'top.sv').write_text('module top (input clk);\n  ot_h9r0_aff #(.W(1)) u_a (.ck(clk));\nendmodule\n'); (kit / 'files.f').write_text(str(kit / 'top.sv') + '\n')
    (wk / 'ot_h9r0_aff.sv').write_text('module ot_h9r0_aff #(parameter integer W = 1) (input wire ck);\nendmodule\n')
    assert S.rtl_closure(str(kit), str(tmp_path / 'rtl'), [str(wk)]) == ['ot_h9r0_aff.sv']


def test_rtl_closure_prefers_the_file_named_after_the_module(tmp_path):
    kit = tmp_path / 'rtlkit'; kit.mkdir(); r = tmp_path / 'rtl'; (r / 'a').mkdir(parents=True); (r / 'z').mkdir()
    (kit / 'top.sv').write_text('module top (input clk);\n  ot_s81_land #(.GSLOT(1)) u_l (.ck(clk));\nendmodule\n'); (kit / 'files.f').write_text(str(kit / 'top.sv') + '\n')
    (r / 'a' / 'pool_main.sv').write_text('module ot_s81_land (input wire ck);\nendmodule\n')
    (r / 'z' / 'ot_s81_land.sv').write_text('module ot_s81_land #(parameter integer GSLOT = 0) (input wire ck);\nendmodule\n')
    assert S.rtl_closure(str(kit), str(r)) == ['ot_s81_land.sv']


def test_rtl_closure_skips_library_cells_and_testbench_models(tmp_path):
    kit = tmp_path / 'rtlkit'; kit.mkdir(); r = tmp_path / 'rtl'; r.mkdir()
    (kit / 'top.sv').write_text('module top (input clk);\n  ICGx1_ASAP7_75t_R u_g (.CLK(clk));\n  ot_x u_x (.ck(clk));\nendmodule\n'); (kit / 'files.f').write_text(str(kit / 'top.sv') + '\n')
    (r / 'tb_a.sv').write_text('module tb_a;\nendmodule\nmodule ICGx1_ASAP7_75t_R (input wire CLK);\nendmodule\nmodule ot_x (input wire ck);\nendmodule\n')
    assert S.rtl_closure(str(kit), str(r)) == []
