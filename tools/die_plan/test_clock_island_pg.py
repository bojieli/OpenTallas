"""clock_island_pg: mesh geometry, emitted files, and a check that names every missing piece."""
import json
import pytest
import clock_island_pg as C

I4 = (43200, 25920, 9720, 2160)
VIA = [("M1", "M2"), ("M2", "M3"), ("M3", "M4"), ("M4", "M5"), ("M5", "M6"), ("M6", "M7")]


def drawn(r):
    """shapes and vias a complete island has, from mesh(): the check must pass on them"""
    x0, y0, w, h = r
    m, sh, vi = C.mesh(*r), [], []
    for k in range(h // 270 + 1):
        net, y = ("VSS", "VDD")[(k + y0 // 270) % 2], y0 + 270 * k
        sh += [(net, L, x0, y - 9, x0 + w, y + 9) for L in ("M1", "M2")]
        vi += [(net, "M1", "M2", x0 + 36, y)]
        for p in m["M5"]:
            vi += [(net, a, b, p[net == "VDD"], y) for a, b in VIA[1:4]]
    for j, net in enumerate(("VSS", "VDD")):
        for p in m["M5"]:
            sh.append((net, "M5", p[j] - 60, y0, p[j] + 60, y0 + h))
            vi += [(net, "M5", "M6", p[j], q[j]) for q in m["M6"]]
        for q in m["M6"]:
            sh.append((net, "M6", x0, q[j] - 144, x0 + w, q[j] + 144))
            vi += [(net, "M6", "M7", p[j], q[j]) for p in m["M7"]]
        for p in m["M7"]:
            sh.append((net, "M7", p[j] - 144, m["M6"][0][j] - 144, p[j] + 144, m["M6"][-1][j] + 144))
            vi += [(net, a, b, p[j], m["M6"][0][j]) for a, b in (("M7", "M8"), ("M8", "M9"), ("M9", "M10"), ("M10", "M11"), ("M11", "M12"))]
    return sh, vi


def test_complete_islands_pass_and_every_cut_is_named():
    isl = {"a": I4, "b": (43200 + 129600, 25920, 3240, 2160)}
    sh, vi = (sum(q, []) for q in zip(*(drawn(r) for r in isl.values())))
    assert C.check(isl, sh, vi) == []
    x0b = isl["b"][0]
    for lo in ("M4", "M5", "M6"):                         # one via gone, each layer pair of the mesh
        k = next(i for i, v in enumerate(vi) if v[1] == lo and v[3] >= x0b)
        f = C.check(isl, sh, vi[:k] + vi[k + 1:])
        assert f and all(x.startswith("b: ") for x in f), lo
    for lo in ("M7", "M8", "M9", "M10", "M11"):                  # one M7 strap without its way up
        k = next(i for i, v in enumerate(vi) if v[1] == lo)
        f = C.check(isl, sh, vi[:k] + vi[k + 1:])
        assert f == [x for x in f if x.startswith("a: ") and f"no {lo} via" in x] and len(f) == 1
    for L in ("M1", "M2"):
        k = next(i for i, q in enumerate(sh) if q[1] == L and q[2] >= x0b)
        assert any(x.startswith(f"b: no VSS {L} rail") for x in C.check(isl, sh[:k] + sh[k + 1:], vi))
    k = next(i for i, q in enumerate(sh) if q[1] == "M1" and q[2] >= x0b)          # a rail on the other net
    assert any("no VSS M1 rail" in x for x in C.check(isl, sh[:k] + [("VDD", *sh[k][1:])] + sh[k + 1:], vi))
    assert C.check(isl, [q for q in sh if q[1] != "M7" or q[2] < x0b], vi)
    assert len({x.split(":")[0] for x in C.check(isl, [], [])}) == 2


@pytest.mark.parametrize("r", [(43200, 25920, 3240, 1890), (43200, 25920, 540, 2160), (43210, 25920, 9720, 2160), (43200, 26190, 9720, 2160)])
def test_too_small_or_off_lattice_stops(r):
    with pytest.raises(ValueError):
        C.mesh(*r)


def test_mesh_stays_inside_and_off_phase_islands_keep_the_track_phase():
    for dx, dy in ((0, 0), (54, 540), (972, 5940)):
        x0, y0, w, h = I4[0] + dx, I4[1] + dy, 9720, 2160
        m = C.mesh(x0, y0, w, h)
        for L, R, lo, hi in (("M5", C.M5, x0, x0 + w), ("M6", C.M6, y0, y0 + h), ("M7", C.M7, x0, x0 + w)):
            for p in m[L]:
                assert all(lo <= c - R["w"] // 2 and c + R["w"] // 2 <= hi for c in p)
                assert p[0] % R["tr"] == R["ph"] and p[1] - p[0] == R["w"] + R["sp"]


def plan(*ch):
    return dict(die=dict(channels=[dict(rect_um=list(r), **k) for r, k in ch]))


def test_emit_takes_islands_only(tmp_path):
    ok = dict(clock_channel=True, reason="clock island")
    p = plan(((43.2, 25.92, 52.92, 28.08), dict(ok, name="i4")), ((172.8, 25.92, 176.04, 28.08), ok),
             ((0, 0, 900, 900), dict(clock_channel=True, reason="clock island reserve")), ((0, 0, 900, 100), dict(reason="seal ring")))
    assert C.emit(p, tmp_path) == {"i4": I4, "isl1": (172800, 25920, 3240, 2160)}
    t = (tmp_path / "islands_pre.tcl").read_text()
    assert t.count("dbRow_create") == 16 == t.count("\not_island_tap tap_") and t.count("define_pdn_grid") == 2 and t.count("\npdngen\n") == 1
    assert (tmp_path / "islands.lef").read_text().count("MACRO ISL_") == 2
    assert json.loads((tmp_path / "islands.json").read_text())["i4"] == list(I4)
    with pytest.raises(ValueError, match="overlap"):
        C.islands_of(plan(((43.2, 25.92, 52.92, 28.08), ok), ((50.76, 27.0, 54.0, 29.16), ok)))
    with pytest.raises(ValueError, match="no island"):
        C.emit(plan(((0, 0, 9, 9), dict(reason="seal ring"))), tmp_path)


def test_equal_islands_are_copied_others_drawn():
    isl = {"a": I4, "b": (43200 + 129600, 25920 + 8640, 9720, 2160), "c": (43200, 25920 + 2 * 8640 + 270 * 16, 9720, 2160), "d": (86400, 25920, 3240, 2160)}
    g = C.groups(isl)
    assert g["a"][0] == "b" and "d" in g and sorted(list(g) + sum(g.values(), [])) == ["a", "b", "c", "d"]
    for a, o in g.items():                                # a copy lands exactly where mesh() puts it
        for n in o:
            dx, dy = isl[n][0] - isl[a][0], isl[n][1] - isl[a][1]
            for L, d in (("M5", dx), ("M6", dy), ("M7", dx)):
                assert [tuple(c + d for c in p) for p in C.mesh(*isl[a])[L]] == [tuple(p) for p in C.mesh(*isl[n])[L]]
    assert len(C.groups({"a": I4, "e": (43200 + 54, 25920, 9720, 2160)})) == 2


def test_route_rule_is_written_and_restores_the_technology(tmp_path):
    C.emit(dict(die=dict(channels=[dict(name="isl_0001", reason="clock island", clock_channel=True, rect_um=[43.2, 25.92, 52.92, 28.08])])), tmp_path)
    t = (tmp_path / "islands_route.tcl").read_text()
    assert "@" not in t and t.count("{") == t.count("}")
    tclsh = pytest.importorskip("tkinter").Tcl()
    tclsh.eval("""
      array set area {M10 18070 M11 18070}; set log {}
      namespace eval ord { proc get_db_tech {} { return tech }; proc get_db_block {} { return blk } }
      proc tech {op a} { if {$op eq "findLayer"} { return L$a }; if {$a in $::vias} { return V$a }; return NULL }
      proc blk {op a} { return N$a }
      proc create_ndr args { lappend ::log [list ndr $args] }; proc assign_ndr args { lappend ::log [list assign $args] }
      namespace eval odb { proc dbTechVia_create {t n} { lappend ::vias $n; return NEW$n }; proc dbBox_create args { lappend ::log [list box $args] } }
      set vias {VIA78 VIA89 VIAM9_M10}
      foreach v $vias { proc V$v {op} { return {bw bc} } }
      foreach {n l half} {bw LM8 16 bc LV8 16} { proc $n {op} [string map [list @L $l @H $half] {switch $op {getTechLayer {return @L} xMin - yMin {return -@H} default {return @H}}}] }
      proc LM8 {op args} { return M8 }; proc LV8 {op args} { return V8 }
      foreach q {M10 M11} { proc L$q {op args} [string map [list @Q $q] {if {$op eq "getArea"} { return $::area(@Q) }; set ::area(@Q) [lindex $args 0]}] }
      foreach n {a b c} { proc N$n args {} }
    """)
    tclsh.eval(t)
    tclsh.eval("ot_island_ndr T1 0.36 {a b}; ot_island_ndr T3 1.08 c")
    log = tclsh.eval("set log")
    assert "M8 0.12 M9 0.12 M11 0.18 M12 0.36 M13 0.36" in log and "M12 1.08 M13 1.08" in log and log.count("assign") == 3
    assert log.count("box") == 6                                     # three via copies, made once
    assert "NEWCK_VIA78 LM8 -60 -60 60 60" in log and "NEWCK_VIA78 LV8 -16 -16 16 16" in log
    tclsh.eval("ot_island_route_begin; ot_island_route_begin")
    assert tclsh.eval("set area(M10)") == str(int(18070 * C.AREA_X)) == tclsh.eval("set area(M11)")
    tclsh.eval("ot_island_route_end")
    assert tclsh.eval("set area(M10)") == "18070" == tclsh.eval("set area(M11)")


def test_every_via_of_an_m2_m5_crossing_is_needed():
    sh, vi = drawn(I4)
    for lo in ("M2", "M3", "M4"):
        f = C.check({"a": I4}, sh, [v for v in vi if v[1] != lo])
        assert f and any(f"no {lo} via" in x for x in f), lo
    f = C.check({"a": I4}, sh, [v for v in vi if v[1] not in ("M2", "M3")])
    assert any("no M2 / M3 via" in x for x in f)


def test_vias_of_a_neighbour_do_not_count_and_the_way_up_is_traced():
    up = (I4[0], I4[1] + 10800, *I4[2:])
    isl = {"a": I4, "above": up}
    (sa, va), (sb, vb) = drawn(I4), drawn(up)
    high = ("M7", "M8", "M9", "M10", "M11")
    assert C.check(isl, sa + sb, va + vb) == []
    f = C.check(isl, sa + sb, [v for v in va if v[1] not in high] + vb)
    straps = sum(q[1] == "M7" for q in sa)
    assert len(f) == straps and all(x.startswith("a: ") and "no M7 via" in x for x in f)
    # M8 to M11 moved 3 um away: only with M8 metal between the two places it is a way up
    k = next(i for i, v in enumerate(va) if v[1] == "M7")
    net, x, y = va[k][0], va[k][3], va[k][4]
    far = [(*v[:3], x, y + 3000) if v[1] in high[1:] and v[3] == x and v[0] == net else v for v in va]
    assert C.check({"a": I4}, sa, far) == [f"a: {net} M7 strap at x {x/1000:.3f} has no M8 via on the way to M12"]
    m8 = (net, "M8", x - 60, y - 60, x + 60, y + 3060)
    assert C.check({"a": I4}, sa + [m8], far) == []
    assert len(C.check({"a": I4}, sa + [("VSS" if net == "VDD" else "VDD", *m8[1:])], far)) == 1
    off = [(*v[:3], x + 200, y) if i == k else v for i, v in enumerate(va)]          # M7 via beside the strap
    assert any("no M7 via" in x for x in C.check({"a": I4}, sa, off))


def cells(r):
    x0, y0, w, h = r
    c = [(f"tap{k}", x0, y0 + 270 * k, x0 + 162, y0 + 270 * k + 270, "MX" if k % 2 else "R0", True, True) for k in range(h // 270)]
    return c + [("b0", x0 + 540, y0 + 540, x0 + 2160, y0 + 810, "R0", True, False), ("b1", x0 + 2160, y0 + 540, x0 + 3780, y0 + 810, "MY", True, False),
                ("b2", x0 + 540, y0 + 270, x0 + 2160, y0 + 540, "MX", True, False), ("block", 0, 0, 20000, 20000, "R0", False, False)]


def test_cells_of_an_island():
    isl, c, x, y = {"a": I4}, cells(I4), I4[0], I4[1]
    assert C.check_cells(isl, c) == []
    one = lambda *q: C.check_cells(isl, c + [q])
    assert any("b0 and z overlap" in f or "z and b0 overlap" in f for f in one("z", x + 540, y + 540, x + 2160, y + 810, "R0", True, False))
    assert any("tap0" in f and "overlap" in f for f in one("z", x, y, x + 1620, y + 270, "R0", True, False))
    assert one("z", x + 4320, y + 270, x + 5940, y + 540, "R0", True, False) == [f"a: z at {(x + 4320)/1000:.3f}, {(y + 270)/1000:.3f} has orientation R0: rails swapped"]
    assert any("off the row lattice" in f for f in one("z", x + 4320, y + 400, x + 5940, y + 670, "R0", True, False))
    assert any("off the row lattice" in f for f in one("z", x + 4330, y, x + 5950, y + 270, "R0", True, False))
    for q in (("z", x + 9000, y, x + 10620, y + 270, "R0", True, False), ("z", x + 99000, y, x + 100620, y + 270, "R0", True, False)):
        assert any("z at" in f and "lies in no island" in f for f in one(*q))
    assert C.check_cells(isl, c[1:]) == [f"a: no well tap in the row at y {y/1000:.3f}"]


def test_well_tap_takes_the_free_end_of_its_row():
    t = pytest.importorskip("tkinter").Tcl()
    t.eval("""
      set log {}; proc blk {op args} { if {$op eq "getInsts"} { return {c0 c1 c2} }; if {$op eq "getRows"} { return r0 } }
      namespace eval ord { proc get_db_block {} { return blk }; proc get_db {} { return db } }
      proc db args { return tapm }; proc tapm op { return 162 }; proc r0 op { return site }
      namespace eval odb { proc dbRow_destroy args {}; proc dbInst_create {b m n} { return new$n } }
      proc core op { return 1 }
      foreach {n x y} {c0 1000 0 c1 1000 270 c2 9000 270} { proc $n op "if {\\$op eq {getMaster}} { return core }; return bb$n"
        proc bb$n op "switch \\$op { xMin { return $x } xMax { return [expr {$x + 1620}] } yMin { return $y } }" }
      foreach n {t0 t1 t2} { proc new$n {op args} "lappend ::log $n \\$op \\$args" }
    """)
    t.eval(C.PRE)
    t.eval("ot_island_tap t0 R0 1000 10720 540; ot_island_tap t1 R0 1000 10720 0")
    assert "t0 setLocation {1000 540}" in t.eval("set log") and "t1 setLocation {10558 0}" in t.eval("set log")
    with pytest.raises(Exception, match="both row ends are taken"):
        t.eval("ot_island_tap t2 MX 1000 10620 270")


def test_check_without_islands_is_an_error(tmp_path, monkeypatch):
    import sys
    import types
    (tmp_path / "i.json").write_text("{}")
    monkeypatch.setenv("PG_CHECK_IN", "x")
    monkeypatch.setenv("PG_ISLANDS", str(tmp_path / "i.json"))
    monkeypatch.setitem(sys.modules, "odb", types.SimpleNamespace())
    assert C.main([]) == 2
