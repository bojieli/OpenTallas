"""pg_reach_audit (PG-REACH-AUDIT 12-05): the CORRIDOR / free-lane judgement that gen_phys.core_pg_reach lacks.

Measured case (S81 ot_s81sl_xrt1, lepw_mu_C floorplan): 12,333 M6 OBS rects, every tile M6 strap lane cut over the macro, 0 of 46 VDD
pin shapes viad; gen_phys.core_pg_reach said 46/46 because it only looks at OBS beside each crossing window."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_reach_audit as A  # noqa: E402


def lef(obs, pins=((10.0, 1.0, 10.12, 29.0), (20.0, 1.0, 20.12, 29.0)), size=(40.0, 30.0)):
    pv = "\n".join(f"      RECT {a} {b} {c} {d} ;" for a, b, c, d in pins)
    ps = "\n".join(f"      RECT {a + .2} {b} {c + .2} {d} ;" for a, b, c, d in pins)
    ob = "\n".join(f"      RECT {a} {b} {c} {d} ;" for a, b, c, d in obs)
    return (f"MACRO m\n  SIZE {size[0]} BY {size[1]} ;\n  PIN VDD\n    USE POWER ;\n    PORT\n      LAYER M5 ;\n{pv}\n    END\n  END VDD\n"
            f"  PIN VSS\n    USE GROUND ;\n    PORT\n      LAYER M5 ;\n{ps}\n    END\n  END VSS\n"
            f"  OBS\n      LAYER M6 ;\n{ob}\n  END\nEND m\n")


def dense_rows(gaps_x=(), y0=0.5, y1=29.5, step=0.064, w=0.032, x1=40.0):
    """horizontal M6 OBS rows on every other 0.064 track; `gaps_x` = x intervals left open (a pin-crossing window)"""
    out, y = [], y0
    while y < y1:
        xs = [0.0]
        segs = []
        for g0, g1 in sorted(gaps_x):
            segs.append((xs[-1], g0))
            xs.append(g1)
        segs.append((xs[-1], x1))
        out += [(a, y, b, y + w) for a, b in segs if b > a]
        y += step
    return out


def audit(text):
    return A.audit_view(A.parse_lef(text))


def test_no_strap_layer_obs_is_ok():
    assert audit(lef([]))["verdict"] == "OK"


def test_dense_strap_obs_leaves_no_lane():
    r = audit(lef(dense_rows()))
    assert r["verdict"] == "UNREACHABLE" and r["free_lanes"] == 0 and r["strap_layer"] == "M6"


def test_old_window_model_misses_it():
    """OBS rows open exactly at the pin columns: the crossing window is clean (old gen_phys.core_pg_reach: reached) but every strap
    lane is cut elsewhere (pdngen drops the strap): the audit says UNREACHABLE."""
    import gen_phys as GP
    text = lef(dense_rows(gaps_x=[(9.8, 10.4), (19.8, 20.4), (10.0, 10.4), (20.0, 20.4)]))
    assert audit(text)["verdict"] == "UNREACHABLE"
    p = Path(__file__).with_name("_pra_tmp.lef")
    p.write_text(text)
    try:
        got = GP.core_pg_reach(str(p), 0.0, 0.0, "R0", (0.0, 0.0), {"M6": (0.288, 0.096, 4.32, 1.968)})
    finally:
        p.unlink()
    assert got["VDD"][0] > 0, got          # the old judgement saw a via site: this is the gap the audit closes


def test_free_lane_makes_it_reachable():
    obs = [r for r in dense_rows() if not (14.0 < r[1] < 16.0)]       # a 2 um clean band across the whole width
    r = audit(lef(obs))
    assert r["free_lanes"] == 1 and r["verdict"] in ("OK", "PARTIAL", "MARGINAL")


def test_band_narrower_than_strap_is_no_lane():
    obs = [r for r in dense_rows() if not (14.0 < r[1] < 14.2)]       # 0.2 um < strap 0.288 + 2 x 0.024
    assert audit(lef(obs))["free_lanes"] == 0


def test_no_connect_layer():
    text = lef([]).replace("LAYER M5", "LAYER M8")
    assert audit(text)["verdict"] == "NO_CONNECT_LAYER"


def test_jog_status_blanket_obs_has_no_site():
    r = audit(lef(dense_rows()))
    assert r["jog"] == "no_site" and r["jog_sites"][0] == 0


def test_jog_below_threshold_when_a_site_exists():
    """pins cut by sparse OBS everywhere except short x windows around the pin: lanes 0, a jog window exists, < 1000 OBS rects"""
    obs = dense_rows(gaps_x=[(5.0, 15.0), (15.0, 25.0)])
    r = audit(lef(obs))
    assert r["verdict"] == "UNREACHABLE" and r["jog"] == "below_min_m6obs" and r["jog_sites"][0] == r["jog_sites"][1]


def test_marginal_one_lane():
    obs = [r for r in dense_rows() if not (14.0 < r[1] < 16.0)]
    assert audit(lef(obs))["verdict"] == "MARGINAL"


def test_carve_pg_windows_gives_blanket_obs_lanes():
    text = lef([(0.0, 0.0, 40.0, 30.0)])
    assert audit(text)["verdict"] == "UNREACHABLE"
    r = audit(A.carve_pg_windows(text, 4.332))
    assert r["free_lanes"] >= 5 and r["verdict"] in ("OK", "PARTIAL")


def test_carve_keeps_other_layers_and_pins():
    text = lef([(0.0, 0.0, 40.0, 30.0)])
    out = A.carve_pg_windows(text, 4.332)
    assert A.parse_lef(out)["pins"] == A.parse_lef(text)["pins"] and "RECT 0.0000 0.0000 40.0000" in out
