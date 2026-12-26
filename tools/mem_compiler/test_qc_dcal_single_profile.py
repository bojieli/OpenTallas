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

IMAGE = ROOT / 'rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh'


def test_every_image_value_is_in_the_rom(tmp_path):
    p = S.extract(IMAGE.read_text())
    S.personalise(IMAGE.read_text(), tmp_path)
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


def _recipe(d):
    d.mkdir()
    r = d / 'r.json'
    r.write_text(json.dumps(dict(base=str(Path(*['..'] * len(d.relative_to(ROOT).parts))), files=['rtl/x.sv', I.OLD], prefer=[I.OLD])))
    return r


def test_recipe_swaps_the_sequencer_and_keeps_the_pad_module(tmp_path):
    import tempfile
    with tempfile.TemporaryDirectory(dir=ROOT) as t:
        t = Path(t)
        rec = I.install(_recipe(t / 'in'), IMAGE, t / 'out')
        r = json.loads((ROOT / rec['recipe']).read_text())
        assert I.OLD not in r['files'] + r['prefer'] and r['files'][0] == 'rtl/x.sv'
        assert (ROOT / rec['recipe']).parent.joinpath(r['base']).resolve() == ROOT
        assert all((ROOT / f).is_file() for f in r['prefer'])
        text = next((ROOT / f).read_text() for f in r['prefer'] if f.endswith('/qfd_sysface_cseq_single.sv'))
        assert re.findall(r'^module (\w+)', text, re.M) == ['qfd_sysface_cseq_single', 'qfd_sysface_land_pad']
        assert (ROOT / re.search(r'IMAGE_VIAMAP = "([^"]+)"', text)[1]).is_file()
        with pytest.raises(ValueError, match='empty folder'):
            I.install(t / 'in/r.json', IMAGE, t / 'out')
