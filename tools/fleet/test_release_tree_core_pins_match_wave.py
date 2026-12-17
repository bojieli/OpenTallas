"""COUNT-AUDIT-BKSEL 12-17: a committed S81 core_pins table must be the byte-identical copy the wave built against.

dsdv_bksel_q.json in main was the 10-23 version (pins_sha 7cb52bf9eda31884) while the wave source dir -- and the unit's 5
signed records -- carry the 11-17 re-pin (pins_sha 385e2bd12cb52b63; 599 of 1803 pins moved).  With the stale copy the plan
cache reports 'pins match no plan design' and the counter drops the unit's signed credit.  Nothing in the plan records a
pins sha, so the committed manifest inputs/core_pins.sha256 (sha256sum format, taken from the wave source dir) is the
reference.  Files in the manifest that are not in the tree are tolerated here (test_release_tree_committed_pins.py owns
presence for the files the plan names); files that ARE in the tree must match.  OT_WAVE_PINS_DIR (optional) additionally
compares byte for byte against a wave source dir.
"""
import hashlib
import os
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
PINS = ROOT / 'physical/die_plan/s81/inputs/core_pins'
MANIFEST = ROOT / 'physical/die_plan/s81/inputs/core_pins.sha256'


def _manifest():
    out = {}
    for ln in MANIFEST.read_text().splitlines():
        if not ln.strip() or ln.startswith('#'):
            continue
        sha, name = ln.split(None, 1)
        out[name.strip().lstrip('*')] = sha
    return out


def _sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def test_manifest_covers_the_wave_source_dir():
    m = _manifest()
    assert len(m) >= 120, 'manifest lists %d files' % len(m)
    assert 'dsdv_bksel_q.json' in m


def test_every_committed_core_pins_file_equals_the_wave_copy():
    m = _manifest()
    present = sorted(p for p in PINS.glob('*.json'))
    assert len(present) >= 100, 'examined %d files' % len(present)
    bad = [p.name for p in present if p.name in m and _sha(p) != m[p.name]]
    assert bad == [], 'committed core_pins differ from the wave source copy: %s' % bad
    assert sum(1 for p in present if p.name in m) >= 100


def test_dsdv_bksel_q_is_the_1117_repin():
    p = PINS / 'dsdv_bksel_q.json'
    assert p.stat().st_size == 148759 and _sha(p) == _manifest()['dsdv_bksel_q.json']


@pytest.mark.skipif(not os.environ.get('OT_WAVE_PINS_DIR'), reason='no wave source dir')
def test_committed_files_are_byte_identical_to_the_wave_source_dir():
    src = Path(os.environ['OT_WAVE_PINS_DIR'])
    bad = [p.name for p in PINS.glob('*.json') if (src / p.name).is_file() and (src / p.name).read_bytes() != p.read_bytes()]
    assert bad == []
