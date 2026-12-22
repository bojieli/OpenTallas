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
    p, why = CR.proof_for(rec(), SHA, "t")
    assert why is None and p["relay_cell"] == "u_rrl_4/_2_" and p["distance_um"] == 0.75 and p["odb_sha256"] == SHA
    assert p["chain"] == [["rst_start_raw_0", "output1"], ["n1", "u_rrl_4/export_q$_DFF_P_"]]


def test_row_beyond_limit_is_named_not_proved():
    p, why = CR.proof_for(rec(cells=[dict(inst="u_rrl_4/_2_", xy=[10.0, 25.5])]), SHA, "t")
    assert p is None and "5.50 um" in why


def test_port_driven_by_a_renamed_relay_is_proved_through_the_walk():
    r = rec(chain=[dict(net="rst_start_raw_0", inst="output1", xy=[1, 1]), dict(net="n1", inst="u_rrl_9/export_q$_DFF_P_", xy=[11, 21])],
            cells=[dict(inst="u_rrl_9/export_q$_DFF_P_", xy=[11.0, 21.0]), dict(inst="u_rrl_4/_2_", xy=[10.0, 20.0])])
    p, why = CR.proof_for(r, SHA, "t")
    assert why is None and p["db_instance"] == "u_rrl_9" and p["relay_cell"] == "u_rrl_9/export_q$_DFF_P_"      # not the nearer u_rrl_4 cell


def test_port_not_driven_by_a_relay_is_named():
    p, why = CR.proof_for(rec(chain=[dict(net="x", inst="hold7", xy=[10, 20])]), SHA, "t")
    assert p is None and "not by a relay" in why


def test_missing_port_and_missing_cells_are_named():
    assert "not found" in CR.proof_for(rec(bterm=False, chain=[]), SHA, "t")[1]
    assert "no cell in the dump" in CR.proof_for(rec(cells=[]), SHA, "t")[1]


def _dump(tmp, rows, sha=SHA, with_sha=True):
    import json
    import os
    os.makedirs(f"{tmp}/rows", exist_ok=True)
    json.dump([rec()], open(f"{tmp}/rows/rows3_t.json", "w"))
    if with_sha:
        os.makedirs(f"{tmp}/sha/t", exist_ok=True)
        open(f"{tmp}/sha/t/odb.sha256", "w").write(sha + "\n")
    return {"partition_types": {"t": {"reset_start_raw_exports": rows}}}


def test_build_and_verify_exit_codes():
    import tempfile
    row = dict(port="rst_start_raw_0", instance="u_rrl_4", net="rst_rl_4", xy_um=[10.0, 20.0])
    with tempfile.TemporaryDirectory() as tmp:
        plan = _dump(tmp, [dict(row)])
        assert CR.run(plan, f"{tmp}/rows", f"{tmp}/sha")[1] == 0                       # built
        built = plan["partition_types"]["t"]["reset_start_raw_exports"][0]["counted_db"]
        assert CR.run(plan, f"{tmp}/rows", f"{tmp}/sha", verify=True)[:2] == (1, 0)    # verify: equal
        built["distance_um"] = 0.0
        built["cell_xy_um"] = [10.0, 20.0]                                            # handwritten 'perfect' cell
        n_ok, n_bad, _, lines = CR.run(plan, f"{tmp}/rows", f"{tmp}/sha", verify=True)
        assert n_bad == 1 and "DIFFERENT" in lines[0]
        assert CR.run({"partition_types": {"t": {"reset_start_raw_exports": [dict(row)]}}}, f"{tmp}/nodump", f"{tmp}/sha")[1] == 1   # missing dump


def test_missing_sha_is_a_failure_not_a_skip():
    import tempfile
    row = dict(port="rst_start_raw_0", instance="u_rrl_4", net="rst_rl_4", xy_um=[10.0, 20.0])
    with tempfile.TemporaryDirectory() as tmp:
        plan = _dump(tmp, [dict(row)], with_sha=False)
        n_ok, n_bad, _, lines = CR.run(plan, f"{tmp}/rows", f"{tmp}/sha")
        assert (n_ok, n_bad) == (0, 1) and "no odb.sha256" in lines[0]


def test_stand_in_is_named_and_everything_else_still_fails():
    import tempfile
    row = dict(port="rst_start_raw_0", instance="u_rrl_4", net="rst_rl_4", xy_um=[10.0, 20.0])
    with tempfile.TemporaryDirectory() as tmp:
        plan = _dump(tmp, [dict(row)], with_sha=False)
        assert CR.run(plan, f"{tmp}/rows", f"{tmp}/sha", stand_ins=("t",))[:2] == (0, 0)
        assert "STAND-IN t" in CR.run(plan, f"{tmp}/rows", f"{tmp}/sha", stand_ins=("t",))[3][0]
        assert CR.run(plan, f"{tmp}/rows", f"{tmp}/sha", stand_ins=("other",))[1] == 1


def test_main_exit_code_and_map_sha_cross_check():
    import json
    import tempfile
    import block_metal as BM
    row = dict(port="rst_start_raw_0", instance="u_rrl_4", net="rst_rl_4", xy_um=[10.0, 20.0])
    with tempfile.TemporaryDirectory() as tmp:
        plan = _dump(tmp, [dict(row)])
        json.dump(plan, open(f"{tmp}/plan.json", "w"))
        assert CR.main(["x", f"{tmp}/plan.json", f"{tmp}/rows", f"{tmp}/sha"]) == 0
        assert CR.main(["x", f"{tmp}/plan.json", f"{tmp}/rows", f"{tmp}/nosha"]) == 1
        f, l = BM.find_map, BM.load_map
        try:
            BM.find_map = lambda d, tn: "m"
            BM.load_map = lambda path: {"odb_sha256": "ee" * 32}          # the map says another database
            assert CR.main(["x", f"{tmp}/plan.json", f"{tmp}/rows", f"{tmp}/sha", "--maps", "/m"]) == 1
            BM.load_map = lambda path: {"odb_sha256": SHA}
            assert CR.main(["x", f"{tmp}/plan.json", f"{tmp}/rows", f"{tmp}/sha", "--maps", "/m"]) == 0
        finally:
            BM.find_map, BM.load_map = f, l


def test_verify_refuses_without_maps_and_a_tampered_sidecar_with_proof():
    import json
    import tempfile
    import block_metal as BM
    row = dict(port="rst_start_raw_0", instance="u_rrl_4", net="rst_rl_4", xy_um=[10.0, 20.0])
    with tempfile.TemporaryDirectory() as tmp:
        plan = _dump(tmp, [dict(row)])
        assert CR.run(plan, f"{tmp}/rows", f"{tmp}/sha", maps=None)[1] == 0
        json.dump(plan, open(f"{tmp}/plan.json", "w"))
        assert CR.main(["x", "--verify", f"{tmp}/plan.json", f"{tmp}/rows", f"{tmp}/sha"]) == 2             # no --maps: refused
        fake = "ff" * 32                                                                                     # edit sidecar AND proof together
        open(f"{tmp}/sha/t/odb.sha256", "w").write(fake + "\n")
        plan["partition_types"]["t"]["reset_start_raw_exports"][0]["counted_db"]["odb_sha256"] = fake
        json.dump(plan, open(f"{tmp}/plan.json", "w"))
        f, l = BM.find_map, BM.load_map
        try:
            BM.find_map = lambda d, tn: "m"
            BM.load_map = lambda path: {"odb_sha256": SHA}                                                   # the real database
            assert CR.main(["x", "--verify", f"{tmp}/plan.json", f"{tmp}/rows", f"{tmp}/sha", "--maps", "/m"]) == 1
        finally:
            BM.find_map, BM.load_map = f, l


if __name__ == "__main__":
    n = 0
    for k, v in sorted(globals().items()):
        if k.startswith("test_") and callable(v):
            v(); n += 1
    print("ok", n)
