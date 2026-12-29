"""Receipt guard 12-18: a sign-off believes a router receipt only when route_bind.py wrote it for these database bytes.

Unit tests for each refusal (route_bind.fault / refusals / find_receipt), the obstruction-free check-only pass (route_bind.check_only
with a fake router session) and ONE test through the real sign-off path (signoff.py run, fake docker) with a hand-written receipt.
A lane running as the same uid can still forge route_binding.json: these tests pin what is DETECTED, not what is impossible."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_bind as RB  # noqa: E402
from test_route_bind import MARK, Kit, drc_clear, odb, sha  # noqa: E402

CLEAN_LOG = "routed\n[INFO DRT-0199]   Number of violations = 0.\n"
OBS_MARK = "violation type: Metal Spacing\n\tsrcs: net:a obstruction:\n\tbbox = (1.0000, 2.0000) - (1.1000, 2.0000) on Layer M3\n"


def tool_receipt(tmp, rpt="", log=CLEAN_LOG, **kw):
    """a receipt the tool wrote -> (directory, database, entry)"""
    d = tmp / "base"
    p = odb(d / "6_final.odb")
    (tmp / "r.rpt").write_text(rpt)
    (tmp / "r.log").write_text(log)
    kw.setdefault("obstructions", 0)                          # as `check` leaves it: measured
    RB.router_receipt(p, tmp / "r.rpt", "t", tmp / "r.log", **kw)
    return d, p, RB.receipts(d)[0]


def rewrite(d, **change):
    """edit the receipt file by hand (what a lane could do), keeping everything else"""
    f = d / RB.RECEIPT
    doc = json.loads(f.read_text())
    for k, v in change.items():
        if v is KeyError:
            doc["entries"][0].pop(k, None)
        else:
            doc["entries"][0][k] = v
    f.write_text(json.dumps(doc))
    return RB.receipts(d)[0]


def test_a_receipt_the_tool_wrote_for_these_bytes_stands(tmp_path):
    d, p, e = tool_receipt(tmp_path)
    assert e["written_by"] == "route_bind" and e["violations"] == 0 and e["report_sha256"] == e["evidence"]["rpt_sha256"]
    assert RB.fault(d, e) is None and RB.verified_entry(d, e)
    assert RB.find_receipt(d, None, sha(p))["drc"] == 0 and RB.refusals(d, sha(p)) == []


@pytest.mark.parametrize("by", [KeyError, "SIGN-QC-HEAD-R2", "", "Route_Bind"])
def test_refuses_a_receipt_without_written_by_route_bind(tmp_path, by):
    d, p, e = tool_receipt(tmp_path)
    e = rewrite(d, written_by=by)
    field, f, why = RB.fault(d, e)
    assert field == "written_by" and f == str(d / "route_binding.json")
    assert RB.find_receipt(d, None, sha(p)) is None
    assert [r["field"] for r in RB.refusals(d, sha(p))] == ["written_by"]


def test_refuses_a_missing_report(tmp_path):
    d, p, e = tool_receipt(tmp_path)
    (d / e["evidence"]["rpt"]).unlink()
    field, f, why = RB.fault(d, e)
    assert field == "evidence.rpt" and f.endswith(".drc.rpt") and "missing" in why
    assert RB.find_receipt(d, None, sha(p)) is None


def test_refuses_an_empty_report_the_router_log_does_not_vouch_for(tmp_path):
    d, p, e = tool_receipt(tmp_path, log="routed\n")
    field, f, why = RB.fault(d, e)
    assert field == "evidence.rpt" and "empty report" in why
    assert RB.find_receipt(d, None, sha(p)) is None


def test_refuses_a_report_without_a_violation_table(tmp_path):
    d, p, e = tool_receipt(tmp_path, rpt="all clean, trust me\n")
    field, f, why = RB.fault(d, e)
    assert (field, why) == ("evidence.rpt", "no violation table")


def test_refuses_a_report_whose_sha256_differs_from_the_receipt(tmp_path):
    d, p, e = tool_receipt(tmp_path, rpt=MARK % 1)
    (d / e["evidence"]["rpt"]).write_text(MARK % 2)
    field, f, why = RB.fault(d, e)
    assert field == "evidence.rpt_sha256" and f.endswith(".drc.rpt")
    assert RB.find_receipt(d, None, sha(p)) is None


def test_refuses_a_receipt_that_names_another_report_hash(tmp_path):
    d, p, e = tool_receipt(tmp_path, rpt=MARK % 1)
    e = rewrite(d, report_sha256="0" * 64)
    assert RB.fault(d, e)[0] == "report_sha256"


def test_refuses_a_count_the_report_does_not_hold(tmp_path):
    d, p, e = tool_receipt(tmp_path, rpt=MARK % 1)
    e = rewrite(d, drc=0, violations=0)
    assert RB.fault(d, e)[0] == "drc"
    e = rewrite(d, drc=1, violations=0)
    assert RB.fault(d, e)[0] == "violations"


def test_refuses_a_receipt_for_other_database_bytes_and_says_which(tmp_path):
    d, p, e = tool_receipt(tmp_path)
    p.write_text(p.read_text() + " ")                                # the database being signed is not the one the receipt names
    assert RB.find_receipt(d, None, sha(p)) is None
    got = RB.refusals(d, sha(p))
    assert [r["field"] for r in got] == ["odb_sha256"] and got[0]["file"].endswith("route_binding.json")


def test_refuses_a_report_that_shows_an_obstruction_the_final_database_lacks(tmp_path):
    d, p, e = tool_receipt(tmp_path, rpt=OBS_MARK, obstructions=0)
    field, f, why = RB.fault(d, e)
    assert field == "obstructions" and f.endswith(".drc.rpt") and "obstruction" in why
    assert RB.find_receipt(d, None, sha(p)) is None
    d2, p2, e2 = tool_receipt(tmp_path / "unmeasured", rpt=OBS_MARK, obstructions=None)               # not measured is not "the database holds it"
    assert RB.fault(d2, e2)[0] == "obstructions"


def test_a_report_that_shows_an_obstruction_the_database_still_holds_is_a_count_not_a_refusal(tmp_path):
    d, p, e = tool_receipt(tmp_path, rpt=OBS_MARK, obstructions=2)
    assert RB.fault(d, e) is None and RB.find_receipt(d, None, sha(p))["drc"] == 1


def test_a_signoff_entry_of_the_sign_off_itself_carries_the_writer_and_is_believed(tmp_path):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", fillers=1)
    rec, c = k.signoff()
    assert c["binding"] == "BOUND-GEOMETRY"
    e = next(x for x in RB.receipts(k.base) if x["kind"] == "signoff")
    assert e["written_by"] == "route_bind" and RB.fault(k.base, e) is None


# ---- the obstruction-free check-only pass ----------------------------------------------------------------------------
def fake_router(obstructions, report="", clean=True, seen=None, after=True):
    def run(cmd, log):
        work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
        if seen is not None:
            seen.append(cmd)
            seen.append((work / "check.tcl").read_text())
        (work / "check.drc.rpt").write_text(report)
        if after:
            (work / "after.odb").write_text("copy of the database")
        Path(log).write_text("OT_OBSTRUCTIONS %d\nOT_HOOK_BLOCKAGES 0\n%sOT_CHECK_DONE\n" % (obstructions, CLEAN_LOG if clean else ""))
        return 0
    return run


CLEAN_DIGEST = dict(equal=True, opens=dict(open=0, unresolved=0), unserialised=dict(n=0))


@pytest.fixture
def digest_equal(monkeypatch):
    calls = []

    def digest(self, seed, final, seed_sha, **kw):
        calls.append((Path(seed), Path(final), seed_sha, kw))
        return dict(CLEAN_DIGEST)
    monkeypatch.setattr(RB.Session, "digest", digest)
    return calls


def test_check_only_leaves_a_receipt_for_a_database_without_obstructions(tmp_path, digest_equal):
    p = odb(tmp_path / "base" / "6_final.odb")
    seen = []
    got = RB.check_only(p, "img", runner=fake_router(0, seen=seen), mem=8)
    e = RB.receipts(tmp_path / "base")[0]
    assert Path(got).name == "route_binding.json" and e["obstructions"] == 0 and e["odb_sha256"] == sha(p)
    assert RB.fault(tmp_path / "base", e) is None and "geometry digest" in e["how"]
    mount = next(a for a in seen[0] if "target=/in/final.odb" in a)
    assert mount.endswith(",readonly")                                             # the database is never writable to the check
    assert "[llength [[ord::get_db_block] getObstructions]]" in seen[1] and "OT_OBSTRUCTIONS" in seen[1]


def test_check_only_leaves_no_database_copy_beside_the_database(tmp_path, digest_equal):
    p = odb(tmp_path / "base" / "6_final.odb")
    RB.check_only(p, "img", runner=fake_router(0), mem=8)
    assert not list((tmp_path / "base").rglob("after.odb"))
    with pytest.raises(ValueError):
        RB.check_only(p, "img", runner=fake_router(2), mem=8)
    assert not list((tmp_path / "base").rglob("after.odb"))


def test_check_only_refuses_a_database_that_still_holds_an_obstruction(tmp_path, digest_equal):
    p = odb(tmp_path / "base" / "6_final.odb")
    with pytest.raises(ValueError, match="obstruction"):
        RB.check_only(p, "img", runner=fake_router(3), mem=8)
    assert RB.receipts(tmp_path / "base") == []


def test_check_only_needs_the_obstruction_count_to_have_been_measured(tmp_path, digest_equal):
    p = odb(tmp_path / "base" / "6_final.odb")
    def run(cmd, log):
        work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
        (work / "check.drc.rpt").write_text("")
        Path(log).write_text("OT_CHECK_DONE\n")
        return 0
    with pytest.raises(RuntimeError):
        RB.check_only(p, "img", runner=run, mem=8)
    assert RB.receipts(tmp_path / "base") == []


def test_check_only_gives_no_receipt_when_the_iteration_changed_the_geometry(tmp_path, monkeypatch):
    """detailed_route -droute_end_iter 0 on a copy may repair what it finds: its report would under-count the original"""
    monkeypatch.setattr(RB.Session, "digest", lambda self, *a, **k: dict(equal=False, difference="a wire moved"))
    p = odb(tmp_path / "base" / "6_final.odb")
    with pytest.raises(ValueError, match="changed the geometry"):
        RB.check_only(p, "img", runner=fake_router(0), mem=8)
    assert RB.receipts(tmp_path / "base") == [] and not list((tmp_path / "base").rglob("after.odb"))


def test_the_receipt_command_alone_is_not_believed_without_a_measured_obstruction_count(tmp_path):
    d = tmp_path / "base"
    p = odb(d / "6_final.odb")
    (tmp_path / "r.rpt").write_text("")
    (tmp_path / "r.log").write_text(CLEAN_LOG)
    assert RB.main(["receipt", "--odb", str(p), "--drc-rpt", str(tmp_path / "r.rpt"), "--log", str(tmp_path / "r.log"), "--tool", "t"]) == 0
    e = RB.receipts(d)[0]
    field, f, why = RB.fault(d, e)
    assert field == "obstructions" and "route_bind.py check" in why and RB.find_receipt(d, None, sha(p)) is None


# ---- through the real sign-off path --------------------------------------------------------------------------------------
def test_signoff_refuses_a_hand_written_receipt_and_measures_instead(tmp_path):
    """the receipt a lane wrote by hand (make_receipt*.py style): evidence files, hashes and a zero count all consistent, no written_by"""
    k = Kit(tmp_path)
    p = odb(k.base / "6_final.odb", iter0=MARK % 1)
    d, s = k.base, RB.sha256(p)
    (d / "hand.rpt").write_text("")
    (d / "hand.log").write_text(CLEAN_LOG)
    ev = dict(rpt="hand.rpt", rpt_sha256=RB.sha256(d / "hand.rpt"), log="hand.log", log_sha256=RB.sha256(d / "hand.log"))
    (d / "route_binding.json").write_text(json.dumps(dict(schema=RB.SCHEMA, entries=[
        dict(kind="router", odb=p.name, odb_sha256=s, drc=0, violations=0, tool="make_receipt", evidence=ev,
             report="hand.rpt", report_sha256=ev["rpt_sha256"], obstructions=0)])))
    rec, c = k.signoff()
    b = rec["route"]["binding"]
    assert c["binding"] == "RECHECKED-ROUTER-ITER0" and c["iter0"]["bad"] == 1             # measured, the zero was not believed
    assert [(r["field"], r["file"]) for r in b["receipt_refusals"]] == [("written_by", str(d / "route_binding.json"))]
    # the same files written by the tool are believed (control: the refusal is the written_by field alone)
    doc = json.loads((d / "route_binding.json").read_text())
    doc["entries"][0]["written_by"] = "route_bind"
    (d / "route_binding.json").write_text(json.dumps(doc))
    (k.out / "signoff.json").unlink()
    rec, c = k.signoff()
    assert (c["binding"], c["verdict"]) == ("BOUND-RECEIPT", "PASS") and drc_clear(rec)
    assert rec["route"]["binding"]["receipt_refusals"] == []


def test_an_earlier_signoff_record_is_read_as_it_was_written(tmp_path):
    """existing SIGNED records (their receipts written before the guard, by hand or tool) are not re-judged: the guard is for the
    receipt file beside a database, i.e. for NEW sign-offs.  A re-sign that finds the earlier record binds from it."""
    k = Kit(tmp_path)
    p = odb(k.base / "6_final.odb")
    (tmp_path / "r.rpt").write_text("")
    (tmp_path / "r.log").write_text(CLEAN_LOG)
    RB.router_receipt(p, tmp_path / "r.rpt", "t", tmp_path / "r.log", antenna=0, obstructions=0)
    rec, c = k.signoff()
    assert c["binding"] == "BOUND-RECEIPT"
    first = k.kit / "signoff"
    first.mkdir()
    for x in k.out.glob("*"):
        if x.is_file():
            (first / x.name).write_bytes(x.read_bytes())
    for x in k.base.glob("route_binding*"):
        x.unlink()                                                  # the receipt file is gone (or was hand-written and removed)
    rec, c = k.signoff()
    assert (c["verdict"], c["binding"]) == ("PASS", "BOUND-RECEIPT") and drc_clear(rec)


# ---- gaps the review found --------------------------------------------------------------------------------------------
def test_refuses_a_log_that_changed_after_the_receipt(tmp_path):
    d, p, e = tool_receipt(tmp_path)
    (d / e["evidence"]["log"]).write_text(CLEAN_LOG + "edited\n")
    field, f, why = RB.fault(d, e)
    assert field == "evidence.log_sha256" and f.endswith(".router.log")


def test_refuses_a_receipt_that_names_another_report_file(tmp_path):
    d, p, e = tool_receipt(tmp_path)
    e = rewrite(d, report="other.drc.rpt")
    assert RB.fault(d, e)[0] == "report"


def test_refuses_an_evidence_name_that_leaves_the_directory(tmp_path):
    d, p, e = tool_receipt(tmp_path)
    (tmp_path / "outside.rpt").write_text("")
    doc = json.loads((d / "route_binding.json").read_text())
    doc["entries"][0]["evidence"]["rpt"] = "../outside.rpt"
    doc["entries"][0]["evidence"]["rpt_sha256"] = RB.sha256(tmp_path / "outside.rpt")
    (d / "route_binding.json").write_text(json.dumps(doc))
    assert RB.fault(d, RB.receipts(d)[0])[0] == "evidence.rpt"


def test_an_entry_without_a_database_sha_is_not_verified(tmp_path):
    d, p, e = tool_receipt(tmp_path)
    assert RB.verified_entry(d, e) and not RB.verified_entry(d, dict(e, odb_sha256=""))


@pytest.mark.parametrize("line", ["FNG_BN_DRC [INFO DRT-0199]   Number of violations = 0.", "   [INFO DRT-0199] Number of violations = 0",
                                  "[INFO DRT-0199]   Number of violations = 0.\r", "OT_ECO2 DRT violations 0"])
def test_the_clean_line_may_carry_a_wrapper_prefix_indentation_or_crlf(tmp_path, line):
    d, p, e = tool_receipt(tmp_path, log="x\n%s\ntrailing output\n" % line)
    assert RB.fault(d, e) is None


@pytest.mark.parametrize("log", ["[INFO DRT-0199]   Number of violations = 10.\n", "[INFO DRT-0199]   Number of violations = 0.\n"
                                 "[INFO DRT-0199]   Number of violations = 4.\n", "Number of violations = 0\n"])
def test_the_last_router_count_line_must_be_zero(tmp_path, log):
    d, p, e = tool_receipt(tmp_path, log=log)
    assert RB.fault(d, e)[0] == "evidence.rpt"


def test_a_clean_line_before_the_64_kib_tail_of_a_long_log_still_vouches(tmp_path):
    log = "[INFO DRT-0199]   Number of violations = 0.\n" + "later output line of a long log\n" * 6000
    assert len(log) > RB.LOG_TAIL
    d, p, e = tool_receipt(tmp_path, log=log)
    assert RB.fault(d, e) is None
    assert RB.LAST_COUNT in (d / e["evidence"]["log"]).read_text()
    d2, p2, e2 = tool_receipt(tmp_path / "noclean", log="no count here\n" * 6000)
    assert RB.fault(d2, e2)[0] == "evidence.rpt"


@pytest.mark.parametrize("src", ["inst:core/obs/x net:a", "net:blockage net:a", "net:obstruction_n net:a", "net:a net:b"])
def test_names_that_look_like_a_blockage_are_not_an_obstruction(tmp_path, src):
    rpt = "violation type: Metal Spacing\n\tsrcs: %s\n\tbbox = (1.0000, 2.0000) - (1.1000, 2.0000) on Layer M3\n" % src
    d, p, e = tool_receipt(tmp_path, rpt=rpt, obstructions=0)
    assert RB.fault(d, e) is None


def test_other_database_entries_are_listed_only_when_none_is_for_these_bytes(tmp_path):
    d, p, e = tool_receipt(tmp_path)
    RB.add_receipt(d, dict(e, odb_sha256="f" * 64, kind="signoff"))
    assert RB.refusals(d, sha(p)) == []


def test_a_receipt_without_a_writer_never_anchors_a_seed(tmp_path):
    k = Kit(tmp_path)
    p = odb(k.base / "5_2_route.odb")
    k.log()                                                         # a route log that names no database: only a receipt could anchor
    (tmp_path / "r.rpt").write_text("")
    (tmp_path / "r.log").write_text(CLEAN_LOG)
    RB.router_receipt(p, tmp_path / "r.rpt", "t", tmp_path / "r.log", obstructions=0)
    assert RB.find_seed(k.base, k.kit)[0]["anchor"].startswith("router receipt")
    rewrite(k.base, written_by=KeyError)
    assert RB.find_seed(k.base, k.kit)[0] is None


def test_check_only_digests_the_database_against_the_iteration_copy_with_the_open_check_and_metal(tmp_path, digest_equal):
    p = odb(tmp_path / "base" / "6_final.odb")
    RB.check_only(p, "img", runner=fake_router(0), mem=8)
    (seed, final, seed_sha, kw), = digest_equal
    assert seed == p.resolve() and final.name == "after.odb" and final != seed and seed_sha == sha(p)
    assert kw["opens"] == "always" and kw["metal"] is True


@pytest.mark.parametrize("digest, field", [
    (dict(CLEAN_DIGEST, opens=dict(open=5, unresolved=0)), "opens"),
    (dict(CLEAN_DIGEST, opens=dict(open=0, unresolved=2, first="net x")), "opens"),
    (dict(CLEAN_DIGEST, opens=None), "opens"),
    (dict(CLEAN_DIGEST, opens=dict(open=None, unresolved=0)), "opens"),
    (dict(CLEAN_DIGEST, unserialised=dict(n=3, first=["w"])), "unserialised")])
def test_check_only_applies_the_open_net_and_hidden_metal_rules_of_the_binding(tmp_path, monkeypatch, digest, field):
    monkeypatch.setattr(RB.Session, "digest", lambda self, *a, **k: dict(digest))
    p = odb(tmp_path / "base" / "6_final.odb")
    with pytest.raises(ValueError, match="field " + field):
        RB.check_only(p, "img", runner=fake_router(0), mem=8)
    assert RB.receipts(tmp_path / "base") == [] and not list((tmp_path / "base").rglob("after.odb"))


@pytest.mark.parametrize("side", ["seed", "final"])
def test_check_only_refuses_a_database_whose_wires_the_router_misreads(tmp_path, monkeypatch, side):
    clean = dict(wires=5, nets=dict(wrong_layer=0, unread_patch=0), first=[])
    bad = dict(wires=5, nets=dict(wrong_layer=1, unread_patch=0), first=[dict(net="n7", after_via="VIA45", layer="M4", read_as="M5", at=[1, 2])])
    p = odb(tmp_path / "base" / "6_final.odb")
    monkeypatch.setattr(RB.Session, "digest", lambda self, *a, **k: dict(CLEAN_DIGEST, wire_form=dict(dict(seed=clean, final=clean), **{side: bad})))
    with pytest.raises(RB.Refused, match="NOT PROVABLE.*n7 after VIA45 on M4 read as M5") as e:
        RB.check_only(p, "img", runner=fake_router(0), mem=8)
    assert e.value.code == "wire-form" and RB.receipts(tmp_path / "base") == []
    assert "NOT PROVABLE" in RB.hidden_metal(dict(wire_form={side: bad}))       # bind() asks here: the database stays unbound
    assert RB.hidden_metal(dict(wire_form=dict(seed=clean, final=clean))) == ""


def test_check_only_without_the_iteration_copy_is_not_a_receipt(tmp_path, digest_equal):
    p = odb(tmp_path / "base" / "6_final.odb")
    with pytest.raises(RuntimeError, match="no database copy"):
        RB.check_only(p, "img", runner=fake_router(0, after=False), mem=8)
    assert RB.receipts(tmp_path / "base") == [] and digest_equal == []


def test_a_router_receipt_with_no_measured_obstruction_count_is_refused_from_any_caller(tmp_path):
    d, p, e = tool_receipt(tmp_path, obstructions=None)
    field, f, why = RB.fault(d, e)
    assert field == "obstructions" and "check" in why and RB.find_receipt(d, None, sha(p)) is None
    d, p, e = tool_receipt(tmp_path / "b", obstructions=True)
    assert RB.fault(d, e)[0] == "obstructions"


@pytest.mark.parametrize("first, last, ok", [(5, 0, True), (0, 5, False)])
def test_the_carried_count_line_is_the_last_one_of_the_whole_log(tmp_path, first, last, ok):
    pad = "later output line of a long log\n" * 3000
    log = ("[INFO DRT-0199]   Number of violations = %d.\n" % first + pad + "[INFO DRT-0199]   Number of violations = %d.\n" % last
           + pad)
    assert log.index("= %d" % last) < len(log) - RB.LOG_TAIL
    d, p, e = tool_receipt(tmp_path, log=log)
    assert (RB.fault(d, e) is None) is ok
    assert (d / e["evidence"]["log"]).read_text().rstrip().endswith("= %d." % last)


# ---- rollout: the tools that write router receipts pass the count they measured -------------------------------------------
@pytest.mark.parametrize("n", [-1, -5])
def test_a_negative_obstruction_count_is_refused(tmp_path, n):
    d, p, e = tool_receipt(tmp_path, obstructions=n)
    assert RB.fault(d, e)[0] == "obstructions"


def probe_runner(text, rc=0, seen=None):
    def run(cmd, log):
        if seen is not None:
            seen.append(cmd)
        Path(log).write_text(text)
        return rc
    return run


def test_the_obstruction_probe_counts_blockages_on_a_read_only_mount(tmp_path):
    p = odb(tmp_path / "x.odb")
    seen = []
    assert RB.obstruction_count(p, "img", docker="docker", runner=probe_runner("OT_OBSTRUCTIONS 4\nOT_PROBE_DONE\n", seen=seen), mem=8) == 4
    assert next(a for a in seen[0] if "target=/in/final.odb" in a).endswith(",readonly")


@pytest.mark.parametrize("text, rc", [("OT_PROBE_DONE\n", 0), ("OT_OBSTRUCTIONS 4\n", 0), ("OT_OBSTRUCTIONS 4\nOT_PROBE_DONE\n", 1), ("", 0)])
def test_the_obstruction_probe_gives_none_when_it_could_not_count(tmp_path, text, rc):
    p = odb(tmp_path / "x.odb")
    assert RB.obstruction_count(p, "img", docker="docker", runner=probe_runner(text, rc), mem=8) is None


def test_every_receipt_writing_tool_passes_a_measured_count():
    for tool, needle in (("eco2/eco2.py", "obstructions=RB.obstruction_count("), ("eco_loop.py", "obstructions=bind.obstruction_count("),
                         ("capskew_eco_run.py", "obstructions=obs_out)"), ("hold_eco_internal_run.py", "obstructions=obs_out)")):
        src = (HERE / tool).read_text()
        assert src.count("router_receipt(") == 1 and needle in src.split("router_receipt(")[1].split("\n    except")[0].split("\n            return")[0], tool


def test_the_obstruction_probe_never_raises_and_reads_the_mounted_database(tmp_path):
    p = odb(tmp_path / "x.odb")

    def boom(cmd, log):
        raise OSError("docker is gone")
    assert RB.obstruction_count(p, "img", docker="docker", runner=boom, mem=8) is None
    assert "read_db /in/final.odb" in RB.PROBE_TCL and "[llength [[ord::get_db_block] getObstructions]]" in RB.PROBE_TCL
    seen = []

    def run(cmd, log):
        work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
        seen.append((work / "probe.tcl").read_text())
        Path(log).write_text("OT_OBSTRUCTIONS 1\nOT_PROBE_DONE\n")
        return 0
    assert RB.obstruction_count(p, "img", docker="docker", runner=run, mem=8) == 1 and seen == [RB.PROBE_TCL]


# ---- follow-up: where the probe runs and what it says --------------------------------------------------------------------
def test_the_probe_scratch_directory_is_removed(tmp_path):
    p = odb(tmp_path / "x.odb")
    dirs = []

    def run(cmd, log):
        dirs.append(Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a)))
        Path(log).write_text("OT_OBSTRUCTIONS 2\nOT_PROBE_DONE\n")
        return 0
    assert RB.obstruction_count(p, "img", docker="docker", runner=run, mem=8) == 2
    assert dirs and not dirs[0].exists()


def test_a_probe_that_gives_no_count_says_so(tmp_path, capsys):
    p = odb(tmp_path / "x.odb")
    assert RB.obstruction_count(p, "IMG1", docker="docker", runner=probe_runner("", 1), mem=8) is None
    out = capsys.readouterr().out
    assert "ROUTE_BIND obstruction probe" in out and "NOT believed" in out and "IMG1" in out and "x.odb" in out
    assert RB.obstruction_count(p, "img", docker="docker", runner=probe_runner("OT_OBSTRUCTIONS 1\nOT_PROBE_DONE\n"), mem=8) == 1
    assert capsys.readouterr().out == ""


def test_the_hold_eco_receipt_counts_the_refilled_file():
    src = (HERE / "hold_eco_internal_run.py").read_text()
    refill = src.index("4b. FILL-REFILL")
    again = src.rindex('obs_out = obstructions(out / "ins" / "route", "hei_routed.odb")')
    assert refill < src.index('"EMPTY_SITES_AFTER"') < again < src.index("# 5. final sign-off")
    assert "after the refill" in src[again:again + 600]


def test_eco2_iterate_hands_the_kit_image_and_host_docker_to_the_receipt():
    assert 'it["route_record"] = refresh_route_record(d, eimg, EL.docker())' in (HERE / "eco2" / "eco2.py").read_text()


def test_the_hold_eco_recount_runs_only_when_the_refill_ran():
    src = (HERE / "hold_eco_internal_run.py").read_text()
    i = src.rindex('obs_out = obstructions(out / "ins" / "route", "hei_routed.odb")')
    assert src[:i].rstrip().splitlines()[-1].strip().startswith("if n_removed:")


def test_the_binding_code_sha_covers_every_file_of_the_digest():
    """an iteration-0 result or a cached seed half of another wire_form.py must not be used again"""
    assert set(RB.DIGEST_FILES) <= set(RB.TOOL_FILES) and "wire_form.py" in RB.DIGEST_FILES
