"""SIGNOFF-INTEG 12-03 independent review (B-REVIEW.md): only content identifies a core; anything else is UNVERIFIABLE / NOT RUN."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "fleet", HERE.parent / "die_plan"):
    sys.path.insert(0, str(p))
import count_hourly as C  # noqa: E402
import merged_drc_gate as G  # noqa: E402
import merged_drc_queue as Q  # noqa: E402
import merged_gds_drc as M  # noqa: E402
import release_tree_plan as R  # noqa: E402
import type_status as T  # noqa: E402
import view_sources as VS  # noqa: E402

A, B = "a" * 64, "b" * 64
LIBS = dict(tt="1" * 64, ff="5" * 64)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def entry(name, odb=None, geom=None, lef=None, libs=LIBS, **kw):
    return dict(master="m", dir=name, lef_sha256=lef or sha(name.encode()), geom=geom or name, lib_sha256=dict(libs),
                odb={odb: ["odb.sha"]} if odb else {}, **kw)


# ---- S1-1: libraries shared by a view with and one without a digest
def test_s1_1_an_equal_library_view_without_a_digest_blocks_identification():
    reg = [entry("va", A), entry("vb")]                      # byte-identical libs, different LEF: consumed = vb or unknown
    assert VS.resolve("m", reg, LIBS, "vb")["odb"] is None
    assert VS.resolve("m", reg, LIBS, "spliced")["odb"] is None
    assert VS.resolve("m", reg, LIBS)["odb"] is None
    assert VS.resolve("m", reg, LIBS, "va")["odb"] == A      # the consumed geometry is the digested view
    assert VS.resolve("m", reg + [entry("va2", lef=sha(b"va"), geom="va")], LIBS, "va")["odb"] is None  # nor is a silent copy (N1)


# ---- S1-2: no Liberty in the sign-off record
def test_s1_2_geometry_alone_never_identifies():
    reg = [entry("va", A)]
    assert VS.resolve("m", reg, None, "va")["odb"] is None
    assert VS.resolve("m", reg, {}, "va", sha(b"va"))["odb"] == A                    # the LEF bytes do
    assert VS.possible("m", reg, None) == []


# ---- S1-7: the signed-record store is judged together with the committed views
def test_s1_7_a_conflicting_store_record_makes_the_view_ambiguous():
    store = dict(entry("signed-store:x", B, libs=LIBS), geom=None, lef_sha256=None, store=True)
    reg = [entry("va", A), store]
    for geom in ("va", "spliced", None):
        got = VS.resolve("m", reg, LIBS, geom)
        assert got["odb"] is None and got["candidates"] == [A, B], geom
    assert VS.resolve("m", [entry("va", A), dict(store, odb={A: ["s"]})], LIBS, "va")["odb"] == A


# ---- S1-3 / S2-2: kits carry the database of every core view; without it the gate is NOT RUN
LEF = "MACRO core_a\n  SIZE 1 BY 1 ;\nEND core_a\n"


def kit(tmp_path, monkeypatch, sidecar=False):
    monkeypatch.delenv("OT_VIEW_SOURCES", raising=False)
    monkeypatch.setenv("OT_CORE_GDS_PACK", str(tmp_path / "nopack"))
    k = tmp_path / "kit"
    mac = k / "macros"
    mac.mkdir(parents=True)
    (mac / "core_a.lef").write_text(LEF)
    (mac / "core_a.gds").write_bytes(b"GDS")
    (mac / "core_a.gds.json").write_text(json.dumps(dict(db_sha256=A, view_lef_sha256=sha(LEF.encode()))))
    if sidecar:
        (mac / "core_a.odb.sha").write_text("%s %s\n" % (A, sha(LEF.encode())))
    (k / "config.mk").write_text("export DESIGN_NAME = top\n")
    base = k / "run/results/asap7/top/base"
    base.mkdir(parents=True)
    (base / "6_final.def").write_text("DEF")
    return k


def test_s1_3_a_kit_without_a_registry_and_without_a_sidecar_is_not_run(tmp_path, monkeypatch):
    k = kit(tmp_path, monkeypatch)                                  # the GDS producer's own word is not the view's source
    monkeypatch.setattr(M, "needs_gate", lambda lef: True)
    assert M.core_gds_of(str(k / "macros/core_a.lef")) is None
    v = dict(verdict="PASS", mode=M.FLAT_MODE, parent_def_sha256=sha(b"DEF"), deck_sha256=M.PINNED_BEOL_DECK_SHA256, deck="beol",
             halo_um=1.0, allow_empty="", tool_sha256=M.tool_sha256(), core_sha256={"core_a": sha(b"GDS")},
             core_db_sha256={"core_a": A})
    (k / "merged_gds_drc").mkdir()
    (k / "merged_gds_drc/verdict.json").write_text(json.dumps(v))
    assert M.gate_check(str(k))["verdict"] == "NOT RUN"
    (k / "macros/core_a.odb.sha").write_text("%s %s\n" % (A, sha(LEF.encode())))
    assert M.gate_check(str(k))["verdict"] == "PASS"
    (k / "macros/core_a.odb.sha").write_text("%s %s\n" % (A, "0" * 64))              # written for other LEF bytes
    assert M.gate_check(str(k))["verdict"] == "NOT RUN"


def test_s3_2_a_refused_gds_on_a_view_that_needs_no_gate_is_a_problem_not_an_empty_macro(tmp_path, monkeypatch):
    k = kit(tmp_path, monkeypatch)
    (k / "macros/gated.lef").write_text("MACRO gated\nEND gated\n")
    (k / "macros/gated.gds").write_bytes(b"G")
    (k / "macros/gated.gds.json").write_text(json.dumps(dict(db_sha256=B, view_lef_sha256=sha(b"MACRO gated\nEND gated\n"))))
    (k / "macros/gated.odb.sha").write_text("%s %s" % (B, sha(b"MACRO gated\nEND gated\n")))
    monkeypatch.setattr(M, "needs_gate", lambda lef: "gated" in lef)
    monkeypatch.setattr(M, "run", lambda a: pytest.fail("must not run with a refused core GDS"))
    import argparse
    ns = argparse.Namespace(kit=str(k), out=None, halo_um=1.0, image="i", mem_gb=1, local=False, deck="beol", hier=False)
    assert M.kit_run(ns) == 2
    assert "core_a" in json.loads((k / "merged_gds_drc/verdict.json").read_text())["problems"][-1]


def test_s1_3_gen_phys_names_the_database_and_backfill_does_it_by_lef_bytes(tmp_path, monkeypatch):
    import gen_phys
    monkeypatch.delenv("OT_VIEW_SOURCES", raising=False)
    monkeypatch.setenv("OT_VIEW_STORE", str(tmp_path / "nostore"))
    view = tmp_path / "repo/physical/views/core_a"
    view.mkdir(parents=True)
    (view / "core_a.lef").write_text(LEF)
    (view / "core_a.gds").write_bytes(b"GDS")
    (view / "core_a.gds.json").write_text(json.dumps(dict(db_sha256=A, view_lef_sha256=sha(LEF.encode()), gds_sha256=sha(b"GDS"))))
    kd = tmp_path / "kd"
    (kd / "macros").mkdir(parents=True)
    shutil.copyfile(view / "core_a.lef", kd / "macros/core_a.lef")
    assert gen_phys.name_core_databases(kd, [("core_a", view / "core_a.lef"), ("ot_sram_1r1w_32x64_m1", view / "x.lef")],
                                        tmp_path / "repo") == {"core_a": A}
    assert (kd / "macros/core_a.odb.sha").read_text().split() == [A, sha(LEF.encode())]
    # an already generated kit: GDS copied, no .gds.json, no sidecar
    old = tmp_path / "old"
    (old / "macros").mkdir(parents=True)
    shutil.copyfile(view / "core_a.lef", old / "macros/core_a.lef")
    shutil.copyfile(view / "core_a.gds", old / "macros/core_a.gds")
    (old / "macros/other.lef").write_text("MACRO other\nEND other\n")
    (old / "macros/other.gds").write_bytes(b"?")
    got = {(m, s) for m, s, _ in VS.backfill(old, VS.entries_for(["core_a", "other"], tmp_path / "repo"))}
    assert ("core_a", "written") in got and ("core_a", "gds.json written") in got and ("other", "UNIDENTIFIED") in got
    assert not (old / "macros/other.odb.sha").exists()
    monkeypatch.setenv("OT_CORE_GDS_PACK", str(tmp_path / "nopack"))
    assert M.core_gds_of(str(old / "macros/core_a.lef")) == old / "macros/core_a.gds"
    changed = tmp_path / "changed"
    (changed / "macros").mkdir(parents=True)
    (changed / "macros/core_a.lef").write_text(LEF.replace("1 BY 1", "2 BY 2"))        # other bytes: never guessed
    assert [s for _, s, _ in VS.backfill(changed, VS.entries_for(["core_a"], tmp_path / "repo"))] == ["UNIDENTIFIED"]


def test_s2_2_a_receipt_with_source_odb_sha256_names_the_database_and_proves_its_gds(tmp_path):
    view = tmp_path / "repo/physical/views/core_a"
    view.mkdir(parents=True)
    (view / "core_a.lef").write_text(LEF)
    (view / "receipt.json").write_text(json.dumps(dict(master="core_a", source_odb_sha256=A,
                                                       files={"core_a.lef": sha(LEF.encode()), "core_a.gds": sha(b"GDS")})))
    old = tmp_path / "old"
    (old / "macros").mkdir(parents=True)
    (old / "macros/core_a.lef").write_text(LEF)
    (old / "macros/core_a.gds").write_bytes(b"GDS")
    got = [(s, d) for _, s, d in VS.backfill(old, VS.entries_for(["core_a"], tmp_path / "repo"))]
    assert got == [("written", A[:16]), ("gds.json written", A[:16])]
    assert json.loads((old / "macros/core_a.gds.json").read_text())["db_sha256"] == A


REPO = HERE.parent.parent
PROVEN = {
    "physical/die_plan/s81/pin_eol_fix_views_1129/dsfd_node_NNfd_1b30415d/dsfd_node_NNfd": "7446189f",
    "physical/die_plan/s81/coregds_views_1130/ot_v41_bf_col3_c/636e126ac57e/ot_v41_bf_col3_c": "92287216",
    "physical/die_plan/s81/sstn_realmetal_views_1129/ot_s81_sstn_base566/091bcfe9944d/ot_s81_sstn_base566": "f13e2df9",
    "physical/die_plan/s81/sstn_realmetal_views_1129/ot_s81_sstn_base566/53ac564401c2/ot_s81_sstn_base566": "f13e2df9",
    "physical/die_plan/s81/coregds_views_1130/dsfd_cfifo_crs4/61a548a2c002/dsfd_cfifo_crs4": "be76a1e3",
}


@pytest.mark.parametrize("stem", sorted(PROVEN))
def test_s2_2_committed_core_gds_name_their_database(stem, monkeypatch):
    if not (REPO / (stem + ".gds")).is_file():
        pytest.skip("view directory not in this checkout")
    monkeypatch.delenv("OT_VIEW_SOURCES", raising=False)
    meta = json.loads((REPO / (stem + ".gds.json")).read_text())
    lef, gds = REPO / (stem + ".lef"), REPO / (stem + ".gds")
    assert meta["db_sha256"].startswith(PROVEN[stem])
    assert meta["gds_sha256"] == M.sha256_file(gds) and meta["view_lef_sha256"] == M.sha256_file(lef)
    receipts = " ".join(p.read_text() for p in lef.parent.glob("receipt*.json"))
    assert meta["db_sha256"] in receipts and meta["gds_sha256"] in receipts          # the producer's record binds both
    master = M.macro_name(lef)
    res = VS.resolve(master, VS.scan_root(str(lef.parent), [master]), None, None, M.sha256_file(lef))
    assert res["odb"] == meta["db_sha256"]


# ---- S1-4: a directory name is not a database
def unit(odb):
    sig = {"generated": "2026-12-01T00:00:00+00:00", "corners": {c: {"macro_libs": ["/k/macros/ot_core_%s.lib" % c],
           "clock_endpoint_coverage": {"models": [{"master": "ot_core", "liberty_sha256": LIBS[c]}]}} for c in ("tt", "ff")}}
    return dict(die="s81", element="col", odb_sha=odb, record="rec" + odb, where="-", signoff=sig, dir="/nonexistent")


REG = [dict(entry("v", B, geom="g"), master="ot_core")]


def run_rec(odb, judged=None, name=B, tool="t" * 12, date="2026-12-01"):
    s = dict(core="ot_core__" + name[:8])
    if judged:
        s["judged_odb_sha256"] = judged
    return dict(name="s81__col__" + odb[:8], verdict="PASS", static={"ot_core": s}, geom={"ot_core": "g"},
                parent_odb_sha256=odb, tool=tool, date=date)


def test_s1_4_exact_only_from_the_judged_content(monkeypatch):
    u = unit("c" * 64)
    assert Q.classify(u, [run_rec(u["odb_sha"], name=B)], REG)[0] == "UNPROVEN"
    assert Q.classify(u, [run_rec(u["odb_sha"], judged=B)], REG)[0] == "EXACT"
    assert Q.classify(u, [run_rec(u["odb_sha"], judged=A)], REG)[0] == "NONEXACT"
    assert Q.classify(u, [run_rec(u["odb_sha"], judged=B), run_rec(u["odb_sha"], judged=A)], REG)[0] == "UNPROVEN"


def test_s3_5_a_run_of_another_parent_tool_or_later_date_is_not_this_rows_run():
    row = ["c" * 64, "r", "-", "s81", "col", "PASS", "", "2026-12-01", "t" * 12]
    ok = run_rec(row[0], judged=B)
    assert Q.run_of(row, [ok]) == [ok]
    for bad in (run_rec("d" * 64, judged=B), run_rec(row[0], judged=B, tool="u" * 12), run_rec(row[0], judged=B, date="2026-12-09"),
                dict(ok, parent_odb_sha256=None)):
        assert Q.run_of(row, [bad]) == []


def test_s3_5_an_old_run_is_bound_to_its_parent_by_the_def_its_verdict_judged(tmp_path, monkeypatch):
    row = ["c" * 64, "r", "-", "s81", "col", "PASS", "", "2026-12-01"]
    (tmp_path / "6_final.def").write_text("DEF")
    u = dict(dir=str(tmp_path), odb_sha=row[0])
    monkeypatch.setattr(Q, "STATE", tmp_path / "state")
    old = dict(run_rec(row[0], judged=B, tool=""), parent_odb_sha256=None, parent_def_sha256=sha(b"DEF"))
    assert Q.run_of(row, [old]) == [] and Q.run_of(row, [old], u) == [old]
    assert Q.run_of(row, [dict(old, parent_def_sha256="9" * 64)], u) == []
    assert Q.run_of(row, [dict(old, name="s81__col__dddddddd")], u) == []
    assert Q.run_of(row, [dict(old, parent_odb_sha256="d" * 64)], u) == []


# ---- COORD 12-03: a proven non-exact PASS leaves even an old record pending; unproven old ones keep counting
def test_a_proven_nonexact_pass_uncounts_an_old_record_and_an_unproven_one_does_not(tmp_path, monkeypatch):
    old = "2026-11-17T00:00:00+00:00"                       # before G.SINCE: counted without any PASS
    units = [dict(unit(o), odb_sha=o, record="r" + o[:2], signoff=dict(unit(o)["signoff"], generated=old), where="-")
             for o in (A, B, "c" * 64)]
    passes = [[u["odb_sha"], u["record"], "-", "s81", "col", "PASS", "", "2026-11-30"] for u in units]
    fail = [["c" * 64, "rcc", "-", "s81", "col", "FAIL", "x", "2026-11-30"]]
    found = [dict(unit=u, row=r, cls=c, per={"ot_core": [c, A, B]}, needs_pass=False, counted=True)
             for u, r, c in zip(units, passes, ("NONEXACT", "UNPROVEN", "NORECORD"))]
    added = [x.split("\t") for x in Q.nonexact_rows(found, "2026-12-04", unproven=True)]
    assert [x[0] for x in added] == [A] and A in added[0][6] and B in added[0][6]      # judged and bound digests in the row
    assert list(Q.audited(found, True)) == [A]
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    (lanes / "MERGED-DRC.tsv").write_text("".join("\t".join(r) + "\n" for r in passes + fail + added))
    assert G.voided_pending(lanes / "MERGED-DRC.tsv") == {A, "r" + A[:2]}
    monkeypatch.setattr(C, "COORD", tmp_path)
    head = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"
    rows = ["\t".join(["s81", "e%s" % o[:1], "t", "r" + o[:2], "/d", "/r", "1", o, "p", "/m%s" % o[:1], "ARCHIVED-BOTH", "x"])
            for o in (A, B)]
    idx = tmp_path / "idx.json"
    idx.write_text(json.dumps({"agidock_index_tsv": "\n".join([head] + rows), "agidock_signoffs": {
        "/m%s" % o[:1]: dict(units[0]["signoff"], verdict="SIGNED") for o in (A, B)}}))
    assert [r["sha256"] for r in C.archived_index_rows(idx)] == [B]
    assert "odb:" + A in C.stop_rows(tmp_path)[1]
    (lanes / "COUNT-DO-NOT-COUNT.tsv").write_text("")
    kept, held = R.split_dnc([dict(name=n, top="col", generated=n, scan_host="h", path="/" + n, odb_sha=o)
                              for n, o in (("a", A), ("b", B))], R.dnc_rows(lanes / "COUNT-DO-NOT-COUNT.tsv"))
    assert [r["name"] for r in held] == ["a"] and [r["name"] for r in kept] == ["b"]
    got = T.export_wait(dict(record="r" + A[:2], generated=old), {"r" + A[:2]: "col"}, G.effective_rows(passes + added), lambda r: False)
    assert got[0] == "merged-drc"
    (lanes / "MERGED-DRC.tsv").write_text("".join("\t".join(r) + "\n" for r in passes + added + [
        passes[0][:7] + ["2026-12-05", "t", "exact:ot_core=" + B]]))
    assert G.voided_pending(lanes / "MERGED-DRC.tsv") == set()


# ---- S1-5
@pytest.mark.parametrize("date", ["", "x", "12/04/2026", None])
def test_s1_5_an_unmarked_pass_without_a_readable_old_date_does_not_count(date):
    row = ["a1", "r", "-", "d", "e", "PASS", ""] + ([] if date is None else [date])
    assert G.effective_rows([row]) == []
    assert G.effective_rows([row[:7] + ["2026-12-01"]])


# ---- S1-6 / S3-8
def coord(tmp_path, ledger=True):
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    row = lambda o, r, el: "\t".join([o, r, "-", "s81_head", el, "FAIL", "x", "2026-12-01"]) + "\n"
    if ledger:
        (lanes / "MERGED-DRC.tsv").write_text(row(A, "ra", "one") + row(B, "rb", "two"))
    (lanes / "COUNT-DO-NOT-COUNT.tsv").write_text("".join(
        "INDEX:s81_head/%s/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC]: %s: fails\t2026-12-01\n" % (e, e) for e in ("one", "two")))
    return tmp_path


def test_s1_6_an_index_hold_that_cannot_be_resolved_stops_loudly(tmp_path, monkeypatch):
    c = coord(tmp_path, ledger=False)
    with pytest.raises(OSError):
        R.dnc_rows(c / "lanes/COUNT-DO-NOT-COUNT.tsv")
    with pytest.raises(OSError):
        C.stop_rows(c)
    monkeypatch.setattr(R, "_mdrc_gate", lambda: (_ for _ in ()).throw(RuntimeError("no gate")))
    with pytest.raises(RuntimeError):
        R.dnc_rows(c / "lanes/COUNT-DO-NOT-COUNT.tsv")


def test_s3_8_each_index_row_holds_its_own_records(tmp_path):
    rows = R.dnc_rows(coord(tmp_path) / "lanes/COUNT-DO-NOT-COUNT.tsv")
    assert R.dnc_hit(dict(odb_sha=B), rows)["dir"] == "s81_head/two/"


def test_s1_6_the_flat_hub_copy_finds_the_gate_beside_it(tmp_path):
    for f in ("fleet/release_tree_plan.py", "autopilot/merged_drc_gate.py"):
        shutil.copyfile(HERE.parent / f, tmp_path / Path(f).name)
    code = ("import ast,sys,pathlib; src=pathlib.Path('release_tree_plan.py').read_text(); t=ast.parse(src); "
            "f=[n for n in t.body if getattr(n,'name','')=='_mdrc_gate'][0]; ns={'pathlib':pathlib,'__file__':'release_tree_plan.py'}; "
            "exec(compile(ast.Module([f],[]),'x','exec'),ns); print(ns['_mdrc_gate']().VERDICTS)")
    assert subprocess.check_output([sys.executable, "-I", "-c", code], cwd=tmp_path, text=True).strip() == "lanes/MERGED-DRC.tsv"


# ---- S2-6: a later PASS clears a host:dir merged-DRC hold in the count
def test_s2_6_a_newer_pass_releases_a_host_hold(tmp_path):
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    row = lambda v: "\t".join([A, "r", "h:/k/signoff", "s81", "x", v, "", "2026-12-01", "t", "exact:m=" + B]) + "\n"
    (lanes / "MERGED-DRC.tsv").write_text(row("FAIL") + row("PASS"))
    (lanes / "COUNT-DO-NOT-COUNT.tsv").write_text("h:/k/signoff/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC]: x: fails\t2026-12-01\n")
    assert C.stop_rows(tmp_path)[1] == []
    line = "\t".join(["s81", "x", "t", "r", "/a", "/b", "1", A, "", "", "ARCHIVED-BOTH", "h:/k/signoff/signoff.json"])
    assert C.dnc_held_units(tmp_path, [line], ledger=tmp_path / "none") == set()


# ---- S3-7
def test_s3_7_an_old_row_without_a_record_sha_is_matched_by_its_signoff_dir():
    rows = [[A, "", "h:/k/signoff", "s81", "x", "FAIL", "bad", "2026-12-01"]]
    got = T.export_wait(dict(record="r", path="/k/signoff/signoff.json", generated="2026-11-01T00:00:00+00:00"), {"r": "x"}, rows,
                        lambda r: False)
    assert got[0] == "merged-drc" and "FAIL" in got[1]


# ---- S3-1 / S3-3 / S3-4 / S2-4
def test_s3_1_the_tool_hash_covers_view_sources(tmp_path, monkeypatch):
    before = M.tool_sha256()
    other = tmp_path / "view_sources.py"
    other.write_bytes(Path(VS.__file__).read_bytes() + b"#")
    monkeypatch.setattr(M.VS, "__file__", str(other))
    assert M.tool_sha256() != before


def test_s3_3_a_kit_never_walks_a_guessed_tree(monkeypatch):
    monkeypatch.delenv("OT_VIEW_SOURCES", raising=False)
    monkeypatch.setattr(VS, "scan_root", lambda *a: pytest.fail("walked a tree nobody named"))
    assert M._view_registry("ot_core") == []
    import merged_drc_record as MDR
    assert MDR.registry_for(["ot_core"]) == []


def test_s3_4_ledger_dates_are_utc(monkeypatch):
    monkeypatch.setenv("TZ", "Etc/GMT+12")
    import time
    time.tzset()
    try:
        assert Q.utc_date(1764806400 + 3600) == "2025-12-04"
    finally:
        monkeypatch.delenv("TZ")
        time.tzset()


def test_s2_4_the_signoff_bundle_ships_view_sources_with_the_record_job(tmp_path):
    import signoff
    assert "view_sources.py" in signoff.KIT_TOOL_DEPENDENCIES["merged_drc_record.py"]


def test_s3_6_a_newer_verdict_keeps_the_audit_from_voiding(tmp_path):
    coordd = tmp_path / "home/coord"
    (coordd / "lanes").mkdir(parents=True)
    (coordd / "bin").mkdir()
    (coordd / "bin/coord-commit.sh").write_text("#!/bin/sh\necho ok\n")
    os.chmod(coordd / "bin/coord-commit.sh", 0o755)
    old = "\t".join([A, "r", "-", "d", "e", "PASS", "", "2026-12-01"])
    newer = "\t".join([A, "r", "-", "d", "e", "PASS", "", "2026-12-04", "t", "exact:m=" + B])
    (coordd / "lanes/MERGED-DRC.tsv").write_text(old + "\n" + newer + "\n")
    void = "\t".join([A, "r", "-", "d", "e", "NONEXACT", "x", "2026-12-04", "", "nonexact:NONEXACT"])

    def hub(guard):
        payload = json.dumps(dict(rows=[void], dnc=[], guard=guard))
        return subprocess.run([sys.executable, "-I", "-c", Q.HUB_PY], input=payload, capture_output=True, text=True, check=True,
                              env=dict(os.environ, HOME=str(tmp_path / "home"))).stdout
    assert "skipped-changed 1" in hub({A: old}) and "NONEXACT" not in (coordd / "lanes/MERGED-DRC.tsv").read_text()
    assert "added 1" in hub({A: newer})


# ---- S2-3
def test_s2_3_a_stale_core_copy_is_replaced(tmp_path, monkeypatch):
    src, dst = tmp_path / "src", tmp_path / "work/core/m__x"
    src.mkdir()
    dst.mkdir(parents=True)
    (src / "6_final.odb").write_bytes(b"right")
    (dst / "6_final.odb").write_bytes(b"stale")
    monkeypatch.setattr(Q, "SSH", ["bash", "-c", 'shopt -u patsub_replacement 2>/dev/null; eval "$2"', "x"])
    Q.push(str(src), str(dst))
    assert (dst / "6_final.odb").read_bytes() == b"right"
    monkeypatch.setattr(Q, "STATE", tmp_path / "state")
    d = sha(b"right")
    assert list(Q.core_offer({"m": [d]}, [dict(odb_sha=d, dir=str(src))], store=tmp_path / "none")) == ["m__" + d]


# ---- S2-1 / S4-3: the cron's real bootstrap order, from an empty runner directory
def test_s2_1_cron_bootstraps_a_runner_copy_without_view_sources(tmp_path):
    bare = tmp_path / "bare"
    bare.mkdir()
    for f in ("merged_drc_queue.py", "merged_drc_gate.py"):
        shutil.copyfile(HERE / f, bare / f)
    out = subprocess.check_output([sys.executable, "-I", str(bare / "merged_drc_queue.py"), "tool-files"], text=True)
    assert "die_plan/view_sources.py" in out.split()
    d, fake = tmp_path / "runner", tmp_path / "bin"
    d.mkdir()
    fake.mkdir()
    (fake / "scp").write_text('#!/bin/bash\nsrc=${@: -2:1}; dst=${@: -1}\ncp "%s/${src#*:*/tools/}" "$dst"\n' % HERE.parent)
    os.chmod(fake / "scp", 0o755)
    got = subprocess.run(["bash", str(HERE / "merged_drc_cron.sh")], capture_output=True, text=True, timeout=120,
                         env=dict(os.environ, PATH="%s:%s" % (fake, os.environ["PATH"]), OT_MDRC_DIR=str(d), OT_MDRC_ARGS="tool-files"))
    assert got.returncode == 0, got.stdout + got.stderr
    assert (d / "view_sources.py").is_file() and (d / "merged_drc_record.py").is_file() and "fetch failed" not in got.stdout
    assert "fetch die_plan/view_sources.py" in (HERE / "merged_drc_cron.sh").read_text()


def test_s2_2_qbank_s_prov_view_names_the_database_of_its_signoff_record(monkeypatch):
    d = REPO / "physical/die_plan/s81/cores/views/dsfd_qbank_S_prov_1101"
    if not (d / "dsfd_qbank_S.lef").is_file():
        pytest.skip("view directory not in this checkout")
    side = (d / "dsfd_qbank_S.odb.sha").read_text().split()
    assert side[1] == M.sha256_file(d / "dsfd_qbank_S.lef") and M.sha256_file(d / "signoff.json") in " ".join(side)
    res = VS.resolve("dsfd_qbank_S", VS.scan_root(str(d), ["dsfd_qbank_S"]), VS.kit_libs(d / "dsfd_qbank_S.lef", "dsfd_qbank_S"),
                     None, side[1])
    assert res["odb"] == side[0] and res["odb"].startswith("21dc0752") and res["match"] == "LEF bytes"


import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _block_mode(monkeypatch):
    """these tests state the strict rules (stage 2); the stage-1 default is die_plan/test_merged_stage1_switch.py"""
    monkeypatch.setenv("OT_MDRC_UNIDENTIFIED", "block")
