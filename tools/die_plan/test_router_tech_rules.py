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


def test_kit_default_is_the_s81_wing_kit_only():
    for tn in ("ot_s81_bfwing__t1",):
        assert R.setting(tn, {}) == "prl"
        assert R.setting(tn, {R.ENV: "off"}) == "" and R.setting(tn, {R.ENV: "0"}) == ""
    for tn in ("col_h9_r2__t1__clce45cab5__pv2833ee2b", "ot_s81_bftile__t1", "leaf_t74__t1", "sle_su_l0__cl086d85ba", "kv3_pc_v1", None):
        assert R.setting(tn, {}) == "" and R.setting(tn, {R.ENV: ""}) == ""
        assert R.setting(tn, {R.ENV: "prl"}) == "prl"
    import pytest
    with pytest.raises(SystemExit):
        R.setting("col_x", {R.ENV: "typo"})


def test_stage_off_writes_nothing_and_on_stages_the_tool(tmp_path):
    assert R.stage(tmp_path, "") == [] and not list(tmp_path.iterdir())
    lines = R.stage(tmp_path, "prl")
    assert (tmp_path / "router_tech_rules.py").read_text() == Path(R.__file__).read_text()
    assert "export OT_ROUTER_TECH_RULES = prl" in lines
    tl = [ln for ln in lines if "TECH_LEF" in ln]
    assert tl == ["override export TECH_LEF := $(shell python3 -I /work/router_tech_rules.py kit-tech --kit /work)"]


def test_kit_tech_writes_once_and_fails_closed(tmp_path, capsys):
    t = tmp_path / "t.lef"
    t.write_text(TECH.replace("0.032", "0.024"))          # M4 + M5 patchable (M6 row irrelevant: only PRL_LAYERS are required)
    p = R.kit_tech(tmp_path, t)
    assert p == str(tmp_path / R.KIT_LEF) and Path(p).read_text().count("0.043") == 2 and (tmp_path / R.KIT_RECEIPT).exists()
    import os
    os.utime(p, (1, 1))
    assert R.kit_tech(tmp_path, t) == p and os.stat(p).st_mtime == 1          # unchanged -> not rewritten (make sees no new input)
    assert R.main(["kit-tech", "--kit", str(tmp_path), "--tech", str(t)]) == 0 and capsys.readouterr().out.strip() == p
    bad = tmp_path / "bad"
    bad.mkdir()
    assert R.kit_tech(bad, tmp_path / "missing.lef") == str(bad / R.KIT_FAIL) and not (bad / R.KIT_FAIL).exists()
    u = tmp_path / "u.lef"
    u.write_text("LAYER M4\nEND M4\n")                                        # no table: must not pass as a patched tech
    assert R.kit_tech(bad, u) == str(bad / R.KIT_FAIL) and not (bad / R.KIT_LEF).exists()
