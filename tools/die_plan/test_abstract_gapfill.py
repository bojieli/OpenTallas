"""abstract_gapfill: real core metal / cuts that the bound abstract omits become OBS; PIN/SIZE/old OBS stay byte-identical;
the gap check FAILS on the old abstract and passes on the new one (MDRC-ABSTRACT 12-05)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_gapfill as G  # noqa: E402

HEAD = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 10 BY 5 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M3 ;
        RECT 4 0 4.018 0.04 ;
    END
  END a
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M5 ;
        RECT 8 1 8.12 4 ;
    END
  END VDD
  OBS
    LAYER M1 ;
      RECT 0 0 10 5 ;
    LAYER M4 ;
      RECT 3 1 6 1.024 ;
"""
EXACT = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 10 BY 5 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M3 ;
        RECT 4 0 4.018 0.04 ;
    END
  END a
  OBS
    LAYER M4 ;
      RECT 3 1 6 1.024 ;
    LAYER M5 ;
      RECT 4 0.5 4.024 4 ;
      RECT 4.072 0.5 4.096 0.8 ;
"""


def _w(tmp, name, txt):
    p = Path(tmp) / name
    p.write_text(txt + "  END\nEND core\n")
    return str(p)


def test_gap_found_filled_and_checked(tmp_path):
    lef, ex = _w(tmp_path, "v.lef", HEAD), _w(tmp_path, "e.lef", EXACT)
    assert G.main(["check", "--lef", lef, "--exact", ex]) == 1          # old abstract: M5 metal is invisible
    out = str(tmp_path / "n.lef")
    assert G.main(["fill", "--lef", lef, "--exact", ex, "--out", out]) == 0
    assert G.main(["check", "--lef", out, "--exact", ex]) == 0          # new abstract: nothing real is hidden
    assert G.preserved(lef, out)
    txt = Path(out).read_text()
    assert "RECT 8 1 8.12 4 ;" in txt and "SIZE 10 BY 5" in txt        # PG pin, SIZE untouched


def test_fill_is_grown_to_min_spacing_and_clipped(tmp_path):
    lef, ex = _w(tmp_path, "v.lef", HEAD), _w(tmp_path, "e.lef", EXACT)
    planar, st = G.planar_fill(lef, ex, ("M5",))
    xs = [r for r in planar["M5"]]
    assert min(r[0] for r in xs) == 4000 - 24          # grown 24 nm per side
    assert min(r[1] for r in xs) >= 0 and max(r[2] for r in xs) <= 10000
    assert st["M5"]["gap_rects"] >= 1


def test_signal_pin_is_never_covered(tmp_path):
    ex = EXACT.replace("LAYER M5 ;", "LAYER M3 ;\n      RECT 4 0.04 4.018 0.08 ;\n    LAYER M5 ;")
    lef, exf = _w(tmp_path, "v.lef", HEAD), _w(tmp_path, "e.lef", ex)
    planar, _ = G.planar_fill(lef, exf, ("M3",))
    pin = (4000, 0, 4018, 40)
    for r in planar["M3"]:
        assert r[2] <= pin[0] or r[0] >= pin[2] or r[3] <= pin[1] or r[1] >= pin[3]   # no overlap with the signal pin


def test_cuts_only_near_outline_or_pin(tmp_path):
    lef = _w(tmp_path, "v.lef", HEAD)
    cuts = {"V4": [[100, 2000, 124, 2024], [5000, 2500, 5024, 2524], [4010, 100, 4034, 124]], "V5": []}
    out = G.cut_fill(lef, cuts, ("V4", "V5"), 500)
    assert [100, 2000, 124, 2024] in [list(r) for r in out["V4"]]        # at the outline
    assert [5000, 2500, 5024, 2524] not in [list(r) for r in out["V4"]]  # deep inside, pin-free
    assert [4010, 100, 4034, 124] in [list(r) for r in out["V4"]]        # beside signal pin a
    new = str(tmp_path / "n.lef")
    G.write(lef, new, {}, out)
    assert "LAYER V4 ;" in Path(new).read_text() and G.preserved(lef, new)


def test_cli_cuts_json_roundtrip(tmp_path):
    lef, ex = _w(tmp_path, "v.lef", HEAD), _w(tmp_path, "e.lef", EXACT)
    cj = tmp_path / "c.json"
    cj.write_text(json.dumps({"V4": [[9990, 4000, 10000, 4024]]}))
    out = str(tmp_path / "n.lef")
    assert G.main(["fill", "--lef", lef, "--exact", ex, "--out", out, "--cuts", str(cj), "--cut-layers", "V4"]) == 0
    assert "RECT 9.99 4 10 4.024 ;" in Path(out).read_text()


def test_wall_closes_every_layer_and_cut_except_pin_notches(tmp_path):
    lef = _w(tmp_path, "v.lef", HEAD)
    cj = tmp_path / "c.json"
    cj.write_text(json.dumps({"V3": [[4000, 20, 4024, 44], [7000, 2000, 7024, 2024]]}))
    out = str(tmp_path / "w.lef")
    assert G.main(["wall", "--lef", lef, "--out", out, "--top", "M5", "--notch-um", "0.048", "--cuts", str(cj)]) == 0
    assert G.preserved(lef, out)
    routing, cutl, st = G.wall_fill(lef, "M5", 48, {"V3": [[4000, 20, 4024, 44], [7000, 2000, 7024, 2024]]})
    assert set(routing) == {"M1", "M2", "M3", "M4", "M5"} and set(cutl) == {"V1", "V2", "V3", "V4"}
    # pin a is on M3: V3, M4, V4, M5 carry a notch around (4,0)-(4.018,0.04); V1/V2 and M1/M2 do not
    assert st["V3"]["notches"] == 1 and st["V2"]["notches"] == 0
    cov = lambda rs, x, y: any(r[0] <= x < r[2] and r[1] <= y < r[3] for r in rs)  # noqa: E731
    assert cov(cutl["V3"], 7000, 2000) and not cov([r for r in cutl["V3"] if r[2] - r[0] > 100], 4005, 10)   # open at the pin, closed elsewhere
    assert [4000, 20, 4024, 44] in [list(r) for r in cutl["V3"]]                                              # the real cut in the notch stays
    assert cov(routing["M4"], 7000, 2000) and not cov(routing["M4"], 4005, 10)


def test_wall_old_view_has_open_cuts_new_has_none(tmp_path):
    lef = _w(tmp_path, "v.lef", HEAD)
    old_cuts = [l for l in Path(lef).read_text().splitlines() if "LAYER V" in l]
    out = str(tmp_path / "w.lef")
    G.main(["wall", "--lef", lef, "--out", out, "--top", "M5"])
    assert not old_cuts and "LAYER V4 ;" in Path(out).read_text()


def test_margin_reports_lost_tracks(tmp_path):
    lef = _w(tmp_path, "v.lef", HEAD)
    out = str(tmp_path / "w.lef")
    G.main(["wall", "--lef", lef, "--out", out, "--top", "M5"])
    b, a = G.margin(lef, layers=("M4", "M5")), G.margin(out, layers=("M4", "M5"))
    assert a["M5"]["free_track_um"] < b["M5"]["free_track_um"] and a["M5"]["free_area_pct"] < 10


def test_wall_never_closes_the_pg_strap_layer(tmp_path):
    # the view has OBS up to M6 and a VDD pin on M5: the parent PDN lands its M6 straps on that pin, so M6 must stay open
    txt = HEAD + "    LAYER M6 ;\n      RECT 0 0 10 5 ;\n"
    lef = _w(tmp_path, "v6.lef", txt)
    assert G.wall_top(lef) == "M5"
    out = str(tmp_path / "w6.lef")
    assert G.main(["wall", "--lef", lef, "--out", out]) == 0
    routing, cutl, st = G.wall_fill(lef, G.wall_top(lef), 0, None, 500)
    assert "M6" not in routing and "V5" not in cutl
    # PG pin keeps a wide notch so the strap can reach it
    cov = lambda rs, x, y: any(r[0] <= x < r[2] and r[1] <= y < r[3] for r in rs)  # noqa: E731
    assert not cov(routing["M5"], 8060, 2500) and not cov(routing["M5"], 8400, 2500) and cov(routing["M5"], 7000, 2500)


def test_fill_never_grows_wide_next_to_a_signal_pin(tmp_path):
    # qbank_S case: a hidden 24 nm wire between two face signal pins at 96 nm; growing it to 72 nm leaves 48 nm to each pin, but wide metal needs 72
    pin = lambda n, a, b: "  PIN %s\n    DIRECTION INPUT ;\n    USE SIGNAL ;\n    PORT\n      LAYER M5 ;\n        RECT %s 0 %s 0.2 ;\n    END\n  END %s\n" % (n, a, b, n)
    head = "VERSION 5.8 ;\nMACRO core\n  CLASS BLOCK ;\n  SIZE 10 BY 5 ;\n" + pin("a", 2.544, 2.568) + pin("b", 2.736, 2.76) + "  OBS\n"
    lef = _w(tmp_path, "p.lef", head)
    ex = _w(tmp_path, "e.lef", head + "    LAYER M5 ;\n      RECT 2.64 0 2.664 0.2 ;\n")
    new, _ = G.planar_fill(lef, ex, ("M5",))
    near = [r for r in new["M5"] if r[1] < 200]
    assert near and min(r[0] for r in near) == 2640 and max(r[2] for r in near) == 2664
