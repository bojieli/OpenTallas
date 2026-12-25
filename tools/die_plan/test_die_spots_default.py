"""die_bays: the die's per-type spot list is applied to a generated kit by default"""
import json
import hashlib
from pathlib import Path

import die_bays

HERE = Path(__file__).resolve().parent


def test_manifest_matches_lists():
    man = json.loads((HERE / "die_spots/s81_head/MANIFEST.json").read_text())
    for name, row in man["lists"].items():
        data = (HERE / "die_spots/s81_head" / (name + ".tsv")).read_bytes()
        assert hashlib.sha256(data).hexdigest() == row["sha256"]
        assert len(die_bays.read_tsv(HERE / "die_spots/s81_head" / (name + ".tsv"))) == row["spots"]


def test_default_on_listed_type_off_otherwise():
    assert die_bays.spot_list("s81_head", "hd_tile", env={}).name == "hd_tile.tsv"
    assert die_bays.spot_list("s81_head", "hd_tile", env={"OT_GEN_DIE_BAYS": "0"}) is None
    assert die_bays.spot_list("s81_head", "no_such_type", env={}) is None
    assert die_bays.spot_list("s81", "hd_tile", env={}) is None


def test_add_spots_replaces_the_export(tmp_path):
    (tmp_path / "config.mk").write_text("export A = 1\nexport DIE_BAYS_EXTRA = /work/old.tsv\n")
    die_bays.add_spots(tmp_path, die_bays.spot_list("s81_head", "hd_ctl", env={}))
    cfg = (tmp_path / "config.mk").read_text()
    assert "DIE_BAYS_SPOTS = /work/die_spots.tsv" in cfg and "DIE_BAYS_EXTRA = /work/old.tsv" in cfg and (tmp_path / "die_spots.tsv").is_file()


def test_face_flops_reserves_the_list():
    text = (HERE / "face_flops.tcl").read_text()
    assert text.index("DIE_SPOT_FF_RESERVE") < text.index("KW-FIX-43 11-10 LAND-RESERVE")


def test_known_bad_wire_or_strap_over_a_die_clock_spot_fails():
    """hd_tile af7d64cb7bea: signal on M3-M8 and PG straps over die clock spots passed because they were judged as relay"""
    spot = [(1000, 0, 2620, 270)]
    for shape in (("wire", "M3", (1100, 0, 1118, 5000)), ("wire", "M8", (0, 100, 5000, 140)), ("pg", "M5", (1500, 0, 1524, 9000))):
        assert die_bays.judge(spot, ["die_clock"], [shape]), shape
        assert not die_bays.judge(spot, ["relay"], [shape]), shape
    assert not die_bays.judge(spot, ["die_clock"], [("wire", "M3", (3000, 0, 3018, 500))])


def test_tcl_blocks_every_layer_on_a_die_clock_spot():
    text = (HERE / "die_bays.tcl").read_text()
    assert "DIE_BAYS_SPOTS die_clock" in text and "for {set n 2} {$n <= $ot_topn} {incr n}" in text
    assert "die_clock $dclk $ot_topn" in text
    assert "die_clock" in (HERE / "m9_bays.tcl").read_text()


def test_strap_only_hits_are_a_separate_class_and_still_fail():
    spot = (0, 0, 1620, 270)
    spots = [spot, (3000, 0, 4620, 270), (6000, 0, 7620, 270)]
    shapes = [("wire", "M5", (10, 0, 34, 900)),                       # signal in spot 0
              ("pg", "M5", (3100, -500, 3200, 900)),                  # one narrow strap: two via columns still fit
              ("pg", "M7", (6100, -500, 7500, 900))]                  # a wide strap leaves no two columns
    kinds = ["die_clock"] * 3
    assert die_bays.classify(spots, kinds, shapes) == dict(signal_or_cell=1, strap_only_via_clear=1, strap_only_via_blocked=1)
    assert len(die_bays.judge(spots, kinds, shapes)) == 3
    assert die_bays.via_columns(spot, [])
    assert not die_bays.via_columns(spot, [(0, 100, 1620, 200)])


def test_strap_only_via_clear_passes_but_signal_and_blocked_straps_fail():
    spots = [(0, 0, 1620, 270), (3000, 0, 4620, 270), (6000, 0, 7620, 270), (9000, 0, 10620, 270)]
    shapes = [("pg", "M5", (100, -500, 200, 900)),                       # narrow strap: via columns fit -> relaxed pass
              ("wire", "M5", (3100, 0, 3124, 900)),                      # signal -> fail
              ("pg", "M7", (6100, -500, 7500, 900))]                     # wide strap, no via path -> fail
    kinds = ["die_clock"] * 4
    bad = die_bays.judge(spots, kinds, shapes)
    assert set(bad) == {0, 1, 2}
    assert set(die_bays.relaxed_bad(spots, kinds, shapes, bad)) == {1, 2}
