#!/usr/bin/env python3
"""DIE-HEAD 12-22: landing_contract._typed_raw_reset_output compares reset_start_raw_exports with the tree BEFORE counted-view pins are installed."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_contract as LC  # noqa: E402
import reset_tree as RT  # noqa: E402

COUNTED_XY = (253.8, 725.3146666666667)       # hd_spn_wshim_rx u_rrl_99: counted database (251.6, 725.6), plan row
INSTALLED_XY = (262.0, 730.0)                 # what the re-derived tree gives after install_counted_view_pins


class FakeP:
    def __init__(self, xy=COUNTED_XY, net="rst_rl_99"):
        self.types = {"hd_spn_wshim_rx": {"private_reset_start_exports": True,
                      "reset_start_raw_exports": [dict(port="rst_start_raw_0", instance="u_rrl_99", net=net, xy_um=list(xy))]}}


def _pinmap():
    return {"hd_spn_wshim_rx": {"rst_start_raw_0": dict(dir="out", kind="ctl", source_registered=True, source_instance="u_rrl_99",
                                                        source_net="rst_start_raw_0", source_copy_from_net="rst_rl_99", source_output_pin="export_q")}}


def _run(P, installed=True, tree_xy=None):
    """the real function with reset_tree.for_type replaced by a tree that depends on the installation like the real one"""
    real = RT.for_type

    def for_type(Pp, tn, reach=None):
        xy = INSTALLED_XY if getattr(Pp, "_counted_view_reset_pins", None) else COUNTED_XY
        return dict(relays=[dict(name="u_rrl_99", q="rst_rl_99", xy=xy, role="raw")])
    RT.for_type = for_type
    try:
        if installed:
            P._counted_view_reset_pins = {"hd_spn_wshim_rx": {"arst_n": (1.0, 2.0)}}
            P._reset_tree_cache = {"keep": 1}
        out = LC._typed_raw_reset_output(P, "hd_spn_wshim_rx", "rst_start_raw_0", _pinmap(), {})
        return out, P
    finally:
        RT.for_type = real


def test_counted_position_is_accepted_with_installed_pins():
    out, P = _run(FakeP())
    assert out == (True, None)
    assert P._counted_view_reset_pins and P._reset_tree_cache == {"keep": 1}      # restored after the call


def test_position_moved_5um_is_refused():
    out, _ = _run(FakeP(xy=(COUNTED_XY[0] + 5.0, COUNTED_XY[1])))
    assert out[0] is False and "differs from actual reset tree" in out[1]


def test_wrong_net_is_refused():
    out, _ = _run(FakeP(net="rst_rl_98"))
    assert out[0] is False and "differs from actual reset tree" in out[1]


def test_installed_tree_position_is_not_the_reference():
    out, _ = _run(FakeP(xy=INSTALLED_XY))                    # a row equal to the re-derived installed tree is NOT the counted block
    assert out[0] is False
