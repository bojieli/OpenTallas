"""S81-CALVIEW 12-03: committed frame schedules carry the hashes of the tree they sit in
(tools/s81_dv/frame_schedule_fresh.py), and the current ones are exactly what the extractor produces today."""
import json
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'landed_parent')]
import frame_schedule as FS  # noqa: E402
import frame_schedule_fresh as F  # noqa: E402


def test_committed_schedules_are_fresh():
    assert F.check() == []


@pytest.mark.parametrize('rel', F.REQUIRED)
def test_current_schedule_content_is_the_extraction(rel):
    committed = json.loads((F.ROOT / rel).read_text())
    assert FS.extract(F.ROOT / committed['spec']) == json.loads(json.dumps(committed))


def _mini(tmp_path):
    """a scratch tree holding the required schedules and their sources only"""
    for rel in F.REQUIRED:
        for f in [rel, *json.loads((F.ROOT / rel).read_text())['source_sha256']]:
            d = tmp_path / f
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(F.ROOT / f, d)
    return tmp_path


def test_mutant_one_changed_source_line_fails(tmp_path):
    t = _mini(tmp_path)
    assert F.check(t, snapshots={}) == []
    src = t / 'rtl/v41die/ot_s81_cfg7_seq.sv'
    src.write_text(src.read_text() + '// one changed line\n')
    bad = F.check(t, snapshots={})
    assert len(bad) == 3 and all('ot_s81_cfg7_seq.sv' in b for b in bad), bad


def test_mutant_missing_source_and_snapshot_edit_fail(tmp_path):
    t = _mini(tmp_path)
    other = t / 'results/arch/x/y_schedule.json'
    other.parent.mkdir(parents=True)
    other.write_text(json.dumps(dict(schema=F.SCHEMA, source_sha256={'rtl/gone.sv': 'a' * 64})))
    bad = F.check(t, snapshots={})
    assert len(bad) == 1 and 'rtl/gone.sv' in bad[0], bad
    snap = {'results/arch/x/y_schedule.json': dict(sha256=F.sha(other), why='test')}
    assert F.check(t, snapshots=snap) == []
    other.write_text(other.read_text() + ' ')
    assert 'listed snapshot changed' in F.check(t, snapshots=snap)[0]
    assert 'cannot be listed' in F.check(t, snapshots={F.REQUIRED[0]: dict(sha256=F.sha(t / F.REQUIRED[0]), why='x')})[0]
