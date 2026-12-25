"""Minimal KV hub C fixture at the measured M7 overlap with clk_c2."""
import hashlib
from types import SimpleNamespace

import pytest

import gen_phys as G

TN = 'kv3_hub_C'
INST = 'u_bound.u_ahub'
PORT = 'clk_c2'
LEF = """MACRO qkd_ahub
  SIZE 604.8 BY 440.64 ;
  PIN ck[1]
    PORT
      LAYER M5 ;
        RECT 190.032 73.2 190.08 73.68 ;
    END
  END ck[1]
  OBS
    LAYER M6 ;
      RECT 188.357 73.36 190.367 73.392 ;
    LAYER M7 ;
      RECT 189.2 5.637 189.232 103.227 ;
      RECT 189.584 21.957 189.616 80.443 ;
  END
END qkd_ahub
"""


@pytest.fixture
def case(tmp_path, monkeypatch):
    d = tmp_path / 'macros'
    d.mkdir()
    f = d / 'qkd_ahub.lef'
    f.write_text(LEF)
    spec = dict(inst=INST, pin='ck[1]', port=PORT, from_xy_um=[405.6, 1118.88], x_um=405.472,
                lef_sha256=hashlib.sha256(f.read_bytes()).hexdigest())
    core = dict(inst='ahub', physical_inst=INST, outline_um=[604.8, 440.64])
    t = dict(clock=dict(core_tap_resite=spec), outline_um=[4320, 1728], hard_cores=[core])
    p = SimpleNamespace(types={TN: t}, layer_budget={'partition_signal_max': 'M7'},
                        layers={r['name']: r for r in G.S.ASAP7_LAYERS})
    monkeypatch.setattr(G.S, 'core_taps', lambda *_: [('clk_c1', 10., 10., {}), (PORT, 406.056, 1118.88, {})])
    monkeypatch.setattr(G, 'core_tap_rows', lambda *_: [(PORT, INST, 'ck[1]', 0., 242.72)])
    monkeypatch.setattr(G, 'type_macros', lambda *_: [(INST, 'qkd_ahub', str(f), None, 216., 1045.44, 'R0')])
    return p, spec, f


def test_conflicting_snap_only_moves_selected_port(case):
    p, spec, f = case
    before = f.read_bytes()
    after = G.core_tap_pins(p, TN)
    del p.types[TN]['clock']['core_tap_resite']
    old = G.core_tap_pins(p, TN)
    assert old[1] == (PORT, 405.6, 1118.88)
    assert after == [old[0], (PORT, 405.472, 1118.88)]
    assert G._pin_box(p, TN, *old[1]) == pytest.approx((405.584, 1118.496, 405.616, 1119.264))
    assert 405.584 - G._pin_box(p, TN, *after[1])[2] == pytest.approx(.096)
    assert f.read_bytes() == before


@pytest.mark.parametrize('delta', [
    dict(port='clk_c7'), dict(pin='ck[0]'), dict(inst='u_bound.u_other'), dict(pin='*'),
    dict(from_xy_um=[405.6, 1118.881]), dict(x_um=405.6), dict(x_um=405.536),
    dict(x_um=405.216), dict(x_um=405.47), dict(x_um=405.664), dict(x_um=408.8),
    dict(x_um=True), dict(x_um=float('nan')), dict(lef_sha256='0'*64), dict(unknown=True)])
def test_stale_or_unsafe_move(case, delta):
    p, spec, _ = case
    spec.update(delta)
    with pytest.raises(ValueError, match='core_tap_resite'):
        G.core_tap_pins(p, TN)


@pytest.mark.parametrize('old,new', [
    ('189.584 21.957 189.616', '189.784 21.957 189.816'), ('190.032', '190.062'), ('189.584 21.957', '189.584 80.1'),
    ('LAYER M7 ;', 'LAYER M7 ;\n      RECT 189.45 73.8 189.5 74 ;')])
def test_new_geometry_checked_even_with_updated_digest(case, old, new):
    p, spec, f = case
    f.write_text(LEF.replace(old, new))
    spec.update(lef_sha256=hashlib.sha256(f.read_bytes()).hexdigest())
    with pytest.raises(ValueError):
        G.core_tap_pins(p, TN)


def test_final_macro_and_staged_copy(case, tmp_path):
    p, spec, f = case
    row = dict(inst=INST, master='qkd_ahub', x=216., y=1045.44, o='R0', lef=f)
    G._check_resite_placement(p, TN, [row], tmp_path)
    for rows in ([], [row, row], [dict(row, x=215.946)], [dict(row, o='MX')]):
        with pytest.raises(ValueError, match='core_tap_resite'):
            G._check_resite_placement(p, TN, rows, tmp_path)
    f.write_text(LEF + '# changed\n')
    with pytest.raises(ValueError, match='core_tap_resite'):
        G._check_resite_placement(p, TN, [row], tmp_path)


def test_generated_clocks_and_reset_keep_spacing(case, monkeypatch):
    p, spec, _ = case
    p.reset = {}
    monkeypatch.setattr(G, 'clock_pins', lambda *_: [('clk', 36., 32.)])
    monkeypatch.setattr(G, 'tap_points', lambda *_: [(36., 32.), (50., 40.)])
    assert (PORT, 405.472, 1118.88) in G.tap_pins(p, TN)
    monkeypatch.setattr(G, 'tap_points', lambda *_: [(36., 32.), (405.472, 1118.88)])
    with pytest.raises(ValueError, match='conflicts'):
        G.tap_pins(p, TN)


@pytest.mark.parametrize('hidden', [
    'LAYER\tM7 ;\n      RECT 189.456 73.1 189.488 74.0 ;',
    'LAYER M7 ; RECT 189.456 73.1 189.488 74.0 ;',
    'layer M7 ;\n      rect 189.456 73.1 189.488 74.0 ;',
    'LAYER M7 ;\n      RECT 1 1 2 2 ; RECT 189.456 73.1 189.488 74.0 ;',
    'LAYER M7 ;\n      POLYGON 189.456 73.1 189.488 73.1 189.488 74.0 189.456 74.0 ;',
])
def test_blockers_cannot_inherit_m6_or_disappear(case, hidden):
    p, spec, f = case
    f.write_text(LEF.replace('    LAYER M7 ;', '    ' + hidden + '\n    LAYER M7 ;'))
    spec['lef_sha256'] = hashlib.sha256(f.read_bytes()).hexdigest()
    with pytest.raises(ValueError):
        G.core_tap_pins(p, TN)


def test_tabbed_pin_and_foreign_pin_blocker(case):
    p, spec, f = case
    valid = LEF.replace('PIN ck', 'PIN\tck').replace('LAYER M7', 'LAYER\tM7').replace('RECT ', 'RECT\t')
    f.write_text(valid)
    spec['lef_sha256'] = hashlib.sha256(f.read_bytes()).hexdigest()
    assert G.core_tap_pins(p, TN)[1] == (PORT, 405.472, 1118.88)
    blocker = '  PIN\tVDD\n    PORT\n      LAYER M7 ;\n      RECT 189.456 73.1 189.488 74 ;\n    END\n  END VDD\n'
    f.write_text(valid.replace('  OBS', blocker + '  OBS'))
    spec['lef_sha256'] = hashlib.sha256(f.read_bytes()).hexdigest()
    with pytest.raises(ValueError, match='lacks M7 clearance'):
        G.core_tap_pins(p, TN)


def test_two_measured_moves_and_combined_checks(case, monkeypatch, tmp_path):
    p, spec, f = case
    pin = """  PIN ck[0]
    PORT
      LAYER M5 ;
        RECT 302.352 241.68 302.4 242.16 ;
    END
  END ck[0]
"""
    f.write_text(LEF.replace('  OBS', pin + '  OBS').replace(
        '    LAYER M7 ;', '    LAYER M7 ;\n      RECT 301.904 241.029 301.936 241.979 ;'))
    spec['lef_sha256'] = hashlib.sha256(f.read_bytes()).hexdigest()
    first = dict(spec, port='clk_c0', pin='ck[0]', from_xy_um=[517.92, 1287.328], x_um=517.792)
    clock = p.types[TN]['clock']
    rows = [('clk_c0', INST, 'ck[0]', 0., 242.72), (PORT, INST, 'ck[1]', 0., 242.72)]
    monkeypatch.setattr(G, 'core_tap_rows', lambda *_: rows)
    monkeypatch.setattr(G.S, 'core_taps', lambda *_: [('clk_c0', 518.376, 1287.36, {}), (PORT, 406.056, 1118.88, {})])
    for pair in ([first, spec], [spec, first]):
        clock['core_tap_resite'] = pair
        assert G.core_tap_pins(p, TN) == [('clk_c0', 517.792, 1287.328), (PORT, 405.472, 1118.88)]
    row = dict(inst=INST, master='qkd_ahub', x=216., y=1045.44, o='R0', lef=f)
    G._check_resite_placement(p, TN, [row], tmp_path)
    for bad in ([], [None], [first, spec, spec], [first, dict(spec, port='clk_c0')],
                [first, dict(spec, pin='ck[0]')], [first, dict(spec, lef_sha256='0'*64)]):
        clock['core_tap_resite'] = bad
        with pytest.raises(ValueError, match='core_tap_resite'):
            G.core_tap_pins(p, TN)
    with pytest.raises(ValueError, match='staged LEF'):
        G._check_resite_placement(p, TN, [row], tmp_path)
    with pytest.raises(ValueError, match='conflicts'):
        G._check_resite_spacing(p, TN, [('clk_c0', 405.536, 1118.88), (PORT, 405.472, 1118.88)], [first, spec])
