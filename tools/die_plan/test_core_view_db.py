"""core_view_db.py: a view is faithful only when pins, near / open cuts and metal of the core database are visible in it"""
import gzip
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_view_db as C  # noqa: E402

LEF = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 10.000 BY 10.000 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT 1.000 1.000 1.100 2.000 ;
    END
  END a
  PIN VDD
    USE POWER ;
    PORT
      LAYER M6 ;
        RECT 0.000 5.000 10.000 5.200 ;
    END
  END VDD
  OBS
    LAYER M4 ;
      RECT 0.000 0.000 10.000 10.000 ;
    LAYER M5 ;
      RECT 0.000 3.000 10.000 10.000 ;
%s  END
END core
"""


def truth(**kw):
    d = dict(schema="opentallas.core_view_db.v2", block="core", size=[10000, 10000], odb_sha256="ab" * 32,
             pins={"a": dict(use="SIGNAL", shapes=[["M5", 1000, 1000, 1100, 2000]]), "VDD": dict(use="POWER", shapes=[["M6", 0, 5000, 10000, 5200]])},
             cuts={}, metal={"M4": [[500, 500, 9000, 600]], "M6": [[0, 5000, 10000, 5200]]})
    d.update(kw)
    return d


def view(tmp_path, obs="", text=None):
    f = tmp_path / "core.lef"
    f.write_text(text if text is not None else LEF % obs)
    return f


def test_a_view_that_shows_everything_is_faithful(tmp_path):
    assert C.compare(view(tmp_path), truth())["ok"]


@pytest.mark.parametrize("cut", ["V3", "V4", "V5"])
def test_a_cut_beside_a_signal_pin_needs_a_blockage_of_its_layer(tmp_path, cut):
    pin = LEF.replace("LAYER M5 ;\n        RECT 1.000", {"V3": "LAYER M4 ;\n        RECT 1.000"}.get(cut, "LAYER M5 ;\n        RECT 1.000"))
    t = truth(cuts={cut: [[1140, 1500, 1164, 1524]]})                      # 40 nm beside the pin
    if cut == "V3":
        t["pins"]["a"]["shapes"] = [["M4", 1000, 1000, 1100, 2000]]
    r = C.compare(view(tmp_path, text=pin % ""), t)
    assert not r["ok"] and r["cuts"] == {cut: [(1140, 1500, 1164, 1524)]}
    assert C.compare(view(tmp_path, text=pin % f"    LAYER {cut} ;\n      RECT 1.140 1.500 1.164 1.524 ;\n"), t)["ok"]
    other = "V4" if cut != "V4" else "V5"
    assert not C.compare(view(tmp_path, text=pin % f"    LAYER {other} ;\n      RECT 1.140 1.500 1.164 1.524 ;\n"), t)["ok"]


def test_a_cut_far_from_pins_counts_only_where_both_metals_are_open(tmp_path):
    t = truth(cuts={"V5": [[8000, 1000, 8024, 1024], [8000, 8000, 8024, 8024]]})      # M5 and M6 open at the first, M5 blocked at the second
    r = C.compare(view(tmp_path), t)
    assert r["cuts"] == {"V5": [(8000, 1000, 8024, 1024)]} and r["open_cuts"] == {"V5": 1}


def test_a_cut_at_the_outline_counts(tmp_path):
    r = C.compare(view(tmp_path), truth(cuts={"V4": [[9960, 8000, 9984, 8024]]}))
    assert r["cuts"] == {"V4": [(9960, 8000, 9984, 8024)]}


def test_a_cut_beside_a_power_pin_under_blocked_metal_does_not_count(tmp_path):
    assert C.compare(view(tmp_path), truth(cuts={"V5": [[4000, 5210, 4024, 5234]]}))["ok"]


def test_pins(tmp_path):
    t = truth()
    t["pins"]["b"] = dict(use="SIGNAL", shapes=[["M5", 1, 1, 2, 2]])
    assert C.compare(view(tmp_path), t)["pins"] == ["b missing in the view"]
    small = LEF.replace("RECT 1.000 1.000 1.100 2.000", "RECT 1.000 1.200 1.100 1.800") % ""
    assert C.compare(view(tmp_path, text=small), truth())["ok"]                 # trimmed: still on the database pin
    moved = LEF.replace("RECT 1.000 1.000 1.100 2.000", "RECT 1.010 1.000 1.110 2.000") % ""
    assert "1 of 1 shapes" in C.compare(view(tmp_path, text=moved), truth())["pins"][0]


def test_size_and_uncovered_metal(tmp_path):
    assert C.compare(view(tmp_path), truth(size=[10000, 10001]))["size"]
    r = C.compare(view(tmp_path), truth(metal={"M5": [[500, 2500, 900, 3500]]}))       # the lower part lies in the open window
    assert r["metal"] == {"M5": 1} and not r["ok"]


def test_the_union_of_two_blockages_covers(tmp_path):
    two = LEF.replace("RECT 0.000 0.000 10.000 10.000", "RECT 0.000 0.000 5.000 10.000 ;\n      RECT 5.000 0.000 10.000 10.000") % ""
    assert C.compare(view(tmp_path, text=two), truth())["ok"]


def test_form_adds_only_the_blockages_and_is_faithful(tmp_path, capsys):
    v, t, o = view(tmp_path), tmp_path / "t.json.gz", tmp_path / "out.lef"
    with gzip.open(t, "wt") as f:
        json.dump(truth(cuts={"V4": [[1140, 1500, 1164, 1524]], "V5": [[1040, 1500, 1064, 1524]]}), f)
    assert C.main(["compare", str(v), str(t)]) == 1
    assert C.main(["form", str(v), str(t), str(o)]) == 0
    assert C.main(["compare", str(o), str(t)]) == 0
    new = o.read_text().splitlines()
    assert [x for x in new if x not in v.read_text().splitlines()] == ["    LAYER V4 ;", "      RECT 1.140 1.500 1.164 1.524 ;", "    LAYER V5 ;", "      RECT 1.040 1.500 1.064 1.524 ;"]
    assert "FAITHFUL core database abababababab" in capsys.readouterr().out


def test_form_gives_a_view_without_obs_a_section_and_ignores_a_second_macro(tmp_path):
    text = "MACRO core\n  SIZE 1 BY 1 ;\nEND core\nMACRO two\n  OBS\n  END\nEND two\n"
    got = C.add_obs(text, "core", {"V4": [(1, 2, 3, 4)]})
    assert got.index("RECT 0.001 0.002 0.003 0.004") < got.index("END core") < got.index("MACRO two")


def test_another_core_or_file_is_not_compared(tmp_path):
    t = tmp_path / "t.json"
    t.write_text(json.dumps(truth(block="other")))
    assert C.main(["compare", str(view(tmp_path)), str(t)]) == 2
    t.write_text("{}")
    assert C.main(["compare", str(view(tmp_path)), str(t)]) == 2


def pin_view(tmp_path, m5="", v4=""):
    """one interior M4 pin, 300 nm long, open above"""
    f = tmp_path / "core.lef"
    f.write_text("MACRO core\n  SIZE 10 BY 10 ;\n  PIN a\n    USE SIGNAL ;\n    PORT\n      LAYER M4 ;\n        RECT 1.000 1.000 1.300 1.024 ;\n    END\n  END a\n  OBS\n"
                 "    LAYER M1 ;\n      RECT 0 0 10 10 ;\n" + m5 + v4 + "  END\nEND core\n")
    return f


def test_access_needs_a_free_run_of_one_track(tmp_path):
    assert C.access(pin_view(tmp_path), {}) == {}
    cut = [(1140, 1000, 1164, 1024)]                                          # in the middle: 82 nm left on one side after 34 nm spacing
    assert C.access(pin_view(tmp_path), {"V4": cut}) == {}
    two = [(1080, 1000, 1104, 1024), (1200, 1000, 1224, 1024)]                 # nowhere 48 nm
    g = C.access(pin_view(tmp_path), {"V4": two})
    assert g["a"]["cut"] < C.RUN <= g["a"]["metal"] and not g["a"]["edge"]
    assert C.access(pin_view(tmp_path), {"V5": two}) == {}                    # cuts of another layer do not matter


def test_access_sees_metal_whose_line_end_is_nearer_than_40_nm(tmp_path):
    """S81 vn_b hq_d[17], 12-25: an M5 blockage ended 37 nm from the pad of the via and took the pin's access (DRT-0073)"""
    m5 = "    LAYER M5 ;\n      RECT 0.900 0.900 1.400 %s ;\n"                    # via pad starts at 1012 - 23 = 989
    assert C.access(pin_view(tmp_path, m5=m5 % "0.949"), {}) == {}
    g = C.access(pin_view(tmp_path, m5=m5 % "0.952"), {})
    assert g["a"]["metal"] < C.RUN <= g["a"]["cut"]


def test_cuts_that_take_the_last_landing_are_left_out_and_the_pin_is_listed(tmp_path):
    far = (1500, 1000, 1524, 1024)
    miss = {"V4": [(1080, 1000, 1104, 1024), (1200, 1000, 1224, 1024), far]}
    keep, lost = C.keep_access(pin_view(tmp_path), miss)
    assert keep == {"V4": [far]} and list(lost) == ["a"] and lost["a"] < C.RUN
    keep, lost = C.keep_access(pin_view(tmp_path), {"V4": [far]})
    assert keep == {"V4": [far]} and lost == {}


def halo_case(tmp_path, m5_obs, real):
    """an interior M4 pin with an M5 blockage beside it, and a database with the given real M5 metal"""
    f = pin_view(tmp_path, m5="    LAYER M5 ;\n" + "".join("      RECT %.3f %.3f %.3f %.3f ;\n" % tuple(x / 1000 for x in r) for r in m5_obs))
    t = dict(schema="opentallas.core_view_db.v2", block="core", size=[10000, 10000], macros_inside=0, cuts={}, metal={"M5": [list(r) for r in real]},
             pins={"a": dict(use="SIGNAL", shapes=[["M4", 1000, 1000, 1300, 1024]])})
    return f, t


def test_a_grown_box_is_cut_back_to_the_real_metal_near_a_pin(tmp_path):
    box, wire = (900, 700, 1400, 952), (1092, 700, 1116, 900)
    f, t = halo_case(tmp_path, [box, (5000, 5000, 6000, 6000)], [wire])
    assert C.access(f, {})["a"]["metal"] < C.RUN and C.tight_pins(f, t) == ["a"]
    text, rec = C.repair(f, t, open_access=True)
    f.write_text(text)
    v = C.read_lef(f)
    assert rec["access_opened"]["pins"] == 1 and C.access(f, {}) == {} and C.tight_pins(f, t) == []
    assert C.Index(v["obs"]["M5"]).covers(wire)                               # the real wire stays blocked in full
    assert (5000, 5000, 6000, 6000) in v["obs"]["M5"] and C.Index(v["obs"]["M5"]).covers((900, 700, 1400, 850))      # away from the pin nothing changes
    assert C.repair(f, t, open_access=True) == (None, {})                                       # a second pass changes nothing


def test_real_metal_that_takes_the_landing_stays(tmp_path):
    box = (900, 700, 1400, 952)
    f, t = halo_case(tmp_path, [box], [box])
    assert C.tight_pins(f, t) == [] and C.repair(f, t, open_access=True) == (None, {})


def test_only_real_metal_is_newly_blocked(tmp_path):
    box, wire = (900, 700, 1400, 952), (1092, 700, 1116, 1200)                 # the wire runs on beyond the blockage
    f, t = halo_case(tmp_path, [box], [wire])
    allowed = C.Index([box, wire])
    assert all(allowed.covers(r) for r in C.parse_lef(C.repair(f, t, open_access=True)[0])["obs"]["M5"])


def test_a_coarse_view_is_faithful_and_the_halo_is_only_noted(tmp_path):
    """blanket blockage covers all real metal: safe.  Opening it needs the option, and the router's word"""
    f, t = halo_case(tmp_path, [(900, 700, 1400, 952)], [(1092, 700, 1116, 900)])
    assert C.repair(f, t) == (None, {})
    assert C.compare(f, t)["ok"] and C.tight_pins(f, t) == ["a"]


def test_a_view_of_another_build_is_not_repaired(tmp_path):
    f, t = halo_case(tmp_path, [(900, 700, 1400, 952)], [])
    t["pins"]["a"]["shapes"] = [["M4", 5000, 1000, 5300, 1024]]
    assert C.repair(f, t) == (None, {})


def ext_case(tmp_path, extra, metal, cuts):
    f = pin_view(tmp_path)
    f.write_text(f.read_text().replace("    END\n  END a", extra + "    END\n  END a"))
    t = dict(schema="opentallas.core_view_db.v2", block="core", size=[10000, 10000], macros_inside=0, cuts=cuts, metal=metal,
             pins={"a": dict(use="SIGNAL", shapes=[["M4", 1000, 1000, 1300, 1024]])})
    return C.compare(f, t)["pins"]


def test_a_pin_extended_over_its_own_wire_is_the_same_pin(tmp_path):
    more = "        RECT 1.200 1.000 2.000 1.024 ;\n      LAYER M5 ;\n        RECT 1.900 0.977 1.924 1.047 ;\n"
    metal = {"M4": [[1000, 1000, 2000, 1024]], "M5": [[1900, 977, 1924, 1047]]}
    cut = {"V4": [[1900, 1000, 1924, 1024]]}
    assert ext_case(tmp_path, more, metal, cut) == []
    assert ext_case(tmp_path, more, metal, {})                                # crossing metal without a cut is another net
    assert ext_case(tmp_path, more, {"M5": metal["M5"]}, cut)                 # the wire is not in the database
    far = "        RECT 3.000 1.000 3.500 1.024 ;\n"
    assert ext_case(tmp_path, far, {"M4": [[3000, 1000, 3500, 1024]]}, {})     # real metal, but not connected to the pin


def test_pin_and_wire_drawn_as_one_rectangle_is_the_same_pin(tmp_path):
    """S81 ot_s81_cfg7_seq_bfp 117d2223, 12-25: a[0] is x 0-84 in the database and 0-569 in the view, with its wire up to 569"""
    f = pin_view(tmp_path)
    old = f.read_text()
    assert old.count("RECT 1.000 1.000 1.300 1.024") == 1

    def pins(rect, metal, pin=(1000, 1000, 1300, 1024)):
        f.write_text(old.replace("RECT 1.000 1.000 1.300 1.024", "RECT " + rect))
        return C.compare(f, dict(schema="opentallas.core_view_db.v2", block="core", size=[10000, 10000], macros_inside=0, cuts={}, metal={"M4": metal},
                                 pins={"a": dict(use="SIGNAL", shapes=[["M4", *pin]])}))["pins"]
    wire = [[1200, 1000, 1800, 1024]]
    assert pins("1.000 1.000 1.800 1.024", wire) == []
    assert pins("1.000 1.000 1.821 1.024", wire)                    # ce0[0]: 21 nm longer than the wire
    assert pins("1.000 1.000 1.800 1.024", [])                      # no wire there
    assert pins("1.000 1.000 1.800 1.024", [[1400, 1000, 1800, 1024]])       # a gap: the far wire is another one
    assert pins("1.000 1.000 1.800 1.034", wire)                    # wider than the metal
    assert pins("2.000 1.000 2.800 1.024", [[1900, 1000, 2800, 1024]])       # real metal, but not on the pin


def test_power_on_another_layer_is_the_same_net_when_real_cuts_join_it(tmp_path):
    """qkd_ahub 12-25: the view offers the M6 straps, the database pin is on M5"""
    db = truth()["pins"]
    db["VDD"] = dict(use="POWER", shapes=[["M5", 2000, 4000, 2100, 6000]])
    metal = {"M6": [[0, 5000, 10000, 5200]], "M5": [[2000, 4000, 2100, 6000]]}
    pins = lambda cuts, m=metal, p=db: C.compare(view(tmp_path), truth(pins=p, metal=m, cuts=cuts))["pins"]      # noqa: E731
    joined = {"V5": [[2030, 5050, 2054, 5082]]}
    assert pins(joined) == []
    assert "VDD" in pins({})[0]                                                 # crossing without a cut
    assert "VDD" in pins(joined, {"M5": metal["M5"]})[0]                         # no such strap in the core
    sig = {**db, "VDD": dict(db["VDD"], use="SIGNAL")}
    lef = (LEF % "").replace("USE POWER", "USE SIGNAL")
    assert C.compare(view(tmp_path, text=lef), truth(pins=sig, metal=metal, cuts=joined))["pins"]      # a signal pin has to stand on the database pin


def test_an_extension_longer_than_the_wire_is_cut_back_and_the_far_wire_blocked(tmp_path):
    """S81 rxsf ck, 12-25: the pin shape ran on over a 242 nm gap of the real wire"""
    f = pin_view(tmp_path)
    f.write_text(f.read_text().replace("    END\n  END a", "        RECT 1.200 1.000 2.500 1.024 ;\n    END\n  END a"))
    t = dict(schema="opentallas.core_view_db.v2", block="core", size=[10000, 10000], macros_inside=0, cuts={},
             metal={"M4": [[1000, 1000, 1600, 1024], [1900, 1000, 2500, 1024]]}, pins={"a": dict(use="SIGNAL", shapes=[["M4", 1000, 1000, 1300, 1024]])})
    text, rec = C.repair(f, t)
    v = C.parse_lef(text)
    assert v["pins"]["a"]["shapes"] == [("M4", (1000, 1000, 1300, 1024)), ("M4", (1200, 1000, 1600, 1024))]
    assert rec["pins_trimmed"] == ["a"] and v["obs"]["M4"] == [(1900, 1000, 2500, 1024)]
    assert C.compare(v, t)["ok"]
    text, rec = C.repair(f, t, keep=["a"])                                     # the router has no other access (qkd_ahub ck[5])
    assert rec["pins_with_extension_without_metal"] == ["a"] and "pins_trimmed" not in rec
    assert ("M4", (1200, 1000, 2500, 1024)) in C.parse_lef(text or f.read_text())["pins"]["a"]["shapes"]


def test_uncovered_metal_is_blocked(tmp_path):
    f = pin_view(tmp_path)
    t = dict(schema="opentallas.core_view_db.v2", block="core", size=[10000, 10000], macros_inside=0, cuts={},
             metal={"M4": [[1000, 1000, 1500, 1024]]}, pins={"a": dict(use="SIGNAL", shapes=[["M4", 1000, 1000, 1300, 1024]])})
    text, rec = C.repair(f, t)
    assert rec == {"metal_added": {"M4": 1}} and C.parse_lef(text)["obs"]["M4"] == [(1348, 1000, 1500, 1024)]      # not in contact with the pin


def test_a_pin_narrowed_in_the_database_is_narrowed_in_the_view(tmp_path):
    f = pin_view(tmp_path)
    t = dict(schema="opentallas.core_view_db.v2", block="core", size=[10000, 10000], macros_inside=0, cuts={}, metal={},
             pins={"a": dict(use="SIGNAL", shapes=[["M4", 1000, 1000, 1200, 1024]])})
    text, rec = C.repair(f, t)
    assert C.parse_lef(text)["pins"]["a"]["shapes"] == [("M4", (1000, 1000, 1200, 1024))] and rec == {"pins_trimmed": ["a"]}
    t["pins"]["a"]["shapes"] = [["M4", 1100, 1000, 1400, 1024]]                # moved, not narrowed: another build
    assert C.repair(f, t) == (None, {})


def cuts_kit(tmp_path):
    old, new = b"MACRO core\nold\n", b"MACRO core\nnew\n"
    (tmp_path / "kit/macros").mkdir(parents=True)
    (tmp_path / "kit/macros/core.lef").write_bytes(old)
    (tmp_path / "kit/macros/sram.lef").write_bytes(b"x")
    d = tmp_path / "store" / C._sha(new)
    d.mkdir(parents=True)
    (d / "core.lef").write_bytes(new)
    t = tmp_path / "t.tsv"
    t.write_text("# comment\n" + "\t".join(("core.lef", C._sha(old), C._sha(new), "ab" * 32)) + "\n")
    return tmp_path / "kit", tmp_path / "store", C.table(t), new


def test_stage_takes_the_proven_view_once(tmp_path):
    k, store, rows, new = cuts_kit(tmp_path)
    assert [(r["name"], r["status"]) for r in C.stage_kit(k, rows, store, log=lambda *_: None)] == [("core.lef", "replaced")]
    assert (k / "macros/core.lef").read_bytes() == new and (k / "macros/sram.lef").read_bytes() == b"x"
    assert json.loads((k / C.RECEIPT).read_text())["rows"][0]["db_sha256"] == "ab" * 32
    assert [r["status"] for r in C.stage_kit(k, rows, store, log=lambda *_: None)] == ["proven"]


def test_stage_stops_when_the_store_is_absent_or_wrong(tmp_path):
    k, store, rows, new = cuts_kit(tmp_path)
    with pytest.raises(ValueError, match="absent on this host or not visible in this sandbox"):
        C.stage_kit(k, rows, tmp_path / "elsewhere")
    next(store.glob("*/core.lef")).write_bytes(b"other")
    with pytest.raises(ValueError, match="does not match its sha256"):
        C.stage_kit(k, rows, store)
    assert (k / "macros/core.lef").read_bytes() != new


def test_stage_stops_at_an_unproven_view_and_leaves_the_kit(tmp_path):
    k, store, rows, _ = cuts_kit(tmp_path)
    (k / "macros/core.lef").write_bytes(b"MACRO core\nthird\n")
    with pytest.raises(ValueError, match="CORE-VIEW-UNPROVEN core.lef"):
        C.stage_kit(k, rows, store, log=lambda *_: None, accept="")
    assert (k / "macros/core.lef").read_bytes() == b"MACRO core\nthird\n" and not (k / C.RECEIPT).exists()


def test_a_stop_changes_no_other_view(tmp_path):
    k, store, rows, _ = cuts_kit(tmp_path)
    rows = {**rows, ("z.lef", "1" * 64): dict(name="z.lef", base_sha256="1" * 64, sha256="2" * 64, db_sha256="3" * 64)}
    before = (k / "macros/core.lef").read_bytes()
    (k / "macros/z.lef").write_bytes(b"MACRO z\n")
    with pytest.raises(ValueError, match="z.lef"):
        C.stage_kit(k, rows, store, log=lambda *_: None, accept="")
    assert (k / "macros/core.lef").read_bytes() == before and not (k / "macros/core.odb.sha").exists()


def test_an_accepted_view_is_named_by_sha_and_stands_in_the_receipt(tmp_path):
    k, store, rows, _ = cuts_kit(tmp_path)
    (k / "macros/core.lef").write_bytes(b"MACRO core\nthird\n")
    sha = C._sha(b"MACRO core\nthird\n")
    r = C.stage_kit(k, rows, store, log=lambda *_: None, accept="core.lef:" + sha[:12])
    assert r[0]["status"] == "accepted" and json.loads((k / C.RECEIPT).read_text())["rows"][0]["by"] == C.ACCEPT
    with pytest.raises(ValueError, match="CORE-VIEW-UNPROVEN"):
        C.stage_kit(k, rows, store, log=lambda *_: None, accept="core.lef:" + "0" * 12)
    for bad in ("core.lef", "core.lef:", "core.lef:12", "*"):
        with pytest.raises(ValueError, match="is not <name>"):
            C.stage_kit(k, rows, store, log=lambda *_: None, accept=bad)


def test_a_view_of_another_database_stops(tmp_path):
    k, store, rows, new = cuts_kit(tmp_path)
    old = (k / "macros/core.lef").read_bytes()
    side = k / "macros/core.odb.sha"
    side.write_text("cd" * 32 + " " + C._sha(old) + "\n")
    with pytest.raises(ValueError, match="names core database cdcdcdcdcdcd"):
        C.stage_kit(k, rows, store, log=lambda *_: None, accept="")
    assert (k / "macros/core.lef").read_bytes() == old
    side.write_text("ab" * 32 + " " + C._sha(old) + "\n")
    assert C.stage_kit(k, rows, store, log=lambda *_: None, accept="")[0]["status"] == "replaced"
    assert side.read_text() == "ab" * 32 + " " + C._sha(new) + "\n"           # the kit names the database and the view it now holds


def test_a_wrong_view_is_replaced_or_stops_and_is_never_accepted(tmp_path):
    k, store, rows, new = cuts_kit(tmp_path)
    lef, side = k / "macros/core.lef", k / "macros/core.odb.sha"
    sha = C._sha(lef.read_bytes())
    wrong = {("core.lef", sha): dict(db_sha256="cd" * 32, reason="drawn from another version")}
    acc = "core.lef:" + sha
    said = []
    side.write_text("ef" * 32 + " " + sha + "\n")               # a third database: nobody knows what this kit is
    with pytest.raises(ValueError, match="names core database efef"):
        C.stage_kit(k, rows, store, log=said.append, accept=acc, wrong=wrong)
    side.write_text("cd" * 32 + " " + sha + "\n")               # the wrong view's own database: no reason to stop, the view goes
    assert [r["status"] for r in C.stage_kit(k, rows, store, log=said.append, accept="", wrong=wrong)] == ["replaced"]
    assert lef.read_bytes() == new and side.read_text().startswith("ab" * 32) and any("drawn from another version" in x for x in said)
    lef.write_bytes(b"MACRO core\nold\n")
    for table in ({}, {x: r for x, r in rows.items() if x[1] != sha}):          # no right view for it: stop, whatever was accepted
        with pytest.raises(ValueError, match="WRONG VIEW, drawn from another version"):
            C.stage_kit(k, table, store, log=said.append, accept=acc, wrong=wrong)


def test_a_view_the_generator_rewrote_is_reported_and_an_untouched_one_stops(tmp_path):
    k, store, rows, new = cuts_kit(tmp_path)
    lef, src = k / "macros/core.lef", tmp_path / "plan/core.lef"
    src.parent.mkdir()
    src.write_bytes(b"MACRO core\nplan\n")
    lef.write_bytes(b"MACRO core\nplan\nOBS\n")
    said = []
    r, = C.stage_kit(k, rows, store, log=said.append, accept="", wrong={}, sources={"core.lef": src})
    assert r["status"] == "rewritten" and r["source_sha256"] == C._sha(src.read_bytes()) and r["source_listed"] is False
    assert json.loads((k / C.RECEIPT).read_text())["rows"] == [r] and any("rewritten by the generator" in x for x in said)
    assert lef.read_bytes() == b"MACRO core\nplan\nOBS\n" and not (k / "macros/core.odb.sha").exists()      # nothing claims it is proven
    stops = lambda **q: pytest.raises(ValueError, match=q.pop("match", "never compared"))      # noqa: E731
    lef.write_bytes(src.read_bytes())
    with stops():                                                             # as in the plan: untouched
        C.stage_kit(k, rows, store, log=said.append, accept="", wrong={}, sources={"core.lef": src})
    lef.write_bytes(b"MACRO core\nother\n")
    for sources in (None, {}, {"core.lef": tmp_path / "absent.lef"}, {"x.lef": src}):          # no source to compare with
        with stops():
            C.stage_kit(k, rows, store, log=said.append, accept="", wrong={}, sources=sources)
    lef.write_bytes(b"MACRO core\nold\n")                                      # a listed view is replaced whatever the plan's file was
    assert [r["status"] for r in C.stage_kit(k, rows, store, log=said.append, accept="", wrong={}, sources={"core.lef": src})] == ["replaced"]
    assert lef.read_bytes() == new


def test_a_wrong_view_stops_untouched_and_rewritten(tmp_path):
    k, store, rows, _ = cuts_kit(tmp_path)
    lef, src = k / "macros/core.lef", tmp_path / "plan.lef"
    src.write_bytes(b"MACRO core\nplan\n")
    row = dict(db_sha256="cd" * 32, reason="drawn from another version")
    for data, name in ((b"MACRO core\nplan\n", src.read_bytes()), (b"MACRO core\nplan\nOBS\n", src.read_bytes()), (b"MACRO core\nplan\nOBS\n", b"MACRO core\nplan\nOBS\n")):
        lef.write_bytes(data)
        with pytest.raises(ValueError, match="WRONG VIEW.*drawn from another version"):
            C.stage_kit(k, rows, store, log=lambda *_: None, accept="core.lef:" + C._sha(data), wrong={("core.lef", C._sha(name)): row}, sources={"core.lef": src})


def test_a_note_of_the_table_is_said(tmp_path):
    k, store, rows, _ = cuts_kit(tmp_path)
    t = tmp_path / "t.tsv"
    t.write_text(t.read_text().rstrip("\n") + "\tdatabase not counted yet\n")
    said = []
    C.stage_kit(k, C.table(t), store, log=said.append, accept="", wrong={})
    assert any("NOTE core.lef" in x and "database not counted yet" in x for x in said)


@pytest.mark.parametrize("row", ["a.lef\t" + "1" * 64 + "\t" + "2" * 64, "a.lef\t" + "1" * 63 + "\t" + "2" * 64 + "\tx", "a.lef\t" + "1" * 64 + "\t" + "2" * 64 + "\t ",
                                 "\n".join(["a.lef\t" + "1" * 64 + "\t" + "2" * 64 + "\tx"] * 2)])
def test_a_bad_row_of_the_wrong_views_stops(tmp_path, row):
    (tmp_path / "w.tsv").write_text(row + "\n")
    with pytest.raises(ValueError):
        C.wrong_views(tmp_path / "w.tsv")


def test_a_kit_without_listed_cores_gets_no_receipt(tmp_path):
    k, store, _, _ = cuts_kit(tmp_path)
    assert C.stage_kit(k, {}, store) == [] and not (k / C.RECEIPT).exists()


def test_two_rows_for_one_view_stop(tmp_path):
    f = tmp_path / "t.tsv"
    f.write_text("".join("\t".join(("a.lef", "1" * 64, x * 64, "3" * 64)) + "\n" for x in "24"))
    with pytest.raises(ValueError, match="two rows"):
        C.table(f)


def test_the_committed_table_reads():
    rows = C.table()
    assert rows
    for n, s in C.wrong_views():                                # a wrong view is never the proven one
        assert (n, s) not in rows or rows[(n, s)]["sha256"] != s


def test_generation_calls_the_step_after_the_last_view_change():
    s = Path(C.__file__).with_name("gen_phys.py").read_text()
    assert s.count("core_view_db as _CVD") == 1
    assert s.index("_CPA.stage_kit_cfg7_obs(") < s.index("_CVD.stage_kit(kd, sources=") < s.index("srcs.append(f\"/work/rtl/{Path(f).name}\")")


def test_a_repair_that_does_not_do_its_job_stops(tmp_path, monkeypatch):
    f = pin_view(tmp_path)
    t = dict(schema="opentallas.core_view_db.v2", block="core", size=[10000, 10000], macros_inside=0, cuts={},
             metal={"M4": [[1000, 1000, 1500, 1024]]}, pins={"a": dict(use="SIGNAL", shapes=[["M4", 1000, 1000, 1300, 1024]])})
    monkeypatch.setattr(C, "add_obs", lambda text, _macro, _cuts: text + "\n")
    with pytest.raises(ValueError, match="the repaired view is not faithful"):
        C.repair(f, t)


def test_a_power_strap_with_a_shorter_end_is_shortened_and_not_dropped(tmp_path):
    """dsdv_svc_sx_hrow, qkd_ectlk_q0/q3 12-25: straps are not connected to each other on their own layer; the first version dropped the short ones"""
    f = tmp_path / "v.lef"
    f.write_text("MACRO core\n  SIZE 10.000 BY 10.000 ;\n  PIN VDD\n    USE POWER ;\n    PORT\n      LAYER M5 ;\n        RECT 1.000 1.000 1.120 9.000 ;\n"
                 "        RECT 5.000 1.000 5.120 9.000 ;\n        RECT 7.000 1.000 7.120 2.000 ;\n    END\n  END VDD\n  OBS\n    LAYER M4 ;\n      RECT 0.000 0.000 10.000 10.000 ;\n  END\nEND core\n")
    straps = [["M5", 1000, 1000, 1120, 9000], ["M5", 5000, 1500, 5120, 9000]]
    t = dict(schema="opentallas.core_view_db.v2", block="core", size=[10000, 10000], macros_inside=0, cuts={}, metal={"M5": [x[1:] for x in straps]},
             pins={"VDD": dict(use="POWER", shapes=straps)})
    text, rec = C.repair(f, t)
    assert rec == {"pins_trimmed": ["VDD"]}
    assert sorted(C.parse_lef(text)["pins"]["VDD"]["shapes"]) == [("M5", (1000, 1000, 1120, 9000)), ("M5", (5000, 1500, 5120, 9000))]      # the third has no metal


def test_a_pin_cut_back_beside_a_blockage_end_gets_the_line_end_repair(tmp_path):
    """dsdv_svc_sx_hrow and ot_s81_cfg7_seq 12-25: kit_preflight col_view_eol refused the first versions (317 and 101 pins)"""
    import view_eol_rule as V
    lef = """MACRO core
  SIZE 10.000 BY 10.000 ;
  PIN a
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT 0.000 1.000 0.100 1.024 ;
    END
  END a
  OBS
    LAYER M5 ;
      RECT 0.100 1.000 0.600 1.024 ;
  END
END core
"""
    t = dict(schema="opentallas.core_view_db.v2", block="core", size=[10000, 10000], macros_inside=0, cuts={},
             pins={"a": dict(use="SIGNAL", shapes=[["M5", 0, 1000, 84, 1024]])}, metal={"M5": [[0, 1000, 84, 1024], [110, 1000, 600, 1024]]})
    new, rec = C.repair(view(tmp_path, text=lef), t)
    assert rec["pins_trimmed"] == ["a"] and rec["line_ends_closed"] == 1
    assert V.summary(new) == {} and C.compare(C.parse_lef(new), t)["ok"]


@pytest.mark.parametrize("flags", [[], ["-I"]])
def test_form_runs_in_an_isolated_python(tmp_path, flags):
    # python3 -I leaves the script's folder out of sys.path; form needs view_eol_rule from there
    t = tmp_path / "t.json.gz"
    with gzip.open(t, "wt") as f:
        json.dump(truth(cuts={"V5": [[1010, 1500, 1090, 1580]]}), f)
    v, o = view(tmp_path), tmp_path / "out.lef"
    r = subprocess.run([sys.executable, *flags, str(Path(C.__file__).resolve()), "form", str(v), str(t), str(o)], capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "FAITHFUL core" in r.stdout and o.is_file()


# VIEW-LOW 12-26: M1-M3, V1, V2 (qkd_ectlk_q3 89f5f528f043: the blanket blockage ends 1.153 um below the outline, the core's wires above it were in no view)
BLANKET = "".join(f"    LAYER {m} ;\n      RECT 0.000 0.000 10.000 9.000 ;\n" for m in ("M1", "M2", "M3"))


def test_a_low_wire_above_the_big_blockage_is_hidden(tmp_path):
    t = truth()
    t["metal"]["M2"] = [[100, 100, 5000, 118], [100, 9500, 5000, 9518]]
    r = C.compare(view(tmp_path, BLANKET), t)
    assert not r["ok"] and r["metal"] == {"M2": 1} and r["low"] == {"M2": [1, 0]} and r["where"]["M2"] == {"west": 1, "north": 1}
    t["metal"]["M2"] = t["metal"]["M2"][:1]
    assert C.compare(view(tmp_path, BLANKET), t)["ok"]


@pytest.mark.parametrize("layer,rect,edge", [("M1", [4000, 4000, 4018, 4300], "inside"), ("M2", [0, 5000, 40, 5018], "west"), ("M3", [9980, 5000, 9998, 5400], "east"),
                                             ("M3", [5000, 0, 5018, 300], "south")])
def test_every_low_layer_every_edge_and_the_inside(tmp_path, layer, rect, edge):
    r = C.compare(view(tmp_path), truth(metal={layer: [rect]}))
    assert not r["ok"] and r["metal"] == {layer: 1} and r["where"][layer] == {edge: 1}


def test_metal_inside_a_cell_counts_at_its_placed_position(tmp_path):
    t = truth(cells=dict(masters=[dict(name="INV", size=[100, 270], shapes=[["M1", 10, 20, 28, 120]])], insts=[[0, "R0", 200, 200], [0, "MX", 200, 8850]]))
    r = C.compare(view(tmp_path, BLANKET), t)                # the second one: y 8850 + 270 - 120 .. 8850 + 270 - 20 = 9000 .. 9100, just above the blanket
    assert r["low"] == {"M1": [0, 1]} and C.real_shapes(C.read_lef(view(tmp_path, BLANKET)), t, "M1") == [((210, 9000, 228, 9100), True)]
    t["cells"]["insts"][1][1] = "R0"                          # not mirrored it ends below 9000
    assert C.compare(view(tmp_path, BLANKET), t)["ok"]


@pytest.mark.parametrize("orient,want", [("R0", (1, 2, 3, 5)), ("MX", (1, 5, 3, 8)), ("MY", (7, 2, 9, 5)), ("R180", (7, 5, 9, 8)), ("R90", (5, 1, 8, 3)), ("R270", (2, 7, 5, 9)),
                                         ("MXR90", (2, 1, 5, 3)), ("MYR90", (5, 7, 8, 9))])
def test_orientations(orient, want):
    assert C._place((1, 2, 3, 5), orient, 10, 10) == want


def test_a_low_cut_counts_only_where_neither_metal_is_blocked(tmp_path):
    t = truth(cuts={"V1": [[200, 9500, 218, 9518]]}, metal={"M1": [[200, 9500, 218, 9600]], "M2": [[190, 9500, 230, 9518]]})
    r = C.compare(view(tmp_path, BLANKET), t)
    assert r["cuts"] == {"V1": [(200, 9500, 218, 9518)]} and set(r["metal"]) == {"M1", "M2"}
    m2 = BLANKET + "    LAYER M2 ;\n      RECT 0.190 9.500 0.230 9.518 ;\n"
    r = C.compare(view(tmp_path, m2), t)                     # M2 over the cut is blocked: the metal spacing keeps a parent via away
    assert r["cuts"] == {} and set(r["metal"]) == {"M1"}


def test_form_blocks_exactly_the_hidden_low_shapes(tmp_path):
    t = truth(cuts={"V1": [[200, 9500, 218, 9518]]}, metal={"M1": [[200, 9500, 218, 9600]], "M2": [[190, 9500, 230, 9518], [100, 8990, 200, 9008]]})
    f = view(tmp_path, BLANKET)
    text, rec = C.repair(f, t)
    old, new = C.read_lef(f), C.parse_lef(text)
    assert rec == {"metal_added": {"M1": 1, "M2": 2}} and new["pins"] == old["pins"] and new["size"] == old["size"]
    assert {L: rs[len(old["obs"][L]):] for L, rs in new["obs"].items() if rs != old["obs"][L]} == {"M1": [(200, 9500, 218, 9600)],
                                                                                                "M2": [(100, 8990, 200, 9008), (190, 9500, 230, 9518)]}
    assert C.compare(view(tmp_path, text=text), t)["ok"]


def test_a_low_wire_that_continues_a_pin_is_no_finding(tmp_path):
    lef = (LEF % "").replace("LAYER M5 ;\n        RECT 1.000 1.000 1.100 2.000", "LAYER M3 ;\n        RECT 1.000 1.000 1.018 2.000")
    t = truth(pins={"a": dict(use="SIGNAL", shapes=[["M3", 1000, 1000, 1018, 2000]]), "VDD": truth()["pins"]["VDD"]}, metal={"M3": [[1000, 990, 1018, 2040]]})
    assert C.compare(view(tmp_path, text=lef), t)["ok"]
    t["metal"]["M3"] = [[1000, 990, 1018, 2100]]             # farther than the pin's own surroundings
    assert C.compare(view(tmp_path, text=lef), t)["metal"] == {"M3": 1}


def test_an_extract_without_the_low_layers_is_refused(tmp_path):
    f = tmp_path / "t.json"
    f.write_text(json.dumps(truth(schema="opentallas.core_view_db.v1")))
    with pytest.raises(ValueError, match="without M1 to M3"):
        C.read_truth(f)
    assert C.main(["compare", str(view(tmp_path)), str(f)]) == 2


@pytest.mark.parametrize("name,view,db", [
    ("ot_s81dv_eng_finish.lef", "194582a69d4a6fd0e2a608004d3e10c9287a6e50dddfd9a8bef5c2e70192bedb", "62632dbdb708fcc8e9c26a7d7f5ad1f1655607af1e80238e12087d3808772dda"),
    ("ot_s81dv_norm_finish.lef", "839b83d277b8d819a24f851503c7c66b36a8274917df23a104a7aa668f62d880", "7e45396df30ab779864e9c473d7519fa837b503a76248dcafb02d39b2bff20a3"),
    ("ot_s81sl_egg.lef", "db7413079ce529d08f4445e9c78e28d132872ee4c2485b249dd3df6c7c2fa2b3", "cb96efd3c1f1a1f1bc7e66ab3e5ac82ec816a6786145831aa32e781de4d28490"),
    ("ot_s81sl_egn.lef", "d12412c70cce94956785ff2f26da3fdf1ea9f3bdf7618f74a3fabc31e9026b9a", "b2ffa454af0e75d43db1ae55be74329178d8449df3be1041dc336f72f92f9a28")])
def test_a_default_kit_gets_the_exchanged_slice_core(name, view, db):
    """map.json replaces the plan's view first, core_cuts.tsv sees its result: the row of that view must lead to the new pair too, and so must
    every other listed view of the core (PR #1758: four rows still led to the old databases)"""
    import lef_override
    t, first = C.table(), lef_override.rows()[name]
    assert first["external"]                                           # the kit's view after select(), or its base where the store lacks it
    for sha in (first["sha256"], first["base_sha256"]):
        assert (t[(name, sha)]["sha256"], t[(name, sha)]["db_sha256"]) == (view, db), sha[:12]
    assert {(r["sha256"], r["db_sha256"]) for (n, _), r in t.items() if n == name} == {(view, db)}
