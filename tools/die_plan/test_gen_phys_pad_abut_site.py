"""PAD-ABUT-SITE 12-19 (KV-HUBC kv3_hub_C, ODB-0420 "tmg_conn::detachTilePins: tilepin inside iterm" at 6_report): a
pads[].macro_pin.abut pad's die pin sits one pin width OUTSIDE its macro, abutting the macro pin, instead of coinciding
with it.  Coincident boxes make pad_abut_wire.tcl draw p0 -> p0 + width, which leaves both boxes; pad_abut_strip.tcl then
keeps the segment and OpenRCX stops.  kit_gen_lint bump_pin_at_macro accepts the abutting box only for an abut bump."""
import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G           # noqa: E402
import kit_contract as KC      # noqa: E402
import kit_gen_lint as GL      # noqa: E402
import schema as S             # noqa: E402

HERE = Path(__file__).resolve().parent
# the kv3_hub_C PLL form: an M4 ABUTMENT pin on the macro's W edge, 0.024 x 0.024 (qkd_pll_analog_model refclk)
LEF = ("MACRO phy\n SIZE 8.64 BY 8.64 ;\n  PIN refclk\n    DIRECTION INPUT ;\n    PORT\n      LAYER M4 ;\n"
       "        RECT 0.000 4.296 0.024 4.320 ;\n    END\n  END refclk\nEND phy\n")
BUMP = dict(port="io_pad_refclk", inst="u_phy", module="phy", pin="refclk", dir="input", width=1)


def _kit(tmp_path, abut):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    (tmp_path / "m.lef").write_text(LEF)
    (tmp_path / "m_tt.lib").write_text("library(phy) {}\n")
    (tmp_path / "m_ff.lib").write_text("library(phy_ff) {}\n")
    raw["partition_types"]["src"].setdefault("contents", []).append(
        dict(inst="u_phy", module="phy", status="planned", lef="m.lef", lib="m_tt.lib", origin_um=[17.28, 25.38],
             outline_um=[8.64, 8.64]))
    b = dict(BUMP, **({"abut": True} if abut else {}))
    return Path(G.write_type_kit(S.Plan(raw), "src", tmp_path / "kit", [], root=tmp_path, bump_ports=[b]))


def _bump(kd):
    m = re.search(r"place_pin -pin_name \{io_pad_refclk\[0\]\} -layer (\S+) -location \{(\S+) (\S+)\} -pin_size \{(\S+) (\S+)\}",
                  (kd / "io.tcl").read_text())
    return m[1], float(m[2]), float(m[3]), float(m[4]), float(m[5])


def test_abut_pin_one_width_outside_the_w_edge(tmp_path):
    kd = _kit(tmp_path, abut=True)
    ln, cx, cy, w, h = _bump(kd)
    # macro at x 17.28; pin box x 17.28..17.304 -> die pin box x 17.256..17.28 (centre 17.268), same y, same size
    assert (ln, cx, cy, w, h) == ("M4", 17.268, 29.688, 0.024, 0.024)
    assert json.loads((kd / "budget.json").read_text())["bump_ports"][0]["abut"] is True
    assert GL.bump_pin_at_macro(kd) == ([], True)


def test_without_abut_the_pin_still_coincides(tmp_path):
    kd = _kit(tmp_path, abut=False)
    assert _bump(kd) == ("M4", 17.292, 29.688, 0.024, 0.024)            # ON the macro pin, as before
    assert "abut" not in json.loads((kd / "budget.json").read_text())["bump_ports"][0]
    assert GL.bump_pin_at_macro(kd) == ([], True)


def _move(kd, x):
    io = kd / "io.tcl"
    io.write_text(io.read_text().replace("-location {17.2680 29.6880}", f"-location {{{x:.4f} 29.6880}}"))


@pytest.mark.parametrize("x, why", [(17.292, "coincident (the ODB-0420 form)"), (17.244, "two widths out"),
                                    (17.316, "inside the macro")])
def test_lint_fails_an_abut_bump_anywhere_but_abutting(tmp_path, x, why):
    kd = _kit(tmp_path, abut=True)
    _move(kd, x)
    errs, applies = GL.bump_pin_at_macro(kd)
    assert applies and len(errs) == 1 and "io_pad_refclk[0]" in errs[0], (why, errs)
    assert GL.lint(kd, yosys=False)["checks"]["bump_pin_at_macro"]["verdict"] == "FAIL"


def test_lint_fails_a_plain_bump_at_the_abutting_site(tmp_path):
    kd = _kit(tmp_path, abut=False)
    io = kd / "io.tcl"
    io.write_text(io.read_text().replace("-location {17.2920 29.6880}", "-location {17.2680 29.6880}"))
    errs, applies = GL.bump_pin_at_macro(kd)
    assert applies and len(errs) == 1, errs                              # the abut box is legal only when declared


def test_abut_rect_needs_exactly_one_edge():
    box = (0.0, 0.0, 8.64, 8.64)
    assert KC.abut_rect((0.0, 4.296, 0.024, 4.32), box) == pytest.approx((-0.024, 4.296, 0.0, 4.32))     # W
    assert KC.abut_rect((8.616, 1.0, 8.64, 1.024), box) == pytest.approx((8.64, 1.0, 8.664, 1.024))      # E
    assert KC.abut_rect((2.0, 0.0, 2.024, 0.05), box) == pytest.approx((2.0, -0.05, 2.024, 0.0))         # S
    assert KC.abut_rect((2.0, 8.59, 2.024, 8.64), box) == pytest.approx((2.0, 8.64, 2.024, 8.69))        # N
    with pytest.raises(ValueError, match="touches 0 edge"):
        KC.abut_rect((4.0, 4.0, 4.024, 4.024), box)                      # interior pin: no outside to abut from
    with pytest.raises(ValueError, match="touches 2 edge"):
        KC.abut_rect((0.0, 0.0, 0.024, 0.024), box)                      # corner pin: ambiguous direction


def test_abut_site_on_an_interior_pin_refuses_generation(tmp_path):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    (tmp_path / "m.lef").write_text(LEF.replace("RECT 0.000 4.296 0.024 4.320", "RECT 4.000 4.296 4.024 4.320"))
    (tmp_path / "m_tt.lib").write_text("library(phy) {}\n")
    raw["partition_types"]["src"].setdefault("contents", []).append(
        dict(inst="u_phy", module="phy", status="planned", lef="m.lef", lib="m_tt.lib", origin_um=[17.28, 25.38],
             outline_um=[8.64, 8.64]))
    with pytest.raises(ValueError, match="touches 0 edge"):
        G.write_type_kit(S.Plan(raw), "src", tmp_path / "kit", [], root=tmp_path, bump_ports=[dict(BUMP, abut=True)])


def test_every_orient_abuts_outside_the_placed_macro():
    pin, w, h = (0.0, 4.296, 0.024, 4.32), 8.64, 6.48
    for o in ("R0", "MX", "MY", "R180", "R90", "R270", "MXR90", "MYR90"):
        p = G._orient_rect(o, w, h, *pin)
        box = G._orient_rect(o, w, h, 0.0, 0.0, w, h)
        a = KC.abut_rect(p, box)
        inside = a[0] < box[2] - 1e-9 and a[2] > box[0] + 1e-9 and a[1] < box[3] - 1e-9 and a[3] > box[1] + 1e-9
        touches = abs(a[0] - p[2]) < 1e-9 or abs(a[2] - p[0]) < 1e-9 or abs(a[1] - p[3]) < 1e-9 or abs(a[3] - p[1]) < 1e-9
        assert not inside and touches, (o, p, box, a)
        # the lint frame (kit_contract._place_rect) gives the same abutting box at a placed site
        mbox = KC._place_rect((0.0, 0.0, w, h), 10, 20, o, w, h)
        lp = KC._place_rect(pin, 10, 20, o, w, h)
        assert KC.abut_rect(lp, mbox) == pytest.approx(tuple(v + d for v, d in zip(a, (10, 20, 10, 20)))), o


@pytest.mark.parametrize("abut", [True, False, None])
def test_pad_bumps_carries_abut_from_the_plan_row_only_when_set(tmp_path, abut):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    (tmp_path / "m.lef").write_text(LEF)
    (tmp_path / "m_tt.lib").write_text("library(phy) {}\n")
    t = raw["partition_types"]["src"]
    t.setdefault("contents", []).append(dict(inst="u_phy", module="phy", status="planned", lef="m.lef", lib="m_tt.lib",
                                             origin_um=[17.28, 25.38], outline_um=[8.64, 8.64]))
    mp = dict(inst="u_phy", pin="refclk", **({} if abut is None else {"abut": abut}))
    t.setdefault("pads", []).append(dict(name="io_pad_refclk", dir="in", width=1, macro_pin=mp))
    rows = G.pad_bumps(S.Plan(raw), "src", root=tmp_path)
    assert [r["port"] for r in rows] == ["io_pad_refclk"]
    assert rows[0].get("abut") is (True if abut else None)               # absent unless set: budget.json byte-identical


# ---- review #370 additions: non-square pins, edge tolerance, rotated macro, lint refusal path, landing guard ----

def test_w_and_e_shift_by_width_s_and_n_by_height_on_non_square_pins():
    box = (0.0, 0.0, 8.64, 8.64)
    assert KC.abut_rect((0.0, 4.0, 0.024, 4.2), box) == pytest.approx((-0.024, 4.0, 0.0, 4.2))           # W: width 0.024
    assert KC.abut_rect((8.616, 4.0, 8.64, 4.2), box) == pytest.approx((8.64, 4.0, 8.664, 4.2))          # E: width 0.024
    assert KC.abut_rect((2.0, 0.0, 2.2, 0.024), box) == pytest.approx((2.0, -0.024, 2.2, 0.0))           # S: height 0.024
    assert KC.abut_rect((2.0, 8.616, 2.2, 8.64), box) == pytest.approx((2.0, 8.64, 2.2, 8.664))          # N: height 0.024


def test_a_pin_just_short_of_the_edge_is_not_on_it():
    with pytest.raises(ValueError, match="touches 0 edge"):
        KC.abut_rect((0.05, 4.0, 0.074, 4.024), (0.0, 0.0, 8.64, 8.64))     # 0.05 um in: no abutting site outside


def _kit_with(tmp_path, abut=True, lef=LEF, orient="R0", origin=(17.28, 25.38), outline=(8.64, 8.64), extra=()):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    (tmp_path / "m.lef").write_text(lef)
    (tmp_path / "m_tt.lib").write_text("library(phy) {}\n")
    (tmp_path / "m_ff.lib").write_text("library(phy_ff) {}\n")
    c = raw["partition_types"]["src"].setdefault("contents", [])
    c.append(dict(inst="u_phy", module="phy", status="planned", lef="m.lef", lib="m_tt.lib", origin_um=list(origin),
                  outline_um=list(outline), orient=orient))
    c.extend(extra)
    b = dict(BUMP, **({"abut": True} if abut else {}))
    return Path(G.write_type_kit(S.Plan(raw), "src", tmp_path / "kit", [], root=tmp_path, bump_ports=[b]))


def test_rotated_macro_abuts_on_its_oriented_edge_in_generator_and_lint(tmp_path):
    # non-square macro, pin on its E edge; R90 puts that edge on top (N) of the 6.48 x 8.64 placed box.  An un-oriented
    # macro box (8.64 x 6.48) finds no edge under the pin, so generator or lint ignoring the orient fails here.
    lef = LEF.replace("SIZE 8.64 BY 8.64", "SIZE 8.64 BY 6.48").replace("RECT 0.000 4.296 0.024 4.320", "RECT 8.616 4.296 8.640 4.320")
    kd = _kit_with(tmp_path, lef=lef, orient="R90", outline=(6.48, 8.64))
    m = re.search(r"place_macro -macro_name \{u_phy\} -location \{(\S+) (\S+)\}(?: -orientation (\S+))?", (kd / "macro_place.tcl").read_text())
    mx, my = float(m[1]), float(m[2])
    ln, cx, cy, w, h = _bump(kd)
    pin = G._orient_rect("R90", 8.64, 6.48, 8.616, 4.296, 8.64, 4.32)            # (2.16, 8.616, 2.184, 8.64): on the N edge
    assert pin[3] == pytest.approx(8.64)
    assert (ln, w, h) == ("M4", 0.024, 0.024)
    assert (cx, cy) == pytest.approx((mx + 2.172, my + 8.652))                    # one height ABOVE the placed macro
    assert GL.bump_pin_at_macro(kd) == ([], True)


def test_lint_reports_the_abut_refusal_of_an_interior_staged_pin(tmp_path):
    kd = _kit_with(tmp_path)
    staged = [p for p in kd.rglob("*.lef") if "MACRO phy" in p.read_text(errors="replace")]
    assert staged, "no staged LEF of phy in the kit"
    for p in staged:                                                            # the staged view now has an interior pin
        p.write_text(p.read_text().replace("RECT 0.000 4.296 0.024 4.320", "RECT 4.000 4.296 4.024 4.320"))
    errs, applies = GL.bump_pin_at_macro(kd)
    assert applies and len(errs) == 1 and "touches 0 edge" in errs[0], errs


def test_generation_refuses_an_abut_pin_outside_the_type_outline(tmp_path):
    with pytest.raises(ValueError, match="outside the type outline"):
        _kit_with(tmp_path, origin=(0.0, 25.38))                                 # macro on the type's W edge


def test_generation_refuses_an_abut_pin_inside_a_neighbour_macro(tmp_path):
    (tmp_path / "nb.lef").write_text("MACRO nb\n SIZE 8.64 BY 8.64 ;\nEND nb\n")
    (tmp_path / "nb_tt.lib").write_text("library(nb) {}\n")
    nb = dict(inst="u_nb", module="nb", status="planned", lef="nb.lef", lib="nb_tt.lib", origin_um=[8.64, 25.38],
              outline_um=[8.64, 8.64])                                           # abutted on u_phy's W side
    with pytest.raises(ValueError, match="inside placed macro u_nb"):
        _kit_with(tmp_path, extra=[nb])


def test_lint_refuses_an_abut_pin_outside_the_die_area(tmp_path):
    kd = _kit_with(tmp_path)
    assert GL.bump_pin_at_macro(kd) == ([], True)
    mk = kd / "config.mk"
    text = mk.read_text()
    m = re.search(r"^export DIE_AREA = 0 0 (\S+) (\S+)$", text, re.M)
    mk.write_text(text.replace(m[0], f"export DIE_AREA = 17.27 0 {m[1]} {m[2]}"))   # die starts right of the abut pin
    errs, applies = GL.bump_pin_at_macro(kd)
    assert applies and len(errs) == 1 and "outside the type outline" in errs[0], errs


def test_schema_accepts_abut_only_as_a_boolean():
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    pads = raw["partition_types"]["src"].setdefault("pads", [])
    pads.append(dict(name="io_pad_refclk", dir="in", width=1, macro_pin=dict(inst="u_phy", pin="refclk", abut=True)))
    assert not [e for e in S.validate(raw) if "macro_pin" in str(e)]
    pads[-1]["macro_pin"]["abut"] = "yes"
    assert [e for e in S.validate(raw) if "abut" in str(e) or "macro_pin" in str(e)]
