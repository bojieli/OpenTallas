"""placed_scan_mechanism: every mechanism is reachable, the order of the tests decides ties, and the class filter counts."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import placed_scan_mechanism as M


def g(src, end, cls="NEED-STATION", bits=1, max_um=600, row="none"):
    return dict(src=src, end=end, cls=cls, bits=bits, max_um=max_um, row=row)


# Endpoint names are the real t8 baseline groups (S81-LEAF-OVF 12-16), one per mechanism.
CASES = [
    ("u_bound.u_ft_ft1_o_2", "u_bound.u_ft_ft1_o_3", "FT-SLOT"),
    ("u_bound.u_lpad_leafdn_i0.r", "u_bound.u_lpad_leafdn_i0.q", "LANDING"),
    ("u_bound.u_y_xd_u_lf1_u_vp_u_rr_rst_n_in_0_2.q", "u_bound.u_u_lf1_u_vp_u_rr.rst_n", "RESET"),
    ("u_bound.u_u_lf1_u_vq", "u_bound.u_ist_leafup_o0_0", "CORE"),
    ("u_bound.g_u_lf1_u_vp_g_ln_8_u_cst_hi_gd_s_1_u_src_30e4", "u_bound.g_u_lf1_u_vp_g_ln_8_u_cst_hi_gd_s_2_u_src_30e4", "OTHER"),
]


def test_each_mechanism_on_real_t8_names():
    for src, end, want in CASES:
        assert M.mechanism(src, end) == want, (src, end)


def test_ft_needs_both_ends():
    # one ft end and one landing end is the landing pad's hop, not an ft slot's station spacing
    assert M.mechanism("u_bound.u_ft_ft1_o_2", "u_bound.u_lpad_leafdn_i0.q") == "LANDING"
    assert M.mechanism("u_bound.u_ft_ft1_o_2", "u_bound.u_u_lf1_u_vs") == "CORE"


def test_landing_wins_over_core_and_reset():
    # t8: lpad_leafdn_i0.q -> u_u_lf1_u_vs is a landing hop although its end is a core
    assert M.mechanism("u_bound.u_lpad_leafdn_i0.q", "u_bound.u_u_lf1_u_vs") == "LANDING"


def test_classify_counts_only_the_requested_class():
    scan = dict(groups=[g(s, e, bits=10 * (i + 1), max_um=500 + i) for i, (s, e, _) in enumerate(CASES)]
                + [g("u_bound.u_ft_ft2_o_0", "u_bound.u_ft_ft2_o_1", cls="REACH", bits=999, max_um=450)])
    ns = M.classify(scan, "NEED-STATION")
    assert ns["FT-SLOT"] == dict(groups=1, bits=10, max_um=500, rows={"none": 1})
    assert sum(v["groups"] for v in ns.values()) == len(CASES)
    assert M.classify(scan, "REACH") == {"FT-SLOT": dict(groups=1, bits=999, max_um=450, rows={"none": 1})}
    assert sum(v["groups"] for v in M.classify(scan, "ALL").values()) == len(CASES) + 1


def test_cli_writes_json(tmp_path):
    p = tmp_path / "placed_scan.json"
    p.write_text(json.dumps(dict(groups=[g(*CASES[0][:2], bits=1104, max_um=656)])))
    out = tmp_path / "mech.json"
    assert M.main([str(p), "--json", str(out)]) == 0
    assert json.loads(out.read_text())["FT-SLOT"]["bits"] == 1104
