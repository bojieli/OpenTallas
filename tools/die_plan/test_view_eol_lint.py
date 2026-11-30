"""view_eol_lint: M5 acceptance metric = kit_preflight col_view_eol count; stub repaired in place; separate OBS stays EOL-REMAINS; clean view untouched;
form() hook fails a view that still has M5 EOL pins."""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import view_eol_lint as VL  # noqa: E402

HEAD = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 100 BY 50 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT  0 20 0.084 20.024 ;
    END
  END a
"""


def lef(obs):
    return HEAD + "  OBS\n    LAYER M5 ;\n" + "".join(f"     RECT  {r} ;\n" for r in obs) + "  END\nEND core\n"


def test_stub_is_repaired_in_place(tmp_path):
    p = tmp_path / "v.lef"
    p.write_text(lef(["0.016 20 0.131 20.024", "0.5 20 3 20.024"]))
    assert VL.m5_count(p) == 1
    r = VL.enforce(p)
    assert r["verdict"] == "FIXED" and r["moved"] == 1 and r["changed"] and VL.m5_count(p) == 0


def test_clean_view_is_byte_identical(tmp_path):
    p = tmp_path / "v.lef"
    p.write_text(lef(["0.5 20 3 20.024"]))
    sha = hashlib.sha256(p.read_bytes()).hexdigest()
    r = VL.enforce(p)
    assert r["verdict"] == "OK" and not r["changed"] and hashlib.sha256(p.read_bytes()).hexdigest() == sha


def test_separate_obs_in_keepout_is_not_touched(tmp_path):
    p = tmp_path / "v.lef"
    p.write_text(lef(["0.1 20 3 20.024"]))
    assert VL.m5_count(p) == 1
    sha = hashlib.sha256(p.read_bytes()).hexdigest()
    r = VL.enforce(p)
    assert r["verdict"] == "EOL-REMAINS" and not r["changed"] and hashlib.sha256(p.read_bytes()).hexdigest() == sha


def test_m4_findings_report_only(tmp_path):
    p = tmp_path / "v.lef"
    p.write_text(lef(["0.5 20 3 20.024"]).replace("LAYER M5 ;\n        RECT  0 20 0.084", "LAYER M4 ;\n        RECT  0 20 0.084").replace("  OBS\n    LAYER M5", "  OBS\n    LAYER M4").replace("0.5 20 3 20.024", "0.016 20 0.131 20.024"))
    assert VL.m5_count(p) == 0 and VL.enforce(p)["verdict"] == "OK"


def test_matches_kit_preflight_count(tmp_path):
    import kit_preflight as KP
    p = tmp_path / "v.lef"
    p.write_text(lef(["0.016 20 0.131 20.024"]))
    assert VL.m5_count(p) == KP.lef_m5_eol_pins(p.read_text()) == 1


def test_off_switch(tmp_path, monkeypatch):
    p = tmp_path / "v.lef"
    p.write_text(lef(["0.016 20 0.131 20.024"]))
    monkeypatch.setenv("OT_VIEWEOL", "off")
    assert VL.enforce(p)["verdict"] == "OK" and VL.m5_count(p) == 1


def test_form_hook_records_lint_and_stays_ok(tmp_path):
    import json
    import test_abstract_exact as T
    import abstract_exact as AE
    b, d, o, r = (tmp_path / n for n in ("b.lef", "d.lef", "o.lef", "r.json"))
    b.write_text(T.blanket())
    d.write_text(T.exact())
    assert AE.form(b, d, o, r, "M4,M5", None) == 0
    rec = json.loads(r.read_text())
    assert rec["view_eol_lint"]["verdict"] == "OK" and rec["verdict"] == "OK"


def test_form_hook_fails_view_with_remaining_m5_eol(tmp_path, monkeypatch):
    import json
    import test_abstract_exact as T
    import abstract_exact as AE
    b, d, o, r = (tmp_path / n for n in ("b.lef", "d.lef", "o.lef", "r.json"))
    b.write_text(T.blanket())
    d.write_text(T.exact())
    monkeypatch.setattr(VL, "lint", lambda path, layers=None: {"M5": {"pins": 2, "shapes": 2, "example": []}})
    monkeypatch.setattr(AE, "pin_eol_fix", lambda a, b_, layers=None: {"moved": 0, "before": {}, "after": {"M5": {"pins": 2}}})
    assert AE.form(b, d, o, r, "M4,M5", None) == 2
    assert json.loads(r.read_text())["view_eol_lint"]["verdict"] == "EOL-REMAINS"


def test_extend_moves_the_whole_own_track_chain_only(tmp_path):
    src, out = tmp_path / "v.lef", tmp_path / "o.lef"
    # a 0.115 um stub (passes the predicate), a half-width jog after it, and foreign metal on the next track
    src.write_text(lef(["0.084 20 0.199 20.024", "0.199 20.012 0.269 20.036", "0.084 20.048 0.5 20.072", "0.269 19.9 0.4 20.1"]))
    assert VL.m5_count(src) == 0
    assert VL.extend(src, out) == {"moved": 2, "pins": 1}          # stub + jog; next track and wide blockage stay
    pin, obs = out.read_text().split("  OBS")
    assert "0.084 20.000 0.199 20.024" in pin and "0.199 20.012 0.269 20.036" in pin
    assert "0.084 20 0.199" not in obs and "0.199 20.012" not in obs
    assert "0.084 20.048 0.5 20.072" in obs and "0.269 19.9 0.4 20.1" in obs

