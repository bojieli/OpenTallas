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


# ---- v4 own-wire rule, on REAL coordinates of the signed kvpc cores (pcc ODB c303603e, pcf ODB bd980c62) -------------------
def _lef(pins, m4=(), m5=()):
    """pins: [(name, use, layer, [rects um])]; m4 / m5: exact OBS rects (um).  A 300 x 270 macro like qkd_kvs_pcc."""
    out = ["VERSION 5.8 ;", "MACRO core", "  CLASS BLOCK ;", "  SIZE 300 BY 270 ;"]
    for name, use, layer, rects in pins:
        out += [f"  PIN {name}", "    DIRECTION INOUT ;", f"    USE {use} ;", "    PORT", f"      LAYER {layer} ;"]
        out += [f"        RECT  {a} {b} {c} {d} ;" for a, b, c, d in rects]
        out += ["    END", f"  END {name}"]
    out += ["  OBS", "    LAYER M4 ;"] + [f"     RECT  {a} {b} {c} {d} ;" for a, b, c, d in m4]
    out += ["    LAYER M5 ;"] + [f"     RECT  {a} {b} {c} {d} ;" for a, b, c, d in m5]
    return "\n".join(out + ["  END", "END core", ""])


def _gm(tmp_path, text, grow=0.048, own_cut=True, tag="o"):
    src, out = tmp_path / f"{tag}_in.lef", tmp_path / f"{tag}_out.lef"
    src.write_text(text)
    st = K.grow_merge(src, out, grow, own_cut=own_cut)
    new = out.read_text()
    return st, _rects(new, "M4"), _rects(new, "M5")


def _nmr(r):
    return tuple(K._nm(v) for v in r)


def _uncovered(rect, obs, minus=()):
    """parts of rect (um) not covered by obs, after removing `minus` (pin shapes, which never are OBS)"""
    return K.union_minus([_nmr(rect)], [_nmr(o) for o in obs] + [_nmr(m) for m in minus])


def _flush(rects, pin, d=0.024):
    q = (pin[0] - d, pin[1] - d, pin[2] + d, pin[3] + d)
    return [r for r in rects if r[0] < q[2] - 1e-9 and r[2] > q[0] + 1e-9 and r[1] < q[3] - 1e-9 and r[3] > q[1] + 1e-9]


PCC_ES187 = (0, 28.86, 0.192, 28.884)          # pc__land_es[187] (M4, west face) and its own wire
PCC_ES187_WIRE = (0.168, 28.86, 4.017, 28.884)
PCC_PO273 = (277.356, 0, 277.38, 0.192)        # pc__po[273] (M5, south face) and its own wire
PCC_PO273_WIRE = (277.356, 0.16, 277.38, 4.596)


def test_v4_own_wire_leaves_no_halo_m4_m5(tmp_path):
    lef = _lef([("es187", "SIGNAL", "M4", [PCC_ES187]), ("po273", "SIGNAL", "M5", [PCC_PO273])],
               m4=[PCC_ES187_WIRE], m5=[PCC_PO273_WIRE])
    st, m4, m5 = _gm(tmp_path, lef)
    assert _flush(m4, PCC_ES187) == [] and _flush(m5, PCC_PO273) == []
    assert st["M4"]["own_wire_rects"] == 1 and st["M5"]["own_wire_rects"] == 1
    # without the v4 cut the halo is there (this is the published 1125c form): the test sees the defect it fixes
    _, r4, r5 = _gm(tmp_path, lef, own_cut=False, tag="ref")
    assert _flush(r4, PCC_ES187) and _flush(r5, PCC_PO273)
    # the own wire away from its pin stays covered
    assert _uncovered((0.3, 28.86, 4.017, 28.884), m4) == [] and _uncovered((277.356, 0.3, 277.38, 4.596), m5) == []


def test_v4_accepted_tradeoff_own_core_opened_inside_zone(tmp_path):
    # F1, stated: the own wire's exact metal inside its pin's zone is no longer OBS (it is the pin's net on the pin's track)
    lef = _lef([("es187", "SIGNAL", "M4", [PCC_ES187])], m4=[PCC_ES187_WIRE])
    _, m4, _ = _gm(tmp_path, lef)
    _, r4, _ = _gm(tmp_path, lef, own_cut=False, tag="ref")
    pt = (0.2, 28.865, 0.21, 28.879)            # on the own wire, 8..18 nm east of the pin end
    assert _uncovered(pt, r4) == [] and _uncovered(pt, m4) != []
    far = (0.26, 28.865, 0.27, 28.879)          # beyond pin + grow: still covered
    assert _uncovered(far, m4) == []


def test_v4_flush_edge_touch_is_own_but_off_track_metal_is_not(tmp_path):
    lef = _lef([("es187", "SIGNAL", "M4", [PCC_ES187])], m4=[(0.192, 28.86, 4.017, 28.884)])   # abuts the pin end only
    st, m4, _ = _gm(tmp_path, lef)
    assert st["M4"]["own_wire_rects"] == 1 and _flush(m4, PCC_ES187) == []
    under = (0, 28.836, 4, 28.86)                # same-pin metal flush UNDER the pin, on the next track: not own_wire
    st, m4, _ = _gm(tmp_path, _lef([("es187", "SIGNAL", "M4", [PCC_ES187])], m4=[under]), tag="u")
    assert st["M4"]["own_wire_rects"] == 0 and _uncovered(under, m4, minus=[PCC_ES187]) == []


PCC_FTCK = [(90.048, 63.615, 90.096, 64.095), (90.06, 63.749, 93.036, 63.803)]    # ft_ck_i_1 M5: real pin + 3 um stub
PCC_FTCK_CROSS = [(90.444, 63.572, 90.468, 64.068), (91.26, 59.82, 91.284, 128.292), (91.644, 63.228, 91.668, 122.004),
                  (92.172, 48.396, 92.196, 118.02)]                                 # clknet_leaf_1286_ck[0], _023583_, net18149, net18135
PCC_STRAPS = [(92.724, 4.297, 92.844, 263.543), (92.916, 4.311, 93.036, 263.529)]   # VSS, VDD (strap metal is OBS)


def test_v4_stub_over_foreign_wires_and_pg_changes_nothing(tmp_path):
    lef = _lef([("ft_ck_i_1", "SIGNAL", "M5", PCC_FTCK)], m5=PCC_FTCK_CROSS + PCC_STRAPS)
    st, _, m5 = _gm(tmp_path, lef)
    _, _, r5 = _gm(tmp_path, lef, own_cut=False, tag="ref")
    assert st["M5"]["own_wire_rects"] == 0 and sorted(m5) == sorted(r5)
    for r in PCC_FTCK_CROSS + PCC_STRAPS:
        assert _uncovered(r, m5, minus=PCC_FTCK) == [], r


PCF_CK0 = [(45.312, 133.68, 45.36, 134.16), (44.7, 132.287, 45.516, 133.777), (44.7, 133.856, 45.516, 135.025)]  # ck[0], 2 false ports
PCF_CK0_FOREIGN = [(45.084, 122.508, 45.108, 233.172), (44.7, 124.812, 44.724, 248.772), (44.892, 133.212, 44.916, 136.692),
                   (45.204, 134.232, 45.324, 263.543), (45.204, 4.297, 45.324, 133.608),
                   (45.396, 134.232, 45.516, 263.529), (45.396, 4.311, 45.516, 133.608)]   # _010215_, _010221_, net5328, VSS x2, VDD x2


def test_v4_false_port_blocks_over_foreign_wires_and_pg_change_nothing(tmp_path):
    lef = _lef([("ck0", "SIGNAL", "M5", PCF_CK0)], m5=PCF_CK0_FOREIGN)
    st, _, m5 = _gm(tmp_path, lef)
    _, _, r5 = _gm(tmp_path, lef, own_cut=False, tag="ref")
    assert st["M5"]["own_wire_rects"] == 0 and sorted(m5) == sorted(r5)


def test_v4_own_wire_of_pin_a_is_foreign_at_pin_b(tmp_path):
    a_pin, a_wire = (9.8, 28.812, 10, 28.836), (0, 28.812, 9.9, 28.836)     # A's wire runs one min spacing under pin b
    lef = _lef([("b", "SIGNAL", "M4", [PCC_ES187]), ("a", "SIGNAL", "M4", [a_pin])], m4=[PCC_ES187_WIRE, a_wire])
    st, m4, _ = _gm(tmp_path, lef, grow=0.1)                    # a large grow opens a wire-wide band if the rule is wrong
    assert st["M4"]["own_wire_rects"] == 2
    assert _uncovered((0, 28.812, 0.5, 28.836), m4) == []       # A's real metal under pin b stays covered


def test_v4_one_conductor_own_wire_of_two_pins(tmp_path):
    d_pin = (8, 28.86, 8.192, 28.884)
    wire = (0.168, 28.86, 8.024, 28.884)                         # same track, touches pin b at one end and pin d at the other
    foreign = (0, 28.812, 4, 28.836)
    pins = [("b", "SIGNAL", "M4", [PCC_ES187]), ("d", "SIGNAL", "M4", [d_pin])]
    st, m4, _ = _gm(tmp_path, _lef(pins, m4=[wire]))
    assert st["M4"]["own_wire_rects"] == 1
    assert _flush(m4, PCC_ES187) == [] and _flush(m4, d_pin) == []      # no own-wire halo at EITHER pin
    # with a foreign wire one min spacing under pin b, that wire keeps its whole grown OBS (also beside the pin)
    _, m4f, _ = _gm(tmp_path, _lef(pins, m4=[wire, foreign]), tag="f")
    assert _uncovered(foreign, m4f, minus=[PCC_ES187]) == [] and _flush(m4f, d_pin) == []


def test_v4_same_centreline_but_other_width_is_not_own(tmp_path):
    # "same width" is half the rule: a wider or a narrower rect on the pin's centreline is not the pin continued, so its
    # growth stays (output identical to the reference)
    for i, rect in enumerate(((0.168, 28.848, 4.017, 28.896), (0.168, 28.866, 4.017, 28.878))):
        lef = _lef([("es187", "SIGNAL", "M4", [PCC_ES187])], m4=[rect])
        st, m4, _ = _gm(tmp_path, lef, tag=f"w{i}")
        _, r4, _ = _gm(tmp_path, lef, own_cut=False, tag=f"r{i}")
        assert st["M4"]["own_wire_rects"] == 0 and sorted(m4) == sorted(r4)


def test_v4_grow_below_two_min_widths_refused(tmp_path):
    lef = _lef([("es187", "SIGNAL", "M4", [PCC_ES187])], m4=[PCC_ES187_WIRE])
    import pytest
    with pytest.raises(ValueError):
        _gm(tmp_path, lef, grow=0.03)
    _gm(tmp_path, lef, grow=0.048, tag="ok")
