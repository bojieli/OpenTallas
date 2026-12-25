"""COORD 12-24: a bad row of lanes/evidence/DRC-TRUTH-RESULTS.tsv is SKIPPED and named; it never improves a unit and never stops the tally."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hub_coord
import stage1_tally as S
import tally_marks as M
from test_stage1_tally import CACHE, item, seed_required_ledgers

D1, D2, TOOL = "1" * 64, "2" * 64, "9" * 64


def _result(sha, real, markers=None):
    markers = real if markers is None else markers
    return dict(schema=M.DRC_TRUTH_SCHEMA, odb_sha256=sha, tool_sha256=TOOL, report_markers=markers, class_a=markers - real, class_b=0, class_c=0, class_d=0,
                class_e=0, class_l=0, real_candidates=real, eol_m4_m7_confirmed=0, eol_m4_m7_unjudged=0,
                load_box=dict(passes=[dict(markers=markers, **(dict(origin=[0, 0], step=[570, 570], shape_layers=2, shapes=9) if markers == 0 else {}))], real_before=markers, dismissed=markers - real, undecided_kept_real=0, real_after=real))


def truth_row(lanes, sha, unit, real, markers=None, lb="1", write_json=True, name=None):
    ev = Path(lanes) / "evidence"
    (ev / "DRC-TRUTH").mkdir(parents=True, exist_ok=True)
    markers = real if markers is None else markers
    rel = "DRC-TRUTH/%s.json" % (name or sha[:12])
    raw = json.dumps(_result(sha, real, markers)).encode()
    if write_json:
        (ev / rel).write_bytes(raw)
    return "\t".join((sha, unit, str(markers), str(real), str(markers), rel, hashlib.sha256(raw).hexdigest(), TOOL, lb, "t")) + "\n"


def put_truth(lanes, *rows):
    p = Path(lanes) / M.DRC_TRUTH_FILE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\t".join(M.DRC_TRUTH_COLUMNS) + "\n" + "".join(rows))


def _publish(tmp_path, tag, *rows, inputs=None):
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    put_truth(lanes, *[r(lanes) if callable(r) else r for r in rows])
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    inputs = inputs if inputs is not None else [item("b", record="a" * 64, odb_sha256=D1, routed_drc_evidence=True)]
    assert S.write(inputs, cache, tmp_path, tag)
    pc = (lanes / "PUBLISHED-COUNT.txt").read_text()
    return pc, next(l for l in pc.splitlines() if l.startswith("HEADLINE"))


# the four invalid classes the hub saw on 12-24, each as a callable building the bad row inside lanes
def _foreign_db(lanes):        # (1) a database that is not the unit's counted db
    return truth_row(lanes, D2, "b", 0)


def _load_box_0(lanes):        # (2)
    return truth_row(lanes, D1, "b", 0, lb="0")


def _missing_json(lanes):      # (3)
    return truth_row(lanes, D1, "b", 0, write_json=False)


def _short_row(lanes):         # (4) only 7 fields
    return "\t".join((D1, "b", "0", "0", "0", "DRC-TRUTH/x.json", "f" * 64)) + "\n"


BAD = {"foreign_db": (_foreign_db, "not a counted database"), "load_box_0": (_load_box_0, "load-box result (1)"),
       "missing_json": (_missing_json, "not a regular file"), "short_row": (_short_row, "columns, expected 10")}


@pytest.mark.parametrize("cls", sorted(BAD))
def test_a_bad_row_is_skipped_named_first_and_the_headline_is_the_one_without_it(tmp_path, cls):
    make, why = BAD[cls]
    base_pc, base_head = _publish(tmp_path / "base", "t1")
    assert "SKIPPED" not in base_pc
    pc, head = _publish(tmp_path / "bad", "t1", make)
    assert head == base_head                                          # headline equals the headline without that row
    assert pc.splitlines()[0].startswith("DRC-TRUTH-RESULTS SKIPPED 1 row(s)")    # named in the FIRST lines
    line2 = pc.splitlines()[1]
    assert "SKIPPED ROW" in line2 and why in line2
    assert (D2[:12] if cls == "foreign_db" else D1[:12]) in line2                  # sha12 named
    assert (" b " in line2) or cls == "short_row"                                  # unit named (a 7-field row has it too, but a cut row may not)


@pytest.mark.parametrize("cls", sorted(BAD))
def test_main_exits_0_logs_the_skipped_row_and_publishes(tmp_path, monkeypatch, capsys, cls):
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    put_truth(lanes, BAD[cls][0](lanes))
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    tiers = tmp_path / "tiers.tsv"
    tiers.write_text("die\telement\n")
    monkeypatch.setenv(hub_coord.NONHUB_ENV, "1")
    assert S.main(["--tiers", str(tiers), "--coord", str(tmp_path), "--cache", str(cache)]) == 0
    out = capsys.readouterr()
    assert "SKIPPED ROW" in out.err and BAD[cls][1] in out.err
    assert (lanes / "PUBLISHED-COUNT.txt").read_text().startswith("DRC-TRUTH-RESULTS SKIPPED 1 row(s)")


def _rows_with_router():
    return [dict(die="KV", unit="b", stage1="yes", signed="yes", odb_sha256=D1, die_obligation="")]


@pytest.fixture
def router_bound(monkeypatch):
    monkeypatch.setattr(M, "router_bound", lambda r: True)


def test_a_valid_row_still_counts_and_proves(tmp_path, router_bound):
    lanes = tmp_path / "lanes"
    put_truth(lanes, truth_row(lanes, D1, "b", 0))
    M.set_sweep(lanes, _rows_with_router())
    assert not M._TRUTH_SKIPPED
    assert M._SWEEP[D1] == 0 and M.drc_state(_rows_with_router()[0]) == "proven"
    assert M.skipped_lines() == ""


@pytest.mark.parametrize("cls", sorted(BAD))
def test_a_skipped_row_gives_no_credit(tmp_path, router_bound, cls):
    lanes = tmp_path / "lanes"
    put_truth(lanes, BAD[cls][0](lanes))
    M.set_sweep(lanes, _rows_with_router())
    assert len(M._TRUTH_SKIPPED) == 1 and D1 not in M._SWEEP and D1 not in M._TRUTH
    assert M.drc_state(_rows_with_router()[0]) == "unknown"          # not proven through the skipped row


@pytest.mark.parametrize("cls", sorted(BAD))
def test_a_malformed_row_never_turns_a_previously_proven_unit_or_a_fail_into_anything_else(tmp_path, router_bound, cls):
    lanes = tmp_path / "lanes"
    sw = lanes / "evidence" / "S81-DRC-SWEEP-RESULTS.tsv"
    sw.parent.mkdir(parents=True)
    sw.write_text("x\t%s\tOK\t3\n" % D1)                              # judged sweep: 3 real markers on D1
    put_truth(lanes, BAD[cls][0](lanes))
    M.set_sweep(lanes, _rows_with_router())
    assert M._SWEEP[D1] == 3 and M.drc_state(_rows_with_router()[0]) == "fail"      # a skipped row claiming 0 does not lift the fail


def test_a_good_row_next_to_a_bad_row_still_counts(tmp_path, router_bound):
    lanes = tmp_path / "lanes"
    put_truth(lanes, _load_box_0(lanes), truth_row(lanes, D1, "b", 0, name="ok"))
    M.set_sweep(lanes, _rows_with_router())
    assert M._SWEEP[D1] == 0 and len(M._TRUTH_SKIPPED) == 1


def test_a_wrong_header_still_stops_the_tally(tmp_path):
    lanes = tmp_path / "lanes"
    p = lanes / M.DRC_TRUTH_FILE
    p.parent.mkdir(parents=True)
    p.write_text("a\tb\n")
    with pytest.raises(M.DrcTruthError):
        M.drc_truth_rows(lanes)


def test_a_last_row_cut_mid_write_is_skipped(tmp_path):
    lanes = tmp_path / "lanes"
    put_truth(lanes, truth_row(lanes, D1, "b", 0))
    p = lanes / M.DRC_TRUTH_FILE
    p.write_text(p.read_text().rstrip("\n"))
    assert M.drc_truth_rows(lanes) == [] and "cut mid-write" in M._TRUTH_SKIPPED[0][2]
