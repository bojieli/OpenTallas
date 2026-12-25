"""BUMP-AT-PLACED 12-15 (KV-HUBC kv3_hub_C: io_pad_refclk[0] at the PLL's plan y while macro_grid_snap had moved the PLL
1.08 um -> DRT-0421 / DRT-0255 at detail route): a bump die pin sits on its macro pin at the PLACED site, and
kit_gen_lint bump_pin_at_macro fails a kit where it does not."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G           # noqa: E402
import kit_gen_lint as GL      # noqa: E402
import schema as S             # noqa: E402

HERE = Path(__file__).resolve().parent
# one M4 (H, pitch 0.048) signal pin, centre y 4.308 in the macro frame: off the kit M4 track at origin y 25.92
LEF = ("MACRO phy\n SIZE 8.64 BY 8.64 ;\n  PIN refclk\n    DIRECTION INPUT ;\n    PORT\n      LAYER M4 ;\n"
       "        RECT 0.000 4.296 0.200 4.320 ;\n    END\n  END refclk\nEND phy\n")
BUMPS = [dict(port="io_pad_refclk", inst="u_phy", module="phy", pin="refclk", dir="input", width=1)]
PIN_Y = 4.308


def _kit(tmp_path, origin_y):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    (tmp_path / "m.lef").write_text(LEF)
    (tmp_path / "m_tt.lib").write_text("library(phy) {}\n")
    (tmp_path / "m_ff.lib").write_text("library(phy_ff) {}\n")
    raw["partition_types"]["src"].setdefault("contents", []).append(
        dict(inst="u_phy", module="phy", status="planned", lef="m.lef", lib="m_tt.lib", origin_um=[17.28, origin_y],
             outline_um=[8.64, 8.64]))
    return Path(G.write_type_kit(S.Plan(raw), "src", tmp_path / "kit", [], root=tmp_path, bump_ports=[dict(b) for b in BUMPS]))


def _sites(kd):
    macro = re.search(r"place_macro -macro_name \{u_phy\} -location \{(\S+) (\S+)\}", (kd / "macro_place.tcl").read_text())
    bump = re.search(r"place_pin -pin_name \{io_pad_refclk\[0\]\} -layer (\S+) -location \{(\S+) (\S+)\}", (kd / "io.tcl").read_text())
    return (float(macro[1]), float(macro[2])), (bump[1], float(bump[2]), float(bump[3]))


def test_snapped_macro_bump_on_snapped_pin(tmp_path):
    kd = _kit(tmp_path, 25.92)
    rows = json.loads((kd / "macro_grid_snap.json").read_text())["macros"]
    assert [(r["inst"], r["plan_um"], r["snapped_um"]) for r in rows] == [("u_phy", [17.28, 25.92], [17.28, 25.38])]
    (mx, my), (ln, bx, by) = _sites(kd)
    assert (mx, my) == (17.28, 25.38)
    assert (ln, bx, by) == ("M4", 17.38, round(my + PIN_Y, 4))          # not the plan pin y 25.92 + 4.308 = 30.228
    assert GL.bump_pin_at_macro(kd) == ([], True)


def test_unsnapped_macro_unchanged(tmp_path):
    kd = _kit(tmp_path, 25.38)                                            # on track: no snap, no receipt
    assert not (kd / "macro_grid_snap.json").exists()
    assert _sites(kd) == ((17.28, 25.38), ("M4", 17.38, 29.688))
    assert GL.bump_pin_at_macro(kd) == ([], True)


def test_lint_catches_bump_off_placed_pin(tmp_path):
    kd = _kit(tmp_path, 25.92)
    io = kd / "io.tcl"
    # the main-branch defect: the bump at the plan pin (origin 25.92), the macro placed at the snapped 25.38
    io.write_text(io.read_text().replace("-location {17.3800 29.6880}", "-location {17.3800 30.2280}"))
    errs, applies = GL.bump_pin_at_macro(kd)
    assert applies and len(errs) == 1, errs
    assert "io_pad_refclk[0]" in errs[0] and "dy -0.54" in errs[0] and "macro_grid_snap moved u_phy" in errs[0]
    rec = GL.lint(kd, yosys=False)
    assert rec["checks"]["bump_pin_at_macro"]["verdict"] == "FAIL" and rec["verdict"] == "FAIL"
    # wrong layer at the right place also fails
    io.write_text(io.read_text().replace("-location {17.3800 30.2280}", "-location {17.3800 29.6880}")
                  .replace("-layer M4 -location {17.3800 29.6880}", "-layer M5 -location {17.3800 29.6880}"))
    errs, _ = GL.bump_pin_at_macro(kd)
    assert len(errs) == 1 and "another layer" in errs[0], errs
    # a bump pin io.tcl does not place at all
    io.write_text("")
    assert "io.tcl places no pin" in GL.bump_pin_at_macro(kd)[0][0]


def test_lint_na_without_bumps(tmp_path):
    (tmp_path / "budget.json").write_text(json.dumps({}))
    assert GL.bump_pin_at_macro(tmp_path) == ([], False)


def test_lint_na_only_on_kv_static_site_form(tmp_path):
    kd = _kit(tmp_path, 25.92)
    (kd / "macro_place.tcl").write_text(GL.KV_SITES_HEAD + "\nforeach {master sites} {phy {{17.28 25.38 R0}}} {\n}\n")
    assert GL.bump_pin_at_macro(kd) == ([], False)


def _displaced(kd):
    """the main-branch defect: bump at the plan pin (origin 25.92), macro placed at the snapped 25.38"""
    io = kd / "io.tcl"
    io.write_text(io.read_text().replace("-location {17.3800 29.6880}", "-location {17.3800 30.2280}"))


def test_lint_reads_place_macro_forms_and_never_na_on_a_displaced_bump(tmp_path):
    kd = _kit(tmp_path, 25.92)
    _displaced(kd)
    mp = kd / "macro_place.tcl"
    readable = {   # each places u_phy at the snapped 25.38: the displaced bump must FAIL with dy -0.54
        "orientation first": "place_macro -macro_name {u_phy} -orientation R0 -location {17.2800 25.3800} -exact\n",
        "continued line": "place_macro -macro_name {u_phy} \\\n    -location {17.2800 25.3800} \\\n    -orientation R0\n",
        "commented-out stale site": "# place_macro -macro_name {u_phy} -location {17.2800 25.9200}\n"
                                    "place_macro -macro_name {u_phy} -location {17.2800 25.3800} -orientation R0\n",
    }
    for why, text in readable.items():
        mp.write_text(text)
        errs, applies = GL.bump_pin_at_macro(kd)
        assert applies and len(errs) == 1 and "dy -0.54" in errs[0], (why, errs)
    unreadable = {
        "empty file": "",
        "only a comment": "# place_macro -macro_name {u_phy} -location {17.2800 25.3800}\n",
        "place_cell form": "place_cell -inst_name u_phy -origin {17.28 25.38} -orient R0 -status FIRM\n",
        "setLocation after place_macro": "place_macro -macro_name {u_phy} -location {17.2800 25.9200} -orientation R0\n"
                                         "[[ord::get_db_block] findInst u_phy] setLocation 17280 25380\n",
        "place_macro without location": "place_macro -macro_name {u_phy} -orientation R0\n",
    }
    for why, text in unreadable.items():
        mp.write_text(text)
        errs, applies = GL.bump_pin_at_macro(kd)
        assert applies and len(errs) == 1 and "cannot parse macro placement" in errs[0], (why, errs)
    assert GL.lint(kd, yosys=False)["checks"]["bump_pin_at_macro"]["verdict"] == "FAIL"


def test_lint_bump_lines_without_budget_declaration_fail(tmp_path):
    kd = _kit(tmp_path, 25.92)
    bud = json.loads((kd / "budget.json").read_text())
    bud.pop("bump_ports")
    (kd / "budget.json").write_text(json.dumps(bud))
    errs, applies = GL.bump_pin_at_macro(kd)
    assert applies and "declares no bump_ports" in errs[0]


def test_kit_wave_classifies_bump_lint_fail():
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import kit_wave
    cls, reason = kit_wave.classify("gen_lint", "  - GEN_LINT FAIL bump_pin_at_macro: bump io_pad_refclk[0] M4 at ...\n")
    assert cls == "FLOW" and "bump_pin_at_macro" in reason, (cls, reason)


def test_all_def_orients_agree_with_lint_geometry():
    import kit_contract as KC
    r, w, h = (0.0, 4.296, 0.2, 4.32), 8.64, 6.48
    for o in ("R0", "MX", "MY", "R180", "R90", "R270", "MXR90", "MYR90"):
        x0, y0, x1, y1 = G._orient_rect(o, w, h, *r)
        assert (x0 + 10, y0 + 20, x1 + 10, y1 + 20) == KC._place_rect(r, 10, 20, o, w, h), o
