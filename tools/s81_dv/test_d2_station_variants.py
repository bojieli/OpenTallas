"""The committed *_d2.sv column modules are what d2_station_variants.py writes, and differ from the base in station names only."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/s81_dv'))
import d2_station_variants as D  # noqa: E402


def test_committed_files_are_current():
    assert subprocess.run([sys.executable, str(ROOT / 'tools/s81_dv/d2_station_variants.py'), '--check']).returncode == 0


def test_only_station_names_change():
    V = D.json.loads(D.MAP.read_text())
    assert len(V) == 9 and sum(len(v['types']) for v in V.values()) == 139
    for name, v in V.items():
        stem = D.FILES[re.match(r'col_(h\d+)_', name)[1]]
        text = (ROOT / (stem + '.sv')).read_text()
        base = D.variant_text(text, v['base'], dict(v, exchanges={}))
        new = D.variant_text(text, name, v).replace('module ' + name, 'module ' + v['base'], 1)
        diff = [(a, b) for a, b in zip(base.split('\n'), new.split('\n')) if a != b]
        assert len(diff) == len(v['exchanges'])
        for a, b in diff:
            inst = re.search(r'(u_t\d+(?:__payload)?)\s*\(', a)[1]
            old, deeper = v['exchanges'][inst]
            assert a.replace(old + ' ' + inst, deeper + ' ' + inst) == b
