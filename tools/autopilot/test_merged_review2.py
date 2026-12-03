"""SIGNOFF-INTEG 12-03 second review (B-REVIEW2.md N1-N4, N6-N9)."""
import gzip
import hashlib
import importlib.util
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
import view_sources as VS  # noqa: E402

REPO = HERE.parent.parent
A, B, D = "a" * 64, "b" * 64, "d" * 64
LIBS = dict(tt="1" * 64, ff="5" * 64)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def entry(name, odb=None, geom=None, lef=None, **kw):
    return dict(master="m", dir=name, lef_sha256=lef or sha(name.encode()), geom=geom or name, lib_sha256=dict(LIBS),
                odb={odb: ["odb.sha"]} if odb else {}, signoff_sha256=None, **kw)


# ---- N1
def test_n1_equal_view_bytes_never_share_a_database():
    lef = sha(b"same")
    silent, named = entry("consumed", lef=lef, geom="g"), entry("copy", A, lef=lef, geom="g")
    assert VS.resolve("m", [silent, named], LIBS, "g", lef)["odb"] is None
    assert VS.resolve("m", [silent, named], LIBS, None, lef)["odb"] is None


def test_n1_three_records_with_byte_identical_exports_from_three_databases_are_ambiguous(tmp_path):
    store = tmp_path / "store/records"
    for i, db in enumerate((A, B, D)):
        rid = "%02d" % i + "0" * 62
        (store / rid[:2]).mkdir(parents=True)
        with gzip.open(store / rid[:2] / (rid + ".json.gz"), "wt") as fh:
            json.dump(dict(id=rid, top="m", files=[["k%d/run/base/6_final.odb" % i, 1, db], ["k%d/run/base/m.lef" % i, 1, "7" * 64],
                                                   ["k%d/run/base/m_tc.lib" % i, 1, LIBS["tt"]],
                                                   ["k%d/run/base/m_BC.lib" % i, 1, LIBS["ff"]]]), fh)
    got = VS.resolve("m", VS.scan_store(str(tmp_path / "store"), {"m"}), LIBS, None, "7" * 64)
    assert got["odb"] is None and got["candidates"] == sorted([A, B, D])


def test_n1_a_release_capsule_names_the_database_of_its_own_signoff_record_only():
    cap = entry("capsule", lef="1" * 64, geom="g")
    cap.update(odb={A: ["PROVENANCE.json sha256[6_final.odb]"]}, signoff_sha256="c" * 64)
    same_record = dict(entry("signed-store:x", lef="1" * 64, geom="g"), signoff_sha256="c" * 64, store=True)
    assert VS.resolve("m", [cap, same_record], LIBS, "g")["odb"] == A
    assert VS.resolve("m", [cap, dict(same_record, signoff_sha256="e" * 64)], LIBS, "g")["odb"] is None


HEAD = {"A": "85f5dcfd", "B": "11bcdd53"}


@pytest.mark.parametrize("el", sorted(HEAD))
def test_n1_the_head_element_view_copies_carry_their_capsule_database(el):
    m = "ot_s81hd_elem%s_cv" % el
    d = REPO / "results/die_head_1027/views" / m
    if not (d / (m + ".lef")).is_file():
        pytest.skip("view directory not in this checkout")
    side = (d / (m + ".odb.sha")).read_text().split()
    cap = json.loads((REPO / ("results/head_core_clockfreeze_release/elem%s_signed/PROVENANCE.json" % el)).read_text())["sha256"]
    assert side[0] == cap["6_final.odb"] and side[0].startswith(HEAD[el]) and side[1] == cap[m + ".lef"] == M.sha256_file(d / (m + ".lef"))
    assert (M.sha256_file(d / (m + "_tt.lib")), M.sha256_file(d / (m + "_ff.lib"))) == (cap[m + "_tc.lib"], cap[m + "_BC.lib"])


# ---- N2
def test_n2_a_geometry_or_lef_that_matches_no_known_view_is_not_named_by_the_libraries():
    reg = [entry("va", A, geom="gA")]
    assert VS.resolve("m", reg, LIBS, "gX")["odb"] is None
    assert VS.resolve("m", reg, LIBS, "gX", "9" * 64)["odb"] is None
    assert VS.resolve("m", reg, LIBS, None, "9" * 64)["odb"] is None
    assert VS.resolve("m", reg, LIBS, lambda: None)["odb"] is None                    # a LEF that cannot be compared
    unknown = dict(entry("s", A), geom=None, lef_sha256=None, store=True)
    assert VS.resolve("m", reg + [unknown], LIBS, "gX")["odb"] is None
    assert VS.resolve("m", reg, LIBS, "gA")["odb"] == A
    assert VS.resolve("m", reg, LIBS)["match"] == "lib-digest TT+FF"                  # nothing consumed to compare
    assert VS.resolve("m", [unknown], LIBS, "gX")["odb"] == A                         # no known geometry at all


# ---- N3: the committed NNfd views in the queue path, with the real signed-record store
NNFD = {"physical/die_plan/s81/pin_eol_fix_views_1129/dsfd_node_NNfd_1b30415d": "7446189f",
        "physical/die_plan/s81/pin_eol_fix_views_1203/dsfd_node_NNfd_78f50193": "8b35d3fe",
        "physical/die_plan/s81/pin_eol_fix_views_1203/dsfd_node_NNfd_63602bf2": "4bcf0ec3"}
RECORDS = {"42ebb17a": "8b35d3feaf5791000cf1f89cfbf3de54db3067520d4d21bf3cb146b152c7a8be",
           "b29e3350": "4bcf0ec3316bb26590502d6e3a7488c3c0241a28d8ffc3756837caf96ea678d8",
           "ca96825b": "7446189f8a77f8fb8c03b0e3b72bfb3a25fc1d72f77d12691c02e096f003d552",
           "62082918": "673d5d49" + "0" * 56}


def test_n3_every_committed_nnfd_view_resolves_uniquely_beside_the_real_store():
    store = Path(os.path.expanduser("~/coord/signed-store"))
    m = "dsfd_node_NNfd"
    if not (store / "records").is_dir() or not all((REPO / d / (m + ".lef")).is_file() for d in NNFD):
        pytest.skip("needs the hub signed-record store and the NNfd view directories")
    entries = VS.scan_root(str(REPO), [m])
    VS.resolve_store(entries, str(store))
    entries += VS.scan_store(str(store), {m})
    full = {}
    for e in entries:
        s = str(e.get("signoff_sha256") or "")
        if s[:8] in RECORDS:
            full[s] = RECORDS[s[:8]]
    VS.resolve_index(entries, full)                                   # as the queue does through the signed-export index
    for d, want in NNFD.items():
        lef = REPO / d / (m + ".lef")
        got = VS.resolve(m, entries, VS.kit_libs(lef, m), VS.geom_of_lef(lef.read_text(), m))       # no LEF bytes: queue path
        assert got["odb"] and got["odb"].startswith(want), (d, got["why"])


# ---- N4
def test_n4_a_view_served_from_the_git_view_cache_of_a_sparse_tree_still_names_its_database(tmp_path, monkeypatch):
    import cores
    import gen_phys
    repo = tmp_path / "repo"
    view = repo / "physical/views/core_a"
    view.mkdir(parents=True)
    lef = "MACRO core_a\n  SIZE 1 BY 1 ;\nEND core_a\n"
    (view / "core_a.lef").write_text(lef)
    (view / "core_a.odb.sha").write_text("%s %s\n" % (A, sha(lef.encode())))
    git = lambda *a: subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True,
                                    capture_output=True)
    git("init", "-q")
    git("add", "physical")
    git("commit", "-qm", "v")
    shutil.rmtree(repo / "physical")                                  # sparse: the view is only in the object store
    monkeypatch.setenv("OT_VIEW_CACHE", str(tmp_path / "cache"))
    monkeypatch.setenv("OT_VIEW_STORE", str(tmp_path / "nostore"))
    monkeypatch.delenv("OT_VIEW_SOURCES", raising=False)
    monkeypatch.delenv("OT_VIEW_TREE_SCAN", raising=False)
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    monkeypatch.setattr(VS, "scan_root", lambda *a: pytest.fail("walked the tree"))
    monkeypatch.setattr(VS, "geom_of_lef", lambda *a: pytest.fail("a kit generator needs no geometry"))
    f = cores.resolve("physical/views/core_a/core_a.lef", repo)
    assert str(f).startswith(str(tmp_path / "cache")) and f.is_file()
    kd = tmp_path / "kd"
    (kd / "macros").mkdir(parents=True)
    shutil.copyfile(f, kd / "macros/core_a.lef")
    assert gen_phys.name_core_databases(kd, [("core_a", f)], repo) == {"core_a": A}
    assert (kd / "macros/core_a.odb.sha").read_text().split() == [A, sha(lef.encode())]


# ---- N6
def test_n6_a_record_left_pending_shows_its_defect(tmp_path):
    spec = importlib.util.spec_from_file_location("record_defects", HERE.parent / "explorer/tools/record_defects.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    (tmp_path / "lanes").mkdir()
    (tmp_path / "signed-store").mkdir()
    (tmp_path / "lanes/MERGED-DRC.tsv").write_text(
        "\t".join([A, "r", "-", "s81_head", "hd_tile", "NONEXACT", "x", "2026-12-03", "", "nonexact:NONEXACT"]) + "\n")
    line = "\t".join(["s81_head", "hd_tile", "t", "r", "/a", "/home/x/s81_head/hd_tile/6_final.odb", "1", A, "", "", "ARCHIVED", "x"])
    got = m.defects(tmp_path, "head\n" + line, C.dnc_held_units, set())
    assert [d["class"] for e in got.values() for d in e["defects"]] == ["C-MERGED-DRC"]


# ---- N7
def test_n7_the_gate_defines_voiding_once():
    src = (HERE / "merged_drc_gate.py").read_text()
    assert src.count("def voided_pending(") == 1 and src.count("\nPROVEN_NONEXACT =") == 1


# ---- N8
def test_n8_a_sidecar_that_does_not_say_which_lef_is_refused(tmp_path):
    lef = tmp_path / "core_a.lef"
    lef.write_text("MACRO core_a\nEND core_a\n")
    (tmp_path / "core_a.odb.sha").write_text(A + "\n")
    got = M.view_source(str(lef))
    assert got[0] is None and "which LEF bytes" in got[1]
    (tmp_path / "core_a.odb.sha").write_text("%s %s note\n" % (A, M.sha256_file(lef)))
    assert M.view_source(str(lef)) == (A, None)


# ---- N9
def test_n9_a_core_rewritten_after_the_run_proves_nothing(tmp_path):
    run = tmp_path / "work/out/drc/s81__col__cccccccc"
    core = tmp_path / "work/core/ot_core__x"
    run.mkdir(parents=True)
    core.mkdir(parents=True)
    (core / "6_final.odb").write_bytes(b"core")
    (run / "record.json").write_text(json.dumps(dict(verdict="PASS", static=dict(ot_core=dict(core="ot_core__x")))))
    ns = {}
    exec(Path(VS.__file__).read_text().split('if __name__ == "__main__":')[0] + Q.AUDIT_REMOTE, ns := dict(__name__="x", __file__=VS.__file__))

    def judged():
        import contextlib
        import io
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            ns["audit_scan"](str(tmp_path / "work/out/drc"))
        return json.loads(out.getvalue())["static"]["ot_core"].get("judged_odb_sha256")
    t = os.path.getmtime(run / "record.json")
    os.utime(core / "6_final.odb", (t - 100, t - 100))
    assert judged() == sha(b"core")
    os.utime(core / "6_final.odb", (t + 100, t + 100))
    assert judged() is None


import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _block_mode(monkeypatch):
    """these tests state the strict rules (stage 2); the stage-1 default is die_plan/test_merged_stage1_switch.py"""
    monkeypatch.setenv("OT_MDRC_UNIDENTIFIED", "block")
