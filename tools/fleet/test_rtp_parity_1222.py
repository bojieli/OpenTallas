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


def test_a_coord_dir_without_lanes_says_so(tmp_path):
    out = subprocess.run([sys.executable, "-c", "import release_tree_plan"], cwd=HERE, capture_output=True, text=True,
                         env=dict(os.environ, OT_COORD_DIR=str(tmp_path), PYTHONPATH=str(HERE / ".." / "autopilot")))
    assert "has no lanes/" in out.stderr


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


# 7. merged DRC: a record that needs it is held until a PASS of its exact database (or its sign-off) replaces the hold
def test_merged_drc_hold_until_a_pass_of_the_exact_database(tmp_path):
    v = lanes(tmp_path) / "MERGED-DRC.tsv"
    def row(odb, verdict, rid="r" * 64, where="epyc1:/k/signoff/"):
        return "\t".join([odb, rid, where, "qwen_compute", "u", verdict, "d", "2026-12-10"])
    a, b, c = "a" * 64, "b" * 64, "c" * 64
    v.write_text("\n".join([row(a, "PASS"), row(b, "FAIL"), row(c, "FAIL"), row(c, "PASS")]) + "\n")
    done, failed = G.load_passed(v), G.load_failed(v)
    assert failed == {b}                                                   # c failed, then PASSed: the PASS replaces the hold
    recs = [dict(rec("epyc1", "/k1/signoff.json", odb=x, name="n" + x[:2]), mgd_need=("n" + x) if x else "") for x in (a, b, c, "d" * 64)]
    recs.append(dict(rec("epyc1", "/k5/signoff.json", odb="e" * 64), mgd_need=""))      # needs no merged DRC
    kept, gone = R.split_mgd(recs, done, failed)
    assert sorted(r["odb_sha"][0] for r in kept) == ["a", "c", "e"]
    why = {r["odb_sha"][0]: r["retired"].split()[0] for r in gone}
    assert why == {"b": "KNOWN-DEFECT[C-MERGED-DRC]", "d": "MERGED-DRC-PENDING"}
    assert not R.split_mgd([dict(recs[3], mgd_need="")], done, failed)[1]  # no need, no hold


def test_the_remote_scan_marks_a_record_that_needs_the_merged_drc(tmp_path):
    import hashlib
    paths = []
    for name, gen, libs in (("new_hard", "2026-12-05T00:00:00", ["qfd_tile_nk_a0c_tt.lib"]), ("old_hard", "2026-11-01T00:00:00", ["qfd_tile_nk_a0c_tt.lib"]),
                            ("new_flat", "2026-12-05T00:00:00", [])):
        f = tmp_path / name / "signoff.json"; f.parent.mkdir()
        f.write_text(json.dumps(dict(name=name, verdict="SIGNED", generated=gen, face_guard=dict(top="t"), corners=dict(tt=dict(macro_libs=libs)))))
        paths.append(f)
    r = subprocess.run([sys.executable, "-c", R.SCAN_PY], input="\n".join(map(str, paths)) + "\n", capture_output=True, text=True, timeout=60, env=dict(os.environ, OT_SCAN_READ_S="0"))
    got = {x["name"]: x for x in json.loads(r.stdout.strip().splitlines()[-1])}
    assert got["new_hard"]["mgd_need"] == hashlib.sha256(paths[0].read_bytes()).hexdigest()
    assert "mgd_need" not in got["old_hard"] and "mgd_need" not in got["new_flat"]


def test_a_stored_record_that_needs_the_merged_drc_carries_mgd_need(monkeypatch):
    import signed_store as SS
    hard = dict(generated="2026-12-05T00:00:00", corners=dict(tt=dict(macro_libs=["qfd_tile_nk_a0c_tt.lib"])))
    monkeypatch.setattr(SS, "unblob", lambda b: b)
    e = dict(id="e" * 64, scan=dict(generated="2026-12-05T00:00:00"), signoff_json=hard)
    assert SS.stored_mgd_need(e) == "e" * 64
    assert SS.stored_mgd_need(dict(e, scan=dict(generated="2026-11-01T00:00:00"))) is None                      # before the rule
    assert SS.stored_mgd_need(dict(e, signoff_json=dict(hard, corners=dict(tt=dict(macro_libs=[]))))) is None   # no hard macro


def test_load_records_hands_the_counter_mgd_need(tmp_path):
    import signed_store as SS
    hard = dict(generated="2026-12-05T00:00:00", corners=dict(tt=dict(macro_libs=["qfd_tile_nk_a0c_tt.lib"])))
    def entry(eid, signoff):
        return dict(schema=SS.SCHEMA, id=eid, origin="h:/x/signoff.json", rows=[dict(die="d", kind="type", key="k")], scan=dict(name="n", top="t", generated="2026-12-05T00:00:00"),
                    aliases=["h:/x/signoff.json"], archive="/archive/x", files=[["srv/a/6_final.v", 1, "aa"]], signoff_json=signoff)
    SS.write_entry(entry("ab" * 32, SS.blob(hard)), str(tmp_path))
    recs, _ = SS.load_records(str(tmp_path))
    assert recs and recs[0].get("mgd_need") == "ab" * 32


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
