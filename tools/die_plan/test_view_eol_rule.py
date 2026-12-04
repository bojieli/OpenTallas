"""C-POROUS-VIEW-EOL-STALL: the static macro-view line-end rule (view_eol_rule) fails the geometries that stall detailed route, is silent on the geometries
proven clean in routed designs, and its generator writes a view that passes without moving a pin or an existing rect."""
import gzip
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_preflight as KP  # noqa: E402
import porous_views as PV  # noqa: E402
import view_eol_rule as V  # noqa: E402


def lef(obs, pins=("0.000 1.000 0.084 1.024",), layer="M5", size="10 BY 10"):
    p = "".join("  PIN p%d\n    USE SIGNAL ;\n    PORT\n      LAYER %s ;\n        RECT %s ;\n    END\n  END p%d\n" % (i, layer, r, i)
                for i, r in enumerate(pins))
    return "MACRO m\n  SIZE %s ;\n%s  OBS\n    LAYER %s ;\n%s  END\nEND m\n" % (size, p, layer, "".join("      RECT %s ;\n" % r for r in obs))


DUP = "0.000 1.000 0.084 1.024"          # the obstruction copy under the pin
# name -> (obstruction rects, failing pins)
CASES = {
    "stub ends 47 nm past the pin (S81 leaf ve_m: 2 markers per pin)": ([DUP, "0.084 1.000 0.131 1.024"], 1),
    "stub ends 35 nm past the pin": ([DUP, "0.084 1.000 0.119 1.024"], 1),
    "stub ends 50 nm past the pin (clean in the same kit)": ([DUP, "0.084 1.000 0.134 1.024"], 0),
    "long strip abutting the pin, nothing under it (cfg7 / NNfu 1125d)": (["0.084 1.000 0.199 1.024"], 1),
    "the same strip with the copy under the pin (the clean sibling form)": ([DUP, "0.084 1.000 0.199 1.024"], 0),
    "copy under the pin with nothing past its end (marked in the synthetic sweep)": ([DUP], 1),
    "no obstruction at the pin": (["3.000 3.000 4.000 3.024"], 0),
    "stub that runs into a wide obstruction has no line end": ([DUP, "0.084 1.000 0.119 1.024", "0.119 0.500 0.600 1.500"], 0),
    "wide blanket abutting the pin": (["0.084 0.500 5.000 1.500"], 0),
    "line end on the next track (gap 24 nm: routed clean)": ([DUP, "0.084 1.000 0.134 1.024", "0.037 1.048 0.100 1.072", "0.100 0.900 0.600 1.100"], 0),
    "separate line end on the pin's own track inside the keep-out": (["0.100 1.000 0.600 1.024"], 1),
}


@pytest.mark.parametrize("name", sorted(CASES))
def test_rule_cases(name):
    obs, n = CASES[name]
    assert sum(V.summary(lef(obs)).values()) == n, name


def test_vertical_pins():
    obs = ["1.000 0.000 1.024 0.084", "1.000 0.084 1.024 0.131"]
    assert V.summary(lef(obs, pins=("1.000 0.000 1.024 0.084",))) == {"M5": 1}


def test_m4_pin_end_counts_only_beside_another_pin():
    obs = [DUP, "0.084 1.000 0.131 1.024"]
    assert V.summary(lef(obs, layer="M4")) == {}                                                    # isolated: escaped
    assert V.summary(lef(obs, pins=(DUP, "0.000 1.096 0.084 1.120"), layer="M4")) == {"M4": 1}      # neighbour 96 nm away


def test_long_pin_is_quiet():
    pin = "0.000 1.000 0.192 1.024"
    assert V.summary(lef(["0.192 1.000 0.300 1.024"], pins=(pin,))) == {}


def test_long_pin_end_only_when_obstruction_runs_on_with_nothing_under():
    pin = "0.000 1.000 0.400 1.024"
    assert V.summary(lef(["0.400 1.000 0.520 1.024"], pins=(pin,))) == {"M5": 1}          # abutting, nothing under (sstn so[1]: 2 marks)
    assert V.summary(lef([pin], pins=(pin,))) == {}                                       # a copy under it only (NNfd fo[0]: probe 0)
    assert V.summary(lef([pin, "0.400 1.000 0.447 1.024"], pins=(pin,))) == {}


def test_m6_uses_its_own_widths():
    obs = ["0.000 1.000 0.084 1.032", "0.084 1.000 0.119 1.032"]                          # S81 xrt1: 2 view-alone marks per M6 pin
    assert V.summary(lef(obs, pins=("0.000 1.000 0.084 1.032",), layer="M6")) == {"M6": 1}


def test_stub_moved_into_the_pin_is_one_long_pin():
    """05da519: the stub is a second pin rect and the copy stays under the first; view-alone probe 0 (S81 leaf ve_m: 238 -> 0)"""
    t = lef([DUP]).replace("        RECT %s ;\n    END" % DUP, "        RECT %s ;\n        RECT 0.084 1.000 0.131 1.024 ;\n    END" % DUP, 1)
    assert V.summary(t) == {}


def test_pin_end_on_the_macro_boundary_is_not_judged():
    assert V.summary(lef([DUP, "0.084 1.000 0.200 1.024"])) == {}      # obstruction flush with the pin end ON the boundary side: not judged


@pytest.mark.parametrize("name", sorted(n for n, (_, k) in CASES.items() if k))
def test_generator_clears_and_only_adds_obstruction(name, tmp_path):
    src = lef(CASES[name][0])
    new, rep = V.fix_text(src)
    assert rep["after"] == {} and rep["added"] == 1 and V.summary(new) == {}
    assert new.split("  OBS")[0] == src.split("  OBS")[0]                          # pins untouched
    assert all(line in new for line in src.splitlines())
    (tmp_path / "v.lef").write_text(src)
    assert V.main(["check", str(tmp_path / "v.lef")]) == 1
    assert V.main(["fix", str(tmp_path / "v.lef"), str(tmp_path / "o.lef")]) == 0
    assert V.main(["check", str(tmp_path / "o.lef")]) == 0


def test_generator_reports_a_pad_that_would_reach_another_pin():
    src = lef([DUP, "0.084 1.000 0.119 1.024"], pins=(DUP, "0.130 1.000 0.200 1.024"))
    assert V.fix_text(src)[1]["blocked"] >= 1


def _stored(name):
    m = json.loads((HERE / "porous_views_data" / "map.json").read_text())
    return gzip.decompress((HERE / "porous_views_data" / m[name]["file"]).read_bytes()).decode()


def test_stored_leaf_rows_pass():
    for n in ("dsfd_su_t_rxsb.lef", "ot_s81sl_vn_a_tpl.lef", "ot_s81sl_vn_b_tpl.lef", "ot_s81sl_vs.lef", "ot_s81sl_ve_m_tpl.lef",
              "ot_s81sl_ve_s_tpl_w1728.lef", "ot_s81sl_vq_tpl.lef", "ot_dsrom_su_hcpost_lane_pr.lef"):
        assert V.summary(_stored(n)) == {}, n


def test_underpin_footprint_copy_on_an_isolated_pin():
    """C-VIEW-UNDERPIN-OBS (leaf t31 / t24 sign-off DRC 70-72 M4 EOL): own-wire stub moved into the pin (119 / 131 nm, M4, no neighbour pin) with the old
    OBS copy of the footprint left under it.  The rule before 12-03 passed these views; the pin metal already blocks, so the copy is removed."""
    for end in ("0.119", "0.131"):
        src = lef(["0.000 1.000 0.084 1.024"], pins=("0.000 1.000 %s 1.024" % end,), layer="M4")
        assert V.summary(src) == {"M4": 1}, end
        new, rep = V.fix_text(src)
        assert V.summary(new) == {} and rep["removed"] == 1 and rep["added"] == 0
        assert V.strip_underpin(new) == (new, {})


def test_underpin_leaves_obstruction_that_runs_on():
    src = lef(["0.000 1.000 0.084 1.024", "0.084 1.000 0.300 1.024"], pins=("0.000 1.000 0.119 1.024",), layer="M4")
    assert V.strip_underpin(src)[1] == {}


def test_every_stored_row_passes_or_is_not_applied(tmp_path, monkeypatch):
    """close by construction: porous_views never applies a stored row that fails the rule"""
    monkeypatch.setenv(PV.ENV, "all")
    monkeypatch.delenv(PV.ALLOW_EOL_ENV, raising=False)
    for name, row in sorted(PV.rows().items()):
        if not V.summary(_stored(name)):
            continue
        plan = tmp_path / name
        plan.write_text("base " + name)
        import hashlib
        monkeypatch.setitem(row, "base_sha256", hashlib.sha256(plan.read_bytes()).hexdigest())
        assert PV.select(str(plan), str, log=lambda *_: None) == str(plan), name


def test_preflight_judges_every_kit_and_every_macro(tmp_path, monkeypatch):
    (tmp_path / "macros").mkdir()
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = anything\n")
    (tmp_path / "macros" / "good.lef").write_text(lef(CASES["stub ends 50 nm past the pin (clean in the same kit)"][0]))
    assert KP.col_view_eol(tmp_path) == []
    (tmp_path / "macros" / "bad.lef").write_text(lef([DUP, "0.084 1.000 0.131 1.024"]))
    assert KP.col_view_eol(tmp_path) == []                         # one pin: advisory
    for i in (2, 3):
        (tmp_path / "macros" / ("bad%d.lef" % i)).write_text(lef([DUP, "0.084 1.000 0.131 1.024"]))
    err = KP.col_view_eol(tmp_path)
    assert err and "macros/bad.lef=M5:1" in err[0] and "view_eol_rule.py fix" in err[0] and "good.lef" not in err[0]
    monkeypatch.setenv("OT_KIT_VIEW_EOL_MAX", "3")
    assert KP.col_view_eol(tmp_path) == []


def test_view_probe_places_the_macro_in_the_kit_orientation(tmp_path):
    """a probe at the wrong orientation or origin is off-grid and proves nothing: MY mirrors the pin side and writes FN"""
    import view_probe as VP
    (tmp_path / "v.lef").write_text("VERSION 5.8 ;\n" + lef([DUP]).replace("USE SIGNAL ;", "DIRECTION INPUT ;\n    USE SIGNAL ;"))
    for orient, code, left in (("R0", " N ;", True), ("MY", " FN ;", False)):
        d = tmp_path / orient
        VP.gen(str(tmp_path / "v.lef"), str(d), 21.732, 855.372, orient)
        text = (d / "vp.def").read_text()
        assert code in text.split("COMPONENTS")[1]
        x = int(text.split("+ PLACED ( ")[1].split()[0])
        assert (x == 0) is left, orient


def test_preflight_still_imports_without_the_rule_beside_it(tmp_path, monkeypatch):
    """kit_flow_refresh can replace an old kit's kit_preflight.py without adding the new sibling: the check is skipped, the preflight runs"""
    (tmp_path / "macros").mkdir()
    (tmp_path / "macros" / "bad.lef").write_text(lef([DUP, "0.084 1.000 0.131 1.024"]))
    monkeypatch.setattr(KP, "view_eol_rule", None)
    assert KP.col_view_eol(tmp_path) == []
    assert "try:\n    import view_eol_rule\nexcept ImportError:" in (HERE / "kit_preflight.py").read_text()


def test_check_with_core_flags_a_power_port_without_core_metal(tmp_path, capsys):
    """sstn_base566 99e0e97e class: VDD port rects where the core DB has no same-net metal"""
    view = ("MACRO m\n  ORIGIN 0 0 ;\n  SIZE 10 BY 10 ;\n  PIN VDD\n    USE POWER ;\n    PORT\n      LAYER M5 ;\n        RECT 1.0 1.0 1.024 9.0 ;\n"
            "        RECT 3.0 1.0 3.024 9.0 ;\n    END\n  END VDD\n  OBS\n  END\nEND m\n")
    (tmp_path / "v.lef").write_text(view)
    core = dict(die=[0, 0, 10, 10], pg=dict(POWER=[["M5", 1.0, 1.0, 1.024, 9.0]]), bterms={})
    (tmp_path / "self.json").write_text(json.dumps(core))
    assert V.main(["check", str(tmp_path / "v.lef")]) == 0
    assert V.main(["check", str(tmp_path / "v.lef"), "--core", str(tmp_path / "self.json")]) == 1
    assert "VIEW_PG_PORTS FAIL" in capsys.readouterr().out
    core["pg"]["POWER"].append(["M5", 3.0, 1.0, 3.024, 9.0])
    (tmp_path / "self.json").write_text(json.dumps(core))
    assert V.main(["check", str(tmp_path / "v.lef"), "--core", str(tmp_path / "self.json")]) == 0


def test_reparent_stubs_moves_own_conductor_only():
    lef = """MACRO m
  SIZE 10 BY 10 ;
  PIN a
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT 0.000 1.000 0.084 1.024 ;
    END
  END a
  OBS
    LAYER M4 ;
      RECT 0.084 1.000 0.195 1.024 ;
      RECT 0.195 1.000 0.266 1.024 ;
      RECT 0.084 2.000 0.195 2.024 ;
      RECT 0.266 1.000 5.000 1.024 ;
  END
END m
"""
    new, n = V.reparent_stubs(lef)
    assert n == {"M4": 2}
    head, obs = new.split("  OBS\n")
    assert "0.084 1.000 0.195" in head and "0.195 1.000 0.266" in head
    assert "0.084 2.000" in obs and "0.266 1.000 5.000" in obs
    assert sorted(l.split()[1:] for l in new.splitlines() if "RECT" in l) == sorted(l.split()[1:] for l in lef.splitlines() if "RECT" in l)
