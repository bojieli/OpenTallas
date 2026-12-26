"""boot_then_emb.py check must fail when an order run left no file."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import boot_then_emb as BTE  # noqa: E402

STEP = 2304


def check(tmp_path, names):
    order = tmp_path / 'order'
    order.mkdir()
    for n in names:
        (order / f'{n}.txt').write_text('LAST 0\nR 100000 0\nBOOT PASS\n')
    (tmp_path / 'reads').write_text('')
    (tmp_path / 'lat').write_text('')
    return subprocess.run([sys.executable, str(HERE / 'boot_then_emb.py'), 'check', str(order), str(tmp_path / 'reads'),
                           str(tmp_path / 'lat'), str(STEP)], capture_output=True, text=True).stdout


def test_sixty_runs_per_phase():
    assert len(BTE.expected(64)) == 4320 and len(BTE.expected(STEP)) == 120


def test_complete_set_is_not_reported(tmp_path):
    assert 'order runs:' not in check(tmp_path, BTE.expected(STEP))


def test_missing_run_fails(tmp_path):
    out = check(tmp_path, sorted(BTE.expected(STEP))[1:])
    assert 'order runs: 1 of 120 missing, 0 unexpected' in out and out.rstrip().endswith('BOOT-THEN-EMB FAIL')
