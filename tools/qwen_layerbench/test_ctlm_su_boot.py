"""ctlm_image --su-boot: the QC su lane start program and its CROM / BTAB markers in the BOOT segment.  Contracts: the five words are
those qc_lane_boot_check builds and accepts (rule 5), the marker payloads are those the slice bench loads, every table word of the
image reads back as planned, and the image without --su-boot is what it was."""
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / 'tools'), str(ROOT / 'tools' / 'die_plan')]
import ctlm_image as CI  # noqa: E402
import dv_lower as DL  # noqa: E402
import qc_lane_boot_check as LB  # noqa: E402

SLICES = [f'{c}{k}' for c in 'WE' for k in range(6)]


def table(wait=60, slices=SLICES):
    return dict(landing_sha256='ab' * 32, slices={
        s: [dict(lane=l, wait=wait + (l >= 4) * 5 + (s[0] == 'W'), req_pad=18 * (l >= 4), wrom_pad=2) for l in range(8)] for s in slices})


def test_ids_follow_the_setid_chain_from_w5():
    assert [CI.su_boot_id(n) for n in ('W5', 'W0', 'E0', 'sl_E5', 'dvs_W4')] == [0, 5, 6, 11, 1]
    with pytest.raises(CI.CompileError):
        CI.su_boot_id('W6')


def test_words_are_the_checked_start_program_in_prog_entries_506_to_510():
    t = table()
    got = CI.su_boot(t)
    for name in SLICES:
        want = LB.start_program(t['slices'][name])
        assert [int(w, 16) for w in got['program'][name]] == want
        k = CI.su_boot_id(name)
        prog = sorted((a, p) for kind, d, a, p in got['words'] if kind == 3 and d == k)
        assert [a for a, _ in prog] == [253, 254, 255]
        back = [x for _, p in prog for x in (p & ((1 << 512) - 1), p >> 512)]
        assert back == want + [0]


def test_marker_payloads_are_the_benchs():
    tb = (ROOT / 'rtl/test/qwen_su_lane_wait/tb_new.sv').read_text()
    for kind, addr, pay in (CI.SU_BOOT_CROM, CI.SU_BOOT_BTAB):
        m = re.search(r"tk=%d;\s*ta=%d;\s*td=1024'h([0-9a-f]+)" % (kind, addr), tb)
        assert m and int(m[1], 16) == pay


@pytest.mark.parametrize('bad', ['missing_slice', 'range', 'lane', 'odd_pidx'])
def test_bad_input_is_refused(bad):
    t, pidx = table(), CI.SU_BOOT_PIDX
    if bad == 'missing_slice':
        del t['slices']['E5']
    elif bad == 'range':
        t['slices']['E5'][3]['wait'] = LB.WAIT_MAX + 1
    elif bad == 'lane':
        t['slices']['E5'].pop()
    else:
        pidx = 505
    with pytest.raises(CI.CompileError):
        CI.su_boot(t, pidx)


def build(tmp_path, monkeypatch, *extra):
    out = tmp_path / ('out%d' % len(list(tmp_path.iterdir())))
    monkeypatch.setattr(sys, 'argv', ['ctlm_image.py', '--out', str(out), *extra])
    rc = CI.main()
    return rc, out


def test_boot_segment_loads_every_table_word_then_runs_the_five_words_first(tmp_path, monkeypatch):
    t = table()
    (tmp_path / 'table.json').write_text(json.dumps(t))
    rc, plain = build(tmp_path, monkeypatch, '--tload')
    assert rc == 0 and not (plain / 'su_boot_program.json').exists()
    rc, out = build(tmp_path, monkeypatch, '--tload', '--su-boot', str(tmp_path / 'table.json'))
    assert rc == 0
    rec = json.loads((out / 'ctlm_image.json').read_text())
    boot = rec['cal']['boot']
    loads = [i for i, e in enumerate(boot) if e['label'].startswith('TLOAD')]
    su = [i for i, e in enumerate(boot) if e['label'].startswith('SU ')]
    assert [e['label'] for i, e in enumerate(boot) if i in su] == [f'SU BOOT {506 + i}' for i in range(5)]
    assert max(loads) < min(su) and [boot[i]['delta'] for i in su[1:]] == [CI.SU_BOOT_GAP] * 4
    assert [int(boot[i]['cmd'], 16) for i in su] == [DL.cmd_su(506 + i, 15) for i in range(5)]
    # every TLOAD entry, read back through its PW block, gives a planned word; all start-program words are there
    pw = [int(x, 16) for x in (out / 'program.memh').read_text().split()]
    seen = set()
    for i in loads:
        c = int(boot[i]['cmd'], 16)
        f = (c >> 4) & ((1 << 108) - 1)
        row, kind, dst, eaddr = f & 63, (f >> 6) & 7, (f >> 9) & 15, (f >> 17) & 0xFFFFFF
        seen.add((kind, dst, eaddr, sum(pw[16 * row + b] << (64 * b) for b in range(16))))
    want = CI.su_boot(t)['words']
    assert set(want) <= seen and set(CI.table_words()[0]) <= seen
    prog = json.loads((out / 'su_boot_program.json').read_text())['slices']
    assert prog == CI.su_boot(t)['program']
    verdict, bad, todo = LB.check([], 'x', {}, t, {'slices': prog})
    assert not [b for b in bad if b.startswith('rule 5')] and not [x for x in todo if 'rule 5' in x]


def test_su_boot_without_tload_is_refused(tmp_path, monkeypatch, capsys):
    (tmp_path / 'table.json').write_text(json.dumps(table()))
    rc, _ = build(tmp_path, monkeypatch, '--su-boot', str(tmp_path / 'table.json'))
    assert rc == 2 and '--tload' in capsys.readouterr().out
