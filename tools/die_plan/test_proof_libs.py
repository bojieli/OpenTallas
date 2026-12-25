"""PROOF-LIBS (COORD 12-25): kits are timed with the proven libraries of the counted core databases (proof_libs.py)."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import proof_libs as PL  # noqa: E402
import signoff  # noqa: E402
import test_cp2 as T  # noqa: E402

REAL = json.loads((HERE / "fixtures/proof_libs_1225.json").read_text())
DB = "d" * 64


def sha(t):
    return hashlib.sha256(t.encode()).hexdigest()


def lib(core="ot_tcore", rise=400.0, rise2=100.0, pins=None, cell=None):
    """a library with every signal pin of test_cp2's LEF"""
    t = T.lib_text(rise, rise + 20, rise2).replace("ot_tcore", cell or core)
    more = pins if pins is not None else ["a[1]", "a[2]", "a[3]", "y[0]", "y[1]", "rst_n", "VDD", "VSS"]
    return t.replace("    bus(\"a\")", "".join(f'    pin("{p}") {{\n      capacitance : 1;\n    }}\n' for p in more) + "    bus(\"a\")").replace(
        'pin("a[0]")', '\n      pin("a[0]")')


OLD, OLD_FF, NEW, NEW_FF = lib(), lib(rise=300.0), lib(rise=470.0, rise2=130.0), lib(rise=350.0)


def make_store(path, proof=((("ot_tcore"), DB, NEW, NEW_FF, ""),), views=(("ot_tcore", sha(T.LEF), sha(T.LEF + "\n"), DB),)):
    path.mkdir(exist_ok=True)
    out = "core\tcounted_db_sha256\tff_sha256\ttt_sha256\thost_path\tnote\n"
    for core, db, tt, ff, note in proof:
        out += "\t".join((core, db, sha(ff), sha(tt), "x:/none_ff.lib", note)) + "\n"
        for c, t in (("tt", tt), ("ff", ff)):
            (path / sha(t)).mkdir(exist_ok=True)
            (path / sha(t) / f"{core}_{c}.lib").write_text(t)
    (path / "proof.tsv").write_text(out)
    (path / "views.tsv").write_text("# name\tbase\tsha\tdb\n" + "".join(f"{n}.lef\t{a}\t{b}\t{d}\n" for n, a, b, d in views))
    return path


def make_kit(path, tt=OLD, ff=OLD_FF, stage="2", latency=True):
    (path / "macros").mkdir(parents=True)
    (path / "macros/ot_tcore.lef").write_text(T.LEF)
    (path / "macros/ot_tcore_tt.lib").write_text(tt)
    (path / "macros/ot_tcore_ff.lib").write_text(ff)
    for f in ("ot_tcore_tt.lib", "ot_tcore_ff.lib"):
        os.utime(path / "macros" / f, (1000, 1000))
    (path / "stage").write_text(stage + "\n")
    if latency:
        row = dict(inst="u_c", module="ot_tcore", basis="legacy_etm_max_bound")
        (path / "core_latency.json").write_text(json.dumps(dict(rows=[dict(row, pin="clk", rise_ps=400.0, tap="clk_c0"), dict(row, pin="ck2", rise_ps=100.0, tap="grid")])))
        (path / "core_latency.txt").write_text("# head\nu_c clk 400 clk_c0\nu_c ck2 100 grid\n")
    return path


def cts(kit, name="4_cts.odb"):
    b = kit / "run/results/asap7/dp_x/base"
    b.mkdir(parents=True)
    (b / name).write_text("x")


@pytest.fixture
def world(tmp_path, monkeypatch):
    """a store, a kit and a hub that is a file: ssh is a stub"""
    monkeypatch.setenv("OT_PROOF_LIB_STORE", str(make_store(tmp_path / "store")))
    monkeypatch.setenv("OT_PROOF_LIB_MISSING", str(tmp_path / "host.tsv"))
    monkeypatch.delenv("OT_STAGE", raising=False)
    (tmp_path / "bin").mkdir()
    (tmp_path / "bin/ssh").write_text(f"#!/bin/sh\n[ -e {tmp_path}/down ] && exit 255\ncat >> {tmp_path}/hub.tsv\n")
    (tmp_path / "bin/ssh").chmod(0o755)
    monkeypatch.setenv("PATH", f"{tmp_path}/bin:{os.environ['PATH']}")
    return tmp_path


def run(kit, **kw):
    out = []
    return PL.check(kit, log=out.append, **kw), "\n".join(out)


# ---- the two real kits (shas) -------------------------------------------------------------------------------------
def real_store(tmp_path):
    s = tmp_path / "real"
    s.mkdir()
    cols = ("core", "counted_db_sha256", "ff_sha256", "tt_sha256", "host_path", "note")
    (s / "proof.tsv").write_text("\t".join(cols) + "\n" + "".join("\t".join(r[c] for c in cols) + "\n" for r in REAL["proof"]))
    (s / "views.tsv").write_text("".join("\t".join(v) + "\n" for v in REAL["views"]))
    return s


def children(kit):
    return dict(masters=[dict(master=r["core"], lef_sha256=r["lef_sha256"], odb_sha256=None, libs=dict(tt=r["tt"], ff=r["ff"])) for r in REAL[kit]])


def test_the_old_cbn_q00_kit_is_reported_and_the_repaired_su_kit_passes(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PROOF_LIB_STORE", str(real_store(tmp_path)))
    v = PL.signoff_verdict(children("red"))
    assert v["verdict"] == "FAIL"
    assert {c["core"]: c["status"] for c in v["cores"]} == {"qfd_tile_nk_a0c": "no_proof", **{c: "differs" for c in (
        "qc_cland_w515_n_d8_local32_codex", "qc_cland_w515_n_d8_nb_codex", "qc_cland_w515_n_d8_rsf_codex", "qc_cland_w517_s_d4_bci00_codex", "qc_cland_w517_s_d4_bci10_codex")}}
    v = PL.signoff_verdict(children("pass"))
    assert v["verdict"] == "PASS" and len(v["cores"]) == 6 and v["problems"] == []


def test_rows_marked_invalid_or_superseded_are_no_proof_and_two_libraries_for_one_database_neither():
    good, bad = PL.proof_index(REAL["proof"])
    assert not [r for r in good.values() if "__" in r["core"]] and [w for w in bad.values() if "invalid or superseded" in w]
    row = dict(core="a", counted_db_sha256=DB, tt_sha256="1" * 64, ff_sha256="2" * 64, note="dir name ends _DO_NOT_COUNT is QFD naming")
    assert PL.proof_index([row, dict(row)])[0][DB]["tt"] == "1" * 64
    good, bad = PL.proof_index([row, dict(row, tt_sha256="3" * 64)])
    assert good == {} and "different libraries" in bad[DB]
    for note in ("NOT VALID: built without a child", "INVALID", "other db of the same name, do not use"):
        assert PL.proof_index([dict(row, note=note)])[0] == {}
        assert PL.proof_index([dict(row, note=note), dict(row, tt_sha256="3" * 64)])[0][DB]["tt"] == "3" * 64


# ---- the kit check ------------------------------------------------------------------------------------------------
def test_a_kit_with_the_proven_libraries_passes_unchanged(world):
    k = make_kit(world / "k", NEW, NEW_FF)
    before = {f: (f.read_bytes(), f.stat().st_mtime_ns) for f in k.rglob("*") if f.is_file()}
    rc, out = run(k)
    assert (rc, out) == (0, "") and all((f.read_bytes(), f.stat().st_mtime_ns) == b for f, b in before.items())
    assert json.loads((k / "proof_libs.json").read_text())["cores"][0]["status"] == "proven" and not (world / "host.tsv").exists()


def test_a_differing_library_is_replaced_logged_and_the_latencies_follow(world):
    k = make_kit(world / "k")
    rc, out = run(k, goal="cts")
    assert rc == 0 and f"tt {sha(OLD)} -> {sha(NEW)}" in out and f"ff {sha(OLD_FF)} -> {sha(NEW_FF)}" in out
    f = k / "macros/ot_tcore_tt.lib"
    assert f.read_text() == NEW and (k / "macros/ot_tcore_ff.lib").read_text() == NEW_FF
    assert f.stat().st_mtime == 1000                                              # a newer library would make the flow start at synthesis
    assert (k / "macros_replaced" / sha(OLD) / f.name).read_text() == OLD
    assert (k / "core_latency.txt").read_text() == "# head\nu_c clk 400 clk_c0\nu_c ck2 130 grid\n"
    assert [r["rise_ps"] for r in json.loads((k / "core_latency.json").read_text())["rows"]] == [400.0, 130.0]
    rec = json.loads((k / "proof_libs.json").read_text())
    assert rec["cores"][0]["status"] == "replaced" and rec["latency_updates"][0]["new_ps"] == 130.0
    assert run(k)[0] == 0 and json.loads((k / "proof_libs.json").read_text())["cores"][0]["replaced"]["tt"] == dict(old=sha(OLD), new=sha(NEW))


def test_a_replacement_is_recorded_for_the_check_before_global_route(world):
    """LIB_EXCHANGE.json: what a lane recorded earlier stays, ours comes last; a kit that needs no replacement gets no record"""
    k = make_kit(world / "k")
    (k / "LIB_EXCHANGE.json").write_text(json.dumps([dict(time="t", why="a lane", libs=[])]))
    run(k)
    first, ours = json.loads((k / "LIB_EXCHANGE.json").read_text())
    assert first["why"] == "a lane"
    assert sorted((d["lib"], d["before"], d["after"]) for d in ours["libs"]) == [("ot_tcore_ff.lib", sha(OLD_FF), sha(NEW_FF)), ("ot_tcore_tt.lib", sha(OLD), sha(NEW))]
    run(k)
    assert len(json.loads((k / "LIB_EXCHANGE.json").read_text())) == 2
    run(make_kit(world / "k2", NEW, NEW_FF))
    assert not (world / "k2/LIB_EXCHANGE.json").exists()


def test_latencies_are_caught_up_after_a_run_that_stopped_half_way(world):
    k = make_kit(world / "k")
    txt, js = (k / "core_latency.txt").read_text(), (k / "core_latency.json").read_text()
    run(k)
    (k / "core_latency.txt").write_text(txt)
    (k / "core_latency.json").write_text(js)
    run(k)
    assert "ck2 130 grid" in (k / "core_latency.txt").read_text()


def test_a_latency_row_set_on_purpose_stays(world):
    k = make_kit(world / "k")
    for f in ("core_latency.txt", "core_latency.json"):
        (k / f).write_text((k / f).read_text().replace("ck2 100 ", "ck2 355 ").replace("100.0", "355.0"))
    run(k)
    assert "ck2 355 grid" in (k / "core_latency.txt").read_text()


def test_a_tap_offset_of_the_plan_that_the_proven_library_no_longer_supports_is_named(world):
    far = lib(rise=480.0)                                 # 430 to 480 ps; the plan's tap says 400
    make_store(world / "store", proof=(("ot_tcore", DB, far, NEW_FF, ""),))
    k = make_kit(world / "k")
    rc, out = run(k)
    assert rc == 0 and "u_c/clk" in out and "400 ps lies outside" in out
    assert json.loads((k / "proof_libs.json").read_text())["latency_drift"][0]["lib_min_ps"] == 430.0


@pytest.mark.parametrize("new, why", [(lib(cell="ot_other"), "is not the LEF macro"), (lib(pins=["a[1]", "a[2]", "a[3]", "y[0]", "rst_n"]), "missing in the library: y[1]"),
                                      (lib(pins=["a[1]", "a[2]", "a[3]", "y[0]", "y[1]", "rst_n", "zz"]), "missing in the LEF: zz")])
@pytest.mark.parametrize("stage", ["1", "2"])
def test_another_cell_or_other_pins_stop_in_every_stage_and_nothing_is_written(world, new, why, stage):
    make_store(world / "store", proof=(("ot_tcore", DB, NEW, new, ""),))        # TT fits, FF does not
    k = make_kit(world / "k", stage=stage)
    with pytest.raises(PL.ProofLibError, match="does not fit the staged LEF") as e:
        run(k)
    assert why in str(e.value) and (k / "macros/ot_tcore_tt.lib").read_text() == OLD
    p = subprocess.run([sys.executable, "-I", str(HERE / "proof_libs.py"), "check", str(k)], capture_output=True, text=True)
    assert p.returncode == PL.RC_STOP and "PROOF-LIBS FAIL" in p.stdout


@pytest.mark.parametrize("name", ["4_1_cts.odb", "4_cts.odb"])
def test_too_late_after_the_clock_tree(world, name):
    k = make_kit(world / "k")
    cts(k, name)
    rc, out = run(k)
    assert rc == PL.RC_STOP and "too late" in out and "--late" in out and (k / "macros/ot_tcore_tt.lib").read_text() == OLD
    (k / "stage").write_text("1\n")
    rc, out = run(k)
    assert rc == 0 and out.startswith("STAGE1-ADVISORY PROOF-LIBS") and (k / "macros/ot_tcore_tt.lib").read_text() == OLD
    assert run(k, late=True)[0] == 0 and (k / "macros/ot_tcore_tt.lib").read_text() == NEW


def test_report_writes_nothing(world):
    k = make_kit(world / "k")
    before = sorted(k.rglob("*"))
    rc, out = run(k, write=False)
    assert rc == PL.RC_STOP and "DIFFERS ot_tcore" in out and sorted(k.rglob("*")) == before and (k / "macros/ot_tcore_tt.lib").read_text() == OLD


# ---- identity -----------------------------------------------------------------------------------------------------
def test_the_name_alone_is_never_proof(world):
    k = make_kit(world / "k")
    (k / "macros/ot_tcore.lef").write_text(T.LEF + "# another view\n")
    rc, out = run(k)
    assert rc == 0 and "no proven library: ot_tcore" in out and (k / "macros/ot_tcore_tt.lib").read_text() == OLD
    (k / "macros/ot_tcore.odb.sha").write_text(DB + "\n")                                   # the sidecar names it
    assert run(k)[0] == 0 and (k / "macros/ot_tcore_tt.lib").read_text() == NEW


def test_a_sidecar_that_contradicts_the_lef_is_no_identity(world):
    k = make_kit(world / "k")
    (k / "macros/ot_tcore.odb.sha").write_text("e" * 64 + "\n")
    rc, out = run(k)
    assert rc == 0 and "the .odb.sha sidecar" in out and (k / "macros/ot_tcore_tt.lib").read_text() == OLD


def test_one_lef_for_two_databases_is_an_error(world):
    make_store(world / "store", views=(("ot_tcore", sha(T.LEF), "", DB), ("ot_tcore", sha(T.LEF), "", "e" * 64)))
    with pytest.raises(PL.ProofLibError, match="two databases"):
        run(make_kit(world / "k"))


def test_a_damaged_library_in_the_store_stops(world):
    (world / "store" / sha(NEW) / "ot_tcore_tt.lib").write_text(NEW + "x")
    with pytest.raises(PL.ProofLibError, match="does not have its sha256"):
        run(make_kit(world / "k"))


def test_generated_memories_are_not_asked_for(world):
    k = make_kit(world / "k", NEW, NEW_FF)
    for n in ("ot_sram_1r1w_64x8.lef", "ot_sram_1r1w_64x8_tt.lib"):
        (k / "macros" / n).write_text("MACRO x\n")
    assert run(k) == (0, "")


# ---- no proof row -------------------------------------------------------------------------------------------------
def test_no_proof_row_warns_in_a_build_and_goes_to_the_hub_list_once(world):
    make_store(world / "store", proof=())
    k = make_kit(world / "k")
    for _ in range(2):
        rc, out = run(k)
        assert rc == 0 and f"ot_tcore: no CORE-PROOF-LIBS row for this database; database {DB}" in out and "missing: a CORE-PROOF-LIBS row 'ot_tcore'" in out
    assert len((world / "hub.tsv").read_text().splitlines()) == 1 and (world / "hub.tsv").read_text() == (world / "host.tsv").read_text()
    assert json.loads((k / "proof_libs.json").read_text())["cores"][0]["status"] == "no_proof"


def test_a_hub_out_of_reach_does_not_fail_the_build(world):
    make_store(world / "store", proof=())
    (world / "down").write_text("")
    rc, out = run(make_kit(world / "k"))
    assert rc == 0 and "wait in the host's list" in out and DB in (world / "host.tsv").read_text()


def test_the_die_switch_stops_only_a_run_that_detail_routes(world):
    make_store(world / "store", proof=())
    k = make_kit(world / "k")
    (k / "proof_libs.json").write_text(json.dumps(dict(die="d", build_stop=True, cores=[])))
    assert run(k, goal="grt")[0] == 0
    rc, out = run(k, goal="route")
    assert rc == PL.RC_STOP and "PROOF-LIBS FAIL no proven library: ot_tcore" in out
    cts(k, "5_2_route.odb")
    assert run(k, goal="finish")[0] == 0                       # already routed: sign-off decides


def test_every_die_starts_with_the_build_stop_off(tmp_path, monkeypatch):
    table = json.loads((HERE / PL.STOP_FILE).read_text())
    assert set(table) == {"qwen_compute", "qwen_kvsys", "s81", "s81_head"} and not any(table.values())
    monkeypatch.setattr(PL, "HERE", tmp_path)
    (tmp_path / PL.STOP_FILE).write_text('{"s81": true, "x": "yes"}')
    assert PL.stop_switch("s81") and not PL.stop_switch("x") and not PL.stop_switch(None)


def test_the_list_is_ordered_by_use(world):
    f = world / "l.tsv"
    base = dict(utc="t", host="h", die="s81", stage="1", where="build", lef_sha256="l", reason="r")
    f.write_text("".join(PL._line(dict(base, kit=k, core=c, db_sha256=c, instances=n)) for k, c, n in
                         (("/w/a", "rare", 9), ("/w/a", "often", 2), ("/w/b", "often", 1), ("/v/b", "often", 1))))
    assert [r[:3] for r in PL.missing_table(f)] == [(2, 3, "often"), (1, 9, "rare")]


def test_an_absent_store_warns_and_does_not_stop(world, monkeypatch):
    monkeypatch.setenv("OT_PROOF_LIB_STORE", str(world / "none"))
    rc, out = run(make_kit(world / "k"))
    assert rc == 0 and "NOT compared" in out


# ---- sign-off -----------------------------------------------------------------------------------------------------
def kids(tt=NEW, ff=NEW_FF, core="ot_tcore"):
    return dict(masters=[dict(master=core, lef_sha256=sha(T.LEF), odb_sha256=None, libs=dict(tt=sha(tt), ff=sha(ff)))])


def test_signoff_verdict(world, monkeypatch):
    assert PL.signoff_verdict(kids())["verdict"] == "PASS"
    assert "ff " in PL.signoff_verdict(kids(ff=OLD_FF))["problems"][0]
    assert PL.signoff_verdict(kids(core="ot_sram_1r1w_64x8"))["verdict"] == "PASS"
    make_store(world / "store", proof=())
    assert PL.signoff_verdict(kids())["verdict"] == "FAIL"
    monkeypatch.setenv("OT_PROOF_LIB_STORE", str(world / "none"))
    assert PL.signoff_verdict(kids())["verdict"] == "NOT RUN"


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
@pytest.mark.parametrize("verdict, stops", [("PASS", False), ("FAIL", True), ("NOT RUN", True), (None, False)])
def test_signoff_is_not_signed_without_the_proven_libraries(verdict, stops, profile, monkeypatch):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    rec = dict(corners={}, inputs={})
    if verdict:
        rec["proven_libs"] = dict(verdict=verdict, problems=["core q has no row"])
    signoff.evaluate(rec)
    assert [r for r in rec["reasons"] if r.startswith("proven_libs")] == ([f"proven_libs: {verdict} core q has no row"] if stops else [])


def test_a_later_proof_row_clears_the_record_without_a_new_run(world, capsys):
    make_store(world / "store", proof=())
    rec = dict(name="x", corners={}, inputs={}, children=kids(), proven_libs=dict(verdict="FAIL", problems=["old"]))
    (world / "signoff.json").write_text(json.dumps(rec))
    signoff.main(["verdict", str(world / "signoff.json")])
    assert "proven_libs: FAIL" in capsys.readouterr().out
    make_store(world / "store")
    signoff.main(["verdict", str(world / "signoff.json")])
    assert "proven_libs" not in capsys.readouterr().out


# ---- the store ----------------------------------------------------------------------------------------------------
def test_fill_takes_only_files_with_the_listed_sha(tmp_path, monkeypatch):
    src = tmp_path / "src"
    src.mkdir()
    (src / "ot_tcore_tt.lib").write_text(NEW)
    (src / "ot_tcore_ff.lib").write_text(NEW_FF)
    (src / "bad_tt.lib").write_text("other")
    (src / "bad_ff.lib").write_text(NEW_FF)
    rows = [("ot_tcore", DB, sha(NEW_FF), sha(NEW), f"hub:{src}/ot_tcore_ff.lib", "ok"), ("bad", "e" * 64, sha(NEW_FF), sha(NEW), f"hub:{src}/bad_ff.lib", "ok")]
    (tmp_path / "p.tsv").write_text("core\tcounted_db_sha256\tff_sha256\ttt_sha256\thost_path\tnote\n" + "".join("\t".join(r) + "\n" for r in rows))
    (tmp_path / "v.tsv").write_text(f"# c\not_tcore.lef\t{sha(T.LEF)}\t\t{DB}\n")
    out = []
    assert PL.fill(tmp_path / "s", tmp_path / "p.tsv", tmp_path / "v.tsv", log=out.append) == 1 and "another file" in out[0]
    st = PL.Store(tmp_path / "s")
    assert set(st.proof) == {DB} and st.lib(st.proof[DB], "tt").read_text() == NEW
    assert subprocess.run(["sha256sum", "-c", "--quiet", "SHA256SUMS"], cwd=tmp_path / "s").returncode == 0


# ---- the wiring ---------------------------------------------------------------------------------------------------
def generate(d, monkeypatch, store):
    monkeypatch.setenv("OT_PROOF_LIB_STORE", str(store))
    _raw, plan, leaves, _ = T.cp2_pair(d)
    out = Path(d) / "pp"
    out.mkdir()
    (out / "leaves.sv").write_text(leaves)
    for t in plan["partition_types"].values():
        t["sources"] = [str(out / "leaves.sv")]
    return {k.name: k for k in gen_phys.write_phys(plan, Path(d) / "kits", str(HERE.parent.parent), proof=True)}


def test_generation_takes_the_proven_libraries_before_it_writes_the_latencies(tmp_path, monkeypatch, capsys):
    kits = generate(tmp_path, monkeypatch, make_store(tmp_path / "store"))
    src = kits["src"]
    assert (src / "macros/ot_tcore_tt.lib").read_text() == NEW and (src / "macros/ot_tcore_ff.lib").read_text() == NEW_FF
    rows = (src / "core_latency.txt").read_text().split("\n")
    assert "u_leaf.u_core clk 400 clk_c0" in rows and "u_leaf.u_core ck2 130 grid" in rows       # the plan's tap stays, the library's row follows
    rec = json.loads((src / "proof_libs.json").read_text())
    assert rec["cores"][0]["status"] == "replaced" and rec["cores"][0]["instances"] == 1 and rec["build_stop"] is False
    assert "OT_PROOF_LIBS REPLACED ot_tcore tt" in capsys.readouterr().out
    assert (src / "proof_libs.py").read_bytes() == (HERE / "proof_libs.py").read_bytes() and (src / "merged_drc_record.py").is_file()
    assert rec["latency_drift"] == [] and signoff.KIT_TOOL_DEPENDENCIES["proof_libs.py"] == ("merged_drc_record.py",)
    assert not (kits["mid"] / "proof_libs.json").exists()                                           # no inner core: nothing written


def test_generation_names_the_view_file_of_every_core(tmp_path, monkeypatch):
    """a kit step may rewrite the staged LEF; the file the plan names keeps the identity"""
    asked, real, ended, end = [], PL.stage_kit, [], PL.finish_latency
    monkeypatch.setattr(PL, "finish_latency", lambda kit, **kw: (ended.append((Path(kit).name, (Path(kit) / "core_latency.txt").is_file())), end(kit, **kw)))
    monkeypatch.setattr(PL, "stage_kit", lambda kit, **kw: (asked.append(kw), real(kit, **kw))[1])
    generate(tmp_path, monkeypatch, make_store(tmp_path / "store"))
    src = next(kw for kw in asked if kw["instances"])
    assert src["instances"] == {"ot_tcore": 1} and Path(src["sources"]["ot_tcore"]).read_text() == T.LEF
    assert ("src", True) in ended                                                                 # the tap offsets are compared once the rows exist


@pytest.mark.parametrize("proven", [True, False])
def test_a_sign_off_run_asks_for_the_proof_of_its_cores(tmp_path, monkeypatch, proven):
    """signoff.py run from end to end with the corner sessions and docker replaced"""
    import test_signoff_pg_connectivity as TP
    k = make_kit(tmp_path / "k", NEW if proven else OLD, NEW_FF)
    monkeypatch.setenv("OT_PROOF_LIB_STORE", str(make_store(tmp_path / "store")))
    corners = TP.record()["corners"]
    for c in ("tt", "ff"):
        corners[c]["macro_libs"] = [str(k / f"macros/ot_tcore_{c}.lib")]
    monkeypatch.setattr(TP, "record", lambda *a, **kw: dict(corners=corners))
    log = TP.SYN_PASS
    try:
        TP.test_cmd_run_runs_the_check_automatically(tmp_path, monkeypatch, log, "PASS")
    except AssertionError:
        pass                                                                                      # its own last lines judge other gates
    rec = json.loads((tmp_path / "out/signoff.json").read_text())
    assert rec["proven_libs"]["verdict"] == rec["checks"]["proven_libs"]["verdict"] == ("PASS" if proven else "FAIL")
    assert proven or (rec["verdict"] != "SIGNED" and "ot_tcore" in str(rec["reasons"]))


def test_generation_finds_a_core_by_the_view_a_kit_step_rewrote(tmp_path):
    k = make_kit(tmp_path / "k")
    (tmp_path / "view.lef").write_text(T.LEF)
    (k / "macros/ot_tcore.lef").write_text(T.LEF + "# cut back by a kit step\n")
    os.environ["OT_PROOF_LIB_STORE"] = str(make_store(tmp_path / "store"))
    try:
        PL.stage_kit(k, sources={"ot_tcore": tmp_path / "view.lef"}, log=lambda *_: None)
        assert (k / "macros/ot_tcore_tt.lib").read_text() == NEW
        assert run(k) == (0, "")                                                                 # the receipt keeps the identity
    finally:
        os.environ.pop("OT_PROOF_LIB_STORE")


def block():
    t = gen_phys.RUN_KIT
    a = t.index("# PROOF-LIBS block")
    return t[a:t.index("# KWRS-END", a)]


@pytest.mark.parametrize("fits", [True, False])
def test_run_kit_block(world, fits):
    make_store(world / "store", proof=(("ot_tcore", DB, NEW if fits else lib(cell="zz"), NEW_FF, ""),))
    k = make_kit(world / "k")
    sh = f'K={k}; GOAL=cts; {{\n{block()}\n}}; echo GOES-ON'
    p = subprocess.run(["bash", "-c", sh], capture_output=True, text=True)
    assert "GOES-ON" in p.stdout and (k / "macros/ot_tcore_tt.lib").read_text() == OLD           # a kit from before this tool stays as it is
    for n in ("proof_libs.py", "merged_drc_record.py", "view_sources.py"):
        (k / n).write_bytes((HERE / n).read_bytes())
    p = subprocess.run(["bash", "-c", sh], capture_output=True, text=True)
    if fits:
        assert "GOES-ON" in p.stdout and (k / "macros/ot_tcore_tt.lib").read_text() == NEW and "REPLACED" in p.stderr
    else:
        assert p.returncode == 18 and "GOES-ON" not in p.stdout and "does not fit" in (k / "FAIL_PREFLOOR").read_text()


def test_the_block_runs_before_the_flow_container():
    t = gen_phys.RUN_KIT
    assert t.index("# RESYNTH-GUARD block") < t.index("# PROOF-LIBS block") < t.index("kwrs_busfit.py")
