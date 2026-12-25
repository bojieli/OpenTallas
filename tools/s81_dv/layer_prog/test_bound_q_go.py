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
        XC.compile_phase(q, s, 0, 0, q_go_lead=2)
