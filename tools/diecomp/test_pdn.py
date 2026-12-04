"""pdn.py: PHY domain comes from the type's pins, mixed instances are parked and get explicit contacts."""
import sys
from pathlib import Path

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
    return dict(die=dict(outline_um=[414.72, 276.48], pg=dict(grid=grid, domains=[
        dict(name="hand", nets=["VDDPHY", "VSS"], rect_um=[0, 0, 10, 10], grid=grid)])),
        partition_types=dict(t=dict(module="mix", outline_um=[138.24, 103.68])),
        partitions=[dict(name="u", type="t", origin_um=[138.24, 69.12], orient=orient)])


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


def test_die_vss_is_one_component_without_instances_and_a_deleted_tie_fails(tmp_path):
    L = lefs(tmp_path)
    text, desc, new = pdn.build(vss_plan(), L)
    f = tmp_path / "pdn.tcl"
    f.write_text(text)
    ties = [(lay, *r) for _, lay, r, _ in U.ties_from_tcl(f)]
    assert desc["vss"]["components"] == 1 and ties
    assert pdn.check_vss(new, L, [])["components"] > 1            # without ties the PHY region is an island
    got = pdn.check_vss(new, L, ties[1:])                          # mutation: one tie deleted
    assert got["missing"] == [ties[0]]
    assert pdn.check_vss(new, L, ties)["missing"] == []
