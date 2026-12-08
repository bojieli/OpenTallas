"""OWNER 12-08 admission by routing layer: M9 free; M10+ old tech never; stack13 M10/M11 by exception list or probe mark"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_m12_hold as H

BUILD = ["bash", "run_kit.sh", "route"]


def kit(tmp_path, layer, tech="stack13", name="unit_a"):
    k = tmp_path / ("%s_%d" % (tech, layer)) / name
    k.mkdir(parents=True)
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M2\noverride export MAX_ROUTING_LAYER = M%d\noverride export TECH_LEF = /work/%s.lef\n" % (layer, tech))
    return str(k)


def allow(tmp_path, monkeypatch, *units):
    f = tmp_path / "exc.tsv"
    f.write_text("die\tunit\tfix\n" + "".join("KV\t%s\tx\n" % u for u in units))
    monkeypatch.setattr(H, "EXCEPTIONS", str(f))
    monkeypatch.delenv("OT_LAYER_PROBE", raising=False)


def test_m9_free_old_tech_never(tmp_path, monkeypatch):
    allow(tmp_path, monkeypatch, "unit_a")
    assert H.refusal(kit(tmp_path, 9, "stack14"), BUILD) == ""
    assert "not stack13" in H.refusal(kit(tmp_path, 10, "stack14"), BUILD)
    assert H.refusal(kit(tmp_path, 12, "stack14"), BUILD, env={"OT_LAYER_PROBE": "1"})


def test_stack13_m11_only_listed_units(tmp_path, monkeypatch):
    allow(tmp_path, monkeypatch, "unit_a")
    assert H.refusal(kit(tmp_path, 11), BUILD) == ""
    assert "EXCEPTIONS" in H.refusal(kit(tmp_path, 10, name="unit_b"), BUILD)
    assert "die PG" in H.refusal(kit(tmp_path, 12), BUILD)


def test_marked_probe_records_and_die_pass(tmp_path, monkeypatch):
    allow(tmp_path, monkeypatch)
    k = kit(tmp_path, 11)
    assert H.refusal(k, BUILD)
    assert H.refusal(k, ["python3", "signoff.py", "stage1"]) == "" and H.refusal(k, BUILD, die=True) == ""
    open(os.path.join(k, "LAYER_PROBE"), "w").close()
    assert H.refusal(k, BUILD) == ""


def test_die_lane_kits_are_not_block_builds(tmp_path, monkeypatch):
    allow(tmp_path, monkeypatch)
    assert H.refusal("/srv/x/claude/DIE-QC/qc3/kit", BUILD) == ""
    assert H.die_chain(None, ["bash", "/srv/x/claude/DIE-S81-KV/s81/run_kit.sh"])
    assert not H.die_chain("/srv/x/claude/S81-LEAF-ERR/t5/gen", BUILD)
