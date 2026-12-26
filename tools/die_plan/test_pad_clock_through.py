"""A pad clock that only passes through a type: input pad -> buffers -> output pad, named clock, no register on it."""
import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import face_guard as FG
import gen_phys as GP
import pad_clock as PC
import schema
import sdc_lint as SL


def plan(clock_name='kv_fwd_ck'):
    p = schema.Plan(json.loads(Path(__file__).with_name('examples').joinpath('tiny_plan.json').read_text()))
    t = p.types['mid']
    per = p.die['period_ps']
    t['pads'] = [dict(name='ck_pad_i', width=1, dir='in', clock=True), dict(name='ck_root_o', width=1, dir='out', clock=True)]
    a = dict(name='ck_pad_i', dir='in', period_ps=per, source='test: other die', layer='M7', xy_um=[10.016, 10.0])
    if clock_name:
        a['clock_name'] = clock_name
    t.setdefault('clock', {})['pad_clock'] = dict(pins=[a, dict(
        name='ck_root_o', dir='out', period_ps=per, source='buffer from ck_pad_i', source_clock_port='ck_pad_i',
        layer='M7', xy_um=[20.0, 10.0])])
    return p


def text_ctx(p):
    return GP.sdc(p, 'mid', GP.type_pins(p, 'mid')), SL.kit_context(p, 'mid')


@pytest.mark.parametrize('name', ['kv_fwd_ck', None])
def test_generated_clock_from_the_named_input_and_no_exception(name):
    text, ctx = text_ctx(plan(name))
    ck = name or 'ck_pad_i'
    assert not SL.lint(text, **ctx)
    assert re.search(rf'^create_clock -name {ck} -period \S+ \[get_ports \{{ck_pad_i\[0\]\}}\]$', text, re.M)
    assert (f'create_generated_clock -name ck_root_o -master_clock {ck} -source [get_ports {{ck_pad_i[0]}}] '
            '-divide_by 1 [get_ports {ck_root_o[0]}]') in text
    assert ('ck_root_o', 'ck_pad_i') in FG.sdc_clock_exports(text) and 'ck_pad_i' in FG.sdc_clock_ports(text)
    for line in text.splitlines():
        if line.startswith(('set_clock_groups', 'set_false_path', 'set_max_delay', 'set_multicycle_path')):
            assert ck not in line and 'ck_root_o' not in line and 'ck_pad_i' not in line


def test_lint_rejects_an_exception_or_a_wrong_source():
    text, ctx = text_ctx(plan())
    for bad in [text + '\nset_clock_groups -asynchronous -group [get_clocks kv_fwd_ck] -group [get_clocks clk]\n',
                text + '\nset_false_path -from [get_clocks kv_fwd_ck] -to [get_clocks clk]\n',
                text.replace('-master_clock kv_fwd_ck -source [get_ports {ck_pad_i[0]}]',
                             '-master_clock clk -source [get_ports {clk}]')]:
        assert bad != text and SL.lint(bad, **ctx)


@pytest.mark.parametrize('fault', ['unknown', 'output', 'self', 'period', 'loop', 'sinks', 'cdc', 'data',
                                   'name-clk', 'name-tap', 'name-pad', 'name-bad', 'name-output', 'name-cdc'])
def test_bad_through_contract_is_refused(fault):
    p = plan(); t = p.types['mid']; pads = t['clock']['pad_clock']['pins']; a, b = pads
    if fault == 'unknown': b['source_clock_port'] = 'missing'
    if fault == 'self': b['source_clock_port'] = 'ck_root_o'
    if fault == 'period': a['period_ps'] += 1
    if fault in ('output', 'loop'):
        t['pads'].append(dict(name='ck2_o', width=1, dir='out', clock=True))
        pads.append(dict(b, name='ck2_o', source_clock_port='ck_root_o', xy_um=[30.0, 10.0]))
        if fault == 'loop': b['source_clock_port'] = 'ck2_o'
    if fault == 'sinks': a['sink_pins'] = [dict(module='native_mem', pin='clk')]
    if fault == 'cdc': a.pop('clock_name'); a.update(cdc='synchronized', cdc_evidence='x')
    if fault == 'data':
        t['pads'].append(dict(name='d_i', width=1, dir='in')); a.pop('clock_name')
        a['data_inputs'] = [dict(port='d_i', max_ps=10, min_ps=0, evidence='actual source-synchronous clock')]
    if fault == 'name-clk': a['clock_name'] = 'clk'
    if fault == 'name-tap': a['clock_name'] = 'vclk'
    if fault == 'name-pad': a['clock_name'] = 'ck_root_o'
    if fault == 'name-bad': a['clock_name'] = 'kv ck'
    if fault == 'name-output': b['clock_name'] = 'other'
    if fault == 'name-cdc': a.update(cdc='synchronized', cdc_evidence='x')
    with pytest.raises(ValueError): PC.pins(p, 'mid')


def test_a_name_already_used_by_another_clock_in_the_text_is_refused():
    with pytest.raises(ValueError, match='already a clock'):
        PC.sdc(plan(), 'mid', 'create_clock -name kv_fwd_ck -period 833 [get_ports x]\n')


NET = '''module top(clk,ck_pad_i,ck_root_o,a);
input clk; input a; input [0:0] ck_pad_i; output [0:0] ck_root_o;
wire q; wire w;
DFFHQNx1_ASAP7_75t_R u_bin_a(.CLK(clk),.D(a),.QN(q));
BUFx24_ASAP7_75t_R u_ck_root(.A(ck_pad_i[0]),.Y(ck_root_o[0]));
%s
endmodule
'''


def guard(extra='', net=NET):
    ps = PC.pins(plan(), 'mid')
    return FG.guard(net % extra, 'top', clocks=['ck_pad_i'], exports=[('ck_root_o', 'ck_pad_i')], pad_clocks=ps)


def test_netlist_with_only_the_buffer_passes():
    r = guard()
    assert r['verdict'] == 'PASS', r
    assert r['pad_clock_inputs']['ck_pad_i']['clock_loads'] == 0


def test_a_path_between_the_two_clocks_is_reported():
    """launch on the passed-through clock, capture on clk (and the reverse): the register on that clock is the finding."""
    cross = ('DFFHQNx1_ASAP7_75t_R u_x(.CLK(ck_pad_i[0]),.D(q),.QN(w)); '
             'DFFHQNx1_ASAP7_75t_R u_y(.CLK(clk),.D(w),.QN(w2)); wire w2;')
    r = guard(cross)
    assert r['verdict'] != 'PASS' and r['fail_counts'].get('pad_clock'), r
    assert 'passed-through clock' in str(r['fails'])
    behind = cross.replace('.CLK(ck_pad_i[0])', '.CLK(cb)') + ' wire cb; BUFx2_ASAP7_75t_R u_b(.A(ck_pad_i[0]),.Y(cb));'
    assert guard(behind)['fail_counts'].get('pad_clock')


def test_clock_used_as_data_or_a_gate_in_the_way_is_reported():
    data = 'DFFHQNx1_ASAP7_75t_R u_x(.CLK(clk),.D(ck_pad_i[0]),.QN(w));'
    assert guard(data)['fail_counts'].get('pad_clock')
    gate = NET.replace('BUFx24_ASAP7_75t_R u_ck_root(.A(ck_pad_i[0])', 'NAND2x1_ASAP7_75t_R u_ck_root(.A(ck_pad_i[0]),.B(a)')
    r = guard(net=gate)
    assert r['fail_counts'].get('pad_clock') and r['fail_counts'].get('clock_export')


def test_schema_and_sidecar_carry_the_name(tmp_path):
    PC.write_contract(plan(), 'mid', tmp_path)
    pins = json.loads((tmp_path / 'pad_clock.json').read_text())['pins']
    assert pins[0]['clock_name'] == 'kv_fwd_ck' and pins[1]['source_clock_port'] == 'ck_pad_i'
    item = lambda s: s['properties']['partition_types']['additionalProperties']['properties']['clock']['properties'][
        'pad_clock']['properties']['pins']['items']['properties']
    published = json.loads(Path(__file__).with_name('die_plan.schema.json').read_text())
    assert item(schema.SCHEMA)['clock_name'] == item(published)['clock_name']
