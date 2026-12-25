"""12-25: the go lead of the FP8 phases is read from the bound columns, never from an environment variable."""
import sys
from pathlib import Path

import pytest

sys.path[:0] = [str(Path(__file__).resolve().parents[k]) for k in (0, 1)] + [str(Path(__file__).resolve().parents[2] / 's81_static_control')]
import bound_q_go as Q  # noqa: E402
import xs_calendar as XC  # noqa: E402

M = Q.ELEM
SRC = f"""module {M} #(parameter MTP = 0) (input clk);
endmodule
module {M}_gb_he #(
    parameter integer MTP = 0,
    parameter integer GO_BOUNDARY = 1,  // registers go
    parameter integer CGR = 0
) (input clk);
endmodule
"""


def bind(tmp, **cols):
    (tmp / 'elem.sv').write_text(SRC)
    for name, insts in cols.items():
        (tmp / f'col_{name}.sv').write_text('module c(input clk);\n' + '\n'.join(f'    {i} (.clk(clk));' for i in insts) + '\nendmodule\n')
    return tmp


def test_default_and_instance_parameter(tmp_path):
    assert Q.lead(bind(tmp_path, a=[f'{M}_gb_he u_c0', f'{M}_gb_he #(.MTP(1), .GO_BOUNDARY(1)) u_c1'])) == 1
    assert Q.lead(bind(tmp_path, a=[f'{M} u_c0', f'{M}_gb_he #(.GO_BOUNDARY(0)) u_c1'])) == 0


def test_a_mix_stops_within_a_column_and_between_columns(tmp_path):
    with pytest.raises(ValueError, match='with and without'):
        Q.lead(bind(tmp_path, a=[f'{M}_gb_he u_c0', f'{M} u_c1']))
    with pytest.raises(ValueError, match='with and without'):
        Q.lead(bind(tmp_path, a=[f'{M}_gb_he u_c0'], b=[f'{M} u_c1']))


def test_unknown_stops(tmp_path):
    for cols in (dict(a=[]), dict(a=[f'{M}_gb_he #(.GO_BOUNDARY(GB)) u_c0']), dict(a=[f'{M}_new u_c0'])):
        with pytest.raises(ValueError):
            Q.lead(bind(tmp_path, **cols))


def test_only_the_launch_row_of_fp8_phases_moves(monkeypatch):
    monkeypatch.setenv('OT_XS_Q_CPR', '1')                                # the old switch has no effect any more
    s = [1 | (i % 4) << 1 | 3 << 12 for i in range(64)]
    q, bf = [2048 << 1 | 64 << 14, 0], [1 | 1024 << 1 | 64 << 14, 0]
    launch = lambda c: [t for t, r in c['rows'].items() if 'launch' in r]
    rest = lambda c: {t: {k: v for k, v in r.items() if not k.startswith('launch')} for t, r in c['rows'].items()
                      if set(r) - {'launch', 'launch_tag'}}
    a, b = XC.compile_phase(q, s, 0, 0), XC.compile_phase(q, s, 0, 0, q_go_lead=1)
    assert launch(b) == [launch(a)[0] - 1] and rest(a) == rest(b)
    w = [1 | 0xF << 4] * 64
    assert XC.compile_phase(bf, w, 0, 0)['packed'] == XC.compile_phase(bf, w, 0, 0, q_go_lead=1)['packed']
    with pytest.raises(ValueError):
        XC.compile_phase(q, s, 0, 0, q_go_lead=16)                       # 47 edges after the configuration


def test_the_earliest_word_of_the_slice_sets_the_lead():
    assert Q.command_lead(1, dict(a=[0, 2], b=[-3, 1])) == 4 and Q.command_lead(1, dict(a=[2, 3])) == 0
    with pytest.raises(ValueError, match='simulated up to 7'):
        Q.command_lead(1, dict(a=[-4, 0], b=[0, 3]))
    for spans in ({}, dict(a=None)):
        with pytest.raises(ValueError):
            Q.command_lead(1, spans)


def test_configuration_goes_with_the_go_in_a_pipeline():
    s = [1 | (i % 4) << 1 | 3 << 12 for i in range(64)]
    q = [2048 << 1 | 64 << 14, 0]
    at = lambda c, k: [t for t, r in sorted(c['rows'].items()) if k in r]
    a, b = (XC.compile_pipeline(q * 1, s, [0], 0, 256, cfg_lead=52, q_go_lead=n) for n in (0, 4))
    for k in ('launch', 'cfg', 'accept_tag'):
        assert at(b, k) == [t - 4 for t in at(a, k)], k
    assert at(b, 'stream_req') == at(a, 'stream_req') and [p['D'] for p in a['phases']] == [p['D'] for p in b['phases']]


def test_the_die_compile_takes_the_lead_from_the_frames():
    src = (Path(__file__).resolve().parents[1] / 'dv_layer_compile.py').read_text()
    assert "ctx['q_go_lead'] = LXS.q_command_lead(die, sl, ctx['q_go_boundary'])" in src


@pytest.mark.parametrize('mode', ['pipeline', 'serial'])
def test_the_wq_b_calendar_takes_the_lead(mode):
    import xs_wqb_die as WD
    s = [1 | (i % 4) << 1 | 3 << 12 for i in range(64)]
    q = [2048 << 1 | 64 << 14, 0]
    a, b = (WD.wqb_calendar(q, s, [0], mode=mode, period=600, q_go_lead=n) for n in (0, 2))
    assert a['packed'] != b['packed'] and [p['abs_launch'] for p in a['phases']] == [p['abs_launch'] for p in b['phases']]


def test_configuration_closer_to_the_go_than_52_stops_the_calendar():
    """bound columns fault from 46 edges on; 48 is the measured limit, 52 the rule"""
    import xs_wqb_die as WD
    s = [1 | (i % 4) << 1 | 3 << 12 for i in range(64)]
    q = [2048 << 1 | 64 << 14, 0]
    WD.wqb_calendar(q, s, [0], mode='pipeline', period=600, cfg_lead=52, q_go_lead=4)
    for lead in (48, 51):
        with pytest.raises(Exception, match='pipe_cfg_lead_ge_min'):
            WD.wqb_calendar(q, s, [0], mode='pipeline', period=600, cfg_lead=lead, q_go_lead=4)


def test_every_calendar_call_of_the_die_compile_passes_the_lead():
    """these calls once took the lead from an environment variable; one without the argument launches a bound die too late"""
    import re
    here = Path(__file__).resolve().parent
    for f in ('xs_place.py', 'lower_xs.py', 'aproj_native.py', 'xs_field_calendar.py'):
        calls = [ln for ln in (here / f).read_text().splitlines()
                 if re.search(r'(?<!def )\b(compile_phase|compile_pipeline|wqb_calendar)\(', ln) and not ln.lstrip().startswith('#')]
        assert calls and all('q_go_lead' in ln for ln in calls), (f, calls)


def test_the_field_calendar_hook_hands_the_lead_on(monkeypatch):
    import xs_field_calendar as XF
    seen = {}

    def ops(*a, **k):
        seen.update(k)
        return dict(cals=[], skipped={})
    monkeypatch.setattr(XF, 'compile_ops', ops)
    XF.emit_files(None, dict(op=next(iter(XF.FLOORS))), dict(fixtures='x', q_go_lead=3), 0)
    assert seen['q_go_lead'] == 3
