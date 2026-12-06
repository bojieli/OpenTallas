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
