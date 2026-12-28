"""grt183_make.sh cfg_num reads a numeric switch from config.mk in both forms make accepts there: 'export X = N' and
'override export X = N' (the override form was skipped, so OT_DPL_DIAMOND_LIMIT_S = 0 did not turn the 3_5 limit off)."""
import subprocess
from pathlib import Path

import pytest

WRAPPER = Path(__file__).resolve().parents[2] / "physical/common_flow/grt183_make.sh"


def cfg_num(tmp_path, cfg):
    lines = WRAPPER.read_text().splitlines()
    i = next(n for n, l in enumerate(lines) if l.startswith("cfg_num()"))
    fn = "\n".join(lines[i:i + 2])          # the function as committed
    (tmp_path / "config.mk").write_text(cfg)
    r = subprocess.run(["bash", "-c", fn + '\ncfg_num OT_DPL_DIAMOND_LIMIT_S 3600'], env={"W": str(tmp_path), "PATH": "/usr/bin:/bin"},
                       capture_output=True, text=True, timeout=30)
    assert r.returncode == 0 and not r.stderr, r.stderr
    return r.stdout


@pytest.mark.parametrize("line,want", [
    ("export OT_DPL_DIAMOND_LIMIT_S = 0", "0"),
    ("override export OT_DPL_DIAMOND_LIMIT_S = 0", "0"),
    ("override  export OT_DPL_DIAMOND_LIMIT_S=7200", "7200"),
    ("# override export OT_DPL_DIAMOND_LIMIT_S = 0", "3600"),
    ("override export OT_DPL_DIAMOND_LIMIT_S_OTHER = 0", "3600"),
    ("", "3600"),
])
def test_cfg_num_forms(tmp_path, line, want):
    assert cfg_num(tmp_path, line + "\n") == want


def test_last_line_wins_across_forms(tmp_path):
    assert cfg_num(tmp_path, "export OT_DPL_DIAMOND_LIMIT_S = 3600\noverride export OT_DPL_DIAMOND_LIMIT_S = 0\n") == "0"
