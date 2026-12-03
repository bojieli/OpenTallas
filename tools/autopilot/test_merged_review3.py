"""SIGNOFF-INTEG 12-03 third review follow-ups."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "fleet", HERE.parent / "die_plan"):
    sys.path.insert(0, str(p))
import merged_drc_queue as Q  # noqa: E402
import view_sources as VS  # noqa: E402

A, B = "a" * 64, "b" * 64
LIBS = dict(tt="1" * 64, ff="5" * 64)
LEF = "MACRO m\n SIZE 1 BY 1 ;\nEND m\n"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def test_a_a_lefgeom_file_that_is_not_an_object_is_ignored():
    for data in (b"[1, 2]", b'"x"', b"3", b"null", b'{"schema": "opentallas.lef_geometry.v1", "master": "m", "lefs": [1]}'):
        assert VS.geometry_entries("p", data, {"m"}) == []


def entry(name, odb, record, why):
    return dict(master="m", dir=name, lef_sha256="7" * 64, geom="g", lib_sha256=dict(LIBS), odb={odb: [why]} if odb else {},
                signoff_sha256=record)


def test_b_capsules_that_disagree_about_one_record_join_nothing():
    why = "PROVENANCE.json sha256[6_final.odb]"
    rec = "c" * 64
    reg = [entry("one", A, rec, why), entry("two", B, rec, why), dict(entry("silent", None, rec, why), store=True)]
    for order in (reg, [reg[1], reg[0], reg[2]]):
        joined = VS._joined(order)
        assert [e["odb"] for e in joined if e["dir"] == "silent"] == [{}]


def test_c_a_master_sidecar_for_other_lef_bytes_names_nothing(tmp_path):
    d = tmp_path / "physical/v"
    d.mkdir(parents=True)
    (d / "m.lef").write_text(LEF)
    for text, want in (("%s %s" % (A, "0" * 64), []), (A, []), ("%s %s note" % (A, sha(LEF.encode())), [A])):
        (d / "m.odb.sha").write_text(text + "\n")
        got = VS.scan_root(str(tmp_path), ["m"])[0]
        assert list(got["odb"]) == want and bool(got["problems"]) == (not want)


def unit():
    sig = {"generated": "2026-11-01T00:00:00+00:00", "corners": {c: {"macro_libs": ["/k/macros/ot_core_%s.lib" % c],
           "clock_endpoint_coverage": {"models": [{"master": "ot_core", "liberty_sha256": LIBS[c]}]}} for c in ("tt", "ff")}}
    return dict(die="s81", element="col", odb_sha="c" * 64, record="r", where="-", signoff=sig, dir="/nonexistent")


def test_d_a_run_without_geometry_never_proves_another_build_from_the_libraries():
    reg = [dict(entry("v", B, None, "odb.sha"), master="ot_core")]
    run = lambda judged, geom: dict(name="s81__col__cccccccc", static={"ot_core": dict(judged_odb_sha256=judged)},
                                    geom={"ot_core": geom} if geom else {})
    assert Q.classify(unit(), [run(A, None)], reg)[0] == "UNPROVEN"
    assert Q.classify(unit(), [run(A, "g")], reg)[0] == "NONEXACT"
    assert Q.classify(unit(), [run(B, None)], reg)[0] == "EXACT"


def test_e_the_store_is_scanned_once_per_master_in_a_process(tmp_path, monkeypatch):
    rid = "ab" + "0" * 62
    (tmp_path / "records/ab").mkdir(parents=True)
    with gzip.open(tmp_path / "records/ab" / (rid + ".json.gz"), "wt") as fh:
        json.dump(dict(id=rid, top="m", files=[["k/base/6_final.odb", 1, A], ["k/views/m_tt.lib", 1, "3" * 64]]), fh)
    calls = []
    real = VS.scan_store
    monkeypatch.setattr(VS, "scan_store", lambda s, m: calls.append(sorted(m)) or real(s, m))
    monkeypatch.setattr(VS, "_STORE_SCANS", {})
    first = VS.with_store([], ["m"], str(tmp_path))
    first[0]["odb"].clear()                                    # a caller's edits stay its own
    second = VS.with_store([], ["m", "n"], str(tmp_path))
    assert calls == [["m"], ["n"]] and list(second[0]["odb"]) == [A]


import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _block_mode(monkeypatch):
    """these tests state the strict rules (stage 2); the stage-1 default is die_plan/test_merged_stage1_switch.py"""
    monkeypatch.setenv("OT_MDRC_UNIDENTIFIED", "block")
