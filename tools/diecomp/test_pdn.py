"""pdn.py: PHY domain comes from the type's pins, mixed instances are parked and get explicit contacts."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdn  # noqa: E402
import pg_union as U  # noqa: E402

LEF = """MACRO mix
 SIZE 138.24 BY 103.68 ;
 PIN VDD
  USE POWER ;
  PORT
   LAYER M7 ;
   RECT 4 1 4.288 39.9 ;
  END
 END VDD
 PIN VDDPHY
  USE POWER ;
  PORT
   LAYER M7 ;
   RECT 0 40 0.288 102.6 ;
   RECT 4 40 4.288 102.6 ;
   RECT 137.952 40 138.24 102.6 ;
  END
 END VDDPHY
 PIN VSS
  USE GROUND ;
  PORT
   LAYER M7 ;
   RECT 6 1 6.288 102.6 ;
  END
 END VSS
END mix
"""


def plan(orient="R0"):
    grid = [dict(layer="M8", width_um=0.48, pitch_um=4.32, offset_um=1.2), dict(layer="M9", width_um=4.0, pitch_um=34.56, offset_um=8.64)]
    p = dict(die=dict(outline_um=[414.72, 276.48], pg=dict(grid=grid, domains=[
        dict(name="hand", nets=["VDDPHY", "VSS"], rect_um=[0, 0, 10, 10], grid=grid)])),
        partition_types=dict(t=dict(module="mix", outline_um=[138.24, 103.68])),
        partitions=[dict(name="u", type="t", origin_um=[138.24, 69.12], orient=orient)])
    p["die"]["pg"]["bump_sites"] = sources(p)
    return p


def sources(p):
    """a dense bump map (every 4 um in x, every 8 um in y) so that only the case under test is unfed."""
    return [(n, 2.0 * i, 8.0 * j) for i in range(208) for j in range(35) for n in ("VDD", "VSS", "VDDPHY")]


def lefs(tmp_path):
    f = tmp_path / "mix.lef"
    f.write_text(LEF)
    return U.load_lefs([], [f"mix={f}"])


def test_domain_follows_type_pins(tmp_path):
    for orient, ys in (("R0", [109.12, 171.72]), ("MX", [70.2, 132.8])):
        text, desc, _ = pdn.build(plan(orient), lefs(tmp_path))
        assert [d["rect_um"][1::2] for d in desc["domains"]] == [ys]
        assert desc["mixed_instances"] == ["u"]
        assert "set ot_mixed {u}" in text and "rename ot_pg_connect_pins ot_pg_pin_vias" in text
        assert sorted(q["pin"] for q in desc["explicit"]) == ["VDD", "VDDPHY", "VSS"]


def test_union_sees_core_vdd_open_in_kit_form_and_closed_when_parked(tmp_path):
    L = lefs(tmp_path)
    got = {}
    for mode in ("kit", "park"):
        p = plan()
        p["die"]["pg"]["domains"][0]["rect_um"] = [0, 69.12, 414.72, 172.8]      # the whole footprint is PHY
        text, _, new = pdn.build(p, L, mode)
        f = tmp_path / f"{mode}.tcl"
        f.write_text(text)
        rep = U.run(new, L, U.straps_from_tcl(f), grids=U.grids_from_tcl(f, new, L))
        got[mode] = rep["contacts"]["u"]["VDD below_secondary M7"]
    assert got == dict(kit=[0, 1], park=[1, 1])


def vss_plan():
    p = plan()
    phy = [dict(layer="M8", width_um=1.92, pitch_um=8.64, offset_um=4.32), dict(layer="M9", width_um=1.92, pitch_um=8.64, offset_um=4.32)]
    p["die"]["pg"]["domains"][0]["grid"] = phy
    p["die"]["pg"]["grid"][1].update(width_um=12.96, offset_um=17.28)
    return p


def built(tmp_path, p):
    L = lefs(tmp_path)
    text, desc, new = pdn.build(p, L)
    f = tmp_path / "pdn.tcl"
    f.write_text(text)
    return L, text, desc, new, U.ties_from_tcl(f)


def test_ties_join_one_net_across_regions_and_mutations_fail(tmp_path):
    L, text, desc, new, ties = built(tmp_path, vss_plan())
    assert not desc["failures"] and {q[0] for q in ties} == {"VDD", "VSS"}
    assert "proc ot_pg_check_ties" in text and "ot_pg_check_ties $ot_pg_ties" in text
    rep = pdn.check_pg(new, L, ties)
    assert not pdn.failures(rep) and rep["nets"]["VSS"]["components"] == 1 and rep["nets"]["VDDPHY"]["ties"] == 0
    assert pdn.check_pg(new, L, [])["nets"]["VSS"]["components"] > 1           # without ties the PHY region is an island
    got = pdn.check_pg(new, L, ties[1:])                                       # mutation: one tie deleted
    assert got["nets"][ties[0][0]]["missing"] == [ties[0]] and pdn.failures(got)
    vdd = next(q for q in ties if q[:2] == ("VDD", "M9"))                      # mutation: one tie onto an other-net strap
    straps, _ = pdn.die_metal(new, L)
    s = next(r for n, lay, r, _ in straps if n == "VSS" and lay == "M9")
    moved = (vdd[0], vdd[1], s[0], s[1], s[2], s[3])
    got = pdn.check_pg(new, L, [moved if q == vdd else q for q in ties])
    assert moved in got["shorts"] and pdn.failures(got)            # it, and any tie it now overlaps


def test_a_vdd_component_without_a_bump_is_unfed(tmp_path):
    p = vss_plan()
    p["die"]["pg"]["bump_sites"] = [b for b in p["die"]["pg"]["bump_sites"] if b[0] != "VDD"]
    L = lefs(tmp_path)
    with pytest.raises(ValueError, match="VDD components have no bump"):
        pdn.build(p, L)
    _, desc, new = pdn.build(p, L, strict=False)
    assert desc["pg"]["nets"]["VDD"]["unfed"] and desc["pg"]["nets"]["VSS"]["unfed"] == []


def test_phy_domain_without_a_macro_terminal_fails(tmp_path):
    p = plan()
    p["die"]["pg"]["domains"][0]["rect_um"] = [138.24, 109.12, 276.48, 171.72]
    L = lefs(tmp_path)
    assert pdn.terminals(p, L) == []
    f = tmp_path / "plain.lef"
    f.write_text(LEF.replace("PIN VDDPHY", "PIN VDDX").replace("END VDDPHY", "END VDDX"))
    bad = pdn.terminals(p, U.load_lefs([], [f"mix={f}"]))
    assert len(bad) == 1 and "no VDDPHY macro terminal" in bad[0]
    with pytest.raises(ValueError, match="no VDDPHY macro terminal"):
        pdn.build(p, U.load_lefs([], [f"mix={f}"]))


def test_planned_abstract_publishes_the_phy_supply(tmp_path):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "die_plan"))
    import pg_regions

    class P:
        parts = dict(u=dict(type="t"))
        die = dict(pg=dict(domains=[dict(name="phy", nets=["VDDPHY", "VSS"], io=["io_u"], rect_um=[0, 50, 100, 100])]))

        def rect(self, n):
            return [0, 0, 100, 100]

        def to_type(self, n, xy):
            return list(xy)

    lef = "MACRO m\n  PIN VDD\n    DIRECTION INOUT ;\n    USE POWER ;\n    PORT\n      LAYER M7 ;\n" \
          "        RECT 4.0 0.0 4.288 100.0 ;\n    END\n  END VDD\n  PIN VSS\n    DIRECTION INOUT ;\n    USE GROUND ;\n" \
          "    PORT\n      LAYER M7 ;\n        RECT 6.0 0.0 6.288 100.0 ;\n    END\n  END VSS\n  OBS\n" \
          "    LAYER M1 ;\n      RECT 0 0 100 100 ;\n  END\nEND m\n"
    io = [dict(name="io_u", part="u")]
    out, boxes = pg_regions.split_phy_pins(P(), "t", lef, io)
    pins = pg_regions.lef_pg_pins(out)
    assert boxes == [[0, 50, 100, 100]]
    assert [r for _, r in pins["VDDPHY"]["rects"]] == [[4.0, 50.0, 4.288, 100.0]]
    assert [r for _, r in pins["VDD"]["rects"]] == [[4.0, 0.0, 4.288, 49.904]]
    assert pg_regions.split_phy_pins(P(), "other", lef, io) == (lef, [])
