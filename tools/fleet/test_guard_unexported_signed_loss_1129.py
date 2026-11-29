"""UNEXPORTED SIGNED LOSS 11-29 (FLEET-OPS-R5 for COORD; found by the PROVENANCE write-failure trace): 8 SIGNED autopilot jobs lost their
autopilot/closed/<die>/<type>__<sha> archive to ot-delete on 11-22 (03:24 UTC) while the archive's signoff.json record was not exported.  One synthetic
closed unit per job id (same shape: kit/signoff/signoff.json verdict SIGNED / LOCAL_PASS_NEEDS_PARENT, base/6_final.odb, AUTOPILOT.json; names only, no
real paths, no real bytes).  Asserts the guard refuses the delete (closed_unit_refusal, signed_unexported_refusal, refuse(), ot-delete) while the record sha is
not in exported_records.txt, also when only the ODB sha is listed (an equivalent ODB in the INDEX does not export THIS record), and allows it once the
record sha is listed."""
import hashlib, importlib.machinery, importlib.util, json, os, sys, time
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as g

_l = importlib.machinery.SourceFileLoader("ot_delete_sigloss", str(Path(__file__).with_name("ot-delete")))
D = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_sigloss", _l))
_l.exec_module(D)

# job id, die, type, src sha of the archive name, verdict the signoff.json carried
CASES = [
    ("012eb2cdb6d4", "s81_head", "hd_spn_wshim_tx", "8569788b03", "SIGNED"),
    ("0191460dfaed", "s81_head", "hd_st_n4", "2dd0d8c9fd", "LOCAL_PASS_NEEDS_PARENT"),
    ("2282f46a1c17", "s81_head", "hd_spn_wshim_tx", "8569788b03", "SIGNED"),
    ("35fa395511d9", "s81_head", "hd_mesh_e", "2dd0d8c9fd", "LOCAL_PASS_NEEDS_PARENT"),
    ("38ac7c6f1e1c", "s81", "slice_station__t42__clcf44e680", "3c913dbdfb", "SIGNED"),
    ("4d7031b5d791", "s81_head", "hd_turn_b", "8569788b03", "SIGNED"),
    ("9d19e99235cb", "s81", "slice_station__t30__cl1653104c", "7073a6b4a5", "SIGNED"),
    ("b5c1eec28c1f", "s81_head", "hd_spn_wshim_tx", "8569788b03", "SIGNED"),
]
IDS = [c[0] for c in CASES]


def closed_unit(tmp, case):
    jid, die, typ, src, verdict = case
    u = tmp / "claude" / "autopilot" / "closed" / die / ("%s__%s" % (typ, src))
    (u / "kit" / "signoff").mkdir(parents=True)
    (u / "base").mkdir()
    odb = ("synthetic final odb of " + jid).encode()
    (u / "base" / "6_final.odb").write_bytes(odb)
    rec = json.dumps({"verdict": verdict, "name": "dp_" + typ, "inputs": {"odb": str(u / "base" / "6_final.odb")}, "job": jid}).encode()
    (u / "kit" / "signoff" / "signoff.json").write_bytes(rec)
    (u / "AUTOPILOT.json").write_text(json.dumps({"id": jid}))
    return u, hashlib.sha256(rec).hexdigest(), hashlib.sha256(odb).hexdigest()


def exported_file(path, shas, age_s=0):
    path.write_text("# built %d\n" % (time.time() - age_s) + "".join(s + "\tINDEX\n" for s in shas))
    return str(path)


@pytest.fixture(autouse=True)
def _isolated_guard_state(tmp_path, monkeypatch):
    monkeypatch.setattr(g, "EXPORTED_LIST", str(tmp_path / "no_exported_list.txt"))
    monkeypatch.setattr(g, "HOLD_LIST", str(tmp_path / "no_hold.txt"))
    monkeypatch.setattr(D, "manifest", lambda t: None)        # never write a real delete manifest from a test


@pytest.mark.parametrize("case", CASES, ids=IDS)
def test_closed_unit_with_unexported_signed_record_is_refused_then_allowed(tmp_path, case):
    u, rec_sha, odb_sha = closed_unit(tmp_path, case)
    assert "not exported" in g.closed_unit_refusal(str(u), exported=set(), hold=set())
    assert "not exported" in g.closed_unit_refusal(str(u.parent), exported=set(), hold=set())      # <die> dir above the unit
    assert "not exported" in g.signed_unexported_refusal(str(u), exported=set())
    # the ODB sha in the INDEX (an equivalent / re-signed export) does NOT export this signoff.json record
    assert "not exported" in g.closed_unit_refusal(str(u), exported={odb_sha}, hold=set())
    assert "not exported" in g.signed_unexported_refusal(str(u), exported={odb_sha})
    assert g.closed_unit_refusal(str(u), exported={rec_sha}, hold=set()) is None
    assert g.signed_unexported_refusal(str(u), exported={rec_sha}) is None


@pytest.mark.parametrize("case", CASES, ids=IDS)
def test_refuse_and_ot_delete_keep_the_closed_unit_until_its_record_sha_is_in_exported_records(tmp_path, monkeypatch, case, capsys):
    u, rec_sha, _ = closed_unit(tmp_path, case)
    kw = dict(protected=set(), ptext="", current={}, allow=set())
    # no list at all: fail closed
    assert "exported_records.txt missing or stale" in g.refuse(str(u), **kw)
    # stale list: fail closed
    monkeypatch.setattr(g, "EXPORTED_LIST", exported_file(tmp_path / "stale.txt", [rec_sha], age_s=100 * 3600))
    assert "exported_records.txt missing or stale" in g.refuse(str(u), **kw)
    # fresh list without the sha: refused, and ot-delete skips (nothing removed)
    monkeypatch.setattr(g, "EXPORTED_LIST", exported_file(tmp_path / "fresh_other.txt", ["0" * 64]))
    assert "signed record not exported" in g.refuse(str(u), **kw)
    gone = []
    assert D.main([str(u)], guard=g, rmtree=gone.append, root_ok=lambda t: False) == 0
    assert gone == [] and u.exists() and "SKIP %s: signed record not exported" % u in capsys.readouterr().out
    # the sha is in exported_records.txt: the guard lets it go
    monkeypatch.setattr(g, "EXPORTED_LIST", exported_file(tmp_path / "fresh_has.txt", [rec_sha]))
    assert g.closed_unit_refusal(str(u)) is None
    assert g.signed_unexported_refusal(str(u)) is None
    why = g.refuse(str(u), **kw)
    assert not why or "not exported" not in why
    if not why:
        assert D.main([str(u)], guard=g, rmtree=gone.append, root_ok=lambda t: False) == 0
        assert gone == [str(u)]


@pytest.mark.parametrize("case", CASES, ids=IDS)
def test_hold_ids_keep_an_exported_closed_unit(tmp_path, case):
    u, rec_sha, _ = closed_unit(tmp_path, case)
    assert "hold" in g.closed_unit_refusal(str(u), exported={rec_sha}, hold={case[0]})                 # autopilot id (AUTOPILOT.json)
    assert "hold" in g.closed_unit_refusal(str(u), exported={rec_sha}, hold={u.name})                  # unit dir name


@pytest.mark.parametrize("case", CASES, ids=IDS)
def test_kit_attempt_dir_of_the_job_is_refused_until_exported(tmp_path, case):
    """the job's own kit (the other copy): kw43 attempt dir with gen/<type>/signoff/signoff.json and its 6_final.odb"""
    jid, die, typ, src, verdict = case
    a = tmp_path / "claude" / "kw43-wave-1109n" / "runs" / die / "kit-wave" / die / "ev" / "items" / typ / "attempt_3"
    so = a / "gen" / typ / "signoff" / "signoff.json"
    so.parent.mkdir(parents=True)
    raw = json.dumps({"verdict": verdict, "job": jid}).encode()
    so.write_bytes(raw)
    (a / "gen" / typ / "run" / "results" / "asap7" / ("dp_" + typ) / "base").mkdir(parents=True)
    (a / "gen" / typ / "run" / "results" / "asap7" / ("dp_" + typ) / "base" / "6_final.odb").write_bytes(b"odb " + jid.encode())
    assert "not exported" in g.signed_unexported_refusal(str(a), exported=set())
    assert g.signed_unexported_refusal(str(a), exported={hashlib.sha256(raw).hexdigest()}) is None
