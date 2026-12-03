"""SIGNOFF-INTEG 12-03 hole B: a ledger PASS counts only if it judged exactly the databases the bound views were cut from;
non-exact PASS rows become pending (appended NONEXACT rows, nothing rewritten); FAIL rows stand."""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "fleet", HERE.parent / "die_plan"):
    sys.path.insert(0, str(p))
import merged_drc_gate as G  # noqa: E402
import merged_drc_queue as Q  # noqa: E402

NEW = "2026-12-01T00:00:00+00:00"
NEED, JUDGED = "b" * 64, "a" * 64


def unit(odb, element="col"):
    sig = {"generated": NEW, "corners": {c: {"macro_libs": ["/k/macros/ot_core_%s.lib" % c],
                                             "clock_endpoint_coverage": {"models": [{"master": "ot_core", "liberty_sha256": h * 64}]}}
                                         for c, h in (("tt", "1"), ("ff", "5"))}}
    return dict(die="s81", element=element, odb_sha=odb, record="rec" + odb, where="h:/x/" + odb, signoff=sig, dir="/nonexistent")


def row(odb, verdict, date="2026-12-01", mark=None):
    return [odb, "rec" + odb, "h:/x/" + odb, "s81", "col", verdict, "", date, "tool"] + ([mark] if mark else [])


def ledger(tmp_path, rows):
    p = tmp_path / "MERGED-DRC.tsv"
    p.write_text("".join("\t".join(r) + "\n" for r in rows))
    return p


def registry(masters, units):
    return [dict(master="ot_core", dir="physical/v", lef_sha256="2" * 64, geom="g", lib_sha256={"tt": "1" * 64, "ff": "5" * 64}, odb={NEED: ["odb.sha"]})]


def test_e_old_pass_of_a_non_exact_run_becomes_pending_and_fail_is_untouched(tmp_path, monkeypatch):
    units = [unit("c1" * 32), unit("f1" * 32), unit("e1" * 32)]
    old = [row("c1" * 32, "PASS"), row("f1" * 32, "FAIL"), row("e1" * 32, "PASS")]
    runs = [dict(name="s81__col__" + o[:8], verdict="PASS", static={"ot_core": dict(core="ot_core__" + j[:8], judged_odb_sha256=j)},
                 geom={"ot_core": "g"}, parent_odb_sha256=o, tool="tool", date="2026-12-01")
            for o, j in (("c1" * 32, JUDGED), ("e1" * 32, NEED))]
    monkeypatch.setattr(Q, "view_registry", registry)
    monkeypatch.setattr(Q, "judged_runs", lambda loc: runs)
    found = Q.audit(units, old, ["h:/r"])
    assert {x["row"][0][:2]: x["cls"] for x in found} == {"c1": "NONEXACT", "e1": "EXACT"}          # a FAIL is not audited
    added = [ln.split("\t") for ln in Q.nonexact_rows(found, "2026-12-04")]
    assert [r[0][:2] for r in added] == ["c1"] and added[0][5] == "NONEXACT" and NEED[:16] in added[0][6]
    done = G.load_passed(ledger(tmp_path, old + added))
    assert "c1" * 32 not in done and "recc1" + "c1" * 31 not in done and "e1" * 32 in done
    assert G.latest_verdicts(old + added)["f1" * 32][5] == "FAIL"
    monkeypatch.setattr(Q, "retry_ready", Q.retry_ready)
    assert [u["odb_sha"][:2] for u in Q.pending(units, old + added)] == ["c1"]


def test_voided_pass_does_not_revive_nor_hide_a_fail(tmp_path):
    rows = [row("a1", "FAIL"), row("a1", "PASS"), row("a1", "NONEXACT")]
    assert G.latest_verdicts(rows)["a1"][5] == "FAIL"
    assert G.superseded_holds(ledger(tmp_path, rows)) == set()
    assert "a1" in G.load_passed(ledger(tmp_path, rows + [row("a1", "PASS", mark="exact:ot_core=" + NEED)]))


def test_new_pass_rows_need_the_exact_mark(tmp_path):
    assert "a1" not in G.load_passed(ledger(tmp_path, [row("a1", "PASS", date=G.EXACT_SINCE)]))
    assert "a1" not in G.load_passed(ledger(tmp_path, [row("a1", "PASS", mark="nonexact:ot_core")]))
    assert "a1" in G.load_passed(ledger(tmp_path, [row("a1", "PASS", date=G.EXACT_SINCE, mark="exact:ot_core=" + NEED)]))
    assert "a1" in G.load_passed(ledger(tmp_path, [row("a1", "PASS")]))                 # legacy rows wait for the audit


def test_published_row_carries_the_exact_mark():
    u = unit("c1" * 32)
    good = {"verdict": "PASS", "static": {"ot_core": dict(exact=True, core_odb_sha256=NEED, view_src_odb_sha256=NEED)}}
    assert Q.row_of(u, good, "d")[9] == "exact:ot_core=" + NEED
    assert Q.row_of(u, {"verdict": "PASS", "static": {"ot_core": dict(core="ot_core__aaaaaaaa")}}, "d")[9] == "nonexact:ot_core"
    assert Q.row_of(u, {"verdict": "NA"}, "d")[9] == "exact:"


def test_only_the_databases_the_view_names_are_offered(tmp_path, monkeypatch):
    for data in (b"A", b"B"):
        d = tmp_path / "store" / ("ot_core__" + hashlib.sha256(data).hexdigest()[:8])
        d.mkdir(parents=True)
        (d / "6_final.odb").write_bytes(data)
    monkeypatch.setattr(Q, "STATE", tmp_path / "state")
    want = hashlib.sha256(b"B").hexdigest()
    assert list(Q.core_offer({"ot_core": [want]}, [], store=tmp_path / "store")) == ["ot_core__" + want]
    assert Q.core_offer({"ot_core": ["9" * 64]}, [], store=tmp_path / "store") == {}


def test_view_registry_tool_ships_with_the_runner():
    assert "die_plan/view_sources.py" in Q.tool_files()


def test_an_explicit_recheck_selects_records_with_a_verdict():
    units = [unit("f1" * 32), unit("f1" * 32), unit("c1" * 32)]
    assert [u["odb_sha"][:2] for u in Q.named(units, ["f1" * 4])] == ["f1"]
    assert Q.named(units, ["f1"]) == []


import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _block_mode(monkeypatch):
    """these tests state the strict rules (stage 2); the stage-1 default is die_plan/test_merged_stage1_switch.py"""
    monkeypatch.setenv("OT_MDRC_UNIDENTIFIED", "block")
