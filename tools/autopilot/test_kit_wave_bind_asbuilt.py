"""FLOW-STRIPBODY-R2 11-22: a private --bind-out carries the as-built manifest that bind read (kit_wave.bind_asbuilt)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


def test_bind_asbuilt_reads_the_bind_provenance_manifest(tmp_path):
    src, bo = tmp_path / "tree", tmp_path / "bind"
    (src / "p").mkdir(parents=True)
    bo.mkdir()
    (src / "p" / "asbuilt_vN.json").write_text("{}")
    (bo / "provenance_bind.json").write_text(json.dumps(dict(provenance=dict(manifest="p/asbuilt_vN.json"))))
    assert KW.bind_asbuilt(bo, src) == str(src / "p" / "asbuilt_vN.json")
    assert KW.bind_asbuilt(bo, None) is None                     # relative manifest, no tree: unknown
    assert KW.bind_asbuilt(tmp_path / "none", src) is None       # no provenance: keep the spec's asbuilt
    (bo / "provenance_bind.json").write_text(json.dumps(dict(provenance=dict(manifest="p/missing.json"))))
    assert KW.bind_asbuilt(bo, src) is None


def test_private_spec_does_not_shadow_the_ab_list():
    # efe70f16d3 named the manifest `ab` inside private_spec and the --ab loop then iterated its characters ("--ab '/'")
    import inspect
    src = inspect.getsource(KW.private_spec)
    assert "\n            ab = " not in src and "\n        ab = " not in src


def test_asbuilt_clock_landing_names_the_split_sidecar(tmp_path):
    src = tmp_path / "tree"
    (src / "p").mkdir(parents=True)
    (src / "p" / "eW_sidecar.json").write_text("{}")
    ab = src / "p" / "asbuilt_vN.json"
    ab.write_text(json.dumps(dict(clock_landing_table="p/eW_sidecar.json")))
    assert KW.asbuilt_clock_landing(ab, src) == str(src / "p" / "eW_sidecar.json")
    ab.write_text(json.dumps(dict()))
    assert KW.asbuilt_clock_landing(ab, src) is None
    assert KW.asbuilt_clock_landing(tmp_path / "none.json", src) is None


def test_bind_asbuilt_resolves_by_sha_when_a_stale_tree_sits_at_the_recorded_path(tmp_path):
    """FLOW-0930 F-05: the bind records the as-built at an absolute path; on another host an old tree sits there with other content"""
    import hashlib
    stale = tmp_path / "C1L" / "tree" / "physical" / "ab.json"
    stale.parent.mkdir(parents=True)
    stale.write_text('{"old": 1}')
    src = tmp_path / "launch" / "physical"
    src.mkdir(parents=True)
    good = src / "sub" / "ab.json"
    good.parent.mkdir()
    good.write_text('{"new": 1}')
    bo = tmp_path / "bind"
    bo.mkdir()
    (bo / "provenance_bind.json").write_text(json.dumps(dict(provenance=dict(manifest=str(stale)))))
    (bo / "native_topology.json").write_text(json.dumps(dict(asbuilt_sha256=hashlib.sha256(good.read_bytes()).hexdigest())))
    assert KW.bind_asbuilt(bo, tmp_path / "launch") == str(good)          # not the stale file at the recorded path
    (bo / "native_topology.json").write_text(json.dumps(dict(asbuilt_sha256="0" * 64)))
    assert KW.bind_asbuilt(bo, tmp_path / "launch") is None               # nothing matches the bind sha
    (bo / "native_topology.json").write_text(json.dumps(dict(asbuilt_sha256=hashlib.sha256(stale.read_bytes()).hexdigest())))
    assert KW.bind_asbuilt(bo, tmp_path / "launch") == str(stale)         # the file at the path IS the bind's: kept


def test_clock_landing_prefers_declared_external_base(tmp_path):
    src = tmp_path / "source"
    capsule = tmp_path / "capsule"
    manifests = capsule / "manifests"
    src.mkdir()
    manifests.mkdir(parents=True)
    legacy = src / "landing.json"
    legacy.write_text('{"stale": true}')
    exact = capsule / "landing.json"
    exact.write_text('{"exact": true}')
    manifest = manifests / "asbuilt.json"
    manifest.write_text(json.dumps({"base": "..", "clock_landing_table": "landing.json"}))

    assert KW.asbuilt_clock_landing(manifest, src) == str(exact)
    exact.unlink()
    assert KW.asbuilt_clock_landing(manifest, src) == str(legacy)

    exact.symlink_to(legacy)
    assert KW.asbuilt_clock_landing(manifest, src) is None


def test_clock_landing_snapshot_rejects_live_fallback(tmp_path):
    live = tmp_path / "live"
    live.mkdir()
    table = live / "landing.json"
    table.write_text("{}")
    root = tmp_path / "snaps" / ("a" * 40) / "root"
    capsule = root / "capsule"
    capsule.mkdir(parents=True)
    manifest = capsule / "asbuilt.json"
    manifest.write_text(json.dumps({"base": ".", "clock_landing_table": "landing.json"}))

    assert KW.asbuilt_clock_landing(manifest, live) is None
    captured = capsule / "landing.json"
    captured.write_text("{}")
    assert KW.asbuilt_clock_landing(manifest, live) == str(captured)
    captured.unlink()
    captured.symlink_to(table)
    assert KW.asbuilt_clock_landing(manifest, live) is None

    mirror = root / live.relative_to("/")
    mirror.mkdir(parents=True)
    (mirror / table.name).write_text("{}")
    manifest.write_text(json.dumps({"base": str(live), "clock_landing_table": str(table)}))
    assert KW.asbuilt_clock_landing(manifest, live) == str(mirror / table.name)


def _same(c, tr):
    return Path(c).is_file() and Path(tr).is_file() and Path(c).read_bytes() == Path(tr).read_bytes()


def test_postbind_copy_asbuilt_reads_the_identical_tree_file(tmp_path, capsys):
    """P-KIT-REBASE-POSTBIND-2 (cbx_q10__cl89936551 on epyc8): spec asbuilt in <tree>_postbind_<stamp>/ (bind provenance of a
    publish_apply post-bind), tree = src; the copy file is the tree's (hardlink) -> the kit reads the tree path"""
    rel = "physical/die_plan/qwen_compute/qc_start_1106/runtime/asbuilt_c1p_1125.json"
    tree, copy = tmp_path / "qc_join_77f2", tmp_path / "qc_join_77f2_postbind_1127090641"
    for r in (tree, copy):
        (r / rel).parent.mkdir(parents=True)
    (tree / rel).write_text('{"base": "../../../../.."}')
    import os
    os.link(tree / rel, copy / rel)
    assert KW.postbind_copy_asbuilt(str(copy / rel), str(tree), _same) == str(tree / rel)
    assert KW.postbind_copy_asbuilt(str(copy / rel), str(tree) + "/", _same) == str(tree / rel)
    assert "KW_ASBUILT_TREE" in capsys.readouterr().out


def test_postbind_copy_asbuilt_keeps_a_diverged_copy(tmp_path, capsys):
    rel = "physical/die_plan/x/asbuilt.json"
    tree, copy = tmp_path / "t", tmp_path / "t_postbind_1"
    for r, txt in ((tree, "{}"), (copy, '{"rewritten": 1}')):
        (r / rel).parent.mkdir(parents=True)
        (r / rel).write_text(txt)
    assert KW.postbind_copy_asbuilt(str(copy / rel), str(tree), _same) == str(copy / rel)
    assert "ASBUILT-COPY-DIVERGED" in capsys.readouterr().out
    # no content check available: never swap
    assert KW.postbind_copy_asbuilt(str(copy / rel), str(tree)) == str(copy / rel)


def test_postbind_copy_asbuilt_leaves_other_paths(tmp_path):
    tree = str(tmp_path / "t")
    never = lambda c, tr: (_ for _ in ()).throw(AssertionError("no check expected"))
    for a in (f"{tree}/p/a.json", f"{tree}_postbind_1/_postbind/out/asbuilt.json", f"{tree}_bind_1/asbuilt.json",
              str(tmp_path / "other" / "a.json"), "", None):
        assert KW.postbind_copy_asbuilt(a, tree, never) == a
    assert KW.postbind_copy_asbuilt(f"{tree}_postbind_1/p/a.json", "", never) == f"{tree}_postbind_1/p/a.json"


def test_kit_rtl_bind_mode_uses_the_postbind_normalised_asbuilt():
    import inspect
    src = inspect.getsource(KW._run_item)
    assert 'a = postbind_copy_asbuilt(kr["asbuilt"], src, ' in src and "cmp -s" in src
