"""KV-PERIOD 12-03: d2d_cal_image_production.sh D2D_TOKEN_PERIOD (one pair period).  Needs the committed token path and
link hand-off inputs; skipped in a sparse checkout without them."""
import os
import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
NEED = ['results/rtl/qwen_layer_tput_1018/compiled_L1/d2d/token_path_compiled.json.gz',
        'results/arch/qwen_split_compute_1014/res_train_decision_1015/decision.json',
        'rtl/qwen_sys/static_kv_die_20261017/qkd_kvs_tiles_hroot_ff_k.sv']
pytestmark = pytest.mark.skipif(not all((ROOT / n).is_file() for n in NEED), reason='pair image inputs not in this checkout')
ENV = dict(D2D_DIE_STAGES='7,7,7,8,8,8/95,95,93,93,93,77,77', D2D_MU='1', D2D_ROPE='1', D2D_EMB_WINDOW='1627',
           D2D_HEAD_PREPARE_EDGES='21', D2D_HOST_STAGES='158', D2D_EMB_STAGES='152', D2D_CAL_OFS='-8', D2D_ATTN_TX_SHIFT='1',
           D2D_STATUS_DELAY='213', D2D_COMPUTE_RECORD_TXD='18', D2D_ATTN_SERVICE_PAD='150')


def image(out, **kw):
    env = {k: v for k, v in os.environ.items() if not k.startswith(('D2D_', 'OT_KV_'))}
    env.update(ENV); env.update(kw)
    p = subprocess.run(['bash', 'tools/qwen_split/d2d_cal_image_production.sh', str(out)], cwd=ROOT, env=env, capture_output=True, text=True)
    return p, (out / 'd2d_cal_image.svh')


def test_default_is_the_bound_pair_image_and_the_period_option_changes_only_the_period(tmp_path):
    p, a = image(tmp_path / 'a')
    assert p.returncode == 0, p.stderr[-800:]
    hist = a.read_text()
    assert 'D2D_TOKEN_PERIOD = 293376;  // compiled token period (token path totals padded to a 768-edge multiple)' in hist
    p, b = image(tmp_path / 'b', D2D_TOKEN_PERIOD='293439', D2D_PERIOD_ALIGN='1')
    assert p.returncode == 0, p.stderr[-800:]
    one = b.read_text()
    assert re.search(r'D2D_TOKEN_PERIOD = 293439;  // compiled token period \(the pair.s ONE token period = frame T; unpadded token path \d+, link idle \d+ edges\)', one)
    strip = lambda t: [l for l in t.split('\n') if 'D2D_TOKEN_PERIOD' not in l]
    assert strip(hist) == strip(one)


def test_a_period_shorter_than_the_token_path_or_off_the_beat_is_refused(tmp_path):
    p, a = image(tmp_path / 'a', D2D_TOKEN_PERIOD='293000', D2D_PERIOD_ALIGN='1')
    assert p.returncode != 0 and not a.exists()
    assert 'shorter than the unpadded token path' in (tmp_path / 'a/program.log').read_text() + p.stderr
    p, a = image(tmp_path / 'b', D2D_TOKEN_PERIOD='293439')          # default align 768: 293439 is not a multiple
    assert p.returncode != 0 and not a.exists()
