"""S81-CALVIEW 12-03: every committed col frame band plan file is reproduced byte for byte by its recorded recipe
(tools/s81_dv/frame_plan_regen.py); one changed line fails."""
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame_plan_events as FPE  # noqa: E402
import frame_plan_regen as R  # noqa: E402


@pytest.fixture(scope='module', params=R.MASTERS)
def regen(request, tmp_path_factory):
    m = request.param
    return m, R.regenerate(m, tmp_path_factory.mktemp(m))


def test_committed_files_reproduce(regen):
    m, d = regen
    assert R.compare(m, d, R.ROOT / R.PLAN) == []


@pytest.mark.parametrize('suffix', ['_kit.sv', '.sv', '_kit_cr.sv'])
def test_mutant_one_changed_line_fails(regen, tmp_path, suffix):
    m, d = regen
    for f in R.files(m):
        shutil.copy(R.ROOT / R.PLAN / f, tmp_path / f)
    victim = tmp_path / f'{m}_l4_lp_plan{suffix}'
    lines = victim.read_text().split('\n')
    i = next(i for i, l in enumerate(lines) if ' u_t0 (' in l)
    lines[i] += ' // hand edit'
    victim.write_text('\n'.join(lines))
    bad = R.compare(m, d, tmp_path)
    assert len(bad) == 1 and bad[0].startswith(victim.name) and '2 diff lines' in bad[0], bad


def test_mutant_replay_without_ifn_fails(regen, tmp_path):
    """the 11-15 gap this check found: the replay without --ifn 0 is not the committed kit (16 split calls)"""
    m, d = regen
    kit = f'{m}_l4_lp_plan_kit.sv'
    committed = (R.ROOT / R.PLAN / kit).read_text()
    assert committed.count('#(.OLAT(1), .IFN(0))') == FPE.N_ROMQ
    (tmp_path / kit).write_text((d / kit).read_text().replace('#(.OLAT(1), .IFN(0))', '#(.OLAT(1))'))
    for f in R.files(m):
        if f != kit:
            shutil.copy(R.ROOT / R.PLAN / f, tmp_path / f)
    bad = R.compare(m, d, tmp_path)
    assert len(bad) == 1 and '32 diff lines' in bad[0], bad


def test_default_replay_unchanged_and_twin_events_keep_instance_lines():
    src = '\n'.join(['    ot_v41_rom_elem_q_qxpq_w10 u_e%d (.xs_v(a), .xs_sv({n1}), .go(g));' % k for k in range(16)])
    assert FPE.romq_split(src)[0].count('_gb_split #(.OLAT(1)) u_e') == 16
    assert FPE.romq_split(src, 0)[0].count('_gb_split #(.OLAT(1), .IFN(0)) u_e') == 16
    band = ('module col_h9_l4_lp_r0 x\n    ot_s81_cfg7_seq u_s0 (.st({n2, n1}));\n'
            '    ot_s81_sstn_base566 u_t0 (.c0({n2, n1}), .ck(ck), .rs(rs));\n') * 1
    two = band + band.replace('_r0 x', '_r0_nx x')
    out, n = FPE.col_st(two, 'col_h9', 2, own_line=True)
    assert n == 2 and out.count('\n    ot_s81_sstn_base566 u_t0 (.c0(cst_st_s1), ') == 2
    inline, _ = FPE.col_st(two, 'col_h9', 2)
    assert inline.count('\n') == two.count('\n')
    assert inline.replace(' ot_s81_sstn_base566 u_t0', '\n    ot_s81_sstn_base566 u_t0') == out
