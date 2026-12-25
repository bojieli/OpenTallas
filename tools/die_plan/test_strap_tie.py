import json

import strap_tie as T

LEF = """MACRO blk
  SIZE 40 BY 20 ;
  PIN VDD
    PORT
      LAYER M7 ;
        RECT 24.000 1.000 24.288 19.000 ;
    END
  END VDD
  PIN VSS
    PORT
      LAYER M7 ;
        RECT 16.000 1.000 16.288 19.000 ;
    END
  END VSS
  PIN strap_k[0]
    PORT
      LAYER M5 ;
        RECT 20.076 8.000 20.100 8.768 ;
    END
  END strap_k[0]
  PIN strap_k[1]
    PORT
      LAYER M5 ;
        RECT 20.268 8.000 20.292 8.768 ;
    END
  END strap_k[1]
  OBS
    LAYER M6 ;
      RECT 21.000 8.300 21.100 8.340 ;
  END
END blk
"""


def kit(tmp_path, orient="R0", value="2'b01"):
    (tmp_path / "kit/grt").mkdir(parents=True)
    (tmp_path / "views/blk").mkdir(parents=True)
    (tmp_path / "views/blk/blk.lef").write_text(LEF)
    (tmp_path / "kit/grt/grt.tcl").write_text(f"ot_place u0 100.0 200.0 {orient}\n")
    (tmp_path / "kit/grt/route.v").write_text("  blk u0 (.a(b));\n")
    (tmp_path / "v.json").write_text(json.dumps({"blk": {"u0": {"strap_k": value}}}))
    T.main(["plan", "--kit", str(tmp_path / "kit"), "--views", str(tmp_path / "views"), "--values",
            str(tmp_path / "v.json"), "--out", str(tmp_path / "t.json"), "--jobs", "1"])
    return json.loads((tmp_path / "t.json").read_text())


def test_each_bit_goes_to_its_supply_clear_of_block_metal(tmp_path):
    for orient in ("R0", "MX"):
        d = kit(tmp_path / orient, orient)
        assert d["stats"]["tied"] == 2 and not d["failed"]
        by = {t["pin"]: t for t in d["ties"]}
        assert by["strap_k[0]"]["net"] == "VDD" and by["strap_k[1]"]["net"] == "VSS"
        fr = T.Frame(orient, 100000, 200000, 40000, 20000)
        obstacle = fr.die((21000, 8300, 21100, 8340))
        wires = [(t["net"], tuple(s[1:])) for t in d["ties"] for s in t["shapes"] if s[0] == "M6"]
        for net, w in wires:
            assert (w[1] + T.HALF6 - T.M6_TRACK) % T.M6_PITCH == 0
            assert T.clear([obstacle], w)
        (a, b) = (wires[0][1], wires[1][1])                  # the two nets keep one M6 space
        assert max(b[1] - a[3], a[1] - b[3]) >= 32 or max(b[0] - a[2], a[0] - b[2]) >= 40


def test_bit_of():
    v = {"strap_k": "6'b011101", "strap_h": "8'hA0"}
    assert [T.bit_of(v, f"strap_k[{i}]") for i in range(6)] == [1, 0, 1, 1, 1, 0]
    assert T.bit_of(v, "strap_h[7]") == 1 and T.bit_of(v, "strap_none[0]") is None


def test_not_own_drops_only_connected_metal():
    pin = (0, 0, 24, 768)
    stub, far, other = (0, 752, 24, 900), (0, 880, 24, 990), (96, 0, 120, 768)
    assert T.not_own([pin, stub, far, other], pin) == [other]


def test_extra_ties_close_only_listed_failures_at_the_same_placement():
    import pytest
    import strap_tie as T
    failed = [dict(inst="a", pin="strap_x[4]"), dict(inst="b", pin="strap_x[4]")]
    extra = [dict(inst="a", pin="strap_x[4]", net="VSS", shapes=[], placed=["R0", 1, 2]),
             dict(inst="z", pin="strap_x[4]", net="VSS", shapes=[], placed=["R0", 0, 0])]
    ties, left = T.merge_extra([], failed, extra, {"a": ("R0", 1, 2), "b": ("R0", 3, 4)})
    assert [t["inst"] for t in ties] == ["a"] and left == [failed[1]]
    with pytest.raises(SystemExit):
        T.merge_extra([], failed, extra, {"a": ("R0", 9, 9)})
    assert T.unconnected([("a", "strap_x", "VDD"), ("b", "strap_x", None), ("c", "strap_y", "n1")]) == [("b", "strap_x", None), ("c", "strap_y", "n1")]


def test_open_obligation_until_the_pin_is_on_the_right_supply_and_the_metal_is_drawn():
    import json
    from pathlib import Path
    import strap_tie as T
    obs = json.loads((Path(T.__file__).parent / T.OBLIGATIONS).read_text())["ties"]
    assert sorted(t["inst"] for t in obs if t["master"].startswith("slw_fw")) == ["sl_W0_fw", "sl_W2_fw", "sl_W4_fw"]
    assert len(obs) == 23
    obs = [t for t in obs if t["master"].startswith("slw_fw")]
    masters = {t["inst"]: t["master"] for t in obs}
    pins = {(t["inst"], t["pin"]): t["net"] for t in obs}
    vias = {}
    for t in obs:
        vias.setdefault(t["net"], set()).update((s[2], s[3]) for s in t["shapes"] if s[0] == "VIA")
    assert T.open_obligations(masters, pins, vias, obs) == []
    assert len(T.open_obligations(masters, {}, vias, obs)) == 3                       # unapplied
    wrong = dict(pins); wrong[("sl_W4_fw", obs[0]["pin"])] = "VSS"                    # sl_W4 needs VDD
    assert [o[0] for o in T.open_obligations(masters, wrong, vias, obs)] == ["sl_W4_fw"]
    assert len(T.open_obligations(masters, pins, {}, obs)) == 3                       # connected, no metal
    assert T.open_obligations({"x": "another_master"}, {}, {}, obs) == []             # other dies unaffected


def test_a_one_bit_strap_x0_is_also_the_die_pin_x():
    import strap_tie as T
    assert T.die_pin_names("strap_cland_use_0[0]") == ("strap_cland_use_0[0]", "strap_cland_use_0")
    assert T.die_pin_names("strap_k[1]") == ("strap_k[1]",)


def test_json_integer_and_sized_literal_plan_identical_physical_ties(tmp_path):
    old = kit(tmp_path / "sized", "MX", "2'b01")
    integer = kit(tmp_path / "integer", "MX", 1)
    assert integer == old and integer["stats"]["tied"] == 2
    for invalid in (-1, True, 1.5, "2'b02"):
        assert T.bit_of({"strap_k": invalid}, "strap_k[1]") is None


def test_die_checks_reject_an_unqualified_tie_before_reading_odb(tmp_path, monkeypatch):
    import pytest
    import die_real_block_check as B

    path = tmp_path / "obligations.json"
    tie = {"inst": "u0", "pin": "strap_k[0]", "net": "VSS", "shapes": [["VIA", "VIA45", 1, 2]]}
    path.write_text(json.dumps({"ties": [tie]}))
    monkeypatch.setenv("STRAP_OBLIGATIONS", str(path))

    with pytest.raises(ValueError, match=r"ties\[0\].*master"):
        T.check_die()
    with pytest.raises(ValueError, match=r"ties\[0\].*master"):
        B.DieSide(None, "unused.odb", None)

    tie["master"] = "blk"
    path.write_text(json.dumps({"ties": [tie]}))
    assert T.load_obligations() == [tie]
