"""COORD 12-24: a fresh drc_truth load-box result (lanes/evidence/DRC-TRUTH-RESULTS.tsv + the result.json copy under lanes/evidence/DRC-TRUTH/) replaces an
older sweep count of the SAME full database sha, in both directions; a malformed row is skipped and named (never applied); only a wrong header or unreadable file stops the tally.  Includes the full publish path (S.write) with rows of
this class (test-new-classes-live #29)."""
import copy
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hub_coord  # noqa: E402
import stage1_tally as S  # noqa: E402
import tally_marks as TM  # noqa: E402
import count_inputs  # noqa: E402
from test_stage1_tally import item, seed_required_ledgers, by_unit  # noqa: E402

TOOL = "61cc00834b7b66eb0eae9c6934a9b47106afeca63dc111a36eb3a44a07ff42b2"
SHA = {n: "%d" % i * 64 for i, n in enumerate(("u1", "u2", "u3", "u4"), 1)}
HEAD = "\t".join(TM.DRC_TRUTH_COLUMNS) + "\n"


def result(sha, real=0, before=None, markers=None, unjudged=0, **kw):
    """the shape of a real drc_truth.py result.json with OT_DRC_TRUTH_LOAD_BOX=1 (kv_cland_w32_ns_58467: 2 markers, 1 dismissed)"""
    before = real + 1 if before is None else before
    dis = before - real
    d = dict(report_markers=(markers if markers is not None else before + 1), class_a=0, class_b=0, class_c=0, class_d=1, class_e=0, class_l=dis, real_candidates=real,
             load_box=dict(passes=[dict(markers=(markers if markers is not None else before + 1)), dict(markers=12)], real_before=before, dismissed=dis, undecided_kept_real=0, real_after=real,
                           dismissed_markers=[]),
             eol_m4_m7_confirmed=1, eol_m4_m7_unjudged=unjudged, by_rule={}, schema=TM.DRC_TRUTH_SCHEMA, odb_sha256=sha, tool_sha256=TOOL, geo_sha256="0" * 64)
    d["class_a"] = d["report_markers"] - d["class_d"] - d["class_l"] - real              # the class sum is honest unless a test breaks it through kw
    d.update(kw)
    return d


def put(lanes, unit, doc, real=None, before=None, markers=None, **row):
    before = before if before is not None else doc.get("load_box", {}).get("real_before", 0)
    """write result.json under lanes/evidence/DRC-TRUTH and return the tsv row"""
    d = Path(lanes) / "evidence" / TM.DRC_TRUTH_DIR
    d.mkdir(parents=True, exist_ok=True)
    raw = (json.dumps(doc, indent=1) + "\n").encode()
    name = "%s-%s.json" % (doc["odb_sha256"][:12], hashlib.sha256(raw).hexdigest()[:8])
    (d / name).write_bytes(raw)
    f = dict(full_sha=doc["odb_sha256"], unit=unit, markers=doc["report_markers"] if markers is None else markers, real=doc["real_candidates"] if real is None else real,
             real_before=before, result_json="%s/%s" % (TM.DRC_TRUTH_DIR, name),
             result_sha256=hashlib.sha256(raw).hexdigest(), tool_sha256=TOOL, load_box="1", time="2026-12-24T04:44:00-08:00")
    f.update(row)
    return "\t".join(str(f[k]) for k in TM.DRC_TRUTH_COLUMNS) + "\n"


def tsv(lanes, *rows, header=HEAD):
    p = Path(lanes) / TM.DRC_TRUTH_FILE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(header + "".join(rows))


def sweep(lanes, **counts):
    ev = Path(lanes) / "evidence" / "SIGNED-DRC-SWEEP2"
    ev.mkdir(parents=True, exist_ok=True)
    (ev / "results.tsv").write_text("# seeded\n" + "".join("x\t%s\tOK\t%d\n" % (SHA[n], c) for n, c in counts.items()))


def lanes_of(tmp_path):
    return seed_required_ledgers(tmp_path)


def test_absent_file_changes_nothing_and_a_header_only_file_too(tmp_path):
    lanes = lanes_of(tmp_path)
    sweep(lanes, u1=3)
    assert TM.set_sweep(lanes) == 1 and TM._SWEEP[SHA["u1"]] == 3 and TM._TRUTH == {}
    tsv(lanes)
    assert TM.set_sweep(lanes) == 1 and TM._SWEEP[SHA["u1"]] == 3 and TM._TRUTH == {}


def test_real_zero_replaces_an_older_worse_count_and_real_positive_replaces_an_older_zero(tmp_path, capsys):
    lanes = lanes_of(tmp_path)
    sweep(lanes, u1=3, u2=0)
    tsv(lanes, put(lanes, "u1", result(SHA["u1"], real=0)), put(lanes, "u2", result(SHA["u2"], real=5, before=5, markers=7)), put(lanes, "u3", result(SHA["u3"], real=0)))
    assert TM.set_sweep(lanes) == 3
    assert (TM._SWEEP[SHA["u1"]], TM._SWEEP[SHA["u2"]], TM._SWEEP[SHA["u3"]]) == (0, 5, 0)            # u3 had no sweep row at all
    err = capsys.readouterr().err
    assert "2 beat a judged sweep row" in err and "u1 111111111111 3->0" in err and "u2 222222222222 0->5" in err and "u3 3333" not in err   # the (unit, old, new) list is printed
    row = {"odb_sha256": SHA["u1"], "stage1": "yes", "signed": "yes", "die": "KV", "drc_router": 0}
    assert TM.drc_state(dict(row, odb_sha256=SHA["u1"])) == "proven" and TM.drc_state(dict(row, odb_sha256=SHA["u2"])) == "fail"


def test_the_m3_corner_class_belongs_to_the_class_sum(tmp_path, capsys):
    lanes = lanes_of(tmp_path)
    ok, short = result(SHA["u1"], real=0), result(SHA["u2"], real=0)
    for d in (ok, short):
        d.update(class_m=1, report_markers=d["report_markers"] + 1)
        d["load_box"]["passes"][0]["markers"] += 1
    short.pop("class_m")                                                             # the same record without the field: one marker is unexplained
    tsv(lanes, put(lanes, "u1", ok), put(lanes, "u2", short))
    TM.set_sweep(lanes)
    assert TM._SWEEP.get(SHA["u1"]) == 0 and SHA["u2"] not in TM._SWEEP
    assert "classes add up to" in capsys.readouterr().err


def test_a_truth_row_never_picks_the_friendlier_count_when_two_sweep_rows_disagree(tmp_path):
    lanes = lanes_of(tmp_path)
    (lanes / "evidence" / "SIGNED-DRC-SWEEP2").mkdir(parents=True, exist_ok=True)
    (lanes / "evidence" / "SIGNED-DRC-SWEEP2" / "results.tsv").write_text("x\t%s\tOK\t0\nx\t%s\tOK\t4\n" % (SHA["u1"], SHA["u1"]))       # worse one wins today: 4
    tsv(lanes, put(lanes, "u1", result(SHA["u1"], real=2, before=2, markers=3)))
    TM.set_sweep(lanes)
    assert TM._SWEEP[SHA["u1"]] == 2                         # the truth row replaces the WORST sweep count (4), whatever direction, by the exact measurement


def test_state_is_reset_between_runs(tmp_path):
    lanes = lanes_of(tmp_path)
    tsv(lanes, put(lanes, "u1", result(SHA["u1"], real=0)))
    TM.set_sweep(lanes)
    assert TM._TRUTH == {SHA["u1"]: 0}
    (lanes / TM.DRC_TRUTH_FILE).unlink()
    TM.set_sweep(lanes)
    assert TM._TRUTH == {} and SHA["u1"] not in TM._SWEEP


def test_unjudged_eol_markers_never_lower_a_count_but_a_higher_count_stands(tmp_path, capsys):
    lanes = lanes_of(tmp_path)
    sweep(lanes, u1=3, u2=1)
    tsv(lanes, put(lanes, "u1", result(SHA["u1"], real=0, unjudged=2)), put(lanes, "u2", result(SHA["u2"], real=4, before=4, markers=5, unjudged=1)),
        put(lanes, "u3", result(SHA["u3"], real=0, unjudged=1)))
    TM.set_sweep(lanes)
    assert TM._SWEEP[SHA["u1"]] == 3 and TM._SWEEP[SHA["u2"]] == 4 and SHA["u3"] not in TM._SWEEP      # 3 stays, 4 stands, no sweep row + unjudged is not proof of 0
    assert "NOT applied" in capsys.readouterr().err


def _mutate(**kw):
    return kw


BAD = {
    "load_box 0": dict(row=dict(load_box="0")),
    "load_box blank": dict(row=dict(load_box="")),
    "short sha": dict(row=dict(full_sha="1" * 63)),
    "upper-case sha": dict(row=dict(full_sha="A" * 64)),
    "other database in result.json": dict(doc=dict(odb_sha256="9" * 64)),
    "markers differ": dict(row=dict(markers=3)),
    "real differs from result.json": dict(row=dict(real=1)),
    "real_before differs": dict(row=dict(real_before=7)),
    "non-numeric real": dict(row=dict(real="0.0")),
    "negative real": dict(row=dict(real="-1")),
    "result sha wrong": dict(row=dict(result_sha256="0" * 64)),
    "tool sha differs": dict(row=dict(tool_sha256="1" * 64)),
    "path escapes": dict(row=dict(result_json="DRC-TRUTH/../SIGNED-DRC-SWEEP2/results.tsv")),
    "path outside the dir": dict(row=dict(result_json="SIGNED-DRC-SWEEP2/results.tsv")),
    "absolute path": dict(row=dict(result_json="/etc/passwd")),
    "file missing": dict(row=dict(result_json="DRC-TRUTH/nothere.json")),
    "schema": dict(doc=dict(schema="opentallas.drc_truth.v0")),
    "error key": dict(doc=dict(error="docker died")),
    "no load_box receipt": dict(drop=("load_box",)),
    "no passes": dict(lb=dict(passes=[])),
    "pass without markers": dict(lb=dict(passes=[dict(origin=[0, 0])])),
    "first pass is not the report": dict(lb=dict(passes=[dict(markers=1), dict(markers=12)])),
    "truncated report (classes < markers)": dict(doc=dict(report_markers=9), row=dict(markers=9), lb=dict(passes=[dict(markers=9)])),
    "load_box does not add up": dict(lb=dict(dismissed=0)),
    "real_after differs": dict(lb=dict(real_after=1)),
    "undecided exceeds real": dict(lb=dict(undecided_kept_real=3)),
    "eol counts missing": dict(drop=("eol_m4_m7_unjudged",)),
    "real_candidates is a bool": dict(doc=dict(real_candidates=False)),
}


def test_any_malformed_row_is_skipped_and_named_and_never_applied(tmp_path, name):
    lanes = lanes_of(tmp_path)
    sweep(lanes, u1=3)
    spec = BAD[name]
    doc = result(SHA["u1"], real=0)
    doc.update(spec.get("doc", {}))
    doc["load_box"].update(spec.get("lb", {}))
    for k in spec.get("drop", ()):
        doc.pop(k, None)
    good = put(lanes, "u2", result(SHA["u2"], real=0))
    row = dict({"full_sha": SHA["u1"]}, **spec.get("row", {}))
    bad = put(lanes, "u1", doc, **row)
    tsv(lanes, good, bad)
    assert [r["unit"] for r in TM.drc_truth_rows(lanes)] == ["u2"]          # the good row stays, the bad one is gone
    assert len(TM._TRUTH_SKIPPED) == 1 and TM._TRUTH_SKIPPED[0][0] in ("u1", "?") and TM._TRUTH_SKIPPED[0][2]
    TM.set_sweep(lanes)
    assert TM._SWEEP.get(SHA["u1"]) == 3 and SHA["u1"] not in TM._TRUTH       # the skipped row did not replace the sweep count
    assert TM._SWEEP.get(SHA["u2"]) == 0 and "SKIPPED ROW" in TM.skipped_lines()


test_any_malformed_row_is_skipped_and_named_and_never_applied = pytest.mark.parametrize("name", sorted(BAD))(test_any_malformed_row_is_skipped_and_named_and_never_applied)


@pytest.mark.parametrize("text", ["u1\tx\n", HEAD.replace("real\t", "reel\t")])
def test_a_bad_header_refuses_the_file(tmp_path, text):
    lanes = lanes_of(tmp_path)
    p = lanes / TM.DRC_TRUTH_FILE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    with pytest.raises(TM.DrcTruthError):
        TM.drc_truth_rows(lanes)


def test_an_empty_file_is_no_file_and_a_short_row_is_skipped(tmp_path):
    lanes = lanes_of(tmp_path)
    p = lanes / TM.DRC_TRUTH_FILE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("")
    assert TM.drc_truth_rows(lanes) == []
    p.write_text(HEAD + "short\trow\n")
    assert TM.drc_truth_rows(lanes) == [] and "columns" in TM._TRUTH_SKIPPED[0][2]


def test_an_unreadable_file_refuses(tmp_path):
    lanes = lanes_of(tmp_path)
    p = lanes / TM.DRC_TRUTH_FILE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b"\xff\xfe\x00bad")
    with pytest.raises(TM.DrcTruthError, match="unreadable"):
        TM.drc_truth_rows(lanes)


def test_a_cut_last_row_without_its_newline_is_skipped(tmp_path):
    lanes = lanes_of(tmp_path)
    tsv(lanes, put(lanes, "u2", result(SHA["u2"], real=0)), put(lanes, "u1", result(SHA["u1"], real=0)).rstrip("\n"))
    assert [r["unit"] for r in TM.drc_truth_rows(lanes)] == ["u2"] and "newline" in TM._TRUTH_SKIPPED[0][2]


def test_two_rows_of_one_database_that_disagree_are_both_skipped_and_two_that_agree_count(tmp_path):
    lanes = lanes_of(tmp_path)
    sweep(lanes, u1=3)
    a = put(lanes, "u1", result(SHA["u1"], real=0))
    tsv(lanes, a, a)
    assert len(TM.drc_truth_rows(lanes)) == 2 and not TM._TRUTH_SKIPPED
    b = put(lanes, "u1", result(SHA["u1"], real=2, before=2, markers=3))
    tsv(lanes, a, b)
    assert TM.drc_truth_rows(lanes) == []
    assert len(TM._TRUTH_SKIPPED) == 2 and all("disagree" in x[2] and x[1] == SHA["u1"][:12] for x in TM._TRUTH_SKIPPED)
    TM.set_sweep(lanes)
    assert TM._SWEEP[SHA["u1"]] == 3                                         # neither measurement was applied


def test_a_symlinked_result_is_skipped(tmp_path):
    lanes = lanes_of(tmp_path)
    row = put(lanes, "u1", result(SHA["u1"], real=0))
    real = next((lanes / "evidence" / "DRC-TRUTH").glob("*.json"))
    other = tmp_path / "elsewhere.json"
    other.write_bytes(real.read_bytes())
    real.unlink()
    real.symlink_to(other)
    tsv(lanes, row)
    assert TM.drc_truth_rows(lanes) == [] and "regular file" in TM._TRUTH_SKIPPED[0][2]


def test_a_sha_that_is_not_in_the_tally_is_skipped_and_the_publish_goes_on(tmp_path):
    lanes = lanes_of(tmp_path)
    tsv(lanes, put(lanes, "u1", result(SHA["u1"], real=0)))
    assert TM.drc_truth_check(lanes, [dict(odb_sha256=SHA["u1"], unit="u1")]) and not TM._TRUTH_SKIPPED
    assert TM.drc_truth_check(lanes, [dict(odb_sha256=SHA["u2"], unit="u2")]) == []
    assert "not a counted database" in TM._TRUTH_SKIPPED[0][2]
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps({"plans": {"p": {"die": "qwen_kvsys", "plan_types": {"u2": None}, "signed_types": {"u2": []}, "abutment_credited": {}, "designs": {}, "signed_designs": {}}}}))
    src = "x:/ECTLK/q3__302.4x172.8/signoff.json"
    assert S.write([item("u2", src=src, odb_sha256=SHA["u2"], drc_router=0)], cache, tmp_path, "now")
    assert (lanes / "PUBLISHED-COUNT.txt").read_text().startswith("DRC-TRUTH-RESULTS SKIPPED 1 row(s)")


def test_the_file_is_a_hashed_optional_count_input():
    f = TM.DRC_TRUTH_FILE
    assert f in S.PUBLISH_INPUTS and "lanes/" + f in count_inputs.INPUTS and f in hub_coord.OPTIONAL_LEDGERS and f not in hub_coord.REQUIRED_LEDGERS


def test_the_publish_header_hash_moves_with_the_file(tmp_path):
    lanes = lanes_of(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text("{}")
    a = S.input_hashes([], cache, lanes)[TM.DRC_TRUTH_FILE]
    assert a == "absent"
    tsv(lanes, put(lanes, "u1", result(SHA["u1"], real=0)))
    b = S.input_hashes([], cache, lanes)[TM.DRC_TRUTH_FILE]
    tsv(lanes, put(lanes, "u1", result(SHA["u1"], real=0)).replace("2026-12-24", "2026-12-23"))
    assert b != "absent" and S.input_hashes([], cache, lanes)[TM.DRC_TRUTH_FILE] != b


def test_the_full_publish_path_with_rows_of_this_class(tmp_path):
    """test-new-classes-live #29: S.write on copies of the inputs, with and without the rows.  u1 swept 5, u2 swept 0, u3 swept 3, u4 never swept: drc_truth says u1 0, u3 0, u4 0
    and u2 4; the strict-DRC states move exactly that way and no routed / signed count moves"""
    src = "x:/ECTLK/q3__302.4x172.8/signoff.json"
    names = list(SHA)
    cache_doc = {"plans": {"p": {"die": "qwen_kvsys", "plan_types": {n: None for n in names}, "signed_types": {n: [] for n in names}, "abutment_credited": {}, "designs": {}, "signed_designs": {}}}}
    out = {}
    for tag in ("before", "after"):
        d = tmp_path / tag
        lanes = seed_required_ledgers(d)
        sweep(lanes, u1=5, u2=0, u3=3)
        if tag == "after":
            tsv(lanes, put(lanes, "u1", result(SHA["u1"], real=0)), put(lanes, "u2", result(SHA["u2"], real=4, before=4, markers=6)),
                put(lanes, "u3", result(SHA["u3"], real=0)), put(lanes, "u4", result(SHA["u4"], real=0)))
        cache = d / "c.json"
        cache.write_text(json.dumps(cache_doc))
        rows = S.write([item(n, src=src, odb_sha256=SHA[n], drc_router=0) for n in names], cache, d, "now")
        out[tag] = (rows, lanes, {r["unit"]: TM.drc_state(r) for r in rows},
                    Counter(r["die"] for r in rows if r["stage1"] == "yes" and r["signed"] == "yes" and TM.drc_state(r) == "proven"))      # drc_state reads the run's own sweep table: judge before the next run
    b, a = out["before"][0], out["after"][0]
    count = lambda rs: (sum(r["stage1"] == "yes" for r in rs), sum(r["signed"] == "yes" for r in rs))
    assert count(a) == count(b) and count(a)[1] == 4                                       # no routed / signed count moves
    proven = lambda tag: out[tag][3]
    assert out["before"][2] == {"u1": "fail", "u2": "proven", "u3": "fail", "u4": "unknown"}
    assert out["after"][2] == {"u1": "proven", "u2": "fail", "u3": "proven", "u4": "proven"}
    assert proven("before")["KV"] == 1 and proven("after")["KV"] == 3                                   # KV +2 here; any other die unchanged
    assert {k: v for k, v in proven("after").items() if k != "KV"} == {k: v for k, v in proven("before").items() if k != "KV"}
    pc = lambda lanes: (lanes / "PUBLISHED-COUNT.txt").read_text()
    assert "DRC-TRUTH-RESULTS.tsv=" in pc(out["after"][1]) and "DRC-TRUTH-RESULTS.tsv=absent" in pc(out["before"][1])


def _undecided_doc(sha, so=1):
    """a result with one undecided Min Step row kept real (before 1, dismissed 0); so=1: that row was made from a moved-grid-only marker (not in pass 1)"""
    d = result(sha, real=1, before=1, markers=2)
    d["load_box"].update(undecided_kept_real=1, shifted_only_undecided=so, dismissed=0, real_after=1)
    d["load_box"]["passes"][0]["markers"] = 2 - so
    d["class_l"] = 0
    d["class_a"] = d["report_markers"] - d["class_d"] - d["class_l"] - 1
    return d


@pytest.mark.parametrize("so", [0, 1])
def test_an_undecided_kept_real_marker_is_never_proven(tmp_path, so):
    lanes = lanes_of(tmp_path)
    sweep(lanes, u1=0)
    tsv(lanes, put(lanes, "u1", _undecided_doc(SHA["u1"], so)))
    assert [r["real"] for r in TM.drc_truth_rows(lanes)] == [1] and not TM._TRUTH_SKIPPED
    TM.set_sweep(lanes)
    assert TM._SWEEP[SHA["u1"]] == 1                                                   # an older sweep 0 is replaced by the undecided-real count
    row = {"odb_sha256": SHA["u1"], "stage1": "yes", "signed": "yes", "die": "KV", "drc_router": 0}
    assert TM.drc_state(row) == "fail"


def test_moved_grid_only_rows_must_reconcile_with_pass_1(tmp_path):
    lanes = lanes_of(tmp_path)
    d = _undecided_doc(SHA["u1"], 1)
    d["load_box"]["shifted_only_undecided"] = 0                                         # report_markers 2, pass 1 has 1, nothing explains the other one
    tsv(lanes, put(lanes, "u1", d))
    assert TM.drc_truth_rows(lanes) == [] and len(TM._TRUTH_SKIPPED) == 1


@pytest.mark.parametrize("bad", [-1, "1", True, 1.0, None, [1]])
def test_a_non_count_shifted_only_undecided_is_refused(tmp_path, bad):
    lanes = lanes_of(tmp_path)
    d = _undecided_doc(SHA["u1"], 1)
    d["load_box"]["shifted_only_undecided"] = bad
    tsv(lanes, put(lanes, "u1", d))
    assert TM.drc_truth_rows(lanes) == [] and len(TM._TRUTH_SKIPPED) == 1
