"""WAIVER 12-24 (COORD, COUNT-AUDIT shadow of #1174): the unified counter must release, through split_ported_holds, every database of the OWNER 12-22 waiver
(7 rows, #1165), exactly as rt's plain counter does -- by the real file formats of lanes/MERGED-DRC.tsv (WAIVED rows), MDRC-WAIVER-ALLOW.tsv,
MDRC-WAIVER-RULED.tsv and COUNT-DIRECT.tsv (fixtures in tmp; the shas are the real ones of the ruling) -- and nothing else."""
import os, sys, pathlib
import pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_tree_plan as R  # noqa: E402

# unit -> (odb sha256, record sha256) of the seven waived rows (lanes/MERGED-DRC.tsv WAIVED rows, 12-23)
W = {
    "cbf_q01": ("ba8a826d1a4d39788002fcd726e1cd51ccb39a5db0d162e7edf513e4141d5adb", "cc12f37ec38959cac29c4627e54e79c3030134a58855c13c46bed1ca07f8374a"),
    "cbf_q11": ("f7e6717e7a4aa7fbbeb15657ce591dfe74bd0a432f8158f222c8dfd46798e554", "00b6a892e1a9841c70add38e305f00e31aa10f41150cbdd82d015f10a914d21a"),
    "cbn_q00__cld7bf7197": ("a3f3e72c8116ffd7232023e234a099e8cdb91416fb24533743fc51c968346af9", "d7ab07039b1f6a3e72059d44d8551327e020db2d2bdc4c72419dc4ef78c3fe2d"),
    "cbn_q01__cld9ff4c40": ("cebe1f666110b8d76e8829f4a390e1d675f3c81de224dcb7fec90c12526618d0", "b1fdbe0d066b71e8365a8a8900b672b172f9081f1ff1c6aec11dfd66f2d2b24e"),
    "cbn_q01__cldd6ea846": ("666e79b70ea7dc13aeae06d60e628e73b362a9fae9c55cb390d1edce143615ab", "32384c818cc6dab5901e861a9c018c3e5cb5bbd88046f28af7eb0754f5bde10b"),
    "cbx_q10__cl89936551_h": ("e30c31447553e92a72291b7461074a9ceb37cf5a68fd7d6a218c9255eeb04ba8", "a905e21cab8540a3fb95529fd84ed7c2453de648521c35c52c16ea730848074e"),
    "cbx_q10__cl94a12200_h": ("b46255cf0c0a2b99d12ef26b3a4749c90d39078ed9c280fea4f0ac1fa8ef148c", "227dfd33fd2ad110b36de278caffe9c8aedc062f97ad6551a2b29d171b8dbded"),
}
DIRECT_FLAG_UNITS = [u for u in W if u != "cbx_q10__cl94a12200_h"]       # the six `+direct` allowlist rows; cl94 needs its COUNT-DIRECT row
C622 = ("76765eae" + "0" * 56, "c" * 64)                                   # cl622f65d2: not in the ruling at all
ALLOW_HDR = "# COORD-issued: odb_sha256, unit, coord_ref, registered_by, record_sha12, [+direct]\n"


def waived_row(odb, recsha, unit):
    return "\t".join([odb, recsha, "intel2:/hub-coord/lanes/MDRC-WAIVER-ALLOW.tsv", "qwen_compute", unit, "WAIVED",
                      "WAIVED by owner ruling OWNER 12-22 4. yes. (COORD allowlist, registered_by COORD): NOT a measured merged-layout DRC PASS", "2026-12-23", "", "exact=unknown"]) + "\n"


def write_hub(tmp, allow_units=tuple(W), ruled_units=tuple(W), direct=True, extra_verdicts=(), waived_units=tuple(W), allow_sha=None):
    lanes = pathlib.Path(tmp) / "lanes"
    lanes.mkdir(parents=True, exist_ok=True)
    (lanes / "MERGED-DRC.tsv").write_text("".join(waived_row(W[u][0], W[u][1], u) for u in waived_units) + "".join(extra_verdicts))
    allow = ALLOW_HDR
    for u in allow_units:
        odb, rs = W[u]
        allow += "\t".join([(allow_sha or {}).get(u, odb), u, "OWNER 12-22 4. yes.", "COORD", rs[:12]] + ([] if u == "cbx_q10__cl94a12200_h" else ["+direct"])) + "\n"
    (lanes / "MDRC-WAIVER-ALLOW.tsv").write_text(allow)
    (lanes / "MDRC-WAIVER-RULED.tsv").write_text("".join("%s\tQC\t%s\n" % (W[u][0], u) for u in ruled_units))
    d = "intel2\t/hub-coord/lanes/evidence/COUNT-AUDIT/cl94_direct/signoff.json\t227dfd33fd2a b46255cf0c0a\n" if direct else ""
    (lanes / "COUNT-DIRECT.tsv").write_text(d)
    return pathlib.Path(tmp)


def record(unit, odb=None, need=None, host="epyc9"):
    o, rs = W.get(unit, C622)
    return dict(name=unit, path="/srv/x/%s/signoff.json" % unit, scan_host=host, odb_sha=odb or o, mgd_need=need or rs)


def verdict(tmp, recs):
    kept, held = R.split_ported_holds([dict(r) for r in recs], coord=tmp)
    return {r["name"] + "@" + r["odb_sha"][:8] for r in kept}, {r["name"] + "@" + r["odb_sha"][:8]: r["retired"] for r in held}


@pytest.fixture
def hub(tmp_path):
    return write_hub(tmp_path / "hub")


@pytest.mark.parametrize("unit", sorted(W))
def test_each_of_the_seven_waived_databases_is_released(hub, unit):
    kept, held = verdict(hub, [record(unit)])
    assert kept == {unit + "@" + W[unit][0][:8]} and not held


def test_all_seven_together_and_b46255cf_in_every_record_form(hub):
    recs = [record(u) for u in W] + [record("dp_cbx_q10__cl94a12200_h", odb=W["cbx_q10__cl94a12200_h"][0]),      # same database through another record name: the database is waived
            record("cbx_q10__cl94a12200_h", host="epyc8")]
    kept, held = verdict(hub, recs)
    assert not held, held
    assert len(kept) == 8                                    # 7 units + dp_ name (the two cl94 records share name@sha8 with different host)


def test_cl622f65d2_is_not_waived(hub):
    kept, held = verdict(hub, [record("cbx_q10__cl622f65d2")])
    assert not kept and list(held.values())[0].startswith("MERGED-DRC-PENDING")


def test_the_right_name_with_another_database_sha_is_not_waived(hub):
    other = "e46255cf" + W["cbx_q10__cl94a12200_h"][0][8:]
    kept, held = verdict(hub, [record("cbx_q10__cl94a12200_h", odb=other, need="f" * 64)])
    assert not kept and held


def test_the_right_database_with_a_record_that_is_not_the_waived_one_is_still_the_database(hub):
    """the gate's identities are the odb sha, the record sha and the dir: a record of the waived DATABASE counts (what #1165 ruled on is the database)"""
    kept, held = verdict(hub, [record("cbx_q10__cl94a12200_h", need="9" * 64)])
    assert kept and not held


def test_a_waived_row_whose_record_sha_does_not_start_with_the_allowlist_sha12_is_not_in_force(tmp_path):
    hub = write_hub(tmp_path / "h", extra_verdicts=[])
    lines = (hub / "lanes" / "MDRC-WAIVER-ALLOW.tsv").read_text().replace("227dfd33fd2a", "000000000000")
    (hub / "lanes" / "MDRC-WAIVER-ALLOW.tsv").write_text(lines)
    kept, held = verdict(hub, [record("cbx_q10__cl94a12200_h")])
    assert not kept and held


def test_no_count_direct_row_and_no_plus_direct_flag_holds_cl94_but_not_the_six_flagged_rows(tmp_path):
    hub = write_hub(tmp_path / "h", direct=False)
    kept, held = verdict(hub, [record(u) for u in W])
    assert set(held) == {"cbx_q10__cl94a12200_h@b46255cf"}
    assert len(kept) == 6


def test_a_database_outside_the_closed_ruled_list_is_not_waived(tmp_path):
    hub = write_hub(tmp_path / "h", ruled_units=[u for u in W if u != "cbf_q11"])
    kept, held = verdict(hub, [record(u) for u in W])
    assert set(held) == {"cbf_q11@f7e6717e"} and len(kept) == 6


def test_a_database_missing_from_the_allowlist_is_not_waived(tmp_path):
    hub = write_hub(tmp_path / "h", allow_units=[u for u in W if u != "cbn_q00__cld7bf7197"])
    kept, held = verdict(hub, [record(u) for u in W])
    assert set(held) == {"cbn_q00__cld7bf7197@a3f3e72c"}


def test_a_later_fail_of_a_waived_database_holds_it_as_a_known_defect(tmp_path):
    fail = "\t".join([W["cbf_q01"][0], "f" * 64, "epyc1:/x/signoff", "qwen_compute", "cbf_q01", "FAIL", "short", "2026-12-24", "abc"]) + "\n"
    hub = write_hub(tmp_path / "h", extra_verdicts=[fail])
    kept, held = verdict(hub, [record(u) for u in W])
    assert set(held) == {"cbf_q01@ba8a826d"}


def test_no_waiver_files_at_all_holds_every_record(tmp_path):
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes" / "MERGED-DRC.tsv").write_text("".join(waived_row(W[u][0], W[u][1], u) for u in W))
    kept, held = verdict(tmp_path, [record(u) for u in W])
    assert not kept and len(held) == 7


def test_the_gate_itself_takes_the_latest_row_a_later_fail_ends_the_waiver_a_later_waiver_ends_a_fail(tmp_path):
    gate = R._mdrc_gate()
    odb, rs = W["cbf_q01"]
    allow = gate.parse_waiver_allow(["\t".join([odb, "cbf_q01", "OWNER 12-22 4. yes.", "COORD", rs[:12], "+direct"])])
    ruled = {odb}
    w = waived_row(odb, rs, "cbf_q01").rstrip("\n").split("\t")
    fail = [odb, "f" * 64, "epyc1:/x/signoff", "qwen_compute", "cbf_q01", "FAIL", "short", "2026-12-24"]
    assert gate.waived_in_force([w], allow, set(), ruled) == [w]
    assert gate.waived_in_force([w, fail], allow, set(), ruled) == []                     # WAIVED, then a FAIL: not in force
    assert gate.waived_in_force([fail, w], allow, set(), ruled) == [w]                    # FAIL, then the owner's WAIVED: in force


def test_split_mgd_holds_a_failed_database_even_when_the_done_set_names_it():
    r = dict(record("cbf_q01"))
    kept, gone = R.split_mgd([r], done={r["mgd_need"]}, failed={r["odb_sha"]})
    assert not kept and gone[0]["retired"].startswith("KNOWN-DEFECT[C-MERGED-DRC]")
