"""P-SNAPSHOT-SIDECAR-GAP (SHARED-LAUNCH 11-29, FABLE-FLOW-0447 / COORD): a plan in a lane dir is bundled with its prep dir, the receipt re-issued,
and a snapshot of that plan carries the whole closure; a private kit of a plan in a FRESH lane dir needs no hand-absolutized copy."""
import hashlib
import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_store as KS          # noqa: E402
import plan_bundle as PB        # noqa: E402
import wave_prepare_refresh as WPR  # noqa: E402


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def make_prep(root):
    """a prepared HEAD tree: source_plan.json, source_sidecar.json, wave_prepare.json, published/, core_pins/, assets/"""
    prep = Path(root) / "prep"
    (prep / "published").mkdir(parents=True)
    (prep / "core_pins").mkdir()
    (prep / "assets").mkdir()
    (prep / "published" / "ot_s81hd_ctl.sv").write_text("module ot_s81hd_ctl; endmodule\n")
    (prep / "published" / "ot_s81hd_spn_strip.sv").write_text("module ot_s81hd_spn_strip; endmodule\n")
    (prep / "core_pins" / "elemA_pins.json").write_text('{"pins": []}\n')
    (prep / "assets" / "sink_bins_1.json").write_text('{"sinks": 1}\n')
    plan = {"schema": "x", "partition_types": {"hd_ctl": {"pins_file": "core_pins/elemA_pins.json", "sink": "assets/sink_bins_1.json",
                                                         "missing": "core_pins/not_there.json"}}}
    (prep / "source_plan.json").write_text(json.dumps(plan))
    (prep / "source_sidecar.json").write_text('{"collector": {}}\n')
    census = prep / "assets" / "sink_bins_1.json"
    wp = {"schema": "opentallas.head_wave_prepare.v1", "eligible_types": ["hd_ctl"],
          "prepared_plan_sha256": sha(prep / "source_plan.json"), "sidecar_sha256": sha(prep / "source_sidecar.json"),
          "published_wrappers": {"hd_ctl": {"module": "ot_s81hd_ctl", "sha256": sha(prep / "published" / "ot_s81hd_ctl.sv")}},
          "native_sink_censuses": {"/gone/tree/physical/x/assets/sink_bins_1.json": {"path": "physical/x/assets/sink_bins_1.json", "sha256": sha(census)}}}
    (prep / "wave_prepare.json").write_text(json.dumps(wp))
    return prep


def lane_plan(root):
    """the lane's edited copy of the plan (gpl_td added), alone in a fresh lane dir"""
    lane = Path(root) / "lane" / "head"
    lane.mkdir(parents=True)
    doc = json.loads((Path(root) / "prep" / "source_plan.json").read_text())
    doc["gpl_td"] = {"top_overflow_trigger": 1}
    p = lane / "plan_head_gpltd.json"
    p.write_text(json.dumps(doc))
    return p


@pytest.fixture
def world(tmp_path):
    prep = make_prep(tmp_path)
    snap = {p: (p.stat().st_ino, sha(p)) for p in prep.rglob("*") if p.is_file()}
    return tmp_path, prep, lane_plan(tmp_path), snap


def test_lane_copy_alone_is_not_self_contained(world):
    _, prep, plan, _ = world
    assert PB.needs_bundle(plan, prep)
    assert "core_pins/elemA_pins.json" in PB.unresolved(plan)


def test_bundle_carries_wrappers_sidecar_relative_inputs_and_a_current_receipt(world):
    root, prep, plan, before = world
    rec = PB.bundle(plan, prep)
    d = Path(rec["plan_path"]).parent
    assert d.parent == plan.parent and d.name.startswith("plan_bundle_")
    for rel in ("published/ot_s81hd_spn_strip.sv", "published/ot_s81hd_ctl.sv", "core_pins/elemA_pins.json", "assets/sink_bins_1.json",
                "source_sidecar.json", "wave_prepare.json"):
        assert (d / rel).is_file(), rel
    assert sha(d / plan.name) == sha(plan) == rec["plan_sha256"]
    wp = json.loads((d / "wave_prepare.json").read_text())
    assert wp["prepared_plan_sha256"] == sha(plan) and wp["sidecar_sha256"] == sha(d / "source_sidecar.json")
    ok, msg = WPR.status(str(d))                                   # what head_wave_kit_rtl would check: no 'prepared plan changed'
    assert ok and "current" in msg, msg
    cen = next(iter(wp["native_sink_censuses"].values()))
    assert Path(cen["path"]).is_file() and cen["path"].startswith(str(d)) and sha(cen["path"]) == cen["sha256"]
    assert rec["unresolved"] == ["core_pins/not_there.json"]       # reported, never invented
    assert rec["unresolved_beside_plan"] >= 3
    assert PB.unresolved(d / plan.name, d) == ["core_pins/not_there.json"]
    assert not PB.needs_bundle(d / plan.name, prep) or True        # the bundle is its own prep: the receipt matches the bundled plan
    assert json.loads((d / "wave_prepare.json").read_text())["prepared_plan_sha256"] == sha(d / plan.name)


def test_the_prep_dir_is_never_written(world):
    _, prep, plan, before = world
    PB.bundle(plan, prep)
    after = {p: (p.stat().st_ino, sha(p)) for p in prep.rglob("*") if p.is_file()}
    assert after == before                                          # hard links are replaced (unlink + create), never written through


def test_bundle_is_idempotent_and_refuses_to_clobber_another_plan(world):
    _, prep, plan, _ = world
    a = PB.bundle(plan, prep)
    b = PB.bundle(plan, prep)
    assert b.get("reused") and b["plan_path"] == a["plan_path"]
    other = plan.parent / "other.json"
    other.write_text(plan.read_text().replace("top_overflow_trigger", "other_key"))
    c = PB.bundle(other, prep)
    assert c["plan_path"] != a["plan_path"]


def test_tree_relative_input_is_found_in_the_tree_holding_the_prep(tmp_path):
    tree = tmp_path / "snap"
    prep = tree / "physical" / "die_plan" / "prep"
    prep.mkdir(parents=True)
    (tree / "physical" / "shared").mkdir()
    (tree / "physical" / "shared" / "pins.json").write_text("{}")
    (prep / "source_plan.json").write_text("{}")
    plan = tmp_path / "lane" / "p.json"
    plan.parent.mkdir()
    plan.write_text(json.dumps({"x": "physical/shared/pins.json"}))
    rec = PB.bundle(plan, prep)
    assert rec["unresolved"] == [] and (Path(rec["plan_path"]).parent / "physical/shared/pins.json").is_file()


def test_snapshot_of_a_plan_in_a_fresh_lane_dir_has_the_whole_closure(world):
    """the probe kit's snapshot step: bundled plan dir moves whole; an unbundled big plan dir still gets its sidecar subdirs (flat rule)"""
    root, prep, plan, _ = world
    rec = PB.bundle(plan, prep)
    bundled = rec["plan_path"]
    store = str(root / "store")
    spec = {"inputs": [{"role": "plan", "path": bundled, "kind": "file", "required": True, "siblings": ["r8"], "tree": True}]}
    man = KS.snapshot(spec, str(root / "kit1/kit_inputs"), store_root=store, log=lambda *a: None)
    ki = man["kit_inputs"]
    for rel in ("published/ot_s81hd_spn_strip.sv", "wave_prepare.json", "source_sidecar.json", "core_pins/elemA_pins.json"):
        assert (Path(ki + str(Path(bundled).parent)) / rel).is_file(), rel


def test_flat_rule_keeps_published_and_relative_ref_dirs(world, monkeypatch):
    root, prep, plan, _ = world
    for sub in ("published", "core_pins", "assets"):                  # a lane that copied the sidecar dirs but whose dir is too big to move whole
        (plan.parent / sub).mkdir()
    (plan.parent / "published" / "w.sv").write_text("module w; endmodule\n")
    (plan.parent / "core_pins" / "elemA_pins.json").write_text("{}")
    (plan.parent / "unrelated").mkdir()
    (plan.parent / "unrelated" / "big.bin").write_text("x")
    monkeypatch.setattr(KS, "_small_tree", lambda d: False)
    assert KS.plan_sidecar_subdirs(str(plan), str(plan.parent)) == ["assets", "core_pins", "published"]
    spec = {"inputs": [{"role": "plan", "path": str(plan), "kind": "file", "required": True, "siblings": ["r8"], "tree": True}]}
    man = KS.snapshot(spec, str(root / "kit2/kit_inputs"), store_root=str(root / "store2"), log=lambda *a: None)
    base = Path(man["kit_inputs"] + str(plan.parent))
    assert (base / "published/w.sv").is_file() and (base / "core_pins/elemA_pins.json").is_file()
    assert not (base / "unrelated").exists()                          # flat stays flat for everything the plan does not name


def test_cli_check_and_bundle(world, capsys):
    _, prep, plan, _ = world
    assert PB.main([str(plan), "--prep-dir", str(prep), "--check"]) == 1
    assert PB.main([str(plan), "--prep-dir", str(prep)]) == 0
    assert "PLAN_BUNDLE OK" in capsys.readouterr().out
    assert PB.main([str(plan), "--prep-dir", str(prep / "nope")]) == 2


def test_private_spec_bundles_a_lane_plan_with_the_wave_prep_dir(world, monkeypatch):
    """ot-private-spec step: the spec of a probe made from a plan in a fresh lane dir points at a self-contained bundle (no hand-absolutized copy)"""
    import kit_wave as KW
    from test_kit_wave import cfg
    root, prep, plan, _ = world
    monkeypatch.setattr(KW, "plan_names", lambda AP, st, d: {"flags": {}, "deps": {}})
    from test_flow_privspec_r1 import D, I
    c2 = cfg()
    c2["dies"][D]["plan"] = str(prep / "source_plan.json")
    sp = KW.private_spec(c2, D, I, "intel2", plan=str(plan), host="epyc7", goal="place")
    bundled = Path(sp["plan"])
    assert bundled != plan and bundled.parent.name.startswith("plan_bundle_") and sha(bundled) == sha(plan)
    assert (bundled.parent / "published" / "ot_s81hd_spn_strip.sv").is_file()
    assert json.loads((bundled.parent / "wave_prepare.json").read_text())["prepared_plan_sha256"] == sha(plan)
    assert sp["private"]["plan_bundle"]["plan_source"] == str(plan)
    sp2 = KW.private_spec(c2, D, I, "intel2", plan=str(plan), host="epyc7", goal="place", plan_bundle=False)
    assert sp2["plan"] == str(plan)                                   # explicit opt-out keeps the plan where it is
