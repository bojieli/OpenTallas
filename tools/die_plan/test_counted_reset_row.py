#!/usr/bin/env python3
"""DIE-HEAD 12-22: a reset_start_raw_exports row may carry the counted database's proof (counted_db); landing_contract compares the
row with the database, a disagreeing tree is a WARN with the distance, every bad proof is refused by name."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_contract as LC  # noqa: E402
import reset_tree as RT  # noqa: E402

ROW_XY = [77.76, 172.832]          # hd_spn_eshim_tx u_rrl_4 plan row
TREE_XY = [8.16, 172.768]          # what the neighbour-influenced derivation gives (HEAD-START-SOLVE)
SHA = "ab" * 32


def proof(**kw):
    p = dict(odb_sha256=SHA, db_port="rst_start_raw_0", db_instance="u_rrl_4", relay_cell="u_rrl_4/q$_DFF_P_", cell_xy_um=[77.5, 172.5], chain_end="u_rrl_4/export_q$_DFF_P_",
             chain=[["rst_start_raw_0", "output1"], ["net1", "u_rrl_4/export_q$_DFF_P_"]], distance_um=0.592)
    p.update(kw)
    return p


class FakeP:
    def __init__(self, counted=None, shas=None, **row_kw):
        self._counted_db_shas = {"hd_spn_eshim_tx": SHA} if shas is None else shas
        row = dict(port="rst_start_raw_0", instance="u_rrl_4", net="rst_rl_4", xy_um=list(ROW_XY))
        row.update(row_kw)
        if counted is not None:
            row["counted_db"] = counted
        self.types = {"hd_spn_eshim_tx": {"private_reset_start_exports": True, "reset_start_raw_exports": [row]}}


def _pinmap():
    return {"hd_spn_eshim_tx": {"rst_start_raw_0": dict(dir="out", kind="ctl", source_registered=True, source_instance="u_rrl_4",
                                                        source_net="rst_start_raw_0", source_copy_from_net="rst_rl_4", source_output_pin="export_q")}}


def _run(P, tree_xy):
    real = RT.for_type
    RT.for_type = lambda Pp, tn, reach=None: dict(relays=[dict(name="u_rrl_4", q="rst_rl_4", xy=list(tree_xy), role="raw")])
    try:
        return LC._typed_raw_reset_output(P, "hd_spn_eshim_tx", "rst_start_raw_0", _pinmap(), {})
    finally:
        RT.for_type = real


def test_valid_proof_with_disagreeing_tree_is_accepted_and_warns_with_distance():
    P = FakeP(proof())
    assert _run(P, TREE_XY) == (True, None)
    w = P._counted_row_warnings[("hd_spn_eshim_tx", "rst_start_raw_0")]
    assert w["tree_xy_um"] == TREE_XY and abs(w["tree_distance_um"] - 69.664) < 0.01 and w["odb_sha256"] == SHA and w["counted_distance_um"] == 0.592


def test_valid_proof_with_agreeing_tree_gives_no_warning():
    P = FakeP(proof())
    assert _run(P, ROW_XY) == (True, None)
    assert not getattr(P, "_counted_row_warnings", {})


def test_no_proof_and_disagreeing_tree_is_refused_as_before():
    out = _run(FakeP(), TREE_XY)
    assert out[0] is False and "differs from actual reset tree" in out[1]


def test_proof_beyond_5um_is_refused_by_name():
    xy = [ROW_XY[0] + 5.5, ROW_XY[1]]
    out = _run(FakeP(proof(cell_xy_um=xy, distance_um=5.5)), TREE_XY)
    assert out[0] is False and "u_rrl_4" in out[1] and "5.50 um" in out[1] and "limit 5.0" in out[1]


def test_proof_exactly_at_limit_is_accepted():
    xy = [ROW_XY[0] + 5.0, ROW_XY[1]]
    assert _run(FakeP(proof(cell_xy_um=xy, distance_um=5.0)), TREE_XY) == (True, None)


def test_relay_renamed_in_the_database_is_accepted_only_through_the_port_walk():
    # the database calls the relay u_rrl_61 (RTL name u_rrl_4): relay_cell, chain_end and db_instance must all say u_rrl_61
    ok = proof(db_instance="u_rrl_61", relay_cell="u_rrl_61/q$_DFF_P_", chain_end="u_rrl_61/export_q$_DFF_P_",
               chain=[["rst_start_raw_0", "output1"], ["net1", "u_rrl_61/export_q$_DFF_P_"]])
    assert _run(FakeP(ok), TREE_XY) == (True, None)
    out = _run(FakeP(dict(ok, relay_cell="u_rrl_4/q$_DFF_P_")), TREE_XY)
    assert out[0] is False and "is not a cell of the database relay u_rrl_61" in out[1]


def test_port_not_driven_by_the_database_relay_is_refused():
    out = _run(FakeP(proof(chain_end="u_rrl_7/export_q$_DFF_P_")), TREE_XY)
    assert out[0] is False and "chain_end" in out[1] and "u_rrl_4" in out[1]


def test_wrong_port_bad_sha_wrong_distance_and_extra_key_are_refused():
    for bad, frag in ((proof(db_port="rst_start_raw_1"), "db_port"), (proof(odb_sha256="xyz"), "64 hex"),
                      (proof(distance_um=0.0), "recomputed"), (dict(proof(), note="x"), "unknown")):
        out = _run(FakeP(bad), TREE_XY)
        assert out[0] is False and frag in out[1], (frag, out)


def test_proof_is_read_only_when_the_tree_disagrees():
    assert _run(FakeP(proof(odb_sha256="xyz")), ROW_XY) == (True, None)          # tree equals the row: the proof is not consulted
    out = _run(FakeP(proof(odb_sha256="xyz")), TREE_XY)
    assert out[0] is False and "counted_db proof is refused" in out[1]


def test_invented_sha_is_refused_against_the_independent_record():
    out = _run(FakeP(proof(odb_sha256="a" * 64)), TREE_XY)
    assert out[0] is False and "is not the counted database" in out[1]


def test_no_independent_sha_refuses_every_proof():
    out = _run(FakeP(proof(), shas={}), TREE_XY)
    assert out[0] is False and "no independent sha" in out[1]
    out = _run(FakeP(proof(), shas={"other_type": SHA}), TREE_XY)
    assert out[0] is False and "no independent sha" in out[1]


def test_chain_must_start_at_the_port_and_end_in_the_relay():
    out = _run(FakeP(proof(chain=[["rst_start_raw_1", "output1"], ["net1", "u_rrl_4/export_q$_DFF_P_"]])), TREE_XY)
    assert out[0] is False and "chain starts at net" in out[1]
    out = _run(FakeP(proof(chain=[["rst_start_raw_0", "output1"], ["net1", "u_rrl_7/export_q$_DFF_P_"]])), TREE_XY)
    assert out[0] is False and "chain ends at" in out[1]
    out = _run(FakeP(proof(chain="x")), TREE_XY)
    assert out[0] is False and "list of [net, driver]" in out[1]


def test_existing_port_row_uses_that_port_in_the_database():
    P = FakeP(proof(db_port="rst_o_0", chain=[["rst_o_0", "output1"], ["net1", "u_rrl_4/export_q$_DFF_P_"]]), existing_port="rst_o_0")
    assert LC.counted_row_confirmed(P.types["hd_spn_eshim_tx"]["reset_start_raw_exports"][0], "hd_spn_eshim_tx", {"hd_spn_eshim_tx": SHA}) == (True, None)


def test_kit_reads_the_independent_sha_from_the_block_metal_maps():
    import block_metal as BM
    import die_trial as DT
    f, l = BM.find_map, BM.load_map
    BM.find_map = lambda d, tn: f"{d}/{tn}.bm.json.gz" if tn == "hd_spn_eshim_tx" else None
    BM.load_map = lambda path: {"odb_sha256": SHA}
    try:
        P = FakeP()
        assert DT.install_counted_db_shas(P, "/maps") == {"hd_spn_eshim_tx": SHA} and P._counted_db_shas == {"hd_spn_eshim_tx": SHA}
        assert DT.install_counted_db_shas(P, None) == {} and P._counted_db_shas == {}      # no maps: no independent sha, every proof refused
    finally:
        BM.find_map, BM.load_map = f, l


if __name__ == "__main__":
    n = 0
    for k, v in sorted(globals().items()):
        if k.startswith("test_") and callable(v):
            v(); n += 1
    print("ok", n)
