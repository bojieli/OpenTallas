"""MDRC-CORE 12-24 (COORD), report only: a merged-DRC PASS whose core shas are not the counted core dbs is labelled MDRC-CORE-MISMATCH, a row naming no core / no sha / an
uncounted core MDRC-CORE-UNKNOWN, a sha waiting in CANDIDATES-WAITING 'candidate core'.  The count never changes.  Full publish path (#29), one real-shaped row of each class."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import merged_drc_gate as G  # noqa: E402
import tally_marks as M  # noqa: E402
import test_stage1_tally as T  # noqa: E402

SRC = "x:/ECTLK/q3__302.4x172.8/signoff.json"
PAR = "11" * 32          # the parent's counted db
CORE = "22" * 32         # the counted db of the core unit "a"
OLD = "33" * 32          # another build of a
CAND = "44" * 32         # a's candidate in CANDIDATES-WAITING


def led(coord, rows, waiting=()):
    lanes = Path(coord) / "lanes"
    lanes.mkdir(parents=True, exist_ok=True)
    (lanes / "MERGED-DRC.tsv").write_text("\n".join("\t".join(r) for r in rows) + "\n")
    if waiting:
        (lanes / "CANDIDATES-WAITING.tsv").write_text("# x\n" + "\n".join("\t".join(w) for w in waiting) + "\n")


def row(odb, col10, verdict="PASS", detail="0 new markers at hard cores"):
    f = [odb, "aa" * 32, "epyc7:/x/signoff", "qwen_compute", "par", verdict, detail, "2026-12-24", ""]
    return f + ([col10] if col10 is not None else [])


def items(par=PAR):
    return [T.item("mod_d", src=SRC, odb_sha256=par), T.item("a", src=SRC, odb_sha256=CORE)]


def run(tmp_path, rows, waiting=()):
    led(tmp_path, rows, waiting)
    rows_, lanes = T._publish(tmp_path, items())
    return T.by_unit(rows_), rows_, lanes


def count(rs):
    return (sum(r["stage1"] == "yes" for r in rs), sum(r["signed"] == "yes" for r in rs))


def exact(*pairs):
    return "exact=unknown;" + ";".join("%s=%s:%s" % p for p in pairs)


def test_parser_reads_only_the_exact_form():
    assert G.core_pairs(row(PAR, exact(("a", "-", CORE)))) == [("a", "", CORE)]
    assert G.core_pairs(row(PAR, exact(("a", CORE, CORE)))) == [("a", CORE, CORE)]
    assert G.core_pairs(row(PAR, "exact=unknown")) == [] and G.core_pairs(row(PAR, None)) == []
    assert G.core_pairs(row(PAR, "exact=true;a=xyz:%s" % CORE)) == []            # a short / non-hex sha is never guessed
    assert G.core_pairs(row(PAR, "note;a=%s:%s" % (CORE, CORE))) == []          # a hand-written note is not the exact mark


def test_equal_core_labels_nothing_and_every_class_goes_through_the_real_publish_path(tmp_path):
    base, rs0, lanes0 = run(tmp_path / "ok", [row(PAR, exact(("a", CORE, CORE)))])
    assert base["d"]["mdrc_core"] == "" and base["d"]["stage1"] == "yes"
    cases = {
        "mismatch": ([row(PAR, exact(("a", "-", OLD)))], (), "MDRC-CORE-MISMATCH"),
        "view only": ([row(PAR, exact(("a", OLD, CORE)))], (), "MDRC-CORE-VIEW-ONLY"),
        "mismatch judged side": ([row(PAR, exact(("a", CORE, OLD)))], (), "MDRC-CORE-MISMATCH"),
        "mismatch both": ([row(PAR, exact(("a", OLD, OLD)))], (), "MDRC-CORE-MISMATCH"),
        "unknown no core": ([row(PAR, "exact=unknown")], (), "MDRC-CORE-UNKNOWN"),
        "unknown no column 10": ([row(PAR, None)], (), "MDRC-CORE-UNKNOWN"),
        "unknown no sha": ([row(PAR, exact(("a", "-", "-")))], (), "MDRC-CORE-UNKNOWN"),
        "unknown core not counted": ([row(PAR, exact(("zz", "-", OLD)))], (), "MDRC-CORE-UNKNOWN"),
        "candidate": ([row(PAR, exact(("a", "-", CAND)))], [("QC", "a", "r1", "r2", CAND, "timing=yes drc=yes")], "candidate core"),
    }
    for name, (rows, waiting, want) in cases.items():
        got, rs, lanes = run(tmp_path / name.replace(" ", "_"), rows, waiting)
        assert want in got["d"]["mdrc_core"], (name, got["d"]["mdrc_core"])
        assert (want == "MDRC-CORE-MISMATCH") == ("MDRC-CORE-MISMATCH" in got["d"]["mdrc_core"]), name
        assert count(rs) == count(rs0), name                                    # a label, no count change
        assert "mdrc_core" in (lanes / "STAGE1-TALLY.tsv").read_text().splitlines()[1].split("\t")
        assert want in (lanes / "STAGE1-TALLY.tsv").read_text()
        assert "MDRC-CORE (report only, the count is NOT changed)" in (lanes / "STAGE1-SUMMARY.txt").read_text() + (lanes / "PUBLISHED-COUNT.txt").read_text()
        head = lambda l: [ln for ln in (l / "PUBLISHED-COUNT.txt").read_text().splitlines() if ln.startswith("SIGNED OFF") or ln.startswith("ROUTED, stage 1")]
        assert head(lanes) == head(lanes0) and head(lanes)
    assert "MDRC-CORE" not in (lanes0 / "STAGE1-TALLY.tsv").read_text()


def test_a_candidate_core_is_not_a_mismatch_but_another_sha_still_is(tmp_path):
    got, _, _ = run(tmp_path / "a", [row(PAR, exact(("a", "-", CAND)))], [("QC", "a", "r1", "r2", CAND, "x")])
    assert "MISMATCH" not in got["d"]["mdrc_core"] and "candidate core" in got["d"]["mdrc_core"]
    got, _, _ = run(tmp_path / "b", [row(PAR, exact(("a", "-", OLD)))], [("QC", "a", "r1", "r2", CAND, "x")])
    assert "MISMATCH" in got["d"]["mdrc_core"] and "candidate core" not in got["d"]["mdrc_core"]
    got, _, _ = run(tmp_path / "c", [row(PAR, exact(("a", "-", CAND)))], [("QC", "b", "r1", "r2", CAND, "x")])
    assert "MISMATCH" in got["d"]["mdrc_core"]                               # the candidate must be the candidate of THAT core


def test_only_the_latest_decisive_pass_of_a_counted_parent_is_judged(tmp_path):
    got, _, _ = run(tmp_path / "a", [row(PAR, exact(("a", "-", OLD))), row(PAR, exact(("a", "-", CORE)))])
    assert got["d"]["mdrc_core"] == ""                                       # the later PASS names the counted core
    got, _, _ = run(tmp_path / "b", [row(PAR, exact(("a", "-", OLD)), verdict="FAIL")])
    assert got["d"]["mdrc_core"] == ""                                       # a FAIL is another gate's business
    got, _, _ = run(tmp_path / "c", [row("55" * 32, exact(("a", "-", OLD)))])
    assert got["d"]["mdrc_core"] == ""                                       # a row of another database


def test_no_macro_instances_row_is_unknown_with_its_reason(tmp_path):
    got, _, _ = run(tmp_path, [row(PAR, "exact=unknown", detail="no macro instances")])
    assert "MDRC-CORE-UNKNOWN" in got["d"]["mdrc_core"] and "no macro instances" in got["d"]["mdrc_core"]


def test_a_parent_that_is_not_counted_gets_no_label(tmp_path):
    led(tmp_path, [row(PAR, exact(("a", "-", OLD)))])
    rows, _ = T._publish(tmp_path, [T.item("mod_d", src=SRC, routed=False, odb_sha256=PAR), T.item("a", src=SRC, odb_sha256=CORE)])
    assert T.by_unit(rows)["d"]["stage1"] != "yes" and T.by_unit(rows)["d"]["mdrc_core"] == ""


def test_table_labels_only_counted_parents_even_when_called_directly(tmp_path):
    led(tmp_path, [row(PAR, exact(("a", "-", OLD)))])
    mk = lambda st: [dict(die="KV", unit="d", stage1=st, odb_sha256=PAR), dict(die="KV", unit="a", stage1="yes", odb_sha256=CORE)]
    assert "MISMATCH" in M.mdrc_core_table(mk("yes"), tmp_path / "lanes")[("KV", "d")]
    assert M.mdrc_core_table(mk("no"), tmp_path / "lanes") == {}


def test_a_row_that_names_only_a_view_db_judges_that_one(tmp_path):
    led(tmp_path, [row(PAR, "exact=unknown;a=%s:-" % OLD)])
    rows = [dict(die="KV", unit="d", stage1="yes", odb_sha256=PAR), dict(die="KV", unit="a", stage1="yes", odb_sha256=CORE)]
    (x,) = M.mdrc_core_findings(rows, tmp_path / "lanes")
    assert x["cls"] == "MISMATCH" and "view db" in x["note"]


def test_a_wrong_judged_db_is_not_also_reported_as_view_only(tmp_path):
    led(tmp_path, [row(PAR, exact(("a", OLD, OLD)))])
    rows = [dict(die="KV", unit="d", stage1="yes", odb_sha256=PAR), dict(die="KV", unit="a", stage1="yes", odb_sha256=CORE)]
    assert [x["cls"] for x in M.mdrc_core_findings(rows, tmp_path / "lanes")] == ["MISMATCH"]
    led(tmp_path, [row(PAR, exact(("a", OLD, "55" * 32)))])
    assert [x["cls"] for x in M.mdrc_core_findings(rows, tmp_path / "lanes")] == ["MISMATCH"]


def test_a_waived_parent_is_judged_with_basis_waived(tmp_path, monkeypatch):
    waived = row(PAR, exact(("a", "-", OLD)), verdict="WAIVED")
    led(tmp_path, [waived])
    monkeypatch.setattr(G, "waived_rows", lambda *a, **k: [waived])
    rows = [dict(die="KV", unit="d", stage1="yes", odb_sha256=PAR), dict(die="KV", unit="a", stage1="yes", odb_sha256=CORE)]
    (x,) = M.mdrc_core_findings(rows, tmp_path / "lanes")
    assert (x["basis"], x["cls"]) == ("WAIVED", "MISMATCH")
    monkeypatch.setattr(G, "waived_rows", lambda *a, **k: [])
    assert M.mdrc_core_findings(rows, tmp_path / "lanes") == []                 # no PASS and no waiver in force: nothing to compare


def test_the_label_is_not_a_mark_class_and_the_published_numbers_do_not_move(tmp_path):
    """PR-REVIEW #1093: adding mdrc_core to MARK_COLS must turn this red (is_marked changes the clean / proven numbers that count(rs) and the headline do not show)"""
    assert "mdrc_core" not in M.MARK_COLS and "mdrc_core" in M.COLS
    base, rs0, lanes0 = run(tmp_path / "ok", [row(PAR, exact(("a", CORE, CORE)))])
    got, rs1, lanes1 = run(tmp_path / "bad", [row(PAR, exact(("a", "-", OLD)))])
    assert "MISMATCH" in got["d"]["mdrc_core"] and base["d"]["mdrc_core"] == ""
    assert M.is_marked(got["d"]) == M.is_marked(base["d"]) and not M.is_marked(got["d"])
    assert M.mark_classes(got["d"]) == M.mark_classes(base["d"])
    keep = lambda lanes: [ln for ln in (lanes / "PUBLISHED-COUNT.txt").read_text().splitlines() if "MDRC-CORE" not in ln]
    assert keep(lanes1) == keep(lanes0) and keep(lanes1)            # every number of the published count, clean / proven lines included, is the same
    clean = lambda rs: sorted(r["unit"] for r in rs if r.get("stage1") == "yes" and not M.is_marked(r))
    assert clean(rs1) == clean(rs0)


def test_a_core_whose_unit_is_not_counted_is_unknown_not_compared(tmp_path):
    led(tmp_path, [row(PAR, exact(("a", "-", OLD)))])
    rows, _ = T._publish(tmp_path, [T.item("mod_d", src=SRC, odb_sha256=PAR), T.item("a", src=SRC, routed=False, odb_sha256=CORE)])
    d = T.by_unit(rows)["d"]["mdrc_core"]
    assert "MDRC-CORE-UNKNOWN" in d and "MISMATCH" not in d and "no counted unit" in d


def test_the_parser_never_guesses_short_or_late_tokens():
    assert G.core_pairs(row(PAR, "exact=true;a=%s:%s" % (CORE[:-1], CORE))) == []                 # 63 hex
    assert G.core_pairs(row(PAR, "exact=true;a=%s:%s" % (CORE.upper().replace("2", "A"), CORE))) == []   # upper case
    assert G.core_pairs(row(PAR, "exact=true;reason=x;a=%s:%s" % (CORE, CORE))) == []             # after reason= the text is free
    assert G.core_pairs(row(PAR, "exact=true;a=%s:%s;b=%s:-" % (CORE, CORE, OLD))) == [("a", CORE, CORE), ("b", OLD, "")]


def test_the_text_orders_mismatch_before_unknown_before_view_only(tmp_path):
    led(tmp_path, [row(PAR, exact(("zz", "-", OLD), ("a", "-", OLD)))])
    rows = [dict(die="KV", unit="d", stage1="yes", odb_sha256=PAR), dict(die="KV", unit="a", stage1="yes", odb_sha256=CORE)]
    text = M.mdrc_core_table(rows, tmp_path / "lanes")[("KV", "d")]
    assert text.index("MDRC-CORE-MISMATCH") < text.index("MDRC-CORE-UNKNOWN")


def test_only_a_counted_core_unit_is_the_reference(tmp_path):
    led(tmp_path, [row(PAR, exact(("a", "-", OLD)))])
    mk = lambda st: [dict(die="KV", unit="d", stage1="yes", odb_sha256=PAR), dict(die="KV", unit="a", stage1=st, odb_sha256=CORE)]
    assert "MDRC-CORE-MISMATCH" in M.mdrc_core_table(mk("yes"), tmp_path / "lanes")[("KV", "d")]
    t = M.mdrc_core_table(mk("no"), tmp_path / "lanes")[("KV", "d")]
    assert "MDRC-CORE-UNKNOWN" in t and "MISMATCH" not in t                      # a core that is not counted is no reference at all
