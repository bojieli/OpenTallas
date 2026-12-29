"""REFUSED-DBS: a counting die kit stops on a listed database, whatever the type is called; a successor database passes."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as DT
import refused_dbs as R

S81 = R.load(R.HERE / "refused_dbs_s81.json")
TYPES = [e["type"] for e in S81["entries"]]
NEW = "ab" * 32


def built(**over):
    return dict({t: NEW for t in TYPES}, **over)


def test_seven_entries_with_reason():
    assert len(S81["entries"]) == 7 and len({e["db_sha256"] for e in S81["entries"]}) == 7


@pytest.mark.parametrize("e", S81["entries"], ids=lambda e: e["type"])
def test_old_db_red_other_db_of_the_type_green(e):
    with pytest.raises(SystemExit):
        R.gate(TYPES, built(**{e["type"]: e["db_sha256"]}))
    assert R.gate(TYPES, built())["status"] == "PASS"


def test_listed_db_under_another_type_name_is_refused():
    sha = S81["entries"][0]["db_sha256"]
    assert R.check(S81, TYPES + ["renamed"], built(renamed=sha))


@pytest.mark.parametrize("sha", [None, "", "2181cf1b5bc1"])
def test_unknown_sha_of_a_listed_type_stops(sha):
    b = built()
    if sha is None:
        del b[TYPES[2]]
    else:
        b[TYPES[2]] = sha
    with pytest.raises(SystemExit):
        R.gate(TYPES, b)


def test_trial_warns_and_continues(capsys):
    rec = R.gate(TYPES, {}, do_not_count=True)
    assert rec["status"] == "FAIL" and len(rec["refused"]) == 7 and "WARNING" in capsys.readouterr().out


def test_plan_without_a_listed_type_is_not_touched():
    assert R.gate(["kv3_a"], {})["status"] == "NOT-APPLICABLE"


def test_prefix_in_the_list_file_is_refused(tmp_path):
    f = tmp_path / "refused_dbs_x.json"
    f.write_text(json.dumps({"schema": R.SCHEMA, "entries": [{"type": "a", "reason": "r", "db_sha256": "03399c61820c"}]}))
    with pytest.raises(SystemExit):
        R.load(f)


def test_write_kit_runs_the_gate(monkeypatch, tmp_path):
    """the changed lines of write_kit themselves: the kit's own databases and the trial switch reach the gate, before any tree work"""
    tn, sha = TYPES[0], S81["entries"][0]["db_sha256"]
    monkeypatch.setattr(DT.S, "load", lambda p: {})
    monkeypatch.setattr(DT.S, "Plan", lambda raw, p: SimpleNamespace(types={tn: {}}))
    lef = tmp_path / "v.lef"
    lef.write_text(f"# x unit {tn} db_sha256 {sha} y\n")
    monkeypatch.setattr(DT, "closed_view_candidates", lambda P, v: ({tn: str(lef)}, {}))
    for f in ("check_tap_stub_cuts_types", "require_taps_on_pins", "install_counted_views", "provisional_reach"):
        monkeypatch.setattr(DT, f, lambda *a, **k: None)
    monkeypatch.setattr(DT, "ensure_view_taps", lambda *a, **k: (None, None))
    monkeypatch.setattr(DT, "infra_default", lambda P, n, a, b: (a, b))
    monkeypatch.setitem(sys.modules, "plan_inputs", SimpleNamespace(check=lambda P: None))

    class Past(Exception):
        pass

    def past(*a, **k):
        raise Past
    monkeypatch.setattr(DT, "kvhalo_gate", past)
    with pytest.raises(SystemExit, match="refused-dbs"):
        DT.write_kit("p.json", tmp_path)
    monkeypatch.setattr(DT, "DO_NOT_COUNT_TRIAL", True)
    with pytest.raises(Past):
        DT.write_kit("p.json", tmp_path)


@pytest.mark.parametrize("args,trial", [([], False), (["--do-not-count"], True)])
def test_command_line_switch_reaches_the_gate(monkeypatch, tmp_path, args, trial):
    seen = []

    def stop(*a, **k):
        seen.append(DT.DO_NOT_COUNT_TRIAL)
        raise SystemExit("seen")
    monkeypatch.setattr(DT, "DO_NOT_COUNT_TRIAL", not trial)
    monkeypatch.setattr(DT, "row_sites_default", stop)            # first call after the switches are read
    with pytest.raises(SystemExit, match="seen"):
        DT.main(["kit", str(tmp_path / "p.json"), "--out", str(tmp_path / "k")] + args)
    assert seen == [trial]
