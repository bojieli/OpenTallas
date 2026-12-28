"""leaf_softcs_row: a packed column becomes a sparse comb off the macros, bit counts kept, and a kit line is rewritten to match."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import leaf_softcs_row as R
import soft_cs_placement


def _type():
    banks = []
    for b in range(4):
        banks.append(dict(id="g_b%d" % b, cell_glob="*b%d_*" % b, source="x", bit_site_cell_um=[1.08, 0.27],
                          bit_sites_um=[[round(4.32 + 0.054 * 3700 + 1.62 * (k % 4), 3), round(4.32 + 0.27 * (400 + k // 4 + 60 * b), 3)]
                                        for k in range(500)]))
    return dict(outline_um=[400.0, 300.0], hard_cores=[dict(origin_um=[230.0, 80.0], outline_um=[110.0, 110.0])],
                internal_stations=[], relay_sites={}, clock=dict(soft_reg_banks=banks))


def test_spread_off_macro_on_grid():
    t = _type()
    old = copy.deepcopy(t)
    rep = R.reseat(t)
    assert rep["max_per_5um_bin_after"] <= 15 < rep["max_per_5um_bin_before"]
    pts = [tuple(p) for b in t["clock"]["soft_reg_banks"] for p in b["bit_sites_um"]]
    assert len(set(pts)) == len(pts) == 2000
    for x, y in pts:
        assert abs((x - 4.32) / 0.054 - round((x - 4.32) / 0.054)) < 1e-6
        assert abs((y - 4.32) / 0.27 - round((y - 4.32) / 0.27)) < 1e-6
        assert not (220.0 - 1.08 < x < 350.0 and 70.0 - 0.27 < y < 200.0)
        assert 4.32 <= x <= 400 - 4.32 and 4.32 <= y <= 300 - 4.32
    assert [len(b["bit_sites_um"]) for b in t["clock"]["soft_reg_banks"]] == [len(b["bit_sites_um"]) for b in old["clock"]["soft_reg_banks"]]


def test_kit_line_rewritten(tmp_path):
    t = _type()
    (tmp_path / "istations.tcl").write_text("\n".join(soft_cs_placement.emit(t["clock"]["soft_reg_banks"])) + "\n")
    R.reseat(t)
    assert R.kit_rewrite(tmp_path, t) == 4
    want = soft_cs_placement.emit(t["clock"]["soft_reg_banks"])[1]
    assert want in (tmp_path / "istations.tcl").read_text()


def test_cap_counts_the_other_flops_of_a_gate_bin():
    import leaf_softcs_row as S
    t = lambda: dict(outline_um=[100.0, 100.0], clock=dict(soft_reg_banks=[
        dict(id="b", bit_site_cell_um=[1.404, 0.27], bit_sites_um=[[50.0, 50.0]] * 60)]))
    others = [(52.0 + 0.01 * i, 52.0) for i in range(45)]          # 45 rank flops in gate bin (9, 9)

    def worst(cap):
        a = t()
        S.reseat(a, others=others, cap=cap)
        pts = a["clock"]["soft_reg_banks"][0]["bit_sites_um"]
        return 45 + sum((int(x // 5.7), int(y // 5.7)) == (9, 9) for x, y in pts)
    assert worst(48) <= 48
    assert worst(0) > 48                                            # control: without the cap the comb fills the bin
