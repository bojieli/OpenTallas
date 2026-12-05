"""QC-PARENT-ECO 12-05 (FABLE-REVIEW-R3 Q4): a sign-off record names the child views it was timed with (Liberty + LEF
sha256 per macro master, child ODB + record sha256 where proven), so a stale parent/child pairing is visible."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signoff as S  # noqa: E402


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def kit(tmp, masters=("lane0", "lane1")):
    m = tmp / "kit" / "macros"
    m.mkdir(parents=True)
    corners = {"tt": {"macro_libs": []}, "ff": {"macro_libs": []}}
    for name in masters:
        (m / f"{name}.lef").write_text(f"MACRO {name}\nEND {name}\n")
        for c in ("tt", "ff"):
            lib = m / f"{name}_{c}.lib"
            lib.write_text(f"library ({name}_{c}) {{ }}\n")
            corners[c]["macro_libs"].append(str(lib))
    return m, corners


def by_master(doc):
    return {r["master"]: r for r in doc["masters"]}


def test_libs_and_lef_are_always_recorded(tmp_path):
    m, corners = kit(tmp_path)
    doc = S.child_bindings(corners)
    assert doc["schema"] == "opentallas.signoff_children.v1" and doc["bound"] == 0 and doc["unbound"] == 2
    row = by_master(doc)["lane0"]
    assert row["libs"] == {"tt": sha(m / "lane0_tt.lib"), "ff": sha(m / "lane0_ff.lib")}
    assert row["lef_sha256"] == sha(m / "lane0.lef")
    assert row["odb_sha256"] is None and "no child_binding.json" in row["miss"]
    json.dumps(doc)                      # the block goes into signoff.json as is


def test_binding_file_names_the_child_odb(tmp_path):
    m, corners = kit(tmp_path)
    (m / "child_binding.json").write_text(json.dumps(dict(schema="opentallas.child_binding.v1", children={
        "lane0": dict(odb_sha256="c3" * 32, record_sha256="71" * 32,
                      libs={"tt": sha(m / "lane0_tt.lib"), "ff": sha(m / "lane0_ff.lib")})})))
    doc = S.child_bindings(corners)
    row = by_master(doc)
    assert row["lane0"]["odb_sha256"] == "c3" * 32 and row["lane0"]["record_sha256"] == "71" * 32
    assert row["lane1"]["odb_sha256"] is None and (doc["bound"], doc["unbound"]) == (1, 1)


def test_stale_binding_file_is_refused(tmp_path):
    """Q4 negative control: the binding names the OLD child Liberty, the kit consumed a NEW one -> no child is claimed"""
    m, corners = kit(tmp_path)
    (m / "child_binding.json").write_text(json.dumps(dict(children={
        "lane0": dict(odb_sha256="73" * 32, libs={"ff": "5c" * 32, "tt": sha(m / "lane0_tt.lib")})})))
    row = by_master(S.child_bindings(corners))["lane0"]
    assert row["odb_sha256"] is None and "names another Liberty" in row["miss"]


def test_signed_view_provenance_gives_record_and_odb(tmp_path):
    m, corners = kit(tmp_path, ("lane0",))
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"routed child")
    so = tmp_path / "signoff.json"
    so.write_text(json.dumps(dict(verdict="SIGNED")))
    (m / "lane0.provenance.json").write_text(json.dumps(dict(type="lane0", views_status="signoff", export=dict(
        signoff=str(so), signoff_sha256=sha(so), odb=str(odb), odb_not_newer_than_signoff=True,
        files_sha256={"lane0_tt.lib": sha(m / "lane0_tt.lib"), "lane0_ff.lib": sha(m / "lane0_ff.lib")}))))
    row = by_master(S.child_bindings(corners))["lane0"]
    assert row["odb_sha256"] == sha(odb) and row["record_sha256"] == sha(so) and "view provenance" in row["source"]
    (m / "lane0_ff.lib").write_text("library (regenerated) { }\n")      # the kit now consumes another FF Liberty
    (m / "lane0_tt.lib").write_text("library (regenerated_tt) { }\n")
    row = by_master(S.child_bindings(corners))["lane0"]
    assert row["odb_sha256"] is None and row["libs"]["ff"] == sha(m / "lane0_ff.lib")


def test_export_index_resolves_by_lib_sha(tmp_path, monkeypatch):
    m, corners = kit(tmp_path, ("lane0",))
    idx = tmp_path / "child_index.json"
    idx.write_text(json.dumps(dict(libs={sha(m / "lane0_ff.lib"): dict(record="71" * 32, odb_sha256="c3" * 32, element="lane0")})))
    monkeypatch.setenv(S.CHILD_INDEX_ENV, str(idx))
    row = by_master(S.child_bindings(corners))["lane0"]
    assert row["odb_sha256"] == "c3" * 32 and row["record_sha256"] == "71" * 32 and S.CHILD_INDEX_ENV in row["source"]
    monkeypatch.setenv(S.CHILD_INDEX_ENV, str(tmp_path / "absent.json"))
    assert by_master(S.child_bindings(corners))["lane0"]["odb_sha256"] is None


def test_no_macros_and_missing_files_never_raise(tmp_path):
    assert S.child_bindings({"tt": {"done": True}, "ff": {}})["masters"] == []
    assert S.child_bindings(None)["masters"] == []
    doc = S.child_bindings({"ff": {"macro_libs": [str(tmp_path / "gone_ff.lib")]}})
    assert doc["unbound"] == 1 and doc["masters"][0]["errors"]
