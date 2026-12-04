"""The committed HEAD schedule copies agree with the generated authority, and the check catches a divergence."""
import json, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/s81_head'))
import head_sched_authority as H  # noqa: E402


class A:
    plan = sidecar = None


def test_committed_copies_agree():
    assert H.check(A) == 0


def test_stale_lane_copy_is_caught(tmp_path, monkeypatch):
    lat = tmp_path / 'lat'; shutil.copytree(H.LAT, lat)
    d = json.loads((lat / 's81_head_latency.json').read_text()); d['lanes']['chE0_h']['cycles'] -= 1
    (lat / 's81_head_latency.json').write_text(json.dumps(d))
    monkeypatch.setattr(H, 'LAT', lat)
    assert H.check(A) == 1


def test_changed_authority_lane_is_caught(tmp_path, monkeypatch):
    a = json.loads(H.AUTH.read_text()); a['lanes']['m0S_tx'] += 1
    p = tmp_path / 'a.json'; p.write_text(json.dumps(a)); monkeypatch.setattr(H, 'AUTH', p)
    assert H.check(A) == 1
