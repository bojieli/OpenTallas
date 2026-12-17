"""PG-CORECONN-1 (opt-in partition_types.<t>.core_pg_connect): hard-core VDD/VSS pins land on the tile PG grid.
python3 -m pytest -q tools/die_plan/test_gen_phys_core_pg_connect.py"""
import copy
import filecmp
import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import kit_preflight  # noqa: E402
import schema  # noqa: E402
from test_g2 import PAIR  # noqa: E402


def _lef(d, name="core", vdd="M5", vss="M5"):
    def pin(p, use, lay):
        geo = f"    PORT\n      LAYER {lay} ;\n        RECT 3.0 1.0 3.2 9.0 ;\n    END\n" if lay else ""
        return f"  PIN {p}\n    USE {use} ;\n{geo}  END {p}\n"
    p = Path(d) / f"{name}.lef"
    p.write_text(f"MACRO {name}\n  SIZE 20 BY 10 ;\n{pin('VDD', 'POWER', vdd)}{pin('VSS', 'GROUND', vss)}END {name}\n")
    return str(p)


def _P(d, **lays):
    cores = [dict(inst="u_b.g_cv[0].u_eA", module="core", lef=_lef(d, **lays), origin_um=[10.0, 20.0]),
             dict(inst="u_b.u_eB", module="core4", lef=_lef(d, "core4", "M4", "M4"), origin_um=[50.0, 20.0])]
    return SimpleNamespace(types={"hd": dict(outline_um=[100.0, 100.0], hard_cores=cores, core_pg_connect=True)})


def test_connect_layer_from_lef():
    with tempfile.TemporaryDirectory() as d:
        assert gen_phys.core_pg_connect_layer(_lef(d)) == ("M5", "M6")
        assert gen_phys.core_pg_connect_layer(_lef(d, "a", "M4", "M4")) == ("M4", "M5")
        assert gen_phys.core_pg_connect_layer(_lef(d, "b", "M6", "M6")) == ("M6", "M7")
        for bad in (dict(vss=None), dict(vdd="M7", vss="M7"), dict(vdd="M5", vss="M4")):
            with pytest.raises(ValueError):
                gen_phys.core_pg_connect_layer(_lef(d, "x", **{**dict(vdd="M5", vss="M5"), **bad}))


def test_grids_per_layer_and_opt_in():
    with tempfile.TemporaryDirectory() as d:
        P = _P(d)
        mac = gen_phys.type_macros(P, "hd")
        t = gen_phys.core_pg_grids(P, "hd", mac)
        txt = "\n".join(t)
        assert "add_pdn_connect -grid {core_pg_M5} -layers {M5 M6}" in txt
        assert "add_pdn_connect -grid {core_pg_M4} -layers {M4 M5}" in txt
        assert r"{^u_b\.g_cv\\\[0\\\]\.u_eA$}" in txt        # escaped ODB bracket name as a pdngen regex
        assert gen_phys.core_pg_unconnected(txt, mac) == []
        P.types["hd"]["core_pg_connect"] = False
        assert gen_phys.core_pg_grids(P, "hd", mac) == []


def test_mutant_unconnected_core_pg_pin_fails():
    """Mutants: a core missing from its grid, a grid without the connect, the connect on the wrong layer pair, and
    the default kit PDN (no macro grid at all) each leave a core PG pin unconnected and must be reported."""
    with tempfile.TemporaryDirectory() as d:
        P = _P(d)
        mac = gen_phys.type_macros(P, "hd")
        good = "\n".join(gen_phys.core_pg_grids(P, "hd", mac))
        drop_inst = good.replace(r"{^u_b\.u_eB$}", "{^nobody$}")
        no_conn = "\n".join(l for l in good.splitlines() if "core_pg_M5} -layers" not in l)
        wrong = good.replace("-grid {core_pg_M5} -layers {M5 M6}", "-grid {core_pg_M5} -layers {M4 M5}")
        assert [b[0] for b in gen_phys.core_pg_unconnected(drop_inst, mac)] == ["u_b.u_eB"]
        assert [b[0] for b in gen_phys.core_pg_unconnected(no_conn, mac)] == ["u_b.g_cv[0].u_eA"]
        assert [b[0] for b in gen_phys.core_pg_unconnected(wrong, mac)] == ["u_b.g_cv[0].u_eA"]
        assert len(gen_phys.core_pg_unconnected(gen_phys.PDN, mac)) == 2
        # generation refuses an opted-in type whose macro has no connectable PG pin
        P2 = _P(d, vdd="M5", vss=None)
        with pytest.raises(ValueError):
            gen_phys.core_pg_grids(P2, "hd", gen_phys.type_macros(P2, "hd"))


def test_schema_accepts_flag():
    raw = copy.deepcopy(PAIR)
    raw["partition_types"]["fa"]["core_pg_connect"] = True
    schema.Plan(raw)


def _same_tree(a, b):
    c = filecmp.dircmp(a, b)
    assert not c.left_only and not c.right_only and not c.diff_files, (c.left_only, c.right_only, c.diff_files)
    for sub in c.common_dirs:
        _same_tree(Path(a) / sub, Path(b) / sub)


def test_kit_byte_identical_off_and_grid_on(monkeypatch, low_stack_optin):
    P0 = schema.Plan(copy.deepcopy(PAIR))
    raw = copy.deepcopy(PAIR)
    raw["partition_types"]["fa"]["core_pg_connect"] = True                  # opted in, no macro: nothing to add
    P1 = schema.Plan(raw)
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        gen_phys.write_type_kit(P0, "fa", a, [])
        gen_phys.write_type_kit(P1, "fa", b, [])
        _same_tree(Path(a) / "fa", Path(b) / "fa")
        assert (Path(a) / "fa" / "pdn.tcl").read_text() == gen_phys.PDN
    # with a placed macro the kit pdn.tcl carries its macro grid after the tile grid, and is checked
    monkeypatch.setattr(gen_phys, "core_pg_grids", lambda P, tn, m, root=None, exclude=(): [
        "define_pdn_grid -macro -name {core_pg_M5} -instances {{^u$}} -voltage_domains {CORE} -halo {0}",
        "add_pdn_connect -grid {core_pg_M5} -layers {M5 M6}"])
    monkeypatch.setattr(gen_phys, "core_pg_unconnected", lambda *a, **k: [])
    with tempfile.TemporaryDirectory() as d:
        gen_phys.write_type_kit(P1, "fa", d, [])
        pdn = (Path(d) / "fa" / "pdn.tcl").read_text()
        assert pdn.startswith(gen_phys.PDN) and pdn.endswith("add_pdn_connect -grid {core_pg_M5} -layers {M5 M6}\n")
    monkeypatch.setattr(gen_phys, "core_pg_unconnected", lambda *a, **k: [("u", "M5", "M6")])
    with tempfile.TemporaryDirectory() as d, pytest.raises(ValueError, match="unconnected"):
        gen_phys.write_type_kit(P1, "fa", d, [])


def test_phy_path_uses_layer_grids_when_opted_in():
    with tempfile.TemporaryDirectory() as d:
        P = _P(d)
        phy = ("u_phy", "phy", _lef(d, "phy", "M6", "M6"), None, 0.0, 0.0, "R0")
        mac = gen_phys.type_macros(P, "hd") + [phy]
        doms = [("phy_pg", "VDDPHY", "VSS", (0.0, 0.0, 20.0, 10.0), ["u_phy"])]
        off = gen_phys.phy_pg_pdn(P, "hd", doms, mac, root=d)
        on = gen_phys.phy_pg_pdn(P, "hd", doms, mac, root=d, core_grids=True)
        assert "-grid {core_macros} -layers {M4 M5}" in off and "core_pg_" not in off      # default unchanged
        assert "core_macros" not in on and "-grid {core_pg_M5} -layers {M5 M6}" in on
        assert "u_phy" not in "\n".join(l for l in on.splitlines() if "core_pg_" in l)     # PHY macro keeps its grid
        assert gen_phys.core_pg_unconnected(on, mac, exclude={"u_phy"}) == []
        assert len(gen_phys.core_pg_unconnected(off, mac, exclude={"u_phy"})) == 1          # the M5 core: M4 M5 only


def test_phy_domain_content_without_macro_view_fails_closed():
    # S81-KITS-G 10-30: a PG domain powering content with no lef/lib (u_phy 'rework') was a raw KeyError 'u_phy'
    with tempfile.TemporaryDirectory() as d:
        P = _P(d)
        mac = gen_phys.type_macros(P, "hd")
        doms = [("phy_pg", "VDDPHY", "VSS", (0.0, 0.0, 20.0, 10.0), ["u_phy"])]
        with pytest.raises(ValueError, match=r"PG domain phy_pg \(hd\): powered content \['u_phy'\] has no macro view"):
            gen_phys.phy_pg_pdn(P, "hd", doms, mac, root=d)


def test_default_on_when_unset_and_skips_unlandable_view():
    """PG-CORECONN-2 11-03 class fix: unset core_pg_connect = ON (S81: 136/158 macro types never set it); explicit
    false keeps the legacy bytes; the implicit default skips a view without PG geometry (comment), explicit true
    still raises."""
    with tempfile.TemporaryDirectory() as d:
        P = _P(d)
        del P.types["hd"]["core_pg_connect"]
        mac = gen_phys.type_macros(P, "hd")
        assert gen_phys.core_pg_on(P, "hd")
        txt = "\n".join(gen_phys.core_pg_grids(P, "hd", mac))
        assert "add_pdn_connect -grid {core_pg_M5} -layers {M5 M6}" in txt
        P.types["hd"]["core_pg_connect"] = False
        assert not gen_phys.core_pg_on(P, "hd") and gen_phys.core_pg_grids(P, "hd", mac) == []
        Q = _P(d, vdd=None, vss=None)
        del Q.types["hd"]["core_pg_connect"]
        mq = gen_phys.type_macros(Q, "hd")
        txt = "\n".join(gen_phys.core_pg_grids(Q, "hd", mq))
        assert "# PG-CORECONN-2 (default-on): macro u_b.g_cv[0].u_eA skipped" in txt
        Q.types["hd"]["core_pg_connect"] = True
        with pytest.raises(ValueError):
            gen_phys.core_pg_grids(Q, "hd", mq)


def _obs(d, rects, name="core"):
    lf = Path(d) / f"{name}.lef"
    body = "".join(f"      RECT {r} ;\n" for r in rects)
    lf.write_text(lf.read_text().replace(f"END {name}\n", f"  OBS\n    LAYER M6 ;\n{body}  END\nEND {name}\n"))
    return lf


CORE = (4.32, 4.32)
# tile M6 straps in the type frame: VSS centre 4.32 + 1.968 + k x 4.32, VDD 0.384 above; at origin y = 20.0 the macro
# sees VSS bands at 4.176 + k x 4.32 - 0.144 and VDD 0.384 higher (k = -1..)
BAND = [round(6.288 - 20.0 + 4.32 * k, 3) for k in range(4, 7)]
ALIGNED = [f"0.0 {c + sh - 0.132:.3f} 20.0 {c + sh + 0.156:.3f}" for c in BAND for sh in (0.0, 0.384)]
BETWEEN = [f"0.0 {c + 1.5:.3f} 20.0 {c + 1.788:.3f}" for c in BAND]


def _one(d, obs, name="core"):
    lf = _lef(d, name)
    if obs:
        _obs(d, obs, name)
    return [("u_core", name, lf, None, 10.0, 20.0, "R0")]


@pytest.mark.parametrize("obs", [[], ["3.0 2.0 3.05 2.1", "10.0 0.0 12.0 10.0"], BETWEEN])
def test_obs_on_the_strap_layer_that_leaves_straps_over_the_pins_lands(obs):
    """PG-CORECONN-4 passing control: strap-layer OBS that does not cut every strap over the pins (COL3, S81 xrt) keeps
    the macro grid by default (PG-CORECONN-2 skipped it on the layer name alone)."""
    with tempfile.TemporaryDirectory() as d:
        mac = _one(d, obs)
        P = SimpleNamespace(types={"hd": dict(outline_um=[100.0, 100.0])})
        txt = "\n".join(gen_phys.core_pg_grids(P, "hd", mac))
        assert "add_pdn_connect -grid {core_pg_M5} -layers {M5 M6}" in txt and "skipped" not in txt
        assert gen_phys.core_pg_unreached(gen_phys.PDN, mac, CORE) == ([], [])


@pytest.mark.parametrize("obs", [["0 0 20 10"], ALIGNED])
def test_pins_no_strap_reaches_are_dead(obs):
    """Failing control: a blanket OBS, or the child's own straps as OBS on the tile strap phase (qfd_tile: free runs
    remain between them, but no tile strap is there): both supplies dead; moved off phase (half a pitch) it lands."""
    with tempfile.TemporaryDirectory() as d:
        mac = _one(d, obs)
        dead, _ = gen_phys.core_pg_unreached(gen_phys.PDN, mac, CORE)
        assert dead == [("u_core", "M6", "VDD/VSS")]
        if obs is ALIGNED:
            moved = [(mac[0][0], mac[0][1], mac[0][2], None, 10.0, 22.16, "R0")]
            assert gen_phys.core_pg_unreached(gen_phys.PDN, moved, CORE)[0] == []


def test_polygon_obs_blankets_like_rects():
    assert gen_phys._polygon_slabs([(0, 0), (4, 0), (4, 2), (2, 2), (2, 4), (0, 4)]) == [(0, 0, 4, 2), (0, 2, 2, 4)]


@pytest.mark.parametrize("flag,obs,why", [
    (None, [], None), (None, BETWEEN, None),
    (None, ["0 0 20 10"], "no tile M6 strap reaches the pins at this placement; no macro grid"),
    (None, ALIGNED, "no tile M6 strap reaches the pins at this placement; no macro grid"),
    (True, ALIGNED, "no tile M6 strap reaches the pins at this placement; macro grid emitted"),
    (False, [], "no macro grid; core_pg_connect=false"),
    (None, "nopins", "no connect layer; no macro grid")])
def test_kit_generation_reports_unreachable_macros_and_never_refuses(monkeypatch, capsys, flag, obs, why):
    """Generator level (write_type_kit): the default kit lands a reachable core's pins with no finding; a core no
    strap reaches, without a connect layer, or under core_pg_connect: false generates all the same, with the warning
    line, pg_macro_reach.json and the kit_preflight report."""
    P = schema.Plan(copy.deepcopy(PAIR))
    with tempfile.TemporaryDirectory() as d:
        if obs == "nopins":
            mac = [("u_core", "core", _lef(d, "core", None, None), None, 10.0, 20.0, "R0")]
        else:
            mac = _one(d, obs)
        if flag is not None:
            P.types["fa"]["core_pg_connect"] = flag
        lib = Path(d) / "core_tt.lib"
        lib.write_text("library (core_tt) {\n  cell (core) {\n    area : 200 ;\n  }\n}\n")
        (Path(d) / "core_ff.lib").write_text(lib.read_text().replace("core_tt", "core_ff"))
        monkeypatch.setattr(gen_phys, "type_macros", lambda P_, tn, root=None: [mac[0][:3] + (str(lib),) + mac[0][4:]])
        gen_phys.write_type_kit(P, "fa", Path(d) / "kit", [])
        kd = Path(d) / "kit/fa"
        pdn, err = (kd / "pdn.tcl").read_text(), capsys.readouterr().err
        report = [l for l in kit_preflight.macro_pg_connect(kd) if l.startswith("PG-MACRO-UNREACHABLE")]
        if why is None:
            assert "add_pdn_connect -grid {core_pg_M5} -layers {M5 M6}" in pdn
            assert not (kd / "pg_macro_reach.json").exists() and "PG-MACRO-UNREACHABLE" not in err and not report
            return
        f, = json.loads((kd / "pg_macro_reach.json").read_text())["findings"]
        assert (f["type"], f["macro"], f["master"], f["net"]) == ("fa", "u_core", "core", "VDD/VSS")
        assert why in f["reason"]
        assert report == [gen_phys.core_pg_reach_line(f)] and report[0] in err.splitlines()
        assert ("add_pdn_connect -grid {core_pg_M5}" in pdn) == (flag is True)
        if flag is None:
            assert "# PG-CORECONN-2 (default-on): macro u_core skipped" in pdn


def _m7_lef(d, name="m7top", m6=False, obs_m7=True):
    """M7-top view like S81 rom_elem_q (M6 PG under its own M7 OBS) / bf_col (M7 PG only): VSS left of VDD."""
    def pin(p, use, x):
        g = f"      LAYER M7 ;\n        RECT {x} 0.5 {x + 0.288} 9.5 ;\n        RECT {x + 10.8} 0.5 {x + 11.088} 9.5 ;\n"
        if m6:
            g += f"      LAYER M6 ;\n        RECT 0 {x} 0.032 {x + 0.288} ;\n"
        return f"  PIN {p}\n    USE {use} ;\n    PORT\n{g}    END\n  END {p}\n"
    obs = "  OBS\n    LAYER M7 ;\n      RECT 0 0 20 10 ;\n  END\n" if obs_m7 else ""
    p = Path(d) / f"{name}.lef"
    p.write_text(f"MACRO {name}\n  SIZE 20 BY 10 ;\n{pin('VDD', 'POWER', 1.24)}{pin('VSS', 'GROUND', 0.856)}{obs}END {name}\n")
    return str(p)


def test_m7_top_views_take_publish_mode():
    """PG-CORECONN-3: M7-only PG and M6-PG-under-M7-OBS views are published (die M8 lands them); an M6 view with an
    open M7 keeps the M6 -> M7 grid; a view with PG nowhere stays unlandable."""
    with tempfile.TemporaryDirectory() as d:
        assert gen_phys.core_pg_mode(_m7_lef(d, "a")) == ("publish", "M7")                  # bf_col / capc5r form
        assert gen_phys.core_pg_mode(_m7_lef(d, "b", m6=True)) == ("publish", "M7")         # rom_elem_q form
        assert gen_phys.core_pg_mode(_m7_lef(d, "b", m6=True), strict=False) == ("publish", "M7")
        assert gen_phys.core_pg_mode(_m7_lef(d, "c", m6=True, obs_m7=False)) == ("grid", "M6", "M7")
        assert gen_phys.core_pg_mode(_lef(d)) == ("grid", "M5", "M6")
        with pytest.raises(ValueError):
            gen_phys.core_pg_mode(_lef(d, "x", None, None))


def _P7(d, explicit):
    cores = [dict(inst="u_b.u_e0", module="m7top", lef=_m7_lef(d, "m7top", m6=True), origin_um=[10.0, 20.0]),
             dict(inst="u_b.g[1].u_v", module="m7only", lef=_m7_lef(d, "m7only"), origin_um=[40.0, 20.0],
                  orient="MY"),
             dict(inst="u_b.u_eB", module="core4", lef=_lef(d, "core4", "M4", "M4"), origin_um=[70.0, 20.0])]
    t = dict(outline_um=[100.0, 100.0], hard_cores=cores)
    if explicit:
        t["core_pg_connect"] = True
    return SimpleNamespace(types={"hd": t})


@pytest.mark.parametrize("explicit", [False, True])
def test_publish_instead_of_skip_and_counted_landed(explicit):
    with tempfile.TemporaryDirectory() as d:
        P = _P7(d, explicit)
        mac = gen_phys.type_macros(P, "hd")
        t = gen_phys.core_pg_grids(P, "hd", mac)                 # explicit true no longer raises on M7-top views
        txt = "\n".join(t)
        assert "skipped" not in txt and "-layers {M6 M7}" not in txt
        assert "# PG-CORECONN-3: macro u_b.u_e0 M7 PG straps published" in txt
        assert "add_pdn_connect -grid {core_pg_M4} -layers {M4 M5}" in txt
        pub = gen_phys.core_pg_published(P, "hd", mac)
        assert pub == ["u_b.u_e0", "u_b.g[1].u_v"]
        assert gen_phys.core_pg_unconnected(txt, mac, strict=explicit, published=set(pub)) == []
        # mutant: a publish-mode macro left out of pg_publish.tcl is reported unconnected
        bad = gen_phys.core_pg_unconnected(txt, mac, strict=explicit, published={"u_b.u_e0"})
        assert bad == [("u_b.g[1].u_v", "M7", "die M8 (not published)")]
        P.types["hd"]["core_pg_connect"] = False
        assert gen_phys.core_pg_published(P, "hd", mac) == []


def test_publish_tcl_net_from_master_use_and_overlap_guard():
    tcl = gen_phys.core_pg_publish_tcl(["u_b.u_e0", "u_b.g[1].u_v"])
    assert tcl.startswith("# GENERATED") and "uplevel #0 {" in tcl and tcl.rstrip().endswith("}")
    assert r"pgp_publish {^u_b\.g\\\[1\\\]\.u_v$}" in tcl                          # same regex form as pdngen
    assert "set use [$mt getSigType]" in tcl and "[$n getSigType] ne $use" in tcl     # VDD<-POWER, VSS<-GROUND
    assert "findBTerm [$n getName]" in tcl                                            # bpin on the ITerm's own net
    assert "proc pgp_check" in tcl and "overlaps" in tcl                              # other-net M7 overlap = error
    assert 'error "OT_PG_PUBLISH: published $pgp_insts of 2 macros"' in tcl
    assert tcl.count("{") == tcl.count("}")


def test_kit_post_pdn_publish_and_composition(monkeypatch):
    monkeypatch.setenv("OT_PG_RAIL_CHECK", "0")   # PG-RAIL-CHECK-1 adds its own POST_PDN step to every kit; not the subject here
    P1 = schema.Plan(copy.deepcopy(PAIR))
    monkeypatch.setattr(gen_phys, "core_pg_published", lambda *a, **k: ["u_x"])
    monkeypatch.setattr(gen_phys, "core_pg_unconnected", lambda *a, **k: [])
    with tempfile.TemporaryDirectory() as d:
        gen_phys.write_type_kit(P1, "fa", d, [])
        k = Path(d) / "fa"
        assert "pgp_publish {^u_x$}" in (k / "pg_publish.tcl").read_text()
        assert "export POST_PDN_TCL = /work/pg_publish.tcl" in (k / "config.mk").read_text()
        assert not (k / "post_pdn.tcl").exists()
    monkeypatch.setattr(gen_phys, "pg_island_cuts", lambda *a, **k: [("u_x", "rst_n", (1.0, 2.0, 3.0, 4.0))])
    with tempfile.TemporaryDirectory() as d:
        gen_phys.write_type_kit(P1, "fa", d, [])
        k = Path(d) / "fa"
        assert "export POST_PDN_TCL = /work/post_pdn.tcl" in (k / "config.mk").read_text()
        assert (k / "post_pdn.tcl").read_text().splitlines()[1:] == ["source /work/pg_island_cut.tcl",
                                                                     "source /work/pg_publish.tcl"]


def test_pg_edge_halo_own_grid_opt_in():
    """PG-EDGE-HALO-1: hard_cores[].pg_halo_um > 0 moves that macro to its own core_pg grid with pdngen -halo; the other
    macros and the default (unset) keep the exact legacy line; the connect census still sees every macro."""
    with tempfile.TemporaryDirectory() as d:
        P = _P(d)
        mac = gen_phys.type_macros(P, "hd")
        base = gen_phys.core_pg_grids(P, "hd", mac)
        P.types["hd"]["hard_cores"][0]["pg_halo_um"] = 0.0
        assert gen_phys.core_pg_grids(P, "hd", mac) == base
        P.types["hd"]["hard_cores"][0]["pg_halo_um"] = 1.296
        t = gen_phys.core_pg_grids(P, "hd", mac)
        txt = "\n".join(t)
        assert r"define_pdn_grid -macro -name {core_pg_M5_h1296} -instances {{^u_b\.g_cv\\\[0\\\]\.u_eA$}} -voltage_domains {CORE} -halo {1.296}" in txt
        assert "add_pdn_connect -grid {core_pg_M5_h1296} -layers {M5 M6}" in txt
        assert "define_pdn_grid -macro -name {core_pg_M4} -instances {{^u_b\\.u_eB$}} -voltage_domains {CORE} -halo {0}" in txt
        assert "{core_pg_M5}" not in txt
        assert gen_phys.core_pg_unconnected(txt, mac) == []
        assert gen_phys.core_pg_halos(P, "hd") == {"u_b.g_cv[0].u_eA": 1.296}
        assert schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"][
            "items"]["properties"]["pg_halo_um"]["minimum"] == 0


# COL3-PG 12-05 (C-COL3-PG-OMISSION): the omission class pinned on the real signed view, not a synthetic OBS.  S81
# col_h9_r2 places ot_v41_bf_col3_c twice; its OBS names M6, so the PG-CORECONN-2 default skipped both macro grids with
# only a pdn.tcl comment (0/46 M5 rails viad on both supplies in six routed columns).
_COL3 = (HERE.parents[1] / "physical/die_plan/s81/coregds_views_1130/ot_v41_bf_col3_c/636e126ac57e/"
         "ot_v41_bf_col3_c.lef")
_COL3_SITES = [("u_bound.u_u_e13e.u_view.u_c", 717.228, 959.052, "MY"),     # FN / N in the routed 6_final.def
               ("u_bound.u_u_e13w.u_view.u_c", 259.308, 959.052, "R0")]


@pytest.mark.skipif(not _COL3.is_file(), reason="signed COL3 view not checked out")
def test_signed_s81_col3_view_gets_its_grid_without_a_plan_flag():
    mac = [(i, "ot_v41_bf_col3_c", str(_COL3), None, x, y, o) for i, x, y, o in _COL3_SITES]
    assert "M6" in gen_phys.macro_obs_layers(str(_COL3))          # what the old name-only rule tripped on
    P = SimpleNamespace(types={"col": dict(outline_um=[1442.88, 1226.88])})      # core_pg_connect unset
    txt = "\n".join(gen_phys.core_pg_grids(P, "col", mac))
    assert "skipped" not in txt and "add_pdn_connect -grid {core_pg_M5} -layers {M5 M6}" in txt
    assert gen_phys.core_pg_unconnected(txt, mac) == []
    pdn, ll = gen_phys.core_pg_tile_pdn(P.types["col"])
    for inst, _m, lef, _l, x, y, o in mac:                        # every supply rail has a strap that can via it
        assert gen_phys.core_pg_reach(lef, x, y, o, ll, gen_phys.pg_top_stripes(pdn)) == {"VDD": (46, 46),
                                                                                         "VSS": (46, 46)}, inst


def test_default_kit_is_the_m9_stack_and_a_low_stack_is_refused_without_the_optin(monkeypatch):
    """LAYER-DEFAULT 12-17: no low_stack_optin in this test: the kit this file generates is M1-M9 by default, and OT_GEN_STACK13=0 alone is refused."""
    from stack13 import StackCeilingRefused
    for k in ("OT_GEN_STACK13", "OT_ALLOW_LOW_STACK", "OT_ALLOW_LOW_STACK_REASON"):
        monkeypatch.delenv(k, raising=False)
    P = schema.Plan(copy.deepcopy(PAIR))
    with tempfile.TemporaryDirectory() as d:
        kd = gen_phys.write_type_kit(P, "fa", d, [])
        assert "export MAX_ROUTING_LAYER = M9" in (kd / "config.mk").read_text()
    monkeypatch.setenv("OT_GEN_STACK13", "0")
    with tempfile.TemporaryDirectory() as d, pytest.raises(StackCeilingRefused, match="OT_ALLOW_LOW_STACK"):
        gen_phys.write_type_kit(P, "fa", d, [])
