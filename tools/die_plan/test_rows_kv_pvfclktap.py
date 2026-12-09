import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pvfclktap as R  # noqa: E402


def test_far_pins_ignores_clk_and_uses_manhattan():
    pins = [dict(name="a", xy_um=[0.0, 0.0]), dict(name="b", xy_um=[1000.0, 0.0])]
    taps = [("clk", 1000.0, 0.0), ("clk_t1", 100.0, 150.0)]
    assert R.far_pins(pins, taps, 300.0) == [("b", [1000.0, 0.0], 1050.0)]


def test_bare_dir_refused(tmp_path):
    (tmp_path / "p.json").write_text("{}")
    with pytest.raises(SystemExit, match="core_conns"):
        R.main([str(tmp_path / "p.json"), str(tmp_path / "o.json"), str(tmp_path / "r.json"), "--tools", str(tmp_path)])
