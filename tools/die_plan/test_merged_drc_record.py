import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merged_drc_record as M  # noqa: E402

CORE = dict(die=[0, 0, 10, 10], bterms={"a": dict(use="SIGNAL", rects=[["M4", 0, 1, 0.1, 1.1]])},
            pg={"POWER": [["M5", 1, 0, 1.2, 10]], "GROUND": [["M5", 2, 0, 2.2, 10]]})


def view(**pins):
    p = {"a": dict(use="SIGNAL", rects=[["M4", 0, 1, 0.1, 1.1]])}
    p.update(pins)
    return dict(size=[10, 10], origin=[0, 0], pins=p, obs=[])


def test_uncovered_area():
    assert M.uncovered_area((0, 0, 2, 2), [(0, 0, 1, 2), (1, 0, 2, 2)]) == 0
    assert abs(M.uncovered_area((0, 0, 2, 2), [(0, 0, 1, 2)]) - 2) < 1e-9
    assert abs(M.uncovered_area((0, 0, 2, 2), []) - 4) < 1e-9


def test_pin_match():
    assert M.pin_match(view(), CORE) == (1, 1)
    assert M.pin_match(view(a=dict(use="SIGNAL", rects=[["M4", 0, 5, 0.1, 5.1]])), CORE) == (0, 1)
    assert M.pin_match(dict(view(), size=[11, 10]), CORE)[0] == 0


def test_false_pg_ports():
    good = view(VDD=dict(use="POWER", rects=[["M5", 1, 0, 1.2, 10]]))
    assert M.false_pg_ports(good, CORE)["false"] == 0
    stale = view(VDD=dict(use="POWER", rects=[["M5", 1, 0, 1.2, 10], ["M5", 3, 0, 3.2, 10]]),
                 VSS=dict(use="GROUND", rects=[["M5", 1, 0, 1.2, 10]]))          # VSS port on the core's VDD strap
    got = M.false_pg_ports(stale, CORE)
    assert got["ports"] == 3 and got["false"] == 2 and got["by_layer"] == {"M5": 2}


def test_generated_masters():
    assert M.generated("ot_sram_1r1w2c_64x546_m1") and M.generated("ot_rom_4096x72_m8")
    assert not M.generated("ot_s81_sstn_base566") and not M.generated("ot_s81_kp4_dchn")


def test_core_odb_map_lets_the_witness_see_def_cores(tmp_path, monkeypatch):
    """S81-MDRC-R3: cores are handed to merged_gds_drc as DEFs; the witness finds their signed ODBs only through this map"""
    import json
    import merged_drc_record as MDR
    import merged_gds_drc as MGD
    d = tmp_path / "ot_core__abcd1234"
    d.mkdir()
    (d / "6_final.odb").write_text("odb")
    (tmp_path / "ot_core.def").write_text("def")
    cores = [("ot_core", str(tmp_path / "ot_core.def"))]
    monkeypatch.delenv("OT_MDRC_CORE_ODB_MAP", raising=False)
    assert MGD.core_odbs(cores) == {}
    monkeypatch.setenv("OT_MDRC_CORE_ODB_MAP", str(MDR.core_odb_map({"ot_core": d}, tmp_path)))
    assert MGD.core_odbs(cores) == {"ot_core": str(d.resolve() / "6_final.odb")}
    other = tmp_path / "other.odb"
    other.write_text("x")
    (tmp_path / "given.json").write_text(json.dumps({"ot_core": str(other)}))
    monkeypatch.setenv("OT_MDRC_CORE_ODB_MAP", str(tmp_path / "given.json"))
    monkeypatch.setenv("OT_MDRC_CORE_ODB_MAP", str(MDR.core_odb_map({"ot_core": d}, tmp_path)))
    assert MGD.core_odbs(cores) == {"ot_core": str(other)}


def test_rom_only_empty_requires_a_layout_for_sram_and_logic(tmp_path, monkeypatch):
    import json
    p = tmp_path / "parent"
    p.mkdir()
    monkeypatch.setattr(M, "extract", lambda odb, out, *, views_only=False: p)
    out = tmp_path / "result"
    args = ["--rom-only-empty", "--odb", str(tmp_path / "unused.odb"), "--out", str(out)]
    for name, expected in (("ot_rom_4096x72_m8", "NA"), ("ot_rom_64x32_m2", "NA"),
                           ("ot_sram_1r1w_32x546_m1", "UNVERIFIABLE"),
                           ("ot_qwen_tile_romleaf", "UNVERIFIABLE"), ("ot_rom_64x32_m2_wrapper", "UNVERIFIABLE")):
        (p / "views.json").write_text(json.dumps({"design": "example", "views": {name: dict(view(), insts=1)}}))
        M.main(args)
        assert json.loads((out / "record.json").read_text())["verdict"] == expected


def test_rom_only_empty_rejects_memories_left_empty_inside_a_core(tmp_path):
    import json
    (tmp_path / "core_ot_a.gds.json").write_text(json.dumps(
        {"empty_cells": ["ot_rom_4096x274_m8$1", "ot_rom_64x32_m2", "ot_sram_1r1w_32x546_m1"]}))
    (tmp_path / "core_ot_b.gds.json").write_text(json.dumps({"empty_cells": ["ot_rom_4096x72_m8"]}))
    assert M.nested_non_rom_empty(tmp_path) == {"ot_a": ["ot_sram_1r1w_32x546_m1"]}


def test_parent_extract_skips_own_pg_but_core_requires_it(tmp_path, monkeypatch):
    out = tmp_path / "extract"
    calls = []

    def run(cmd, stdout, stderr):
        views_only = "MDRC_VIEWS_ONLY=1" in cmd
        calls.append(views_only)
        (out / "views.json").write_text("{}")
        if not views_only:
            (out / "self.json").write_text("{}")
        stdout.write("MDRC_EXTRACT_DONE\n")

    monkeypatch.setattr(M.subprocess, "call", run)
    odb = tmp_path / "input.odb"
    assert M.extract(odb, out, views_only=True) == out
    assert not (out / "self.json").exists()
    assert M.extract(odb, out, views_only=True) == out
    assert M.extract(odb, out) == out
    assert (out / "self.json").exists()
    assert M.extract(odb, out) == out
    assert calls == [True, False]


def test_landing_open_with_the_deck_not_run_is_landing_fail_not_fail(tmp_path, monkeypatch):
    """DECK-MARK 12-15 (S81-RECORD-BOUND): a landing open used to turn a deck that never ran (UNVERIFIABLE: missing masters) or was not
    needed (NA) into FAIL and dropped the deck's own result.  The open still fails the record (LANDING-FAIL, rc 1); the deck is recorded
    apart (NOT-RUN / NA) with its own reason."""
    import json
    p = tmp_path / "parent"
    p.mkdir()
    monkeypatch.setattr(M, "extract", lambda odb, out, *, views_only=False: p)
    monkeypatch.setattr(M, "landing_check", lambda odb, out, mem_gb=48, real=None: {"violations": 0, "opens": 1})
    for name, deck in (("ot_core_missing", "NOT-RUN"), ("ot_sram_1r1w_32x546_m1", "NA")):
        out = tmp_path / ("result_" + name)
        (p / "views.json").write_text(json.dumps({"design": "example", "views": {name: dict(view(), insts=1)}}))
        rc = M.main(["--landing-check", "--need-all-cores", "--odb", str(tmp_path / "unused.odb"), "--def", "x.def", "--out", str(out)])
        rec = json.loads((out / "record.json").read_text())
        assert (rc, rec["verdict"], rec["deck"], rec["landing_verdict"]) == (1, "LANDING-FAIL", deck, "OPEN"), rec
        assert "1 macro pins whose net never reaches" in rec["why"] and rec["deck_why"]


def test_a_deck_fail_states_its_landing_result_clean_or_not():
    """the 12-15 hub records (deck FAIL with spacing markers) kept landing opens out of `why`; the tally needs the stated result"""
    why = "19 new markers at hard cores {'V4.M5.AUX.2': 2, 'V4.S.1-2-3': 15, 'M4.W.3': 2}"
    for opens, state in ((0, "PASS"), (1, "OPEN")):
        rec = dict(verdict="FAIL", why=why, landing={"violations": 0, "opens": opens, "pins": 54085, "real_pins_checked": 30048})
        assert M.fold_landing(rec) == "FAIL" and (rec["deck"], rec["landing_verdict"]) == ("FAIL", state)
        assert rec["why"] == why + "; landing check: 0 parent shapes on a macro pin of another net; %d macro pins whose net never reaches " \
                                   "the real pin metal" % opens
    rec = dict(verdict="PASS", why=None, landing={"violations": 2, "opens": 0})
    assert M.fold_landing(rec) == "LANDING-FAIL" and (rec["deck"], rec["landing_verdict"]) == ("PASS", "SHORT")
    for land in ({"violations": 0, "opens": 0, "real_pins_checked": 0}, {"violations": 0}, {"violations": 0, "opens": 0},
                 {"violations": 0, "opens": 0, "real_pins_checked": 12}, {"violations": 0, "opens": 0, "pins": 54085, "real_pins_checked": 3000}):
        # opens never measured, or real pins absent / implausibly few: never "0 opens"
        rec = dict(verdict="FAIL", why=why, landing=land)
        assert M.fold_landing(rec) == "FAIL" and rec["landing_verdict"] == "NOT-MEASURED" and "macro pins whose net" not in rec["why"]
    rec = dict(verdict="FAIL", why=why)                                   # no landing run: nothing stated, nothing invented
    assert M.fold_landing(rec) == "FAIL" and rec["why"] == why and "landing_verdict" not in rec


def test_a_clean_landing_leaves_the_deck_verdict_alone(tmp_path, monkeypatch):
    import json
    p = tmp_path / "parent"
    p.mkdir()
    monkeypatch.setattr(M, "extract", lambda odb, out, *, views_only=False: p)
    monkeypatch.setattr(M, "landing_check", lambda odb, out, mem_gb=48, real=None: {"violations": 0, "opens": 0, "real_pins_checked": 500})
    (p / "views.json").write_text(json.dumps({"design": "example", "views": {"ot_core_missing": dict(view(), insts=1)}}))
    M.main(["--landing-check", "--need-all-cores", "--odb", str(tmp_path / "unused.odb"), "--def", "x.def", "--out", str(tmp_path / "o")])
    rec = json.loads((tmp_path / "o" / "record.json").read_text())
    assert (rec["verdict"], rec["deck"], rec["landing_verdict"]) == ("UNVERIFIABLE", "NOT-RUN", "PASS")
