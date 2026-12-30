"""packed_input_delay accepts ot_dp_dly_keep as the fixed packed delay it is (KV pv18 v1e), and nothing else new."""
import re
from pathlib import Path

import pytest

import bind_pad_tail_split as TS
import kit_istations as K

HERE = Path(__file__).resolve().parent


def _module(text, name):
    m = re.search(r'^module ' + name + r' #\(.*?^endmodule', text, re.M | re.S)
    assert m, name
    return m.group(0)


def _plain(body):
    """module body without comments, the store-complement branch (OT_DLY_CPL, internal polarity only) and (* keep *)"""
    body = re.sub(r'//[^\n]*', '', body)
    body = re.sub(r'`ifdef OT_DLY_CPL.*?`else(.*?)`endif', r'\1', body, flags=re.S)
    body = body.replace('(* keep *)', '')
    return re.sub(r'\s+', '', body)


def test_keep_cell_is_dly_plus_keep():
    dly = _module((HERE / 'bind.py').read_text(), 'ot_dp_dly')
    keep = _module(TS.KEEP_CELL, 'ot_dp_dly_keep')
    assert '(* keep *) reg' in keep
    assert _plain(keep) == _plain(dly).replace('moduleot_dp_dly#', 'moduleot_dp_dly_keep#')
    assert 'rst' not in _plain(keep)


BUS = dict(name='x', dir='in')


def _rtl(master='ot_dp_dly_keep', w=9, d=6, extra=''):
    return ('    ot_dp_st #(.W(8)) u_bin_x (.clk(clk), .rst_n(rst_n), .d(x[7:0]), .ea(x[8]), .q(x_b), .eq(x_eb));\n'
            f'    {master} #(.W({w}), .D({d})) u_lpad_x (.clk(clk), .d({{x_eb, x_b}}), .q({{x_eq, x_q}}));\n' + extra)


COPY = ('    ot_dp_dly_keep #(.W(9), .D(6)) u_lpad_x__dst0 (.clk(clk), .d({x_eb, x_b}), .q({c_eq, c_q}));\n')


@pytest.mark.parametrize('master', ['ot_dp_dly', 'ot_dp_dly_keep'])
def test_accepted_with_its_own_master(master):
    r = K.packed_input_delay('t', BUS, _rtl(master), 8, 4)
    assert (r['master'], r['width'], r['depth']) == (master, 9, 6)
    assert r['stage_registers'] == [f'u_lpad_x.r[{j}]' for j in range(6)]


def test_relay_branch_copy_stays_a_separate_instance():
    r = K.packed_input_delay('t', BUS, _rtl(extra=COPY), 8, 4)
    assert r['instance'] == 'u_lpad_x'
    assert not any('__dst0' in s for s in r['stage_registers'])


@pytest.mark.parametrize('rtl', [
    _rtl('ot_dp_dly_other'),
    _rtl('ot_dp_dly_keepx'),
    _rtl(w=10),
    _rtl(d=0),
    _rtl(extra=_rtl('ot_dp_dly').splitlines()[1] + '\n'),
], ids=['unknown-master', 'suffixed-master', 'width', 'depth', 'two-delays'])
def test_still_refused(rtl):
    with pytest.raises(ValueError):
        K.packed_input_delay('t', BUS, rtl, 8, 4)
