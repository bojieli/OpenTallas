"""kvpc_exact_m45: M4/M5 OBS become exact, M1-M3 stay blanket, pins and M6/M7 unchanged."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kvpc_exact_m45 as K

HEAD = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 100 BY 50 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT  1 49.5 1.05 50 ;
    END
  END a
  PIN VSS
    DIRECTION INOUT ;
    USE GROUND ;
    PORT
      LAYER M5 ;
        RECT  10 1 10.12 49 ;
    END
  END VSS
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M5 ;
        RECT  12 1 12.12 49 ;
    END
  END VDD
"""
BASE = HEAD + "".join(f"  OBS\n" if i == 0 else "" for i in range(1)) + "".join(
    f"    LAYER M{i} ;\n     RECT  0 0 100 50 ;\n" for i in range(1, 6)) + \
    "    LAYER M6 ;\n     RECT  30 30 31 31 ;\n  END\nEND core\n"
DETAIL = HEAD + "  OBS\n    LAYER M4 ;\n     RECT  20 20 30 20.1 ;\n    LAYER M5 ;\n     RECT  40 0 40.1 50 ;\n" \
    "    LAYER M6 ;\n     RECT  0 0 100 50 ;\n  END\nEND core\n"


def _run(tmp_path, detail_obs, *extra):
    (tmp_path / "b.lef").write_text(BASE)
    (tmp_path / "d.lef").write_text(HEAD + detail_obs + "END core\n")
    out = tmp_path / "n.lef"
    rc = K.main(["--base", str(tmp_path / "b.lef"), "--detail", str(tmp_path / "d.lef"), "--out", str(out),
                 "--receipt", str(tmp_path / "r.json"), *extra])
    return rc, out.read_text()


def _rects(text, layer):
    seg = text.split("  OBS\n")[1]
    seg = seg.split(f"LAYER {layer} ;")[1].split("LAYER")[0]
    return [tuple(map(float, l.split()[1:5])) for l in seg.splitlines() if l.strip().startswith("RECT")]


def test_v1_exact_with_zero_grow(tmp_path):
    rc, new = _run(tmp_path, "  OBS\n    LAYER M4 ;\n     RECT  20 20 30 20.1 ;\n    LAYER M5 ;\n     RECT  40 0 40.1 50 ;\n", "--grow-um", "0")
    assert rc == 0
    assert new.split("  OBS\n")[0] == HEAD
    for i in (1, 2, 3):
        assert f"LAYER M{i} ;\n     RECT  0 0 100 50 ;" in new
    assert _rects(new, "M4") == [(20.0, 20.0, 30.0, 20.1)] and _rects(new, "M5") == [(40.0, 0.0, 40.1, 50.0)]
    assert "RECT  30 30 31 31 ;" in new


def test_v2_grow_merge_and_pin_clear(tmp_path):
    # two M4 wires 0.09 apart (< 2 x pitch) merge into one grown shape; a third 0.2 away stays separate
    obs = ("  OBS\n    LAYER M4 ;\n     RECT  20 20 30 20.024 ;\n     RECT  20 20.114 30 20.138 ;\n"
           "     RECT  20 20.338 30 20.362 ;\n    LAYER M5 ;\n     RECT  40 0 40.024 50 ;\n")
    rc, new = _run(tmp_path, obs)
    assert rc == 0
    m4 = _rects(new, "M4")
    assert (19.952, 19.952, 30.048, 20.186) in m4 and len(m4) == 2
    assert min(r[0] for r in m4) == 19.952
    m5 = _rects(new, "M5")
    assert m5 == [(39.952, 0.0, 40.072, 50.0)]
    st = json.loads((tmp_path / "r.json").read_text())["grow_merge"]
    assert st["grow_um"] == 0.048 and st["stats"]["M4"]["rects_after"] == 2 and st["stats"]["M4"]["rects_before"] == 3
    assert new.split("  OBS\n")[0] == HEAD
    assert "RECT  30 30 31 31 ;" in new


def test_v3_pin_shape_cut_foreign_spacing_kept(tmp_path):
    # pin a (M4) is (1, 49.5)-(1.05, 50).  Its own wire (0.5 .. 1.05) must leave the pin shape ...
    own = "  OBS\n    LAYER M4 ;\n     RECT  0.5 49.5 1.05 50 ;\n    LAYER M5 ;\n     RECT  40 0 40.024 50 ;\n"
    rc, new = _run(tmp_path, own)
    assert rc == 0
    assert not any(r[0] < 1.05 and r[2] > 1.0 and r[1] < 50 and r[3] > 49.5 for r in _rects(new, "M4"))
    # ... while a FOREIGN wire 0.05 beside the pin keeps its whole grown shape (v2 cut it back to 1.098)
    foreign = "  OBS\n    LAYER M4 ;\n     RECT  1.1 49.5 5 50 ;\n    LAYER M5 ;\n     RECT  40 0 40.024 50 ;\n"
    rc, new = _run(tmp_path, foreign)
    assert rc == 0
    m4 = _rects(new, "M4")
    assert min(r[0] for r in m4) == 1.052 and max(r[2] for r in m4) == 5.048


def test_v3_no_sliver_below_min_width(tmp_path):
    # a foreign wire 0.003 wide beside the pin cut would leave slivers; every M4/M5 OBS rect is >= 0.024 in both directions
    obs = ("  OBS\n    LAYER M4 ;\n     RECT  0.5 49.5 1.05 50 ;\n     RECT  1.1 49.5 5 50 ;\n     RECT  7 10 7.003 20 ;\n"
           "    LAYER M5 ;\n     RECT  40 0 40.024 50 ;\n")
    rc, new = _run(tmp_path, obs)
    assert rc == 0
    for L in ("M4", "M5"):
        for r in _rects(new, L):
            assert min(round(r[2] - r[0], 3), round(r[3] - r[1], 3)) >= 0.024, (L, r)
    st = json.loads((tmp_path / "r.json").read_text())["grow_merge"]["stats"]
    assert st["M4"]["dropped"] == 0


def test_fix_slivers_regrow_and_drop():
    bbox = (0, 0, 10000, 10000)
    clear = [(0, 0, 100, 1000)]
    res = [(100, 0, 3000, 1000), (100, 2000, 103, 3000), (50, 1000, 100, 1010), (9990, 5000, 10000, 5010)]
    out, st = K.fix_slivers(res, clear, 24, bbox)
    assert st["slivers_found"] == 3 and st["regrown"] == 3 and st["dropped"] == 0
    assert all(min(r[2] - r[0], r[3] - r[1]) >= 24 for r in out)
    assert not any(r[0] < 100 and r[2] > 0 and r[1] < 1000 and r[3] > 0 for r in out)      # never over the pin shape
    assert all(0 <= r[0] and r[2] <= 10000 for r in out)
    # nothing can grow without touching the pin: dropped
    out2, st2 = K.fix_slivers([(100, 0, 110, 1000)], [(0, 0, 105, 1000), (105, 0, 400, 1000)], 24, bbox)
    assert st2["dropped"] == 1 and out2 == []


def test_v3_real_metal_stays_covered_and_inside(tmp_path):
    obs = "  OBS\n    LAYER M4 ;\n     RECT  0 10 0.024 10.024 ;\n     RECT  50 49.99 80 50 ;\n    LAYER M5 ;\n     RECT  40 0 40.024 50 ;\n"
    rc, new = _run(tmp_path, obs)
    assert rc == 0
    for L in ("M4", "M5"):
        for r in _rects(new, L):
            assert r[0] >= 0 and r[1] >= 0 and r[2] <= 100 and r[3] <= 50      # inside the macro outline
    m4 = _rects(new, "M4")
    assert any(r[0] <= 0 and r[2] >= 0.024 and r[1] <= 10 and r[3] >= 10.024 for r in m4)   # edge wire still covered


def test_splice_args_fixed():
    a = K.splice_args("b", "d", "o")
    assert a[a.index("--layers") + 1] == "M4,M5" and a[a.index("--bloat-factor") + 1] == "0"


def test_union_minus():
    r = K.union_minus([(0, 0, 10, 10), (5, 0, 20, 10)], [(8, 0, 12, 10)])
    assert sorted(r) == [(0, 0, 8, 10), (12, 0, 20, 10)]


def test_rect_index_matches_brute_force():
    """RectIndex (slice_station__t41 speed fix) answers exactly like the full scans it replaced, incl. cell boundaries"""
    import random
    import kvpc_exact_m45 as K
    rnd = random.Random(7)

    def rect():
        x, y = rnd.choice((0, 999, 1000, 1001, rnd.randrange(0, 6000))), rnd.randrange(0, 6000)
        return (x, y, x + rnd.choice((1, 24, 1000, 2500)), y + rnd.choice((1, 24, 1000)))

    rs = [rect() for _ in range(300)]
    ix = K.RectIndex(rs)
    for q in [rect() for _ in range(600)] + rs[:50]:
        assert ix.overlaps(q) == any(q[0] < p[2] and q[2] > p[0] and q[1] < p[3] and q[3] > p[1] for p in rs)
        assert ix.contains(q) == any(c[0] <= q[0] and c[1] <= q[1] and c[2] >= q[2] and c[3] >= q[3] for c in rs)
        touching = [i for i, p in enumerate(rs) if p[0] <= q[2] and p[2] >= q[0] and p[1] <= q[3] and p[3] >= q[1]]
        near = ix.near(q)
        assert near == sorted(near) and set(touching) <= set(near)


# OWN-PIN 12-17: the shapes of the signed qkd_kvs_pcc core (ODB c303603e) at the three kv3_pc_v1 r8f64f1de3 "Short M4"
# markers: pin pc__land_es[187] on M4 with its own wire running east from under it, and pin pc__po[273] on M5 (south face)
# with its own wire running north.  The core has NO other metal within 60 nm of either pin.
OWNPIN_LEF = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 10 BY 50 ;
  PIN b
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT  0 28.86 0.192 28.884 ;
    END
  END b
  PIN c
    DIRECTION OUTPUT ;
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT  5.356 0 5.38 0.192 ;
    END
  END c
  OBS
    LAYER M4 ;
{m4}    LAYER M5 ;
{m5}  END
END core
"""
PIN_B, PIN_C = (0, 28.86, 0.192, 28.884), (5.356, 0, 5.38, 0.192)
OWN_B = "     RECT  0.168 28.86 4.017 28.884 ;\n"        # pin b's own wire (overlaps the pin by 24 nm)
OWN_C = "     RECT  5.356 0.16 5.38 4.596 ;\n"           # pin c's own wire
FOREIGN_B = "     RECT  0 28.812 4 28.836 ;\n"           # another net's wire one min spacing (24 nm) below pin b


def _grow(tmp_path, m4, m5):
    src, out = tmp_path / "in.lef", tmp_path / "out.lef"
    src.write_text(OWNPIN_LEF.format(m4=m4, m5=m5))
    st = K.grow_merge(src, out, 0.048)
    return st, out.read_text()


def _hits(rects, pin, d):
    """rects whose interior meets pin grown by d (d = min spacing 0.024: a rect there sits flush on / against the pin)"""
    q = (pin[0] - d, pin[1] - d, pin[2] + d, pin[3] + d)
    return [r for r in rects if r[0] < q[2] - 1e-9 and r[2] > q[0] + 1e-9 and r[1] < q[3] - 1e-9 and r[3] > q[1] + 1e-9]


def test_v4_own_wire_leaves_no_halo_on_its_pin(tmp_path):
    st, new = _grow(tmp_path, OWN_B, OWN_C)
    assert _hits(_rects(new, "M4"), PIN_B, 0.024) == []     # was OBS 0.12 28.836 4.073 28.86 flush under the pin
    assert _hits(_rects(new, "M5"), PIN_C, 0.024) == []     # was OBS 5.38 0.112 5.428 0.192 flush beside the pin
    # the own wire away from the pin is still covered (grown), only the pin zone opened
    assert any(r[0] <= 0.3 and r[2] >= 4.017 and r[1] <= 28.86 and r[3] >= 28.884 for r in _rects(new, "M4"))
    assert any(r[1] <= 0.3 and r[3] >= 4.596 and r[0] <= 5.356 and r[2] >= 5.38 for r in _rects(new, "M5"))
    assert st["M4"]["own_pin_rects"] == 1 and st["M5"]["own_pin_rects"] == 1


def test_v4_foreign_wire_beside_pin_keeps_its_grown_obs(tmp_path):
    # the other way round: FOREIGN metal one min spacing from the pin keeps its whole grown shape, inside the pin zone too
    st, new = _grow(tmp_path, OWN_B + FOREIGN_B, OWN_C)
    m4 = _rects(new, "M4")
    assert any(r[0] <= 0 and r[2] >= 4 and r[1] <= 28.812 and r[3] >= 28.836 for r in m4)     # foreign core covered
    assert _hits(m4, PIN_B, 0.024)                                                          # and its growth reaches the pin
    assert not any(r[0] < 0.192 and r[2] > 0 and r[1] < 28.884 and r[3] > 28.86 for r in m4)   # pin shape itself never OBS
    assert st["M4"]["own_pin_rects"] == 1


def test_v4_own_wire_of_another_pin_is_foreign_at_this_pin(tmp_path):
    # PR #162 review: net A's wire touches ITS pin (c, on M4 here) and runs one min spacing under pin b.  It is A's own
    # conductor at pin c but foreign at pin b, so under pin b its real metal must stay covered.
    lef = OWNPIN_LEF.replace("      LAYER M5 ;\n        RECT  5.356 0 5.38 0.192 ;",
                             "      LAYER M4 ;\n        RECT  9.8 28.812 10 28.836 ;")
    src, out = tmp_path / "in.lef", tmp_path / "out.lef"
    src.write_text(lef.format(m4=OWN_B + "     RECT  0 28.812 9.9 28.836 ;\n", m5=OWN_C))
    st = K.grow_merge(src, out, 0.1)                       # a larger grow opens a wire-wide band if the rule is wrong
    m4 = _rects(out.read_text(), "M4")
    # every point of A's wire under pin b (x 0 .. 0.3) is still inside some OBS rect
    xs = sorted({0.0, 0.3} | {r[0] for r in m4 if 0 < r[0] < 0.3} | {r[2] for r in m4 if 0 < r[2] < 0.3})
    for a, b in zip(xs, xs[1:]):
        mid = (a + b) / 2
        assert any(r[0] <= mid <= r[2] and r[1] <= 28.812 and r[3] >= 28.836 for r in m4), mid
    assert st["M4"]["own_pin_rects"] == 2


def test_v4_edge_contact_is_own(tmp_path):
    # a conductor that only abuts the pin edge (same track) is the pin's own metal too: no flush OBS on the pin
    st, new = _grow(tmp_path, "     RECT  0.192 28.86 4.017 28.884 ;\n", OWN_C)
    assert _hits(_rects(new, "M4"), PIN_B, 0.024) == []
    assert st["M4"]["own_pin_rects"] == 1
