"""The kit generators load master_slice.py by path (_ms()); that must work with tools/die_plan off sys.path."""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
GENERATORS = [
    "physical/die_plan/hbm/cores/harden/gen_core_kit.py",
    "physical/die_plan/s81/cores/eng/gen_core_kit.py",
    "physical/die_plan/s81/cores/svc/gen_core_kit_s81.py",
    "physical/die_plan/s81/cores/legacy/gen_core_kit_legacy.py",
    "physical/die_plan/qwen_kvsys/cores/harden/gen_core_kit_kv.py",
]


@pytest.mark.parametrize("gen", GENERATORS)
def test_generator_loads_master_slice_without_pythonpath(gen):
    # -I: no PYTHONPATH, no current directory; a fresh process so nothing imported by pytest is reused
    code = "import runpy, sys; ms = runpy.run_path(sys.argv[1])['_ms'](); assert ms.PW.__name__ == 'pin_width'"
    r = subprocess.run([sys.executable, "-I", "-c", code, str(ROOT / gen)], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr[-2000:]
