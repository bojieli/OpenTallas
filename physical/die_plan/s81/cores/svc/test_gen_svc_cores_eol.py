"""attn_hcore generated LEF stub: no signal pin has M5 OBS inside its line-end keep-out (C-VIEW-OBS-PIN-ABUT, 581 pins before)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[4] / "tools" / "die_plan"))
import gen_svc_cores as G  # noqa: E402
import abstract_exact as AE  # noqa: E402


def test_stub_has_no_m5_eol_pins(tmp_path):
    f = tmp_path / "s.lef"
    f.write_text(G.lef_text(G.pins()))
    assert AE.pin_eol_findings(f).get("M5", {}).get("pins", 0) == 0
