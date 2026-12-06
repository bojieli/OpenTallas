"""Rule from the measured hd_host_e V5.S.1-2-3 marker: a parent via on a core pin beside the core's own via of that net."""
import core_cut_keepout as K


def test_only_cuts_near_a_signal_pin_are_obstructions():
    got = K.cut_obs({"V5": [[200172, 272, 200196, 304], [100000, 100000, 100024, 100032]]}, {"M5": [(200172, 0, 200196, 315)]})
    assert got == {"V5": [(200172, 272, 200196, 304)]}


def test_splice_only_adds_to_obs(tmp_path):
    lef = tmp_path / "a.lef"
    lef.write_text("MACRO m\n  SIZE 1.000 BY 1.000 ;\n  PIN a\n    PORT\n      LAYER M5 ;\n        RECT 0.500 0.000 0.524 0.300 ;\n"
                   "    END\n  END a\n  PIN VDD\n    USE POWER ;\n    PORT\n      LAYER M5 ;\n        RECT 0.700 0.000 0.724 0.900 ;\n    END\n  END VDD\n"
                   "  OBS\n      LAYER M1 ;\n        RECT 0 0 1 1 ;\n  END\nEND m\n")
    W, H, pins, sig = K.lef_pins(lef)
    assert (W, H) == (1000, 1000) and sig == {"M5": [(500, 0, 524, 300)]} and len(pins["M5"]) == 2
    K.splice(lef, tmp_path / "b.lef", K.cut_obs({"V5": [[500, 272, 524, 304], [700, 500, 724, 532]]}, sig))
    new = (tmp_path / "b.lef").read_text()
    assert "LAYER V5 ;\n        RECT 0.500 0.272 0.524 0.304 ;" in new and "RECT 0.700 0.500" not in new
    assert all(ln in new for ln in lef.read_text().splitlines())


def test_cut_across_diagonal_bin_boundary():
    cuts = {"V4": [(970, 970, 1030, 1030)]}
    pins = {"M4": [(1060, 910, 1070, 925)]}
    assert K.cut_obs(cuts, pins) == cuts


def test_existing_obstructions_exclude_pins():
    lines = """PIN ck
    PORT
      LAYER V4 ;
      RECT 1 1 2 2 ;
    END
  END ck
  OBS
    LAYER V4 ;
    RECT MASK 1 0.002 0.003 0.026 0.027 ;
  END"""
    assert K.existing_cut_obs(lines.splitlines()) == {"V4": {(2, 3, 26, 27)}}


def test_form_preserves_prior_output_on_invalid_input_and_skips_existing_cuts(tmp_path):
    import pytest

    a, b, c = [tmp_path / (name + ".lef") for name in "abc"]
    a.write_text("MACRO m\n  OBS\n  END\nEND m\n")
    cut = {"V4": [(101, 202, 125, 226)]}
    assert K.splice(a, b, cut) == cut
    assert K.splice(b, c, cut) == {}
    previous = c.read_bytes()
    assert previous == b.read_bytes()
    a.write_text("MACRO m\nEND m\n")
    with pytest.raises(ValueError, match="no OBS"):
        K.splice(a, c, cut)
    assert c.read_bytes() == previous
    with pytest.raises(ValueError, match="separate derived view"):
        K.splice(b, b, cut)
    assert b.read_bytes() == previous


# ---------------------------------------------------------------------------------------------------- BFT-GENERIC 12-05: select + stage
import hashlib  # noqa: E402
import json  # noqa: E402
import pytest  # noqa: E402

try:
    import corridor_view as CV
except Exception:                                            # pragma: no cover
    CV = None
needs_klayout = pytest.mark.skipif(CV is None or CV.pya is None, reason="klayout Python module not installed")


def _opened_view(tmp_path):
    """the corridor_view synthetic core with the M5 OBS opened over the x 8..12 window (a corridor-style view)"""
    lef, gds, _ = CV.synth(tmp_path)
    text = lef.read_text().replace("    LAYER M5 ;\n      RECT 0 0 20 20 ;\n", "    LAYER M5 ;\n      RECT 0 0 8 20 ;\n      RECT 12 0 20 20 ;\n")
    assert text != lef.read_text()
    opened = tmp_path / "open" / "syn_core.lef"
    opened.parent.mkdir()
    opened.write_text(text)
    return lef, opened, gds


@needs_klayout
def test_pin_and_reach_selection_on_the_synthetic_core(tmp_path):
    base, opened, gds = _opened_view(tmp_path)
    # standard abstract (blanket OBS): the only reachable cut is the one on the pin; both rules agree
    assert K.klayout_form_rects(str(gds), str(base))[1] == K.klayout_reach_rects(str(gds), str(base))[1] == {"V4": {(9000, 10000, 9024, 10024)}}
    # M5 window opened: the cut in the window is reachable (reach) but 2 um from any pin (pin rule); pin set is a subset of reach
    pin = K.klayout_form_rects(str(gds), str(opened))[1]["V4"]
    reach = K.klayout_reach_rects(str(gds), str(opened))[1]["V4"]
    assert pin == {(9000, 10000, 9024, 10024)} and reach == pin | {(11000, 8000, 11024, 8024)}
    assert (1000, 1000, 1024, 1024) not in reach          # the cut under base OBS stays out of both


@needs_klayout
def test_form_is_idempotent_and_select_changes_the_view(tmp_path):
    base, opened, gds = _opened_view(tmp_path)
    a, b = tmp_path / "a.lef", tmp_path / "b.lef"
    assert K.form_from_gds(str(gds), str(opened), str(a), "pin")[2] == {"V4": 1}
    assert K.form_from_gds(str(gds), str(a), str(b), "pin")[2] == {}          # second application adds nothing
    assert a.read_bytes() == b.read_bytes()
    c = tmp_path / "c.lef"
    assert K.form_from_gds(str(gds), str(opened), str(c), "reach")[2] == {"V4": 2}


def _fake_klayout(monkeypatch, add):
    """stage_kit's own logic without klayout: the job runner writes <lef>.cutkeepout.tmp with a fixed cut set"""
    def run(script, jobs, work, tools_dir=None, image=None):
        for j in jobs:
            K.splice(work / j["lef"], work / j["out"], add)
    monkeypatch.setattr(K, "run_klayout", run)


def test_stage_kit_in_place_idempotent_skips_gds_less_macros(tmp_path, monkeypatch):
    m = tmp_path / "macros"
    m.mkdir()
    lef = "MACRO core\n  SIZE 1.000 BY 1.000 ;\n  OBS\n    LAYER M5 ;\n      RECT 0 0 1 1 ;\n  END\nEND core\n"
    (m / "core.lef").write_text(lef)
    (m / "core.gds").write_bytes(b"gds")
    (m / "rom.lef").write_text(lef.replace("core", "rom"))            # a ROM: no GDS beside it
    _fake_klayout(monkeypatch, {"V4": {(101, 202, 125, 226)}})
    r1 = {r["master"]: r for r in K.stage_kit(tmp_path)}
    assert r1["core"]["status"] == "changed" and r1["rom"]["status"] == "no_gds"
    assert "LAYER V4 ;\n        RECT 0.101 0.202 0.125 0.226 ;" in (m / "core.lef").read_text()
    assert (m / "rom.lef").read_text() == lef.replace("core", "rom")
    r2 = {r["master"]: r for r in K.stage_kit(tmp_path)}
    assert r2["core"]["status"] == "unchanged" and r2["core"]["lef_sha256_after"] == r1["core"]["lef_sha256_after"]
    assert not list(m.glob("*.tmp"))
    rec = json.loads((tmp_path / "core_cut_keepout.json").read_text())
    assert {r["master"]: r.get("gds_sha256") for r in rec["rows"]}["core"] == hashlib.sha256(b"gds").hexdigest()


def test_stage_kit_failure_leaves_no_tmp_and_no_partial_view(tmp_path, monkeypatch):
    m = tmp_path / "macros"
    m.mkdir()
    (m / "core.lef").write_text("MACRO core\n  OBS\n  END\nEND core\n")
    (m / "core.gds").write_bytes(b"gds")
    before = (m / "core.lef").read_bytes()

    def boom(*a, **k):
        (m / "core.lef.cutkeepout.tmp").write_text("partial")
        raise RuntimeError("klayout failed")
    monkeypatch.setattr(K, "run_klayout", boom)
    with pytest.raises(RuntimeError):
        K.stage_kit(tmp_path)
    assert (m / "core.lef").read_bytes() == before and not list(m.glob("*.tmp"))


def test_stage_kit_takes_the_pack_gds_of_exactly_these_view_bytes(tmp_path, monkeypatch):
    pack = tmp_path / "pack"
    pack.mkdir()
    m = tmp_path / "kit" / "macros"
    m.mkdir(parents=True)
    lef = "MACRO core\n  SIZE 1.000 BY 1.000 ;\n  OBS\n    LAYER M5 ;\n      RECT 0 0 1 1 ;\n  END\nEND core\n"
    (m / "core.lef").write_text(lef)
    sha = hashlib.sha256(lef.encode()).hexdigest()
    (pack / ("core__" + sha[:12] + ".gds")).write_bytes(b"gds")
    (pack / ("core__" + sha[:12] + ".gds.json")).write_text("{}")
    (pack / ("core__000000000000.gds")).write_bytes(b"other")
    monkeypatch.setenv("OT_CORE_GDS_PACK", str(pack))
    _fake_klayout(monkeypatch, {"V4": {(101, 202, 125, 226)}})
    rows = K.stage_kit(tmp_path / "kit")
    assert rows[0]["status"] == "changed" and (m / "core.gds").read_bytes() == b"gds" and (m / "core.gds.json").is_file()
    (m / "core.lef").write_text(lef.replace("M5", "M6"))                        # other view bytes: no pack entry -> no_gds, LEF untouched
    (m / "core.gds").unlink()
    assert K.stage_kit(tmp_path / "kit")[0]["status"] == "no_gds"
