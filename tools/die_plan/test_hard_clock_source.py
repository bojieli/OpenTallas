"""An internal related PHY provider has a real physical output and an exact ratio."""
import pytest

import gen_phys as GP
import hard_clock_source as HCS
import sdc_lint as SL
from test_pad_clock import plan


def source_plan():
    p = plan()
    t = p.types['mid']
    t['contents'] = [dict(inst='phy', physical_inst='u_bound.u_phy', lef='phy.lef', lib='phy_tt.lib', origin_um=[60, 60], outline_um=[10, 10])]
    t['clock']['edge_clocks'] = [dict(port='clk_coll_blk', tap_um=[24, 24], period_mult=6)]
    row = dict(name='clk_ucie_fdi', source_port='clk_coll_blk', instance='u_bound.u_phy',
               pin='lclk', multiply_by=5, basis='common PLL and phase-aligned 6:5 gearbox')
    t['clock']['hard_clock_sources'] = [row]
    return p, row


def test_exact_related_hard_source_and_missing_or_weakened_constraints():
    p, row = source_plan()
    text = GP.sdc(p, 'mid', GP.type_pins(p, 'mid'))
    ctx = SL.kit_context(p, 'mid')
    line = SL.hard_clock_source_sdc(row)
    assert './' not in line and line in text
    assert not SL.lint(text, **ctx)
    assert SL.lint(text.replace(line, ''), **ctx)
    assert SL.lint(text.replace('-multiply_by 5', '-multiply_by 6'), **ctx)
    assert SL.lint(text.replace('/lclk}', '/clk}'), **ctx)
    assert SL.lint(text.replace(line, 'create_clock -name clk_ucie_fdi -period 999.6 [get_pins {u_bound.u_phy/lclk}]'), **ctx)
    p.types['mid']['clock']['edge_clocks'][0]['cdc'] = 'synchronized'
    with pytest.raises(ValueError, match='not a synchronous edge clock'):
        HCS.sources(p, 'mid')


def test_staged_provider_must_be_a_physical_output(tmp_path):
    p, _ = source_plan()
    lef = tmp_path / 'phy.lef'
    lib = tmp_path / 'phy_tt.lib'
    lef.write_text('PIN lclk\n  DIRECTION OUTPUT ;\n  USE CLOCK ;\nEND lclk\n')
    lib.write_text('pin (lclk) {\n  direction : output;\n}\n')
    HCS.validate_macro_views(p, 'mid', tmp_path)
    lib.write_text('pin (lclk) {\n  direction : input;\n}\n')
    with pytest.raises(ValueError, match='must declare lclk output'):
        HCS.validate_macro_views(p, 'mid', tmp_path)
    lef.write_text('PIN clk\n  DIRECTION INPUT ;\n  USE CLOCK ;\nEND clk\n')
    with pytest.raises(ValueError, match='must declare lclk OUTPUT CLOCK'):
        HCS.validate_macro_views(p, 'mid', tmp_path)


def test_one_bit_vector_source_port_is_spelled_like_its_own_clock():
    """gen_phys names a [0:0] clock port 'X[0]' (sdc_bit0): the related macro clock follows, and only together with its master"""
    p, row = source_plan()
    text = GP.sdc(p, 'mid', GP.type_pins(p, 'mid'), ['clk_coll_blk'])
    ctx = SL.kit_context(p, 'mid')
    line = SL.hard_clock_source_sdc(row, 'clk_coll_blk[0]')
    assert '-source [get_ports {clk_coll_blk[0]}]' in line and line in text
    assert not SL.lint(text, **ctx)
    for bad in (SL.hard_clock_source_sdc(row),                                   # bare name under a bit-named master
                line.replace('clk_coll_blk[0]', 'clk_coll_blk[1]'),              # another bit
                line.replace('{clk_coll_blk[0]}', '{clk}'),                      # another port
                line.replace('-multiply_by 5', '-multiply_by 6'),
                line.replace('/lclk}', '/clk}'), ''):
        assert any('hard_clock' in e for e in SL.lint(text.replace(line, bad), **ctx)), bad
    plain = GP.sdc(p, 'mid', GP.type_pins(p, 'mid'))                             # bit name under a bare master
    assert any('hard_clock' in e for e in SL.lint(plain.replace(SL.hard_clock_source_sdc(row), line), **ctx))
