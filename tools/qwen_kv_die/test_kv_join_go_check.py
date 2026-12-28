import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_join_go_check as J  # noqa: E402

I = {n: i for i, (n, _, _) in enumerate(J.F.FIELDS)}


def old(go0, go1):
    return ''.join(f"  ot_qwen_tp8_pv_wide_ctl_tbf #(.FLAG_D(58){'' if g is None else f', .JOIN_GO({g})'}, .TRUNK_D(54)) pvw_{p}__u_ctl (.clk(ck[0]), .cmd(c[59:0]));\n"
                   for p, g in enumerate((go0, go1)))


def new(swap=False):
    t = ''
    for p in (0, 1):
        i = 10 * I[f'JOIN_GO.pair{p ^ swap}']
        t += f'  ot_qwen_tp8_pv_wide_ctl_tbfl #(.END_FLOOR(1)) pvw_{p}__u_ctl (.cfg_fia({{a[16], a[7:0]}}), .cfg_join(n_kvhb_f[{i + 3}:{i}]), .clk(ck[0]));\n'
    return t


VAL = {'JOIN_GO.pair0': 3, 'JOIN_GO.pair1': 3}


def test_three_passes_in_both_forms():
    assert J.check(old(3, 3))[0] == []
    assert J.check(new(), VAL)[0] == []


@pytest.mark.parametrize('text, values, depth, what', [
    (old(None, None), None, 2, 'not set'), (old(3, None), None, 2, 'pvw_1__u_ctl'), (old(2, 3), None, 2, 'JOIN_GO 2'), (old(3, 3), None, 3, 'at least 4'),
    (old(2, 2), None, 1, 'JOIN_GO 2'), (new(), None, 2, 'no value file'), (new(), dict(VAL, **{'JOIN_GO.pair1': 2}), 2, 'JOIN_GO 2'),
    (new(), {'JOIN_GO.pair0': 3}, 2, 'JOIN_GO None'), (new(True), VAL, 2, 'expected the boot field'), (old(3, 3).splitlines()[0], None, 2, '0 instances')])
def test_everything_else_is_refused(text, values, depth, what):
    assert what in '\n'.join(J.check(text, values, depth)[0])
