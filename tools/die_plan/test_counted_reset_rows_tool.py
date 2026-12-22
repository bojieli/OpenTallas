#!/usr/bin/env python3
"""DIE-HEAD 12-22: counted_reset_rows.proof_for names every row it cannot prove and proves only rows the landing check also accepts."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import counted_reset_rows as CR  # noqa: E402

SHA = "cd" * 32


def rec(**kw):
    r = dict(port="rst_start_raw_0", instance="u_rrl_4", net="rst_rl_4", xy_um=[10.0, 20.0], existing_port=None, bterm=True,
             chain=[dict(net="rst_start_raw_0", inst="output1", xy=[1, 1]), dict(net="n1", inst="u_rrl_4/export_q$_DFF_P_", xy=[11, 21])],
             cells=[dict(inst="u_rrl_4/export_q$_DFF_P_", xy=[11.0, 21.0]), dict(inst="u_rrl_4/_2_", xy=[10.5, 20.25])], near=[["u_rrl_4", 0.75]])
    r.update(kw)
    return r


def test_row_with_matching_relay_gets_the_nearest_cell_proof():
    p, why = CR.proof_for(rec(), SHA)
    assert why is None and p["relay_cell"] == "u_rrl_4/_2_" and p["distance_um"] == 0.75 and p["odb_sha256"] == SHA


def test_row_beyond_limit_is_named_not_proved():
    p, why = CR.proof_for(rec(cells=[dict(inst="u_rrl_4/_2_", xy=[10.0, 25.5])]), SHA)
    assert p is None and "5.50 um" in why


def test_port_driven_by_another_relay_is_named():
    p, why = CR.proof_for(rec(chain=[dict(net="x", inst="u_rrl_9/q$_DFF_P_", xy=[10, 20])], near=[["u_rrl_9", 0.0]]), SHA)
    assert p is None and "u_rrl_9" in why and "not by relay u_rrl_4" in why


def test_missing_port_and_missing_cells_are_named():
    assert "not found" in CR.proof_for(rec(bterm=False, chain=[]), SHA)[1]
    assert "no cell" in CR.proof_for(rec(cells=[]), SHA)[1]


if __name__ == "__main__":
    n = 0
    for k, v in sorted(globals().items()):
        if k.startswith("test_") and callable(v):
            v(); n += 1
    print("ok", n)
