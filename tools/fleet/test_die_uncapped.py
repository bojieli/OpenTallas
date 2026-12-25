"""DIEUNCAP_1201: the full-die detailed-route exemption from the die memory cap is per-job and explicit."""
import re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'die_region_drt'))


def test_ot_heavy_exemption_is_gated():
    s = (HERE / 'ot-heavy').read_text()
    assert 'DIEUNCAP_1201' in s and 'OT_DIE_MEM_UNCAPPED:-0}"' in s and '*OT_DIE_MEM_UNCAPPED=1*' in s
    assert re.search(r'\*region_drt\*\|\*/run\.sh\*', s)           # only the full-die DRT job class
    assert '_tot - 48' in s
    assert s.index('DIEUNCAP_1201') < s.index('export OT_HEAVY_DIE_CAP_GB="$_dc"')
    assert s.index('_dieclass" = 1') < s.index('DIEUNCAP_1201')       # inside the die-class branch only
    assert subprocess.run(['bash', '-n', str(HERE / 'ot-heavy')]).returncode == 0


def test_run_sh_drops_limit_only_when_flag_set():
    t = (HERE.parent / 'die_region_drt' / 'region_drt.py').read_text()
    assert 'OT_DIE_MEM_UNCAPPED:-0}}" = 1' in t and '--memory-swap={a.mem}g' in t
