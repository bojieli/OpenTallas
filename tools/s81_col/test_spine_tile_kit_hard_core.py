import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spine_tile_kit as K
import spine_build as B

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
NET = """module k ();
    dsfd_cfifo_crs4 #(.LFACE(0), .LGATE(1)) u_u_r0_u_cf (
        .cr(c));
    dsfd_node_LLfu u_u_r0_u_n0 (.clk(c));
    dsfd_rstg u_u_r0_u_rg1 (
        .ck(c));
    dsfd_rstg u_u_r0_u_rg2 (.ck(c));
endmodule
"""


def _tile():
    node = lambda x, y: dict(inst='n%g_%g' % (x, y), origin_um=[x, y], outline_um=[43.2, 77.76])
    stn = lambda x, y: dict(inst='s%g_%g' % (x, y), origin_um=[x, y], outline_um=[86.4, 30.24])
    return dict(hard_cores=[node(475.2 + 60.48 * i, y) for i in range(6) for y in (8.64, 414.72)]
                + [stn(x, y) for x in (8.64, 138.24) for y in (25.92, 406.08)])


def test_signed_cores_of_the_netlist_become_hard_cores(tmp_path):
    f = tmp_path / 'k_bound.sv'; f.write_text(NET)
    found = K.signed_core_insts(str(f))
    assert found == {'u_u_r0_u_cf': 'dsfd_cfifo_crs4', 'u_u_r0_u_rg1': 'dsfd_rstg', 'u_u_r0_u_rg2': 'dsfd_rstg'}
    taps = [(x, 216.0) for x in (324.0, 396.0, 468.0, 540.0)] + [(x, y) for x in (144.0, 432.0, 720.0) for y in (129.6, 388.8)]
    t = K.add_signed_cores(_tile(), found, [864.0, 518.4], taps)
    new = {h['inst']: h for h in t['hard_cores'] if 'module' in h}
    assert t['verilog_defines'] == ['DSFD_CRS4_LGATE']   # else synth stops: .LGATE(1) != signed header default 0
    assert sorted(new) == ['u_r2.u_r0_u_cf', 'u_r2.u_r0_u_rg1', 'u_r2.u_r0_u_rg2']
    assert new['u_r2.u_r0_u_cf']['physical_inst'] == 'u_bound.u_u_r0_u_cf' and new['u_r2.u_r0_u_cf']['orient'] == 'MX'
    assert new['u_r2.u_r0_u_rg1']['origin_um'] != new['u_r2.u_r0_u_rg2']['origin_um']


def test_views_exist_and_match_the_declared_outline():
    for mod, c in K.SIGNED_CORES.items():
        assert mod.startswith(B.MACRO_PREFIX)
        lef = os.path.join(ROOT, c['lef'])
        assert os.path.exists(os.path.join(ROOT, c['lib'])) and os.path.exists(os.path.join(ROOT, c['lib'].replace('_tt.lib', '_ff.lib')))
        assert 'SIZE %s BY %s ;' % tuple('%g' % v for v in c['outline_um']) in open(lef).read()


def test_a_covered_clock_tap_or_a_third_station_without_a_site_is_refused():
    for found, taps in (({'u_u_r0_u_cf': 'dsfd_cfifo_crs4'}, [(540.0, 300.0)]), ({'u_a%d' % i: 'dsfd_rstg' for i in range(3)}, [])):
        try: K.add_signed_cores(_tile(), found, [864.0, 518.4], taps)
        except AssertionError: continue
        raise SystemExit('accepted')
