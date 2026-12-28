import pytest
import capture_delay as C

CW = [f'cw_{s}_{k}' for s in 'sn' for k in 'vad']


def wrapper(slice_, master='capc5r', cfg=3, cw=3, cw_cell=None):
    p = f'{slice_}_u_lp'
    lines, conns = [], ['        .rt_w({{70{1\'b0}}, ret_q[69:0]})', '        .rt_e({280{1\'b0}})']
    for port in ('cfg_v', 'cfg_d'):
        w, d = f'w_{p}_u_xr_{port}', f'd_{p}_u_xr_{port}'
        lines.append(f'    wire [0:0] {w};')
        if cfg:
            lines.append(f'    ot_dp_dly #(.W(1), .D({cfg})) u_{d} (.clk(clk), .d({w}), .q({d}));')
        conns.append(f'        .{port}({d if cfg else w}[0])')
    for port in CW:
        w, d = f'w_{p}_u_cap_{port}', f'd_{p}_u_cap_{port}'
        lines.append(f'    wire [0:0] {w};')
        if cw_cell:
            lines.append(f'    {cw_cell} u_x_{port} (.d({w}), .q({d}));')
        elif cw:
            lines.append(f'    ot_dp_dly #(.W(1), .D({cw})) u_{d} (.clk(clk), .d({w}), .q({d}));')
        lines.append(f'    assign y_{port} = {d if cw or cw_cell else w};')
        conns.append(f'        .{port}({w})')
    lines.append(f'    ot_s81sl_{master} #(.MUT(0)) u_{p}_u_cap (\n' + ',\n'.join(conns) + '\n    );')
    return 'module m;\n' + '\n'.join(lines) + '\nendmodule\n'


def rtl(tmp_path, **forms):
    for s, kw in forms.items():
        (tmp_path / f'{s}.sv').write_text(wrapper(s, **kw))
    return tmp_path


def test_capc5r_with_transports_is_12(tmp_path):
    assert C.for_compile(['u_a'], rtl(tmp_path, u_a={}), None)[0] == 12


def test_master_and_transports_both_count(tmp_path):
    assert C.derive(['u_a'], rtl(tmp_path, u_a=dict(master='capc2_w3')))[0] == 6
    assert C.derive(['u_a'], rtl(tmp_path, u_a=dict(cfg=0, cw=0)))[0] == 6
    assert C.derive(['u_a'], rtl(tmp_path, u_a=dict(cw=4)))[0] == 13


def test_mixed_forms_take_the_longest(tmp_path):
    edges, rec = C.derive(['u_a', 'u_b'], rtl(tmp_path, u_a=dict(master='capc2'), u_b=dict(master='capc5r_e6')))
    assert edges == 12 and rec['u_a']['edges'] == 6


@pytest.mark.parametrize('kw, why', [(dict(master='capc5c'), 'no measured edges'), (dict(cw_cell='ot_other'), 'unknown cell')])
def test_unknown_form_refused(tmp_path, kw, why):
    with pytest.raises(ValueError, match=why):
        C.derive(['u_a'], rtl(tmp_path, u_a=kw))


def test_unbound_slice_refused(tmp_path):
    d = rtl(tmp_path, u_a={})
    with pytest.raises(ValueError, match='1 of 2 slices: u_b'):
        C.for_compile(['u_a', 'u_b'], d, None)
    with pytest.raises(ValueError, match='unknown'):
        C.for_compile(['u_a', 'u_b'], d, '1')
    with pytest.raises(ValueError, match='unknown'):
        C.for_compile(['u_a', 'u_b'], d, None, diagnostic=True)
    assert C.for_compile(['u_a', 'u_b'], d, '1', diagnostic=True)[0] == 14
    with pytest.raises(ValueError, match='names no netlist'):
        C.for_compile(['u_a'], None, None)


def test_env_does_not_set_the_number(tmp_path):
    d = rtl(tmp_path, u_a=dict(cfg=5))
    assert C.for_compile(['u_a'], d, '1')[0] == C.for_compile(['u_a'], d, '0')[0] == 14


def test_config_chain_is_summed_and_station_takes_no_edge(tmp_path):
    text = wrapper('u_a', cfg=3, cw=0)
    for port in ('cfg_v', 'cfg_d'):
        d = f'd_u_a_u_lp_u_xr_{port}'
        text = text.replace(f'.{port}({d}[0])', f'.{port}(x_{port}[0])').replace(
            '    ot_s81sl_', f'    ot_dp_dly #(.W(1), .D(1)) u_y_{port} (.clk(clk), .d({d}[0:0]), .q(x_{port}));  // relay_depth\n    ot_s81sl_')
    for port in CW:
        w = f'w_u_a_u_lp_u_cap_{port}'
        text = text.replace(f'assign y_{port} = {w};', f"ot_dp_st #(.W(1)) u_ist_leafdn_{port} (.clk(clk), .d({{{w}}}), .q(y_{port}));")
    (tmp_path / 'u_a.sv').write_text(text)
    r = C.derive(['u_a'], tmp_path)[1]['u_a']
    assert (r['cfg_edges'], r['cw_edges'], r['edges'], r['write_edges']) == (4, 0, 10, 6)


def test_delay_on_the_return_data_counts(tmp_path):
    text = wrapper('u_a').replace('    ot_s81sl_', '    ot_dp_dly #(.W(70), .D(2)) u_rt (.clk(clk), .d(ret_i), .q(ret_q));\n    ot_s81sl_')
    (tmp_path / 'u_a.sv').write_text(text)
    assert C.derive(['u_a'], tmp_path)[0] == 14


@pytest.mark.parametrize('inner', ['_u_lp', '_u_sl', '_u_slice', ''])
def test_wrapper_instance_names_map_to_the_die_slice(tmp_path, inner):
    (tmp_path / 'w.sv').write_text(wrapper('u_a').replace('u_a_u_lp', f'u_a{inner}'))
    assert C.derive(['u_a'], tmp_path)[0] == 12


def test_s4S_form_is_14(tmp_path):
    """the longest slice measured (s_4S): config through a 3-deep cell and two 1-deep relay_depth stages, writes 3, capc5r"""
    text = wrapper('u_a')
    for port in ('cfg_v', 'cfg_d'):
        d = f'd_u_a_u_lp_u_xr_{port}'
        stages = (f'    ot_dp_dly #(.W(1), .D(1)) u_y0_{port} (.clk(clk), .d({d}[0:0]), .q(s0_{port}));  // stage 1/2\n'
                  f'    ot_dp_dly #(.W(1), .D(1)) u_y1_{port} (.clk(clk), .d(s0_{port}), .q(s1_{port}));  // stage 2/2\n')
        text = text.replace(f'.{port}({d}[0])', f'.{port}(s1_{port}[0])').replace('    ot_s81sl_', stages + '    ot_s81sl_')
    (tmp_path / 'u_a.sv').write_text(text)
    edges, rec = C.derive(['u_a'], tmp_path)
    assert edges == 14 and (rec['u_a']['cfg_edges'], rec['u_a']['cw_edges']) == (5, 3)


def test_compiler_uses_the_derived_number():
    src = open(__file__.replace('test_capture_delay.py', '../dv_layer_compile.py')).read()
    assert 'capture_delay.for_compile(' in src and 'capture_extra=capture_extra' in src
