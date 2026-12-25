"""PIN-GAP in the counter (COUNT-AUDIT / COORD 12-24): on HEAD and QC a unit is DRC proven only with a pin-gap scan of exactly the counted database and 0
pairs; S81 and KV are reported only; without a usable ledger nothing is published."""
import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

import count_inputs
import hub_coord
import stage1_tally as S
import tally_marks as M
from test_stage1_tally import CACHE, by_unit, item, seed_required_ledgers

A, B, C, D = "a1" * 32, "b2" * 32, "c3" * 32, "cbc1bc130d33fe598efdb3ac751387af194787c8220745bc376be37de79eaeb3"      # D: sle_fe_v1__cl1cbb7497, 2 real pairs
HEAD = "\t".join(M.PIN_GAP_COLUMNS) + "\n"


def line(unit, sha, pairs, rule="rules_wide", scan="1" * 64, tool=M.PIN_GAP_TOOLS[0], at="2026-12-24T01:00:00Z", f="work/x.out"):
    return "\t".join([unit, sha, str(pairs), "13" if pairs not in (0, "0") else "-", rule, f, scan, tool, at]) + "\n"


def ledger(lanes, text):
    p = lanes / M.PIN_GAP_FILE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def sweep(lanes, *shas):
    d = lanes / "evidence" / "SIGNED-DRC-SWEEP2"
    d.mkdir(parents=True, exist_ok=True)
    (d / "results.tsv").write_text("".join("u\t%s\tOK\t0\t5\n" % s for s in shas))


@pytest.fixture(autouse=True)
def _clean():
    yield
    for x in (M._PIN, M._SWEEP, M._CAVEAT, M._CONFLICTS):
        x.clear()
    del M._PIN_SKIPPED[:]


def row(die, unit, sha, **kw):
    return dict(dict(die=die, unit=unit, odb_sha256=sha, stage1="yes", signed="yes", die_obligation="", drc_router="0.0"), **kw)


def state(tmp_path, text, r):
    ledger(tmp_path, text)
    sweep(tmp_path, A, B, C, D)
    M.set_sweep(tmp_path)
    return M.drc_state(r)


@pytest.mark.parametrize("die", ["HEAD", "QC"])
def test_condition_on_head_and_qc(tmp_path, die):
    text = HEAD + line("sle_fe_v1__cl1cbb7497", D, 2) + line("ok", A, 0)
    assert state(tmp_path, text, row(die, "u", D)) == "fail"                         # sweep real 0, 2 pin pairs
    assert state(tmp_path, text, row(die, "u", A)) == "proven"
    assert state(tmp_path, HEAD + line("sle_fe_v1__cl1cbb7497", D, 2), row(die, "u", A)) == "unknown"          # row deleted
    assert state(tmp_path, text, row(die, "u", "")) == "unknown"


@pytest.mark.parametrize("die", ["S81", "KV"])
def test_s81_and_kv_are_reported_only(tmp_path, die):
    text = HEAD + line("x", D, 2)
    assert state(tmp_path, text, row(die, "u", D)) == "proven" and state(tmp_path, text, row(die, "u", A)) == "proven"


def test_a_clean_scan_lifts_nothing(tmp_path):
    text = HEAD + line("x", A, 0) + line("y", "e" * 64, 0)
    assert state(tmp_path, text, row("QC", "u", A, die_obligation="DRC FAIL: 3")) == "fail"
    assert state(tmp_path, text, row("QC", "u", B, die_obligation="DRC FAIL: 3")) == "fail"          # and an open scan does not soften a fail
    assert state(tmp_path, text, row("QC", "u", "e" * 64)) == "unknown"                  # never swept
    assert state(tmp_path, text, row("QC", "u", A, trim_spacing="x")) == "unknown"


def test_two_rows_worse_wins_in_both_orders_and_is_named(tmp_path, capsys):
    for text in (line("x", A, 0) + line("x", A, 3), line("x", A, 3) + line("x", A, 0)):
        assert state(tmp_path, HEAD + text + line("y", B, 0), row("HEAD", "u", A)) == "fail"
        assert "two rows of x %s disagree" % A[:12] in capsys.readouterr().err
    assert state(tmp_path, HEAD + line("x", A, 0) * 2 + line("y", B, 0), row("HEAD", "u", A)) == "proven"
    assert "disagree" not in capsys.readouterr().err


@pytest.mark.parametrize("bad,why", [
    (line("x", A[:12], 0), "not 64"), (line("x", A.upper(), 0), "not 64"), (line("x", A, "-1"), "not a count"), (line("x", A, ""), "not a count"),
    (line("x", A, "\u0663"), "not a count"), (line("x", A, 0, rule="rules_narrow"), "is not rules_wide"), (line("x", A, 0, scan="-"), "scan_sha256"),
    (line("x", A, 0, tool="abc"), "tool_sha256"),
    (line("x", A, 0, tool="4a724e43" + "0" * 56), "tool 4a724e430000 is not one of"), (line("x", A, 0, at=" "), "blank"), (line("x", A, 0, f=""), "blank"), (line(" ", A, 0), "blank"),
    ("x\t%s\t0\n" % A, "3 columns"), (line("x", A, 0).rstrip("\n") + "\textra\n", "10 columns")])
def test_malformed_row_is_no_row_and_is_named(tmp_path, capsys, bad, why):
    assert state(tmp_path, HEAD + bad + line("y", B, 0), row("QC", "u", A)) == "unknown"
    err = capsys.readouterr().err
    assert "SKIPPED ROW" in err and why in err
    M.set_sweep(tmp_path)                                                              # a second read names it once, not twice
    assert M.drc_state(row("QC", "v", B)) == "proven" and "SKIPPED ledger rows 1" in M.pin_gap_line([])


def test_last_row_without_newline_is_not_read(tmp_path):
    assert state(tmp_path, HEAD + line("y", B, 0) + line("x", A, 0).rstrip("\n"), row("QC", "u", A)) == "unknown"
    assert "cut mid-write" in M._PIN_SKIPPED[0][2]


UNUSABLE = [None, "", "# only a comment\n", HEAD, line("x", A, 0), HEAD.replace("pairs", "n") + line("x", A, 0), HEAD + line("x", "zz", 0)]


@pytest.mark.parametrize("text", UNUSABLE)
def test_unusable_ledger_proves_nothing(tmp_path, text):
    sweep(tmp_path, A)
    if text is not None:
        ledger(tmp_path, text)
    M._PIN[A] = 0                                                                      # of an earlier read: must not survive
    with pytest.raises(M.PinGapError):
        M.pin_gap_rows(tmp_path)
    M.set_sweep(tmp_path)
    assert M.drc_state(row("QC", "u", A)) == "unknown" and M.drc_state(row("KV", "u", A)) == "proven"


def test_line(tmp_path):
    ledger(tmp_path, HEAD + line("a", A, 0) + line("d", D, 2))
    sweep(tmp_path, A, B, C, D)
    M.set_sweep(tmp_path)
    rows = [row("HEAD", "ok", A), row("QC", "gap", D), row("QC", "open", B), row("QC", "no", "f" * 64), row("QC", "uns", B, signed="no"), row("S81", "s1", C),
            row("S81", "s2", D), row("KV", "k", A)]
    assert M.pin_gap_line(rows) == ("PIN-GAP: scanned 2 of 3 proven candidates, withheld: QC gap (2 pin pairs), QC open (pin scan open)"
                                    "; S81 report only: pin scan open 1 of 2 signed, with pin pairs 1 (s2); KV report only: pin scan open 0 of 1 signed, with pin pairs 0\n")
    assert M.pin_gap_line(rows[:1]).startswith("PIN-GAP: scanned 1 of 1 proven candidates, withheld: none; ")


def publish(tmp_path, text):
    """the whole publish path with one signed QC unit whose sweep is clean -> (rows, lanes)"""
    lanes = seed_required_ledgers(tmp_path)
    sweep(lanes, D)
    ledger(lanes, text or "")
    if text is None:
        (lanes / M.PIN_GAP_FILE).unlink()
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps({"plans": {"p": dict(CACHE["plans"]["p"], die="qwen_compute", signed_types={"d": ["x"], "a": [], "c": []})}}))
    rows = S.write([item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json", die="qwen_compute", odb_sha256=D, drc_router="0.0")], cache, tmp_path, "2026-12-24 09:05")
    return by_unit(rows)["d"], lanes


@pytest.mark.parametrize("pairs,st,held", [(2, "fail", "QC d (2 pin pairs)"), (0, "proven", "none"), (None, "unknown", "QC d (pin scan open)")])
def test_full_publish_path(tmp_path, pairs, st, held):
    r, lanes = publish(tmp_path, HEAD + line("other", B, 0) + ("" if pairs is None else line("d", D, pairs)))
    assert (r["die"], r["stage1"], r["signed"]) == ("QC", "yes", "yes")                  # routed and signed never change
    assert M.drc_state(r) == st
    txt = (lanes / "PUBLISHED-COUNT.txt").read_text()
    n = int(st == "proven")
    assert "PIN-GAP: scanned %d of 1 proven candidates, withheld: %s;" % (int(pairs is not None), held) in txt
    assert "timing + DRC proven: %d of " % n in txt
    assert (lanes / S.DRC_SERIES).read_text().splitlines()[1] == "2026-12-24 09:05\t0\t%d\t%d" % (n, n)


@pytest.mark.parametrize("text", UNUSABLE)
def test_publish_refuses_without_a_usable_ledger_and_writes_nothing(tmp_path, text):
    lanes = tmp_path / "lanes"
    with pytest.raises(hub_coord.CoordError) as e:
        publish(tmp_path, text)
    assert "PIN-GAP" in str(e.value)
    assert M.PIN_GAP_FILE in S.PUBLISH_INPUTS and M.PIN_GAP_FILE in hub_coord.REQUIRED_LEDGERS and "lanes/" + M.PIN_GAP_FILE in count_inputs.INPUTS
    assert not (lanes / "PUBLISHED-COUNT.txt").exists() and not (lanes / "STAGE1-TALLY.tsv").exists() and not (lanes / S.DRC_SERIES).exists()


def test_the_repo_rules_file_is_accepted_and_asks_72_nm_tip_to_tip(tmp_path):
    """HEAD-DRC-FIX's control.  The sha check is meant to go red when pin_gap_rules.py changes: look at the verdict of the new file, then list its sha"""
    f = Path(__file__).resolve().parents[1] / "die_plan" / "pin_gap_rules.py"
    assert hashlib.sha256(f.read_bytes()).hexdigest() in M.PIN_GAP_TOOLS
    spec = importlib.util.spec_from_file_location("pgr", f)
    R = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(R)
    a = (0, 0, 80, 400)
    assert R.pair_gap_wide_nm(a, (0, 448, 80, 800), "M7") == (48, "gap-in-y", 72)
    assert R.pair_gap_wide_nm(a, (0, 472, 80, 800), "M7") == (72, "gap-in-y", 72)
    for tool in M.PIN_GAP_TOOLS:
        assert state(tmp_path, HEAD + line("x", A, 0, tool=tool), row("QC", "u", A)) == "proven"


def test_a_scan_that_read_no_pin_box_is_no_scan(tmp_path, capsys):
    """the optional 10th column: with it in the header every row needs a count above 0; without it the 9-column rows read as before"""
    h10 = HEAD.rstrip("\n") + "\tpin_boxes\n"
    ten = lambda u, s, n, b: line(u, s, n).rstrip("\n") + "\t%s\n" % b
    ok = ten("y", B, 0, 5120)
    assert state(tmp_path, h10 + ten("x", A, 0, 1) + ok, row("QC", "u", A)) == "proven"
    for b in ("0", "", "-", "-3"):
        assert state(tmp_path, h10 + ten("x", A, 0, b) + ok, row("QC", "u", A)) == "unknown", b
        assert "the scan read no pin box" in capsys.readouterr().err
    assert state(tmp_path, h10 + line("x", A, 0) + ok, row("QC", "u", A)) == "unknown"            # 9 columns under the 10-column header
    assert state(tmp_path, HEAD + ten("x", A, 0, 7) + line("y", B, 0), row("QC", "u", A)) == "unknown"
    ledger(tmp_path, h10.replace("pin_boxes", "boxes") + ok)
    with pytest.raises(M.PinGapError):
        M.pin_gap_rows(tmp_path)


def test_a_refused_publish_keeps_the_numbers_and_posts_one_alarm(tmp_path, monkeypatch):
    r, lanes = publish(tmp_path, HEAD + line("d", D, 0))
    before = {f: (lanes / f).read_bytes() for f in ("PUBLISHED-COUNT.txt", "STAGE1-TALLY.tsv", S.DRC_SERIES, "STAGE1-SUMMARY.txt")}
    tiers = tmp_path / "t.tsv"
    tiers.write_text("die\telement\n")
    monkeypatch.setattr(hub_coord, "resolve", lambda c: tmp_path)
    run = lambda: S.main(["--tiers", str(tiers), "--cache", str(tmp_path / "c.json"), "--coord", str(tmp_path)])
    post = lanes / "posts" / "COUNT-ALARM.md"
    for text in ("", None, HEAD):
        n = len(post.read_text().splitlines()) if post.exists() else 0
        if text is None:
            (lanes / M.PIN_GAP_FILE).unlink()
        else:
            ledger(lanes, text)
        for _ in range(2):                                                             # the second run of the same refusal adds no line
            with pytest.raises(hub_coord.CoordError):
                run()
        got = post.read_text().splitlines()
        assert len(got) == n + 1 and "COUNT NOT PUBLISHED, the last published numbers stay" in got[-1] and "PIN-GAP" in got[-1]
    assert before == {f: (lanes / f).read_bytes() for f in before}
    post.unlink(); post.parent.rmdir(); post.parent.write_text("a file")                # not writable: the refusal still comes out
    with pytest.raises(hub_coord.CoordError):
        run()
