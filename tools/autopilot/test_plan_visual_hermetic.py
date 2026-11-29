"""G11: form_v3_sha256 is a hermetic content key: type row + die scalars + recipe file contents + overlay."""
import copy
import hashlib
import json

import pytest

import plan_visual_review as PVR

PLAN = {"schema": 3, "die": {"name": "d", "tech": "n3", "grid_um": 4, "outline_um": [100, 100], "label": "x"},
        "clock": {"big": [1, 2, 3]}, "partition_types": {"t1": {"outline_um": [10, 20], "hard_cores": []},
                                                         "t2": {"outline_um": [30, 40]}}}


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj))
    return str(path)


@pytest.fixture
def spec(tmp_path):
    src = tmp_path / "tree"
    side = write(src / "side.json", {"landing": 1})
    return {"die": "s81", "item": "t1", "kind": "type", "plan": write(tmp_path / "plan.json", PLAN),
            "gen_host": "localhost", "launch_plan_review_required": True, "src": str(src),
            "src_manifest_hash": "b" * 64, "gen_env": {"OT_FLOW_TAG": "x", "OT_FENCE_PATH": side},
            "gen_args": ["--clock-landing", side, "--hold-ff-margin", "0"]}


def req(spec, **kw):
    sha = hashlib.sha256(open(spec["plan"], "rb").read()).hexdigest()
    return PVR.request(spec, plan_sha=sha, **kw)


def v3(spec, **kw):
    return req(spec, **kw)["form_v3_sha256"]


def replan(spec, tmp_path, mutate, name="plan2.json"):
    plan = copy.deepcopy(PLAN)
    mutate(plan)
    return dict(spec, plan=write(tmp_path / name, plan))


def test_other_type_edit_keeps_v3_but_not_legacy(spec, tmp_path):
    other = replan(spec, tmp_path, lambda p: p["partition_types"]["t2"].update(outline_um=[31, 40]))
    assert v3(other) == v3(spec)
    assert req(other)["form_sha256"] != req(spec)["form_sha256"]
    assert v3(replan(spec, tmp_path, lambda p: p.update(clock={"big": [9]}), "p3.json")) == v3(spec)


def test_own_row_and_die_scalar_edit_change_v3(spec, tmp_path):
    assert v3(replan(spec, tmp_path, lambda p: p["partition_types"]["t1"].update(outline_um=[11, 20]))) != v3(spec)
    assert v3(replan(spec, tmp_path, lambda p: p["die"].update(grid_um=8), "p3.json")) != v3(spec)
    assert v3(replan(spec, tmp_path, lambda p: p["die"].update(label="y"), "p4.json")) == v3(spec)


def test_same_sidecar_other_path_keeps_v3(spec, tmp_path):
    base = v3(spec)
    side = spec["gen_args"][1]
    for new in (write(tmp_path / "tree_postbind_123" / "side.json", {"landing": 1}),
                write(tmp_path / "srv" / "rt" / "abc" / "side.json", {"landing": 1}),
                write(tmp_path / "anything" / "new" / "name.json", {"landing": 1})):
        moved = dict(spec, gen_env={"OT_FLOW_TAG": "other", "OT_FENCE_PATH": new}, gen_args=["--clock-landing", new, "--hold-ff-margin", "0"])
        assert v3(moved) == base
    assert side != new


def test_sidecar_content_change_changes_v3(spec, tmp_path):
    changed = write(tmp_path / "other" / "side.json", {"landing": 2})
    other = dict(spec, gen_args=["--clock-landing", changed, "--hold-ff-margin", "0"])
    assert v3(other) != v3(spec)
    other = dict(spec, gen_args=["--clock-landing", spec["gen_args"][1], "--hold-ff-margin", "1"])
    assert v3(other) != v3(spec)


def test_other_source_manifest_keeps_v3(spec):
    other = dict(spec, src_manifest_hash="c" * 64)
    assert req(other)["form_sha256"] != req(spec)["form_sha256"]
    assert v3(other) == v3(spec)
    with pytest.raises(ValueError):
        PVR.request(dict(spec, private={"lane": "x"}, src_manifest_hash=""), plan_sha="0" * 64)


def test_missing_type_has_no_v3(spec):
    assert "form_v3_sha256" not in req(dict(spec, item="nope"))


def row(request, form, decision, who="r"):
    return "\t".join(("2026-11-29", request["die"], request["item"], form, decision, "/img.png", "a" * 64, who, "finding")) + "\n"


def test_old_receipts_match_and_later_v3_bad_wins(spec, tmp_path):
    first = req(spec)
    moved = dict(spec, src="/new/tree", src_manifest_hash="d" * 64)
    second = req(moved)
    assert PVR.verdict(row(first, first["form_sha256"], "GOOD"), first) == "GOOD"
    assert PVR.verdict(row(first, first["legacy_form_sha256"] if "legacy_form_sha256" in first else first["form_sha256"], "GOOD"), first) == "GOOD"
    assert PVR.verdict(row(first, first["form_sha256"], "GOOD"), second) is None            # legacy receipt of another form
    good_v3 = row(first, first["form_v3_sha256"], "GOOD")
    assert PVR.verdict(good_v3, second) == "GOOD"                                            # hermetic receipt survives a re-seal
    ledger = row(first, first["form_sha256"], "GOOD") + row(second, second["form_v3_sha256"], "BAD")
    assert PVR.verdict(ledger, first) == "BAD"
    assert PVR.verdict(ledger, second) == "BAD"
    assert PVR.verdict(row(first, first["form_v3_sha256"], "BAD") + row(first, first["form_sha256"], "GOOD"), first) == "GOOD"


def test_plan_path_in_args_is_not_part_of_v3(spec, tmp_path):
    a = dict(spec, gen_args=spec["gen_args"] + ["--plan", spec["plan"]])
    other = replan(a, tmp_path, lambda p: p["partition_types"]["t2"].update(x=1))
    other["gen_args"] = spec["gen_args"] + ["--plan", other["plan"]]
    assert v3(other) == v3(a)


def test_b8_renderer_or_checker_change_changes_v3(spec, monkeypatch):
    a = v3(spec)
    monkeypatch.setattr(PVR, "v3_tool_digest", lambda: "c" * 64)
    assert v3(spec) != a
    monkeypatch.setattr(PVR, "v3_tool_digest", lambda: "")
    assert "form_v3_sha256" not in req(spec)                     # no renderer here: no hermetic key, the strict keys decide


def test_b8_directory_recipe_path_gives_no_v3(spec, tmp_path):
    d = tmp_path / "tree" / "sidecars"
    d.mkdir(parents=True)
    assert "form_v3_sha256" not in req(dict(spec, gen_args=["--clock-landing", str(d)]))
