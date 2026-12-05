"""router_tech_rules: opt-in PRL column for M4/M5 (deck M4.S.5/M5.S.5); default off; limitation record present."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import router_tech_rules as R  # noqa: E402

TECH = """LAYER M4
  TYPE ROUTING ;
 SPACING 0.024 ;
  SPACINGTABLE
 PARALLELRUNLENGTH 0.0
 WIDTH 0.0 0.024
 WIDTH 0.025 0.072 ;
END M4
LAYER M5
  SPACINGTABLE
 PARALLELRUNLENGTH 0.0
 WIDTH 0.0 0.024
 WIDTH 0.025 0.072 ;
END M5
LAYER M6
  SPACINGTABLE
 PARALLELRUNLENGTH 0.0
 WIDTH 0.0 0.032
 WIDTH 0.033 0.072 ;
END M6
"""


def test_patch_adds_prl_column_on_m4_m5_only():
    out, st = R.patch(TECH)
    assert st == {"M4": "patched", "M5": "patched"}
    assert out.count("PARALLELRUNLENGTH 0.0 0.043") == 2
    assert "WIDTH 0.0 0.025 0.024" in out and "WIDTH 0.025 0.072 0.072 ;" in out
    m6 = out[out.index("LAYER M6"):]
    assert "PARALLELRUNLENGTH 0.0\n WIDTH 0.0 0.032" in m6               # M6 untouched


def test_m6_cannot_fire_and_is_reported():
    _, st = R.patch(TECH, ("M6",))
    assert "already >= deck" in st["M6"]


def test_default_off_returns_platform_tech(tmp_path):
    t = tmp_path / "t.lef"
    t.write_text(TECH)
    assert R.kit_hook({}, t, tmp_path) == str(t)
    assert R.kit_hook({R.ENV: ""}, t, tmp_path) == str(t)
    p = R.kit_hook({R.ENV: "prl"}, t, tmp_path)
    assert p != str(t) and "0.043" in Path(p).read_text() and (tmp_path / "router_tech_rules.json").exists()
    assert t.read_text() == TECH                                          # platform file never edited


def test_limitation_record_lists_blind_rules():
    names = " ".join(x["rule"] for x in R.limitations()["not_modelled"])
    assert "V4.M5.AUX.2" in names and "core-internal" in names
