"""PARITY 12-22 (TOOLFIX, COORD decision 2/3): the features the hub's flat release_tree_plan.py carries that main lacked, so that the counter can run from rt/current
without crediting a unit by dropping a hold.  One test per feature; each is red when its feature is removed.  Contract inputs are built here, not a copy of today's data."""
import json
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "autopilot"):
    sys.path.insert(0, str(p))
import merged_drc_gate as G  # noqa: E402
import release_tree_plan as R  # noqa: E402

RID = "a1b2c3d4e5f6" + "0" * 52
ODB = "0f1e2d3c4b5a" + "9" * 52


def lanes(tmp_path):
    (tmp_path / "lanes").mkdir(exist_ok=True)
    return tmp_path / "lanes"


def rec(host, path, store_id="", odb="", name="u", gen="g"):
    return dict(scan_host=host, path=path, name=name, top="t", generated=gen, store_id=store_id, odb_sha=odb)


# 1. COORD_DIR: every lane table is read below ONE directory, OT_COORD_DIR wins over the file's own parent
def test_every_lane_table_follows_ot_coord_dir(tmp_path):
    code = ("import release_tree_plan as R, json;"
            "print(json.dumps([str(x) for x in (R.COORD_DIR, R.COUNT_DNC, R.COUNT_REVOKED, R.COUNT_CREDIT, R.COUNT_STRAP, R.RETIRED)] + [str(R.direct_paths.__globals__['COORD_DIR'])]))")
    lanes(tmp_path)
    out = subprocess.run([sys.executable, "-c", code], cwd=HERE, capture_output=True, text=True, env=dict(os.environ, OT_COORD_DIR=str(tmp_path), PYTHONPATH=str(HERE / ".." / "autopilot")))
    got = json.loads(out.stdout.strip().splitlines()[-1])
    assert all(x.startswith(str(tmp_path)) for x in got), got
    assert (HERE / "release_tree_plan.py").read_text().count("COORD_DIR = pathlib.Path(") == 1       # no second assignment clobbering the env value


def test_a_coord_dir_without_lanes_stops_the_count(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "COORD_DIR", tmp_path)                      # no lanes/ below it
    with pytest.raises(SystemExit) as e:
        R.require_lanes()
    assert "STOP" in str(e.value) and "OT_COORD_DIR" in str(e.value)
    lanes(tmp_path)
    R.require_lanes()                                                   # with lanes/ it goes on


def called_names(fn):
    import ast
    return {n.func.id for n in ast.walk(ast.parse(__import__("inspect").getsource(fn))) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}


def test_the_counter_calls_the_ported_holds():
    """the holds are inline steps of refresh() / load(): a later edit that disconnects one must turn a test red"""
    assert {"require_lanes", "split_ported_holds", "split_dnc"} <= called_names(R.refresh)
    assert "exclude_known_defect_units" in called_names(R.load)
    assert {"split_mgd", "split_pc_unchecked", "split_wrong_outline"} <= called_names(R.split_ported_holds)


# 2. identity-key holds: RECORD:<id>/ and db:<sha>/ rows hold that id itself, whatever the class text
def test_identity_key_rows_hold_their_record_and_database(tmp_path):
    f = lanes(tmp_path) / "COUNT-DO-NOT-COUNT.tsv"
    f.write_text("RECORD:%s/\tHOLD\tKNOWN-DEFECT[C-LEC-PROVEN-DIFF]: evidence only, names no ids\t2026-12-10\n"
                 "db:%s/\tHOLD\tMERGED-DRC-OPEN: evidence only\t2026-12-10\n" % (RID, ODB))
    rows = R.dnc_rows(str(f))
    assert R.dnc_hit(rec("epyc1", "/elsewhere/signoff.json", store_id=RID), rows)           # the record, found through a copy at another path
    assert R.dnc_hit(rec("epyc1", "/elsewhere/signoff.json", odb=ODB), rows)                 # the database
    assert not R.dnc_hit(rec("epyc1", "/elsewhere/signoff.json", store_id="f" * 64, odb="e" * 64), rows)
    f.write_text(f.read_text().replace("HOLD", "CLEARED"))
    assert not R.dnc_hit(rec("epyc1", "/x/signoff.json", store_id=RID), R.dnc_rows(str(f)))   # only HOLD holds


# 3. AUTO-EXPORT ledger known_defect rows hold like KNOWN-DEFECT rows
def test_ledger_known_defect_holds_the_unit(tmp_path, monkeypatch):
    lg = tmp_path / "ledger.json"
    lg.write_text(json.dumps({"units": {"a": dict(host="epyc2", signoff="/run/a/signoff/signoff.json", known_defect="C-X", defect_evidence="why", generated="2026-12-01T00:00"),
                                        "b": dict(host="epyc2", signoff="/run/b/signoff/signoff.json", generated="2026-12-01"),
                                        "c": dict(known_defect="C-Y")}}))
    got = R.ledger_defect_rows(str(lg))
    assert [(g["host"], g["dir"], g["state"]) for g in got] == [("epyc2", "/run/a/signoff/", "HOLD")] and "KNOWN-DEFECT[C-X]" in got[0]["reason"]
    assert R.ledger_defect_rows(str(tmp_path / "missing.json")) == []
    home = tmp_path / "home"; (home / ".local/state/ot-auto-export").mkdir(parents=True)
    (home / ".local/state/ot-auto-export/ledger.json").write_text(lg.read_text())
    monkeypatch.setenv("HOME", str(home))
    (lanes(tmp_path) / "COUNT-DO-NOT-COUNT.tsv").write_text("")
    monkeypatch.setattr(R, "COUNT_DNC", lanes(tmp_path) / "COUNT-DO-NOT-COUNT.tsv")
    assert R.dnc_hit(rec("epyc2", "/run/a/signoff/signoff.json"), R.dnc_rows())              # default call reads the ledger
    assert not R.dnc_hit(rec("epyc2", "/run/b/signoff/signoff.json"), R.dnc_rows())


# 4. owner-retired types leave the type numerator and denominator
def test_owner_retired_types_come_from_the_lane_table(tmp_path, monkeypatch):
    (lanes(tmp_path) / "COUNT-OWNER-RETIRED.tsv").write_text("# die\ttype\tmodule\tdate\treason\n"
                                                           "qwen_compute\tt_gone\tm_gone\t12-01\towner retired it\n"
                                                           "qwen_compute\tt_absent\tm_x\t12-01\tnot in this plan\n"
                                                           "hbm\tt_keep\tm_k\t12-01\tother die\n")
    monkeypatch.setattr(R, "COORD_DIR", tmp_path)
    got = R.owner_retired_types("qwen_compute", {"t_gone": {}, "t_keep": {}})
    assert got == {"t_gone": "owner retired it"}
    assert R.owner_retired_types("qwen_compute", {}) == {}


# 5. ingest time budgets: settable, ssh budget exceeds walk + read, a cut READ marks the host PARTIAL
def test_ingest_budgets_follow_the_environment():
    out = subprocess.run([sys.executable, "-c", "import release_tree_plan as R;print(R.SCAN_WALK_S,R.SCAN_READ_S,R.SCAN_SSH_S);print('OT_SCAN_READ_S=7' in R.scan_cmd())"],
                         cwd=HERE, capture_output=True, text=True, env=dict(os.environ, OT_SCAN_WALK_S="20", OT_SCAN_READ_S="7", PYTHONPATH=str(HERE / ".." / "autopilot")))
    assert out.stdout.split("\n")[:2] == ["20 7 87", "True"], out.stdout + out.stderr
    assert R.SCAN_SSH_S > R.SCAN_WALK_S + R.SCAN_READ_S


def test_a_cut_read_marks_the_host_partial_and_keeps_the_records(monkeypatch):
    R.PARTIAL.clear()
    monkeypatch.setattr(R, "sh_ssh", lambda cmd, t, **kw: SimpleNamespace(returncode=0, stderr="", stdout="OT_WALK_RC=0\nOT_READ_RC=124\n" + json.dumps([dict(path="/p/signoff.json")])))
    monkeypatch.setattr(R, "is_local", lambda h: False, raising=False)
    got = R.scan_host("epycZ", [])
    assert got and got[0]["scan_host"] == "epycZ" and "epycZ" in R.PARTIAL
    R.PARTIAL.clear()


def test_the_remote_scan_cuts_its_read_and_skips_a_fifo(tmp_path):
    ok = tmp_path / "ok" / "signoff.json"; ok.parent.mkdir()
    ok.write_text(json.dumps(dict(name="n")))
    fifo = tmp_path / "fifo" / "signoff.json"; fifo.parent.mkdir(); os.mkfifo(fifo)
    stdin = "%s\n%s\n" % (fifo, ok)
    def run(read_s):
        return subprocess.run([sys.executable, "-c", R.SCAN_PY], input=stdin, capture_output=True, text=True, timeout=60, env=dict(os.environ, OT_SCAN_READ_S=read_s))
    r = run("0")
    assert "OT_READ_RC=0" in r.stdout, r.stdout + r.stderr              # the FIFO did not block the read
    assert "OT_READ_RC=124" in run("0.000001").stdout                  # a read budget that is already spent is reported as a cut


# 6. epyc13 is a plan host even when the host list does not carry it
def test_epyc13_is_a_plan_host(monkeypatch, tmp_path):
    monkeypatch.setattr(R, "HOSTS", ["local", "epyc7"])
    assert "epyc13" in R.plan_hosts(str(tmp_path))


# 7. merged DRC: a record that needs it is held until a PASS of its exact database; ANY FAIL / LANDING-FAIL row of the database holds (the flat rule)
def mdrc_rows(*rows):
    return "\n".join("\t".join(r) for r in rows) + "\n"


def vrow(odb, verdict, rid="r" * 64, where="epyc1:/k/signoff/", detail="d"):
    return [odb, rid, where, "qwen_compute", "u", verdict, detail, "2026-12-10"]


DECK = ("3 new markers at hard cores {'M4.S.5': 3}; landing check: 0 parent shapes on a macro pin of another net; "
        "0 macro pins whose net never reaches the real pin metal")


def test_merged_drc_hold_until_a_pass_of_the_exact_database(tmp_path):
    v = lanes(tmp_path) / "MERGED-DRC.tsv"
    a, b, c, d, e, f = ("a" * 64, "b" * 64, "c" * 64, "d" * 64, "e" * 64, "f" * 64)
    v.write_text(mdrc_rows(vrow(a, "PASS"), vrow(b, "FAIL"), vrow(c, "FAIL"), vrow(c, "PASS"), vrow(e, "LANDING-FAIL"), vrow(f, "FAIL", detail=DECK)))
    done, failed = G.load_passed(v), G.load_failed(v)
    assert failed == {b, c, e}                                             # c failed, then PASSed: still held (flat rule); LANDING-FAIL holds; f is an owner-accepted deck-only FAIL
    recs = [dict(rec("epyc1", "/k1/signoff.json", odb=x, name="n" + x[:2]), mgd_need=("n" + x)) for x in (a, b, c, d, e, f)]
    recs.append(dict(rec("epyc1", "/k5/signoff.json", odb="9" * 64), mgd_need=""))      # needs no merged DRC
    kept, gone = R.split_mgd(recs, done | G.load_deck_only(v), failed)
    assert sorted(r["odb_sha"][0] for r in kept) == ["9", "a", "f"]
    why = {r["odb_sha"][0]: r["retired"].split()[0] for r in gone}
    assert why == {"b": "KNOWN-DEFECT[C-MERGED-DRC]", "c": "KNOWN-DEFECT[C-MERGED-DRC]", "e": "KNOWN-DEFECT[C-MERGED-DRC]", "d": "MERGED-DRC-PENDING"}
    assert not R.split_mgd([dict(recs[3], mgd_need="")], done, failed)[1]  # no need, no hold


def test_the_ported_holds_run_together_with_strict_pass_only(tmp_path):
    """split_ported_holds on a coord tree: merged DRC (a WAIVED row IN FORCE passes here, as at the counter's gate), the KV PC check and the slot outline; each hold alone is enough to hold"""
    L = lanes(tmp_path)
    a, w = "a" * 64, "5" * 64
    (L / "MERGED-DRC.tsv").write_text(mdrc_rows(vrow(a, "PASS"), vrow(w, "WAIVED", rid="c" * 64, where="epyc1:/w/signoff/")))
    (L / "MDRC-WAIVER-ALLOW.tsv").write_text("%s\tu\tOWNER 12-22 waived\tCOORD\t%s\t+direct\n" % (w, "c" * 12))
    (L / "MDRC-WAIVER-RULED.tsv").write_text("%s\tu\n" % w)
    assert w in {x for x in G.load_gate_passed(L / "MERGED-DRC.tsv")}      # the setup is a real waiver in force: the counter's gate WOULD pass it
    (L / "COUNT-DO-NOT-COUNT.tsv").write_text("")
    (L / "PCCLK-CHECK.tsv").write_text("")
    (L / "SLOT-OUTLINES.tsv").write_text("S81\tslot_a\t100\t50\n")
    (L / "DB-OUTLINE.tsv").write_text("%s\t200\t50\n" % ("6" * 64))
    ok = rec("epyc1", "/ok/signoff.json", odb=a, name="ok"); ok["mgd_need"] = "need"
    waived = rec("epyc1", "/w/signoff.json", odb=w, name="w"); waived["mgd_need"] = "need2"
    pc = dict(rec("epyc1", "/pc/signoff.json", odb="7" * 64, name="pc"), top="kv3_pc")
    wrong = dict(rec("epyc1", "/o/signoff.json", odb="6" * 64, name="o"), top="slot_a")
    fine = rec("epyc1", "/f/signoff.json", odb="8" * 64, name="f")
    kept, gone = R.split_ported_holds([ok, waived, pc, wrong, fine], tmp_path)
    assert [r["name"] for r in kept] == ["ok", "w", "f"]
    assert sorted(r["name"] for r in gone) == ["o", "pc"]


# 8. a record whose database is not the outline of its die slot, and a KV PC record without a passing clock pin check, do not count
def test_a_database_that_is_not_the_slot_outline_does_not_count(tmp_path):
    L = lanes(tmp_path)
    (L / "SLOT-OUTLINES.tsv").write_text("# die\tunit\tw\th\nS81\tslot_a\t100\t50\nS81\tslot_b\t300\t300\n")
    (L / "OUTLINE-AGREED.tsv").write_text("S81\tslot_b\t310\t300\n")
    (L / "DB-OUTLINE.tsv").write_text("# odb\tw\th\n%s\t100.004\t50\n%s\t200\t50\n%s\t310\t300\n%s\t100.5\t50\n" % ("a" * 64, "b" * 64, "c" * 64, "e" * 64))
    f = str(L / "COUNT-DO-NOT-COUNT.tsv")
    recs = [dict(top="dp_slot_a", odb_sha="a" * 64), dict(top="dp_slot_a", odb_sha="b" * 64), dict(top="slot_b", odb_sha="c" * 64),
            dict(top="slot_a", odb_sha="d" * 64), dict(top="no_slot", odb_sha="b" * 64), dict(top="slot_a", odb_sha="e" * 64)]
    kept, gone = R.split_wrong_outline(recs, f)
    assert [r["odb_sha"][0] for r in kept] == ["a", "c", "d", "b"]   # 100.004 is within 0.01                  # right outline, agreed outline, outline unread, no slot named
    assert [g["odb_sha"][0] for g in gone] == ["b", "e"] and gone[0]["retired"] == "outline 200x50 is not the die slot of slot_a"


def test_a_kv_pc_record_needs_a_passing_clock_pin_check(tmp_path):
    L = lanes(tmp_path)
    (L / "PCCLK-CHECK.tsv").write_text("%s\tPASS\n%s\tFAIL\n%s\tPASS\n%s\tFAIL\n%s\tFAIL\n%s\tPASS\n" % ("a" * 64, "b" * 64, "c" * 64, "c" * 64, "e" * 64, "e" * 64))
    f = str(L / "COUNT-DO-NOT-COUNT.tsv")
    recs = [dict(top="kv3_pc", odb_sha="a" * 64), dict(top="dp_kv3_pc_x", odb_sha="b" * 64), dict(top="kv3_pc", odb_sha="c" * 64), dict(top="kv3_pc", odb_sha="d" * 64),
            dict(top="kv3_pcx", odb_sha="d" * 64), dict(top="kv3_pc", odb_sha="e" * 64)]
    kept, gone = R.split_pc_unchecked(recs, f)
    assert [r["odb_sha"][0] for r in kept] == ["a", "d"] and len(gone) == 4          # a: pass; kv3_pcx is no PC; b fail, c pass-then-fail, d never checked, e fail-then-pass (any FAIL holds)


# 9. lanes/SIGNED-EXCLUDE.tsv: a unit with a measured defect leaves the signed sets (the sign-off definition: no known defect)
def test_a_signed_exclude_row_takes_the_unit_out_of_the_signed_sets(tmp_path):
    L = lanes(tmp_path)
    (L / "SIGNED-EXCLUDE.tsv").write_text("# die\tunit\treason\nQC\tu1\tmeasured mismatch in its database\nKV\tk1\t\nS81\ts1\twhy\n")
    f = str(L / "COUNT-DO-NOT-COUNT.tsv")
    new = dict(plans=dict(q=dict(die="qwen_compute", signed_types={"u1": ["ref"], "u2": ["ref"]}, signed_designs={"u1#9": ["r"]}, signed_cores={}),
                          k=dict(die="qwen_kvsys", signed_types={"k1": ["ref"]}),             # empty reason: row ignored
                          s=dict(die="s81", signed_cores={"s1": ["ref"]})))
    out = R.exclude_known_defect_units(new, f)
    q = out["plans"]["q"]
    assert sorted(q["signed_types"]) == ["u2"] and q["signed_designs"] == {} and q["excluded_known_defect"] == {"u1": ["ref"], "u1#9": ["r"]}
    assert "k1" in out["plans"]["k"]["signed_types"] and out["plans"]["s"]["signed_cores"] == {} and "s1" in out["plans"]["s"]["excluded_known_defect"]
    assert R.exclude_known_defect_units(dict(plans={}), str(tmp_path / "none" / "x.tsv")) == dict(plans={})        # no table: nothing excluded


def test_a_stored_record_without_a_readable_date_needs_the_merged_drc(monkeypatch):
    import signed_store as SS
    monkeypatch.setattr(SS, "unblob", lambda b: b)
    plain = dict(generated="2026-12-05T00:00:00", corners=dict(tt=dict(macro_libs=[])))
    for gen in ("", None, "yesterday", "12/05/2026"):
        e = dict(id="e" * 64, scan=dict(generated=gen) if gen is not None else {}, signoff_json=plain)
        assert SS.stored_mgd_need(e) == "e" * 64, gen              # unreadable date: fail closed (even with no hard macro)
    assert SS.stored_mgd_need(dict(id="e" * 64, scan=dict(generated="2026-12-05T00:00:00"), signoff_json=plain)) is None


def test_a_database_with_a_failed_merged_drc_is_held_through_split_ported_holds(tmp_path):
    """the failed set reaches split_mgd from split_ported_holds: a FAIL row holds the database even when the record needs no check (an empty failed set would keep it)"""
    L = lanes(tmp_path)
    bad, good = "b" * 64, "a" * 64
    (L / "MERGED-DRC.tsv").write_text(mdrc_rows(vrow(good, "PASS"), vrow(bad, "FAIL")))
    for n in ("COUNT-DO-NOT-COUNT.tsv", "PCCLK-CHECK.tsv"):
        (L / n).write_text("")
    (L / "SLOT-OUTLINES.tsv").write_text("")
    (L / "DB-OUTLINE.tsv").write_text("")
    failing = dict(rec("epyc1", "/b/signoff.json", odb=bad, name="bad"), mgd_need="")
    fine = dict(rec("epyc1", "/g/signoff.json", odb=good, name="good"), mgd_need="")
    kept, gone = R.split_ported_holds([failing, fine], tmp_path)
    assert [r["name"] for r in kept] == ["good"] and [r["name"] for r in gone] == ["bad"] and gone[0]["retired"].startswith("KNOWN-DEFECT[C-MERGED-DRC]")


def test_a_stored_record_that_needs_the_merged_drc_is_flagged_and_an_undecodable_blob_fails_closed():
    import base64, gzip, zlib
    import signed_store as SS
    need = dict(generated="2026-12-05T00:00:00", checks=dict(merged_gds_drc=dict(verdict="NOT RUN")))
    blob = lambda d: base64.b64encode(gzip.compress(json.dumps(d).encode())).decode()
    mk = lambda sj: dict(id="e" * 64, scan=dict(generated="2026-12-05T00:00:00"), signoff_json=sj)
    assert SS.stored_mgd_need(mk(blob(need))) == "e" * 64                                  # a record that needs the check is flagged (never None for all)
    assert SS.stored_mgd_need(mk(blob(dict(generated="2026-12-05T00:00:00", corners=dict(tt=dict(macro_libs=[])))))) is None
    for bad in ("###not base64###", base64.b64encode(b"not gzip").decode(), base64.b64encode(zlib.compress(b"x")).decode(),
                base64.b64encode(gzip.compress(b"{not json")).decode(), base64.b64encode(gzip.compress(b"[1]")).decode(), None, ""):
        assert SS.stored_mgd_need(mk(bad)) == "e" * 64, bad                                 # cannot be decoded -> needs the check


# 9. COORD 12-24: split_ported_holds reads the counter's gate (load_gate_passed), so a WAIVED row in force releases the record of its database; every condition of the waiver still holds
def _waiver_tree(tmp_path, allow=True, ruled=True, direct=True, direct_flag=False, later=None):
    L = lanes(tmp_path)
    w, rid = "5" * 64, "c" * 64
    rows = [vrow(w, "WAIVED", rid=rid, where="epyc1:/w/signoff/")] + ([vrow(w, later, rid=rid, where="epyc1:/w/signoff/")] if later else [])
    (L / "MERGED-DRC.tsv").write_text(mdrc_rows(*rows))
    (L / "MDRC-WAIVER-ALLOW.tsv").write_text(("%s\tu\tOWNER 12-22 waived\tCOORD\t%s%s\n" % (w, "c" * 12, "\t+direct" if direct_flag else "")) if allow else "")
    (L / "MDRC-WAIVER-RULED.tsv").write_text(("%s\tu\n" % w) if ruled else "")
    (L / "COUNT-DIRECT.tsv").write_text(("epyc1\t/w/signoff.json\t%s\n" % ("c" * 12)) if direct else "")
    for n in ("COUNT-DO-NOT-COUNT.tsv", "PCCLK-CHECK.tsv", "SLOT-OUTLINES.tsv", "DB-OUTLINE.tsv"):
        (L / n).write_text("")
    r = rec("epyc1", "/w/signoff.json", odb=w, name="w"); r["mgd_need"] = "need"
    return r


def test_a_waived_database_in_force_is_kept_by_the_ported_holds(tmp_path):
    r = _waiver_tree(tmp_path)
    assert G.load_passed(tmp_path / "lanes" / "MERGED-DRC.tsv") == set()          # a WAIVED row is still no PASS for the measuring readers
    kept, gone = R.split_ported_holds([r], tmp_path)
    assert kept == [r] and gone == []
    kept, gone = R.split_ported_holds([r], tmp_path)                                # +direct allowlist line needs no COUNT-DIRECT row
    assert kept == [r]


@pytest.mark.parametrize("kw", [dict(allow=False), dict(ruled=False), dict(direct=False), dict(later="FAIL"), dict(later="LANDING-FAIL")])
def test_a_waiver_that_is_not_in_force_still_retires_the_record(tmp_path, kw):
    r = _waiver_tree(tmp_path, **kw)
    kept, gone = R.split_ported_holds([r], tmp_path)
    assert kept == [] and [x["name"] for x in gone] == ["w"], kw
    assert gone[0]["retired"].startswith(("MERGED-DRC-PENDING", "KNOWN-DEFECT[C-MERGED-DRC]"))


def test_a_later_fail_is_a_known_defect_not_only_pending(tmp_path):
    r = _waiver_tree(tmp_path, later="FAIL")
    kept, gone = R.split_ported_holds([r], tmp_path)
    assert gone[0]["retired"].startswith("KNOWN-DEFECT[C-MERGED-DRC]")           # load_failed is read first


def test_the_ported_holds_read_the_gate_loader():
    assert "gate.load_gate_passed(mgd_file)" in __import__("inspect").getsource(R.split_ported_holds)
