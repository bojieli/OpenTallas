"""A proved hard landing is accepted only at its exact parent interface."""
import copy
import json
import pytest
import face_guard as F
import hard_landing as H

NET = '''module top(clk, fclk_in_a, other, a, start);
input clk; input fclk_in_a; input other; input [1:0] a; input start;
signed_ring u_child (.clk(clk), .fclk(fclk_in_a), .d(a), .t_rst_n(start));
endmodule'''


def specs(tmp_path):
    row = dict(form='hard_child', D=4, instance='u_child', master='signed_ring',
               port='d', width=2, clock_pin='fclk', clock_port='fclk_in_a', evidence=str(tmp_path))
    return dict(a=row, start=dict(row, port='t_rst_n', width=1))


def proof(_):
    return (dict(master='signed_ring', D=4, width=2),
            dict(land_mux_bits=2, ring_start=dict(t_rst_n=dict(ring_clock=['fclk'], writer_flops=5))))


def test_exact_parent_child_and_writer_clock(tmp_path, monkeypatch):
    monkeypatch.setattr(H, 'prove', proof)
    r = F.guard(NET, land=specs(tmp_path), clocks=['fclk_in_a', 'other'])
    assert r['verdict'] == 'PASS' and r['hard_landing_bits'] == 3
    assert r['hard_landings']['start']['port'] == 't_rst_n'


@pytest.mark.parametrize('mutation', ['master', 'instance', 'port', 'clock', 'bits', 'extra_load', 'depth', 'width'])
def test_mismatched_actual_parent_rejected(tmp_path, monkeypatch, mutation):
    monkeypatch.setattr(H, 'prove', proof)
    net, land = NET, specs(tmp_path)
    if mutation == 'master': net = net.replace('signed_ring u_child', 'wrong_master u_child')
    if mutation == 'instance': net = net.replace('u_child', 'wrong_child')
    if mutation == 'port': net = net.replace('.d(a)', '.wrong(a)')
    if mutation == 'clock': net = net.replace('.fclk(fclk_in_a)', '.fclk(other)')
    if mutation == 'bits': net = net.replace('.d(a)', '.d({a[0],a[1]})')
    if mutation == 'extra_load': net = net.replace('endmodule', 'DFFHQNx1_ASAP7_75t_R extra (.CLK(clk), .D(a[0]), .QN()); endmodule')
    if mutation == 'depth': land['a']['D'] = 5
    if mutation == 'width': land['a']['width'] = 3
    r = F.guard(net, land=land, clocks=['fclk_in_a', 'other'])
    assert r['verdict'] == 'FAIL' and r['fail_counts'].get('land_slot'), r


def test_missing_real_evidence_never_accepts_macro(tmp_path):
    r = F.guard(NET, land=specs(tmp_path), clocks=['fclk_in_a', 'other'])
    assert r['verdict'] == 'FAIL'
    assert 'evidence rejected' in str(r['fails'])


def test_no_selected_hard_landing_keeps_metadata_unchanged(tmp_path):
    land = dict(schema='land_slots/3', buses=dict(a=dict(D=4, form='hold_mux')))
    assert H.emit({}, land, tmp_path, tmp_path) == land


def test_external_evidence_path_rejected(tmp_path):
    land = specs(tmp_path)
    p = tmp_path / 'land_slots.json'; p.write_text(json.dumps(dict(buses=land)))
    with pytest.raises(ValueError, match='inside the kit'): F.kit_land(p)


def _selected_row(wreg=1, **view):
    row = dict(inst='cl_a', module='ring_a', physical_inst='u_bound.u_cland_a', physical_master='ring_a',
               param_wrap=dict(base='ot_dp_clk_landing_cas', params=dict(DEPTH=4, WREG=wreg)), **view)
    return dict(hard_cores=[row]), dict(schema='land_slots/3', buses=dict(a=dict(D=4, form='hold_mux')))


@pytest.mark.parametrize('view,missing', [({}, 'lef/lib'), (dict(lef='x.lef'), 'lib'), (dict(lib='x.lib'), 'lef')])
def test_selected_landing_without_provider_view_names_it(tmp_path, view, missing):
    t, land = _selected_row(**view)
    with pytest.raises(ValueError, match=f'u_bound.u_cland_a: selected hard landing ring_a has no {missing} view'):
        H.emit(t, land, tmp_path, tmp_path)


def test_unselected_row_without_view_is_untouched(tmp_path):
    t, land = _selected_row()
    t['hard_cores'][0]['physical_inst'] = 'u_bound.u_other'
    assert H.emit(t, land, tmp_path, tmp_path) == land


def test_wreg0_ring_is_judged_by_its_proof_not_a_param(tmp_path):
    """KV-RINGMAC-R1: a WREG=0 ring passes the declared-ring check and goes on to the view + proof (prove) checks."""
    t, land = _selected_row(wreg=0)
    with pytest.raises(ValueError, match='has no lef/lib view'):
        H.emit(t, land, tmp_path, tmp_path)
    t['hard_cores'][0]['param_wrap']['params']['DEPTH'] = 8
    with pytest.raises(ValueError, match='does not match declared ring'):
        H.emit(t, land, tmp_path, tmp_path)


# post-route: the flow buffers every input port ('inputNNN' BUFx2); the check follows single-load non-inverting buffers
# from the parent port to the child pin, and nothing else
NETB = '''module top(clk, fclk_in_a, other, a, start);
input clk; input fclk_in_a; input other; input [1:0] a; input start;
BUFx2_ASAP7_75t_R input1 (.A(a[0]), .Y(ab0));
BUFx2_ASAP7_75t_R input2 (.A(a[1]), .Y(ab1));
signed_ring u_child (.clk(clk), .fclk(fclk_in_a), .d({ab1, ab0}), .t_rst_n(start));
endmodule'''


def test_port_buffers_are_followed(tmp_path, monkeypatch):
    monkeypatch.setattr(H, 'prove', proof)
    r = F.guard(NETB, land=specs(tmp_path), clocks=['fclk_in_a', 'other'])
    assert r['verdict'] == 'PASS' and r['hard_landing_bits'] == 3, r['fails']
    # a chain of two buffers is followed as well
    two = NETB.replace('BUFx2_ASAP7_75t_R input1 (.A(a[0]), .Y(ab0));',
                       'BUFx2_ASAP7_75t_R input1 (.A(a[0]), .Y(abx)); BUFx2_ASAP7_75t_R input1b (.A(abx), .Y(ab0));')
    r = F.guard(two, land=specs(tmp_path), clocks=['fclk_in_a', 'other'])
    assert r['verdict'] == 'PASS', r['fails']


@pytest.mark.parametrize('mutation', ['second_load_on_port', 'second_load_on_buffered', 'inverter', 'swapped_bits', 'logic'])
def test_port_buffer_mutants_rejected(tmp_path, monkeypatch, mutation):
    monkeypatch.setattr(H, 'prove', proof)
    net = NETB
    extra = 'DFFHQNx1_ASAP7_75t_R extra (.CLK(clk), .D(%s), .QN());'
    if mutation == 'second_load_on_port': net = net.replace('endmodule', extra % 'a[0]' + ' endmodule')
    if mutation == 'second_load_on_buffered': net = net.replace('endmodule', extra % 'ab0' + ' endmodule')
    if mutation == 'inverter': net = net.replace('BUFx2_ASAP7_75t_R input1', 'INVx1_ASAP7_75t_R input1')
    if mutation == 'swapped_bits': net = net.replace('.d({ab1, ab0})', '.d({ab0, ab1})')
    if mutation == 'logic': net = net.replace('BUFx2_ASAP7_75t_R input1 (.A(a[0]), .Y(ab0));',
                                              'AND2x2_ASAP7_75t_R input1 (.A(a[0]), .B(other), .Y(ab0));')
    r = F.guard(net, land=specs(tmp_path), clocks=['fclk_in_a', 'other'])
    assert r['verdict'] == 'FAIL' and r['fail_counts'].get('land_slot'), (mutation, r)
