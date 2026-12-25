import inspect
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "fleet"))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import count_hourly as C  # noqa: E402
import merged_drc_gate as G  # noqa: E402
import merged_drc_queue as Q  # noqa: E402

NEW, OLD = "2026-12-01T00:00:00+00:00", "2026-11-29T00:00:00+00:00"


def rec(generated, *libs):
    return {"generated": generated, "verdict": "SIGNED", "corners": {"tt": {"macro_libs": ["/k/macros/%s_tt.lib" % n for n in libs]}}}


def test_only_hard_core_macros_need_the_check():
    assert G.mgd_hard_macros(rec(NEW, "ot_sram_1r1w_32x64_m1", "ot_rom_4096x274_m8", "qkd_hbm3e_phy_pc4")) == []
    assert G.mgd_hard_macros(rec(NEW, "ot_sram_1r1w_32x64_m1", "ot_nhb_zh")) == ["ot_nhb_zh"]
    assert G.mgd_needed(rec(NEW, "ot_nhb_zh"))
    assert not G.mgd_needed(rec(OLD, "ot_nhb_zh"))          # already counted records stay until they have a verdict
    assert not G.mgd_needed(rec(NEW))
    assert not G.mgd_needed(None)


def test_functions_are_self_contained_for_remote_scans():
    ns = {}
    exec(inspect.getsource(G.mgd_hard_macros) + inspect.getsource(G.mgd_needed), ns)
    assert ns["mgd_needed"](rec(NEW, "ot_nhb_zh"))


def test_passed_rows_and_a_fail_wins(tmp_path):
    p = tmp_path / "v.tsv"
    p.write_text("# h\no1\tr1\th:/a/signoff\td\te\tPASS\t\tx\no2\tr2\t-\td\te\tPASS\t\tx\no2\tr3\t-\td\te\tFAIL\t\tx\n"
                 "o4\tr4\t-\td\te\tUNVERIFIABLE\t\tx\n")
    done = G.load_passed(p)
    assert G.passed(["o1"], done) and G.passed(["r1"], done) and "h:/a/signoff/" in done
    assert not G.passed(["o2", "r2"], done) and not G.passed(["o4", "r4", ""], done)


def index(tmp_path, record):
    head = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"
    row = "s81\tx\tt\t\t/db\t/rtx\t1\todsha\tp\t/m/signoff.json\tARCHIVED-BOTH\texplorer"
    p = tmp_path / "idx.json"
    p.write_text(json.dumps({"agidock_index_tsv": head + "\n" + row + "\n", "agidock_signoffs": {"/m/signoff.json": record}}))
    return p


def test_any_plan_count_waits_for_a_pass(tmp_path, monkeypatch):
    (tmp_path / "lanes").mkdir()
    monkeypatch.setattr(C, "COORD", tmp_path)
    new = rec(NEW, "ot_nhb_zh")
    assert C.index_rows(index(tmp_path, new)) == []
    (tmp_path / "lanes" / "MERGED-DRC.tsv").write_text("odsha\t\t-\ts81\tx\tPASS\t\td\n")
    assert C.index_rows(index(tmp_path, new)) == [("s81", "x", "t")]
    (tmp_path / "lanes" / "MERGED-DRC.tsv").unlink()
    assert C.index_rows(index(tmp_path, rec(OLD, "ot_nhb_zh"))) == [("s81", "x", "t")]
    assert C.index_rows(index(tmp_path, rec(NEW, "ot_sram_1r1w_32x64_m1"))) == [("s81", "x", "t")]


def test_queue_pending_rows_and_holds():
    u = dict(die="s81", element="x", odb_sha="odsha000", record="r", where="h:/a/signoff", signoff=rec(NEW, "ot_nhb_zh"))
    assert Q.pending([u, dict(u)], []) == [u]
    assert Q.pending([u], [["odsha000", "", "-", "s81", "x", "UNVERIFIABLE"]]) == []
    assert Q.pending([dict(u, signoff=rec(OLD, "ot_nhb_zh"))], []) == []
    assert Q.row_of(u, {"verdict": "NA", "why": "a\tb", "static": {"m": {"core_odb_sha256": "ab" * 32}}}, "d")[5:7] == ["PASS", "a b"]
    assert Q.row_of(u, {"verdict": "NA", "why": "a\tb"}, "d")[5] == "ERROR"          # MDRC-CORE 12-24: a PASS that names no core is not written (test_merged_drc_row_names_cores.py)
    assert Q.dnc_line(u, {"verdict": "PASS"}, "d") is None
    assert Q.dnc_line(u, {"verdict": "UNVERIFIABLE"}, "d") is None
    line = Q.dnc_line(u, {"verdict": "FAIL", "why": "5 new markers"}, "d").split("\t")
    assert line[0] == "h:/a/signoff/" and line[1] == "HOLD" and line[2].startswith("KNOWN-DEFECT[C-MERGED-DRC]")


def test_cutoff_uses_utc_for_offset_timestamps():
    assert not G.mgd_needed(rec("2026-11-30T01:29:59-08:00", "ot_nhb_zh"))
    assert G.mgd_needed(rec("2026-11-30T01:30:00-08:00", "ot_nhb_zh"))
    assert G.mgd_needed(rec("2026-11-30T01:53:03-08:00", "ot_nhb_zh"))
    assert G.mgd_needed(rec("2026-11-30T09:30:00Z", "ot_nhb_zh"))
    assert not G.mgd_needed(rec("2026-11-30T14:59:59+05:30", "ot_nhb_zh"))
    assert G.mgd_needed(rec("2026-11-30T09:30:00", "ot_nhb_zh"))


def test_core_store_builds_are_candidates_beside_the_exports(tmp_path):
    import merged_drc_queue as Q
    for name in ("m_core__aaaaaaaa", "other__bbbbbbbb", "m_core__empty000"):
        (tmp_path / name).mkdir()
    (tmp_path / "m_core__aaaaaaaa" / "6_final.odb").write_bytes(b"x")
    (tmp_path / "other__bbbbbbbb" / "6_final.odb").write_bytes(b"x")
    exp = tmp_path / "export"
    exp.mkdir()
    (exp / "6_final.odb").write_bytes(b"x")
    units = [dict(element="m_core__ax_0123", odb_sha="c" * 64, dir=str(exp))]
    got = Q.core_exports(units, {"m_core"}, store=tmp_path)
    assert got == {"m_core__aaaaaaaa": str(tmp_path / "m_core__aaaaaaaa"), "m_core__cccccccc": str(exp)}
    assert Q.core_exports(units, {"m_core"}, store=tmp_path / "none") == {"m_core__cccccccc": str(exp)}


def test_blind_signoff_record_still_needs_merged_drc():
    """BUG-1 12-14: the S81 column stage-1 signoff.json population has no corners/macro_libs at all (STA never loaded
    into it), so mgd_hard_macros() returns [] the same as a record that genuinely has zero hard macros.  A silent-drop
    bug treated both the same way ("nothing to check"); a blind record must still be queued -- merged_drc_record.py
    finds its real hard macros from the ODB itself."""
    blind = {"generated": NEW, "verdict": "SIGNED"}                 # no "corners" key: never STA-loaded
    assert G.mgd_hard_macros(blind) == []
    assert G.mgd_blind(blind)
    assert G.mgd_needed(blind)                                      # used to be silently False before the fix
    blind_empty_corners = {"generated": NEW, "verdict": "SIGNED", "corners": {}}
    assert G.mgd_blind(blind_empty_corners) and G.mgd_needed(blind_empty_corners)
    blind_corner_no_key = {"generated": NEW, "verdict": "SIGNED", "corners": {"tt": {}}}
    assert G.mgd_blind(blind_corner_no_key) and G.mgd_needed(blind_corner_no_key)
    # a record whose corners DO carry macro_libs (even an empty list: STA ran and genuinely used no macros) is not
    # blind, and a genuine zero stays excluded -- the fix must not turn every record into a forced check
    assert not G.mgd_blind(rec(NEW))
    assert not G.mgd_needed(rec(NEW))
    # pre-cutoff records are still excluded regardless of blindness (records signed off before SINCE stay counted
    # until they have a verdict)
    assert not G.mgd_needed(dict(blind, generated=OLD))


def test_named_includes_blind_records():
    """BUG-1 12-14: merged_drc_queue.named() (the --only explicit re-check path) used the same mgd_hard_macros()==[]
    test to mean "nothing to check" and silently dropped blind records too."""
    blind = dict(die="s81", element="col_h9_r2", odb_sha="f" * 64, signoff={"generated": NEW, "verdict": "SIGNED"})
    known_empty = dict(die="s81", element="col_other", odb_sha="e" * 64, signoff=rec(NEW))
    assert Q.named([blind], ["f" * 8]) == [blind]
    assert Q.named([known_empty], ["e" * 8]) == []                 # a genuinely macro-free record is still excluded


def test_pending_queues_blind_s81_column_signoff():
    """BUG-1 12-14 end to end: pending() must queue a blind S81-column-shaped record for a merged DRC run instead of
    silently dropping it as nothing-to-check."""
    u = dict(die="s81", element="col_h9_r2", odb_sha="abcd1234" + "0" * 56, record="r", where="h:/a/signoff",
              signoff={"generated": NEW, "verdict": "SIGNED"})
    assert Q.pending([u], []) == [u]


def test_own_open_merged_check_is_never_counted_without_a_pass(tmp_path, monkeypatch):
    """negative control: wing 2c878099 and 13 QC units - the record itself says NOT RUN or FAIL; its date does not matter"""
    for verdict in ("NOT RUN", "FAIL", "ERROR", "UNVERIFIABLE"):
        assert G.mgd_needed(dict(rec(OLD, "ot_nhb_zh"), checks=dict(merged_gds_drc=dict(verdict=verdict)))), verdict
    for verdict in ("PASS", "NOT-REQUIRED"):
        assert not G.mgd_needed(dict(rec(OLD, "ot_nhb_zh"), checks=dict(merged_gds_drc=dict(verdict=verdict)))), verdict
    open_rec = dict(rec(OLD, "ot_nhb_zh"), checks=dict(merged_gds_drc=dict(verdict="NOT RUN")))
    (tmp_path / "lanes").mkdir()
    monkeypatch.setattr(C, "COORD", tmp_path)
    assert C.index_rows(index(tmp_path, open_rec)) == []
    (tmp_path / "lanes" / "MERGED-DRC.tsv").write_text("odsha\t\t-\ts81\tx\tPASS\t\td\n")
    assert C.index_rows(index(tmp_path, open_rec)) == [("s81", "x", "t")]
    ns = {}
    exec(inspect.getsource(G.mgd_hard_macros) + inspect.getsource(G.mgd_needed), ns)
    assert ns["mgd_needed"](open_rec)

