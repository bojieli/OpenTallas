#!/usr/bin/env python3
"""REBIND 12-23 (COORD, HEAD-DRC-FIX): `signoff.py rebind` binds a finished record to a route_bind receipt that arrived after its timing, without timing
again.  Refuses (exit 4, nothing written) on a different odb / SDC / library sha, a missing sha, a receipt with violations or of another database, a record
of a refused run, an already bound or rebound record, and a SPEF; never overwrites the old record.

  python3 -m pytest tools/die_plan/test_signoff_rebind_1223.py"""
import argparse
import hashlib
import json
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import signoff as SO  # noqa: E402


def sha(b):
    return hashlib.sha256(b).hexdigest()


class W:
    """a base dir + kit with an old UNBOUND record, a receipt stub and the discover / evaluate stubs"""

    def __init__(self, tmp, monkeypatch):
        self.tmp = tmp
        self.base, self.kit, self.lib = tmp / "base", tmp / "kit", tmp / "lib.lib"
        self.base.mkdir(), self.kit.mkdir()
        (self.base / "6_final.odb").write_bytes(b"ODB-A")
        (self.kit / "constraint.sdc").write_bytes(b"create_clock\n")
        self.lib.write_bytes(b"LIB")
        self.verdict_if_zero = "SIGNED"
        self.rec = dict(schema=SO.SCHEMA, name="u", generated="2026-12-23T10:00:00-08:00", inputs=dict(odb_sha256=sha(b"ODB-A")), sdc_file=dict(sha256=sha(b"create_clock\n")),
                        corners={"tt": dict(done=True), "ff": dict(done=True)},
                        library_files={c: [dict(path=str(self.lib), sha256=sha(b"LIB"))] for c in ("tt", "ff")},
                        route=dict(drc=None, binding=dict(state="UNBOUND", reason="x")), verdict="NOT SIGNED", reasons=["drc: NOT RUN"],
                        corners_note="timing untouched")
        self.binding = dict(state="BOUND-RECEIPT", odb_sha256=sha(b"ODB-A"), drc=0, source="receipt")
        self.disc = dict(odb=str(self.base / "6_final.odb"), sdc=str(self.kit / "constraint.sdc"), base=str(self.base), kit=str(self.kit),
                         metrics={}, sdc_lint_ctx=None, spef=None)
        self.calls = []
        monkeypatch.setattr(SO, "discover", lambda base, kit=None, sdc=None, record=None: self.disc)
        monkeypatch.setattr(SO, "route_counts", lambda d: dict(drc=None, antenna_nets=None, drc_source=None, antenna_source=None))
        monkeypatch.setattr(SO, "bind_route", self.bind_route)
        monkeypatch.setattr(SO, "evaluate", self.evaluate)
        monkeypatch.setattr(SO, "auto_export_enqueue", lambda p, r: self.calls.append("export"))
        monkeypatch.setattr(SO, "export_gate_rc", lambda rec, p, rc, write=True: rc)
        monkeypatch.setattr(SO, "image_record", lambda image, docker=None: dict(id="img123"))

    def bind_route(self, disc, route, out, image, docker, consumed):
        self.calls.append(("bind", consumed))
        return dict(route, binding=self.binding, drc=self.binding.get("drc"))

    def evaluate(self, rec, insertion_target=None):
        self.calls.append("evaluate")
        assert rec["route"]["binding"]["state"] == self.binding["state"]          # the new route is in place before today's rules run
        rec["verdict"] = self.verdict_if_zero if rec["route"]["drc"] == 0 else "NOT SIGNED"
        rec["reasons"] = []

    def write_old(self):
        self.old = self.tmp / "old" / "signoff.json"
        self.old.parent.mkdir(exist_ok=True)
        self.old.write_text(json.dumps(self.rec))
        return self.old

    def run(self, name="new"):
        old = self.write_old()
        a = argparse.Namespace(record=str(old), base=str(self.base), kit=str(self.kit), sdc=None, out=str(self.tmp / name), insertion_target=None,
                               image="img", docker="docker")
        return SO.cmd_rebind(a)


@pytest.fixture
def w(tmp_path, monkeypatch):
    return W(tmp_path, monkeypatch)


def refused(w, capsys):
    rc = w.run()
    return rc == 4 and "REBIND REFUSED" in capsys.readouterr().out and not (w.tmp / "new" / "signoff.json").exists()


def test_rebinds_keeps_timing_stamps_old_sha_and_never_touches_the_old_record(w):
    before = w.write_old().read_bytes()
    assert w.run() == 0
    new = json.loads((w.tmp / "new" / "signoff.json").read_text())
    assert new["verdict"] == "SIGNED" and new["route"]["binding"]["state"] == "BOUND-RECEIPT"
    assert new["corners"] == w.rec["corners"] and new["corners_note"] == "timing untouched"            # no timing number is changed
    r = new["rebound"]
    assert r["note"] == "REBOUND, timing not repeated" and r["from_sha256"] == sha(before) and r["receipt"].endswith("route_binding.json")
    assert w.old.read_bytes() == before                                                                # the old record is not overwritten
    assert new["generated"] == "2026-12-23T10:00:00-08:00"                                             # record identity key (name, top, generated): unchanged
    assert new["inputs"] == w.rec["inputs"] and new["inputs"]["odb_sha256"] == sha(b"ODB-A")           # the database the timing judged is not overwritten
    assert "export" in w.calls                                                                         # the new record is spooled like a run's
    assert ("bind", sha(b"ODB-A")) in w.calls and "evaluate" in w.calls


def test_exit_code_zero_only_for_signed(w):
    w.verdict_if_zero = "NOT SIGNED"
    assert w.run() == 1
    assert json.loads((w.tmp / "new" / "signoff.json").read_text())["verdict"] == "NOT SIGNED"


def test_a_refusal_after_the_receipt_leaves_no_directory_behind(w, capsys):
    w.binding = dict(w.binding, drc=3)
    assert refused(w, capsys) and not (w.tmp / "new").exists()


def test_out_must_be_new(w):
    w.write_old()
    with pytest.raises(SystemExit):
        SO.cmd_rebind(argparse.Namespace(record=str(w.old), base=str(w.base), kit=None, sdc=None, out=str(w.old.parent), insertion_target=None,
                                         image="i", docker="d"))


def test_other_odb_refuses(w, capsys):
    (w.base / "6_final.odb").write_bytes(b"ODB-B")
    assert refused(w, capsys) and not w.calls


def test_other_sdc_refuses(w, capsys):
    (w.kit / "constraint.sdc").write_bytes(b"other\n")
    assert refused(w, capsys)


def test_other_library_refuses(w, capsys):
    w.lib.write_bytes(b"LIB2")
    assert refused(w, capsys)


@pytest.mark.parametrize("field", ["odb", "sdc", "lib", "libempty"])
def test_missing_sha_refuses(w, capsys, field):
    if field == "odb":
        del w.rec["inputs"]["odb_sha256"]
    elif field == "sdc":
        w.rec["sdc_file"] = None
    elif field == "lib":
        w.rec["library_files"]["tt"][0]["sha256"] = None
    else:
        w.rec["library_files"]["ff"] = []
    assert refused(w, capsys)


def test_receipt_with_violations_refuses(w, capsys):
    w.binding = dict(w.binding, drc=3)
    assert refused(w, capsys)


def test_receipt_of_another_unit_refuses(w, capsys):
    w.binding = dict(w.binding, odb_sha256=sha(b"OTHER"))
    assert refused(w, capsys)


def test_unbound_receipt_refuses(w, capsys):
    w.binding = dict(state="UNBOUND", reason="no receipt", drc=0, odb_sha256=sha(b"ODB-A"))      # everything else fits: only the state refuses
    assert refused(w, capsys)


def test_record_of_a_refused_or_incomplete_run_refuses(w, capsys):
    w.rec["corners"]["ff"] = dict(done=False)
    assert refused(w, capsys) and not w.calls


def test_already_bound_or_rebound_refuses(w, capsys):
    w.rec["route"]["binding"] = dict(state="BOUND-RECEIPT")
    assert refused(w, capsys)
    w.rec["route"]["binding"] = dict(state="UNBOUND")
    w.rec["rebound"] = {"note": "x"}
    assert refused(w, capsys)


def test_spef_refuses_and_image_library_needs_the_same_image(w, capsys, tmp_path):
    (w.base / "6_final.spef").write_bytes(b"spef")
    assert refused(w, capsys)
    (w.base / "6_final.spef").unlink()
    w.rec["library_files"]["tt"] = [dict(path="/OpenROAD-flow-scripts/flow/platforms/asap7/lib/x.lib.gz", sha256="ab")]
    w.rec["orfs_image"] = dict(id="img123")
    assert w.run("n1") == 0                                    # same image id: the image's libraries are the same files
    w.rec["orfs_image"] = dict(id="other")
    assert w.run("n2") == 4 and not (w.tmp / "n2" / "signoff.json").exists()
    w.rec["orfs_image"] = {}
    assert w.run("n3") == 4
    w.rec["orfs_image"] = dict(id="img123")
    w.rec["library_files"]["tt"][0]["sha256"] = None            # an image library without a sha is as missing as a host one
    assert w.run("n4") == 4


# ---- PR-REVIEW follow-up on #993: each guard pinned by its own test (a mutant of each was green) ---------------------------------------------------
def test_a_library_that_cannot_be_found_refuses(w, capsys):
    w.lib.unlink()                                               # a host path (not the image's) that is gone: "cannot be hashed now"
    assert refused(w, capsys) and not w.calls


def test_a_missing_sha_together_with_an_unhashable_file_refuses(w, capsys):
    del w.rec["inputs"]["odb_sha256"]
    (w.base / "6_final.odb").unlink()                            # sha missing in the record AND the file cannot be hashed: None == None must not pass
    assert refused(w, capsys)
    w.rec["inputs"]["odb_sha256"] = sha(b"ODB-A")
    (w.base / "6_final.odb").write_bytes(b"ODB-A")
    w.rec["sdc_file"] = {}
    (w.kit / "constraint.sdc").unlink()
    assert refused(w, capsys)


def test_both_image_ids_missing_refuses(w, capsys, monkeypatch):
    w.rec["library_files"]["tt"] = [dict(path="/OpenROAD-flow-scripts/flow/platforms/asap7/lib/x.lib.gz", sha256="ab")]
    w.rec["orfs_image"] = {}
    monkeypatch.setattr(SO, "image_record", lambda image, docker=None: {})          # the image of this run has no id either: None == None is not a proof
    assert refused(w, capsys)


def test_a_record_with_no_corners_refuses(w, capsys):
    w.rec["corners"] = {}
    assert refused(w, capsys)


def test_a_receipt_without_a_drc_count_refuses(w, capsys):
    w.binding = dict(w.binding, drc=None)                       # a verified receipt that says nothing about DRC is not DRC 0
    assert refused(w, capsys)


def test_the_two_out_guards_each_refuse_alone(w):
    old = w.write_old()
    renamed = old.with_name("rec.json")
    old.rename(renamed)                                         # the record is not named signoff.json: only "out is the record's own directory" can refuse
    ns = lambda out: argparse.Namespace(record=str(renamed), base=str(w.base), kit=str(w.kit), sdc=None, out=str(out), insertion_target=None, image="i", docker="d")
    with pytest.raises(SystemExit):
        SO.cmd_rebind(ns(renamed.parent))
    other = w.tmp / "other"
    other.mkdir()
    (other / "signoff.json").write_text("{}")                   # another directory that already holds a record: only the exists() guard can refuse
    with pytest.raises(SystemExit):
        SO.cmd_rebind(ns(other))
    assert not [c for c in w.calls if c != "export"]            # nothing was bound or evaluated
