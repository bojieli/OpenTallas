"""ROM content and recipe of qfd_sysface_cseq_single_rom."""
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'tools/mem_compiler'), str(ROOT / 'tools/qwen_static_kv/qc_dcal_rom')]
import install_single as I
import qc_dcal_single_profile as S
import rom_gen

F = S.F

IMAGE = ROOT / 'rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh'


def face(p, first=0, period=0, starts=None, ext=0):
    """face ROM of image values p, with one value changed on request."""
    s = starts or p['START']
    t = [(s[0] + F.GO_OFS, 5, 128), (s[0] + 275, 0, 65)] + [(x + F.GO_OFS, 0, 64 | i + 2) for i, x in enumerate(s[1:])]
    ev = dict(first_token=p['FIRST_OFS'] - F.GO_OFS + first, T=t + [(p['PERIOD'] + period, 1, 4)])
    return F.viamap(F.build(ev, F.bench_program(), t_gap_ext=ext)[0])


def test_every_image_value_is_in_the_rom(tmp_path):
    p = S.extract(IMAGE.read_text())
    S.personalise(IMAGE.read_text(), face(p), tmp_path)
    assert (tmp_path / 'sys_face_cfg.viamap.hex').read_text() == face(p)
    w = rom_gen.read_hex(tmp_path / 'qc_dcal_single.hex')
    lo, hi = [x & 0xffffffff for x in w], [x >> 32 for x in w]
    assert lo[:32] == p['TX'] and hi[:32] == p['RX']
    assert [x for a in zip(lo[32:50], hi[32:50]) for x in a] == p['START']
    assert (lo[50:54], hi[50:54]) == ([p['PERIOD'], p['RX_SEG1'], p['RX_SEG2'], p['ADM_LEN']], [p['TX_SEG1'], p['TX_SEG2'], p['ADM_OFS'], p['FIRST_OFS']])
    assert w[54:] == [0] * 10


def test_bad_images_are_refused():
    p = S.extract(IMAGE.read_text())
    for chg in (dict(START=[1] + p['START'][1:]), dict(PERIOD=p['START'][-1] + 3), dict(ADM_OFS=70), dict(FIRST_OFS=p['ADM_OFS'])):
        with pytest.raises(ValueError):
            S.pack({**p, **chg})


def test_face_calendar_of_another_image_is_refused(tmp_path):
    p = S.extract(IMAGE.read_text())
    s = p['START']
    late = s[:20] + [s[20] + 1] + s[21:]
    for kw, word in ((dict(first=1), 'first token'), (dict(period=1), 'period'), (dict(starts=late), 'at run 20'), (dict(starts=s[:20] + s[21:]), '35 runs for 36')):
        with pytest.raises(ValueError, match=word):
            S.personalise(IMAGE.read_text(), face(p, **kw), tmp_path / 'x')
    assert not (tmp_path / 'x').exists()


def test_17_bit_gaps_of_the_token_calendar(tmp_path):
    p = S.extract(IMAGE.read_text())
    s = [p['START'][0] + 17405 * i for i in range(36)]
    q = {**p, 'START': s, 'PERIOD': s[-1] + 2 * 16384 + 100}
    S.check_face(q, S.read_face(face(q, ext=3), 3))
    late = s[:20] + [s[20] + 16384] + s[21:]                              # exactly the bit a 14-bit reader loses
    for rom, ext in ((face(q, ext=3), 0), (face(q, starts=late, ext=3), 3), (face(q, period=16384, ext=3), 3)):
        with pytest.raises(ValueError):
            S.check_face(q, S.read_face(rom, ext))
    S.personalise(IMAGE.read_text(), face(p, ext=3), tmp_path / 'x', t_gap_ext=3)
    assert json.loads((tmp_path / 'x/qc_dcal_single.personalisation.json').read_text())['face_t_gap_bits'] == 17
    e = F.entry(100, 1, 1, 0, 4, rep=9)                                    # a burst has no meaning in the wide calendar
    rows = {F.BOOT_BASE: F.TARGET['FIRST'] << 68, F.BOOT_BASE + 1: F.TARGET['T'] << 68 | e, F.BOOT_BASE + 2: 15 << 68}
    S.read_face(F.viamap(rows))
    with pytest.raises(ValueError, match='burst'):
        S.read_face(F.viamap(rows), 3)


def _recipe(d):
    d.mkdir()
    r = d / 'r.json'
    r.write_text(json.dumps(dict(base=str(Path(*['..'] * len(d.relative_to(ROOT).parts))), files=['rtl/x.sv', I.OLD], prefer=[I.OLD])))
    return r


def test_recipe_swaps_the_sequencer_and_keeps_the_pad_module(tmp_path):
    import tempfile
    with tempfile.TemporaryDirectory(dir=ROOT) as t:
        t = Path(t)
        fr = t / 'face.hex'
        fr.write_text(face(S.extract(IMAGE.read_text())))
        rec = I.install(_recipe(t / 'in'), IMAGE, fr, t / 'out')
        r = json.loads((ROOT / rec['recipe']).read_text())
        assert I.OLD not in r['files'] + r['prefer'] and r['files'][0] == 'rtl/x.sv'
        assert (ROOT / rec['recipe']).parent.joinpath(r['base']).resolve() == ROOT
        assert all((ROOT / f).is_file() for f in r['prefer'])
        text = next((ROOT / f).read_text() for f in r['prefer'] if f.endswith('/qfd_sysface_cseq_single.sv'))
        assert re.findall(r'^module (\w+)', text, re.M) == ['qfd_sysface_cseq_single', 'qfd_sysface_land_pad']
        assert (ROOT / re.search(r'IMAGE_VIAMAP = "([^"]+)"', text)[1]).is_file()
        with pytest.raises(ValueError, match='empty folder'):
            I.install(t / 'in/r.json', IMAGE, fr, t / 'out')
