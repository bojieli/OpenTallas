"""P-COMPOSE-DROP-FORM: compose seals the declared drops into the plan (compose_drop_list); PRE COMPOSEDROP fails only on undeclared ones"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose_drop_guard as CDG  # noqa: E402
import row_gate as RG  # noqa: E402

BASE = {"partition_types": {"a": {"relays": [1], "tap_offset": 5, "x": 1}, "b": {"y": 2}}}


def test_seal_declared_only_and_pre_reads_it():
    new = {"partition_types": {"a": {"relays": [1]}, "b": {"y": 2}}}
    named, unnamed = CDG.seal(BASE, new, CDG.declared_pats(["partition_types.a.tap_offset"]))
    assert named == ["partition_types.a.tap_offset"] and unnamed == ["partition_types.a.x"]
    assert new[CDG.SEALED_KEY] == ["DROP partition_types.a.tap_offset  # intended"]
    pre = CDG.findings_for_pre(BASE, new)                 # the sealed key alone, no side file, no env list
    assert pre and "x1" in pre[1] and all("tap_offset" not in ln for ln in pre)


def test_seal_clears_inherited_list_and_key_is_never_a_finding():
    base = dict(BASE, compose_drop_list=["DROP partition_types.q  # old"])
    new = json.loads(json.dumps(BASE))
    named, unnamed = CDG.seal(base, new, [])
    assert not named and not unnamed and CDG.SEALED_KEY not in new   # the base's list is gone, its loss is not a DROP
    assert CDG.findings_for_pre(base, new) == []


def test_declared_container_covers_partial_readd():
    new = {"partition_types": {"a": {"relays": [1], "tap_offset": 5, "x": 1}, "b": {}}}
    named, unnamed = CDG.seal(BASE, new, CDG.declared_pats(["partition_types.b"]))
    assert named == ["partition_types.b.y"] and not unnamed


def _plan(p, raw):
    p.write_text(json.dumps(raw))
    return str(p)


def test_apply_rows_ops_declare_script_must_declare(tmp_path):
    src = _plan(tmp_path / "base.json", BASE)
    ops = tmp_path / "ops.json"
    ops.write_text(json.dumps([{"path": "/partition_types/a", "old": BASE["partition_types"]["a"], "value": {"relays": [1], "x": 1}}]))
    silent = tmp_path / "silent.py"
    silent.write_text("import json,sys\nr=json.load(open(sys.argv[1]))\ndel r['partition_types']['b']['y']\njson.dump(r,open(sys.argv[2],'w'))\n")
    decl = tmp_path / "decl.py"
    decl.write_text("import json,sys,os\nr=json.load(open(sys.argv[1]))\ndel r['partition_types']['a']['x']\njson.dump(r,open(sys.argv[2],'w'))\n"
                    "open(os.path.join(os.path.dirname(sys.argv[2]),'compose_drop_list.txt'),'w').write('DROP partition_types.a.x # reason\\n')\n")
    specs = [RG.parse_spec(f"ops:{ops}"), RG.parse_spec(f"script:{silent}"), RG.parse_spec(f"script:{decl}")]
    work = tmp_path / "w"
    work.mkdir()
    dec = []
    rc, recs = RG.apply_rows(specs, src, str(tmp_path / "out.json"), str(work), str(tmp_path), dict(os.environ), declared_out=dec)
    assert rc == 0, recs
    assert dec == ["partition_types.a.tap_offset", "partition_types.a.x"]
    assert recs[1]["drops"]["undeclared"] == ["partition_types.b.y"]
    assert not (work / "compose_drop_list.txt").exists()           # renamed so the next row never inherits it
    out = json.loads((tmp_path / "out.json").read_text())
    named, unnamed = CDG.seal(BASE, out, CDG.declared_pats(dec))
    assert unnamed == ["partition_types.b.y"]


def test_apply_rows_ledger_intended_drops(tmp_path):
    src = _plan(tmp_path / "base.json", BASE)
    silent = tmp_path / "silent.py"
    silent.write_text("import json,sys\nr=json.load(open(sys.argv[1]))\ndel r['partition_types']['b']['y']\njson.dump(r,open(sys.argv[2],'w'))\n")
    work = tmp_path / "w"
    work.mkdir()
    dec = []
    rc, _ = RG.apply_rows([RG.parse_spec(f"script:{silent}")], src, str(tmp_path / "out.json"), str(work), str(tmp_path), dict(os.environ),
                          declared_out=dec, intend={0: ["DROP partition_types.b.* # ledger"]})
    assert rc == 0 and dec == ["partition_types.b.y"]
