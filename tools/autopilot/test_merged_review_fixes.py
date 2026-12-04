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




def test_s3_5_a_run_of_another_parent_tool_or_later_date_is_not_this_rows_run():
    row = ["c" * 64, "r", "-", "s81", "col", "PASS", "", "2026-12-01", "t" * 12]
    ok = run_rec(row[0], judged=B)
    assert Q.run_of(row, [ok]) == [ok]
    for bad in (run_rec("d" * 64, judged=B), run_rec(row[0], judged=B, tool="u" * 12), run_rec(row[0], judged=B, date="2026-12-09"),
                dict(ok, parent_odb_sha256=None)):
        assert Q.run_of(row, [bad]) == []




# ---- COORD 12-03: a proven non-exact PASS leaves even an old record pending; unproven old ones keep counting


# ---- S1-5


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


# ---- S3-7


# ---- S3-1 / S3-3 / S3-4 / S2-4






def test_s2_4_the_signoff_bundle_ships_view_sources_with_the_record_job(tmp_path):
    import signoff
    assert "view_sources.py" in signoff.KIT_TOOL_DEPENDENCIES["merged_drc_record.py"]




# ---- S2-3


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

