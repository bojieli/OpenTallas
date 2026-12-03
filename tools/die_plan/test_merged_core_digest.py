"""SIGNOFF-INTEG 12-03 hole B: the merged-layout DRC judges exactly the core database the bound view was cut from (by sha256).
Identical pin metal never selects a core; a core GDS or an old verdict of another build does not count."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import merged_drc_record as R  # noqa: E402
import merged_gds_drc as M  # noqa: E402

MASTER = "ot_core"
PIN = ["M4", 0.0, 1.0, 0.1, 1.1]
VIEW = dict(size=[10, 10], origin=[0, 0], pins={"a": dict(use="SIGNAL", dir="INPUT", rects=[PIN])}, obs=[], insts=1)
SELF = dict(design=MASTER, die=[0, 0, 10, 10], bterms={"a": dict(use="SIGNAL", rects=[PIN])}, pg={})
A, B = b"build A", b"build B"
SHA_A, SHA_B = hashlib.sha256(A).hexdigest(), hashlib.sha256(B).hexdigest()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def record(tmp_path, monkeypatch, builds, source=SHA_B):
    """run merged_drc_record with the OpenROAD extraction and the KLayout run replaced; the view's provenance names `source`"""
    for name, data in builds:
        d = tmp_path / "cores" / ("%s__%s" % (MASTER, sha(data)[:8]))
        d.mkdir(parents=True)
        (d / "6_final.odb").write_bytes(data)
    parent = tmp_path / "rec"
    parent.mkdir()
    (parent / "6_final.odb").write_bytes(b"parent")
    (parent / "6_final.def").write_text("DEF")
    (parent / "signoff.json").write_text(json.dumps(dict(corners={c: dict(clock_endpoint_coverage=dict(
        models=[dict(master=MASTER, liberty_sha256=h * 64)])) for c, h in (("tt", "1"), ("ff", "5"))})))

    def extract(odb, out, mem_gb=48):
        out = Path(out)
        (out / "lef").mkdir(parents=True, exist_ok=True)
        if Path(odb).parent == parent:
            (out / "views.json").write_text(json.dumps(dict(design="top", views={MASTER: VIEW})))
            (out / "lef" / (MASTER + ".lef")).write_text("MACRO %s\nEND %s\n" % (MASTER, MASTER))
        (out / "self.json").write_text(json.dumps(SELF))
        return out

    def mgd(cmd, **kw):
        out = Path(cmd[cmd.index("--out") + 1])
        out.mkdir(parents=True, exist_ok=True)
        cores = dict(cmd[i + 1].split("=", 1) for i, x in enumerate(cmd) if x == "--core")
        got = {m: sha(Path(p).read_bytes()) for m, p in cores.items()}
        (out / "verdict.json").write_text(json.dumps(dict(verdict="PASS", core_sha256=got, core_db_sha256=got)))
        return 0

    registry = [dict(master=MASTER, dir="physical/views/b", lef_sha256="2" * 64, geom=None, lib_sha256=dict(tt="1" * 64, ff="5" * 64),
                     odb={source: ["odb.sha"]} if source else {})]
    monkeypatch.setattr(R, "extract", extract)
    monkeypatch.setattr(R.subprocess, "call", mgd)
    monkeypatch.setattr(R, "registry_for", lambda masters, path=None: registry, raising=False)
    R.main(["--odb", str(parent / "6_final.odb"), "--def", str(parent / "6_final.def"), "--cores", str(tmp_path / "cores"),
            "--out", str(tmp_path / "out")])
    return json.loads((tmp_path / "out" / "record.json").read_text())


def test_a_two_builds_with_identical_pins_the_view_names_one(tmp_path, monkeypatch):
    first = min((A, B), key=lambda d: sha(d))           # what the pin-match picker took: the first in name order
    other = B if first == A else A
    rec = record(tmp_path, monkeypatch, [("x", A), ("y", B)], source=sha(other))
    assert rec["verdict"] == "PASS", rec
    assert rec["static"][MASTER]["core"] == "%s__%s" % (MASTER, sha(other)[:8])
    assert rec["mgd"]["core_sha256"] == {MASTER: sha(other)}
    assert rec["static"][MASTER]["exact"] and rec["static"][MASTER]["core_odb_sha256"] == rec["static"][MASTER]["view_src_odb_sha256"]


def test_b_only_another_build_is_unverifiable_and_names_the_needed_digest(tmp_path, monkeypatch):
    rec = record(tmp_path, monkeypatch, [("x", A)])
    assert rec["verdict"] == "UNVERIFIABLE", rec
    assert "no matching core layout for %s:" % MASTER in rec["why"]
    assert "needs core %s odb sha256 %s" % (MASTER, SHA_B) in rec["why"]


def test_a_core_directory_name_is_not_its_content(tmp_path, monkeypatch):
    d = tmp_path / "cores" / (MASTER + "__0123abcd")
    d.mkdir(parents=True)
    (d / "6_final.odb").write_bytes(B)
    assert R.exact_candidate(MASTER, [str(tmp_path / "cores")], SHA_B)[0] == d


def test_view_without_source_digest_is_unverifiable(tmp_path, monkeypatch):
    rec = record(tmp_path, monkeypatch, [("x", A)], source=None)
    assert rec["verdict"] == "UNVERIFIABLE" and "no source-DB digest" in rec["why"], rec


LEF = "MACRO %s\n  CLASS BLOCK ;\n  SIZE 10 BY 10 ;\nEND %s\n" % (MASTER, MASTER)


def kit(tmp_path, monkeypatch, gds_db):
    mac = tmp_path / "kit" / "macros"
    mac.mkdir(parents=True)
    (mac / (MASTER + ".lef")).write_text(LEF)
    (mac / (MASTER + ".odb.sha")).write_text("%s %s\n" % (SHA_B, sha(LEF.encode())))
    (mac / (MASTER + ".gds")).write_bytes(b"GDS")
    if gds_db:
        (mac / (MASTER + ".gds.json")).write_text(json.dumps(dict(db_sha256=gds_db, view_lef_sha256=sha(LEF.encode()))))
    monkeypatch.setenv("OT_CORE_GDS_PACK", str(tmp_path / "pack"))
    monkeypatch.delenv("OT_VIEW_SOURCES", raising=False)
    return mac / (MASTER + ".lef")


def test_c_pack_gds_of_another_build_is_not_used(tmp_path, monkeypatch):
    lef = kit(tmp_path, monkeypatch, None)
    (lef.parent / (MASTER + ".gds")).unlink()
    pack = tmp_path / "pack"
    pack.mkdir()
    key = "%s__%s" % (MASTER, sha(LEF.encode())[:12])
    (pack / (key + ".gds")).write_bytes(b"GDS")
    meta = pack / (key + ".gds.json")
    meta.write_text(json.dumps(dict(db_sha256=SHA_A, view_lef_sha256=sha(LEF.encode()))))
    assert M.core_gds_of(str(lef)) is None
    meta.write_text(json.dumps(dict(db_sha256=SHA_B, view_lef_sha256=sha(LEF.encode()))))
    assert M.core_gds_of(str(lef)) == pack / (key + ".gds")


def test_c_gds_beside_the_view_needs_its_meta(tmp_path, monkeypatch):
    assert M.core_gds_of(str(kit(tmp_path, monkeypatch, None))) is None


def test_c_view_without_digest_takes_no_gds_producer_s_word(tmp_path, monkeypatch):
    lef = kit(tmp_path, monkeypatch, SHA_A)
    (lef.parent / (MASTER + ".odb.sha")).unlink()
    assert M.core_gds_of(str(lef)) is None


def test_d_existing_pass_judged_with_another_build_stops_counting(tmp_path, monkeypatch):
    kit(tmp_path, monkeypatch, SHA_A)                                  # the GDS (and the old verdict) are of build A, the view of B
    monkeypatch.setattr(M, "needs_gate", lambda lef: True)
    k = tmp_path / "kit"
    (k / "config.mk").write_text("export DESIGN_NAME = top\n")
    base = k / "run/results/asap7/top/base"
    base.mkdir(parents=True)
    (base / "6_final.def").write_text("DEF")
    (k / "merged_gds_drc").mkdir()
    v = dict(verdict="PASS", mode=M.FLAT_MODE, parent_def_sha256=sha(b"DEF"), deck_sha256=M.PINNED_BEOL_DECK_SHA256, deck="beol",
             halo_um=1.0, allow_empty="", tool_sha256=M.tool_sha256(), core_sha256={MASTER: sha(b"GDS")},
             core_db_sha256={MASTER: SHA_A})
    (k / "merged_gds_drc" / "verdict.json").write_text(json.dumps(v))
    assert M.gate_check(str(k))["verdict"] == "NOT RUN"
    (k / "macros" / (MASTER + ".odb.sha")).write_text("%s %s" % (SHA_A, sha(LEF.encode())))     # under a view cut from A it counts
    assert M.gate_check(str(k))["verdict"] == "PASS"


def test_geometry_key_of_a_committed_lef_equals_the_dumped_view():
    import view_sources as VS
    lef = ("MACRO m\n CLASS BLOCK ;\n ORIGIN 0 0 ;\n SIZE 10 BY 10 ;\n PIN a\n  DIRECTION INPUT ;\n  PORT\n   LAYER M4 ;\n"
           "    RECT 0 1 0.1 1.1 ;\n  END\n END a\n OBS\n  LAYER M2 ;\n   RECT 0 0 10 10 ;\n END\nEND m\n")
    dumped = dict(size=[10, 10], origin=[0, 0], pins=dict(a=dict(rects=[["M4", 0.0, 1.0, 0.1, 1.1]])), obs=[["M2", 0, 0, 10, 10]])
    assert VS.geom_of_lef(lef, "m") == VS.geom_of_view(dumped)
    assert VS.geom_of_lef(lef.replace("1.1 ;", "1.2 ;"), "m") != VS.geom_of_view(dumped)


def test_resolve_libraries_shared_by_two_builds_need_the_geometry():
    import view_sources as VS
    libs = dict(tt="t", ff="f")
    e = lambda geom, odb: dict(master="m", dir=geom, lef_sha256=geom, geom=geom, lib_sha256=dict(libs), odb=odb)
    reg = [e("g1", {SHA_A: ["odb.sha"]}), e("g2", {SHA_B: ["receipt"]})]          # repaired build with byte-identical libs
    assert VS.resolve("m", reg, libs, "g2")["odb"] == SHA_B
    assert VS.resolve("m", reg, libs, "spliced")["odb"] is None                     # ambiguous: no pick
    assert VS.resolve("m", reg[:1], libs, "spliced")["odb"] is None                 # a geometry that is no known view's
    got = VS.resolve("m", reg[:1], libs)
    assert got["odb"] == SHA_A and got["match"] == "lib-digest TT+FF"
    assert VS.resolve("m", reg[:1] + [e("g3", {})], libs, "g3")["odb"] is None      # the consumed view records none
    assert VS.resolve("m", reg[:1] + [e("g3", {})], libs, "spliced")["odb"] is None  # nor may the other view's digest stand in
    assert VS.resolve("m", reg[:1], dict(tt="t"), "spliced")["odb"] is None         # TT alone does not identify
    assert VS.resolve("m", reg[:1], dict(tt="t", ff="other"), "g1")["odb"] is None  # other libraries: another view
    assert VS.resolve("m", reg[:1], None, "g1")["odb"] is None                      # geometry alone never identifies
    assert VS.possible("m", reg, libs) == sorted([SHA_A, SHA_B])
    store = dict(e("signed-store:x", {SHA_B: ["signed-store export"]}), geom=None, lef_sha256=None, store=True)
    assert VS.resolve("m", reg[:1] + [store], libs, "spliced")["odb"] is None       # the store is judged with the views


def test_scan_reads_release_capsules_and_the_signed_store(tmp_path):
    import gzip
    import view_sources as VS
    lef = "MACRO m\n SIZE 1 BY 1 ;\nEND m\n"
    d = tmp_path / "results" / "capsule"
    d.mkdir(parents=True)
    (d / "m.lef").write_text(lef)
    (d / "PROVENANCE.json").write_text(json.dumps(dict(sha256={"6_final.odb": SHA_A, "m.lef": sha(lef.encode()),
                                                                "m_tc.lib": "1" * 64, "m_BC.lib": "2" * 64})))
    got = VS.scan_root(str(tmp_path), ["m"])[0]
    assert list(got["odb"]) == [SHA_A] and got["lib_sha256"] == dict(tt="1" * 64, ff="2" * 64)
    rid = "ab" + "0" * 62
    store = tmp_path / "store" / "records" / "ab"
    store.mkdir(parents=True)
    files = [["k/base/6_final.odb", 1, SHA_B], ["k/views/m_tt.lib", 1, "3" * 64], ["k/views/m_ff.lib", 1, "4" * 64],
             ["k/macros/m_tt.lib", 1, "9" * 64], ["x/repo/physical/v/m_tt.lib", 1, "8" * 64]]
    with gzip.open(store / (rid + ".json.gz"), "wt") as fh:
        json.dump(dict(id=rid, top="m", files=files), fh)
    out = VS.scan_store(str(tmp_path / "store"), {"m"})
    assert [(x["lib_sha256"], list(x["odb"])) for x in out] == [(dict(tt="3" * 64, ff="4" * 64), [SHA_B])]
    rid2 = "cd" + "0" * 62                                    # a view-only record: its database is named by the index
    (tmp_path / "store" / "records" / "cd").mkdir()
    with gzip.open(tmp_path / "store" / "records" / "cd" / (rid2 + ".json.gz"), "wt") as fh:
        json.dump(dict(id=rid2, top="m", files=[["v/views/m_tt.lib", 1, "6" * 64], ["v/views/m_ff.lib", 1, "7" * 64]]), fh)
    only = [x for x in VS.scan_store(str(tmp_path / "store"), {"m"}) if not x["odb"]]
    assert list(VS.resolve_index(only, {rid2: SHA_A})[0]["odb"]) == [SHA_A]
    view = dict(master="m", odb={}, signoff_sha256=rid[:12])
    assert list(VS.resolve_store([view], str(tmp_path / "store"))[0]["odb"]) == [SHA_B]


def test_scan_reads_every_digest_form(tmp_path):
    import view_sources as VS
    lef = "MACRO m\n SIZE 1 BY 1 ;\nEND m\n"

    def view(name, **files):
        d = tmp_path / "physical" / name
        d.mkdir(parents=True)
        (d / "m.lef").write_text(lef)
        for f, text in files.items():
            (d / f.replace("__", ".")).write_text(text)
    view("a", odb__sha=SHA_A)
    view("b", receipt__coregds__json=json.dumps(dict(master="m", lef_sha256=sha(lef.encode()), source_db=dict(sha256=SHA_B))))
    view("c", signoff__json="{}")
    view("d", gates__json=json.dumps(dict(id="export-view:" + "c" * 12)))
    view("e", provenance__json=json.dumps(dict(export=dict(signoff_sha256="d" * 64, files_sha256={"m.lef": "0" * 64}))))
    got = {e["dir"].split("/")[-1]: e for e in VS.scan_root(str(tmp_path), ["m"])}
    VS.resolve_index(got.values(), {sha(b"{}"): "5" * 64, "c" * 64: "6" * 64, "d" * 64: "7" * 64})
    assert {k: sorted(v["odb"]) for k, v in got.items()} == {"a": [SHA_A], "b": [SHA_B], "c": ["5" * 64], "d": ["6" * 64], "e": []}
    assert got["e"]["problems"]


import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _block_mode(monkeypatch):
    """these tests state the strict rules (stage 2); the stage-1 default is die_plan/test_merged_stage1_switch.py"""
    monkeypatch.setenv("OT_MDRC_UNIDENTIFIED", "block")
