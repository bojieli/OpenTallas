import json

import pytest

import clock_bay_rows as R


def test_eligibility(tmp_path):
    f = tmp_path / "s.tsv"
    f.write_text("# x\ndie\ttype\tkind\tfamily\tsigned_any_plan\tstage\tcause_class\n"
                 "KV\ta\ttype\tf\tno\tfloorplan\tRUNNING\nKV\tb\ttype\tf\tno\tsynth\tHELD\nKV\tc\ttype\tf\tno\tplace\tHELD\n"
                 "KV\td\ttype\tf\tyes\tnone\tHELD\nQC\te\ttype\tf\tno\tnone\tHELD\n")
    ok, skip = R.eligibility(["a", "b", "c", "d", "e"], R.type_status(f, "KV"))
    assert ok == {"a": "placing", "b": "idle"}
    assert "past placement" in skip["c"] and "signed view" in skip["d"] and skip["e"].startswith("signed")


def test_ops_roundtrip_and_stale_old():
    raw = {"partition_types": {"a": {"clock": {"reserved_sites_um": [1]}}, "b": {"clock": {}}, "c": {"clock": {"tap_um": 1}}}}
    ops = R.to_ops(raw, {t: {"clock.reserved_sites_um": [t]} for t in "abc"}, "r")
    assert [o["op"] for o in ops["ops"]] == ["replace"] * 3
    import row_gate
    got = json.loads(json.dumps(raw))
    assert row_gate.apply_ops(got, ops["ops"]) == (3, []) and got == R.apply_ops(raw, ops)
    new = R.apply_ops(raw, ops)
    assert all(new["partition_types"][t]["clock"]["reserved_sites_um"] == [t] for t in "abc")
    assert raw["partition_types"]["a"]["clock"]["reserved_sites_um"] == [1]
    raw["partition_types"]["a"]["clock"]["reserved_sites_um"] = [2]
    with pytest.raises(ValueError, match="old value"):
        R.apply_ops(raw, ops)


def test_mirror_plan(tmp_path):
    d = tmp_path / "tree" / "physical" / "die_plan" / "x"
    d.mkdir(parents=True)
    (d / "plan.json").write_text("base")
    (d / "side.json").write_text("s")
    (tmp_path / "tree" / "tools").mkdir()
    p = tmp_path / "patched.json"
    p.write_text("new")
    m = R.mirror_plan(d / "plan.json", p, tmp_path / "mirror")
    assert m.read_text() == "new" and (m.parent / "side.json").read_text() == "s" and (d / "plan.json").read_text() == "base"
    assert (tmp_path / "mirror" / "tools").is_symlink()
