import json
import pytest
import rows_s81_col_bftgeneric as R


def plan():
    hc = lambda *m: [dict(inst="u%d" % i, module=x) for i, x in enumerate(m)]   # noqa: E731
    return {"partition_types": {
        "col_a": {"hard_cores": hc("ot_v41_bf_col3_c", "ot_s81_cfg7_seq_bfp", "ot_rom_4096x72_m8")},
        "col_b": {"hard_cores": hc("ot_s81_sstn_base566")},
        "col_c": {"hard_cores": hc("ot_rom_4096x72_m8")},
        "other": {"hard_cores": hc("ot_v41_bf_col3_c")}}}


def test_rows_set_only_where_the_master_is_bound():
    p = plan()
    rep = R.apply(p)
    t = p["partition_types"]
    assert rep == dict(types_matched=2, core_cut_keepout=2, core_m6_clear=1, clock_pin_reconcile=1, select="pin")
    assert t["col_a"]["core_cut_keepout"] is True and t["col_a"]["core_m6_clear"] is True
    assert t["col_a"]["clock_pin_reconcile"] == R.PINS
    assert "core_m6_clear" not in t["col_b"] and "clock_pin_reconcile" not in t["col_b"]
    assert "core_cut_keepout" not in t["col_c"] and "core_cut_keepout" not in t["other"]


def test_select_reach_and_switches():
    p = plan()
    rep = R.apply(p, select="reach", m6=False, clock_pin=False)
    assert p["partition_types"]["col_a"]["core_cut_keepout"] == "reach" and rep["core_m6_clear"] == 0 == rep["clock_pin_reconcile"]


def test_cli_writes_new_file_only(tmp_path):
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    a.write_text(json.dumps(plan()))
    assert R.main([str(a), str(b)]) == 0
    with pytest.raises(FileExistsError):
        R.main([str(a), str(b)])
    with pytest.raises(SystemExit):
        R.main([str(a), str(tmp_path / "c.json"), "--types", "^nomatch"])


def test_plan_schema_accepts_the_three_keys_and_rejects_bad_values():
    import schema as S
    props = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]
    assert {"core_cut_keepout", "core_m6_clear", "clock_pin_reconcile"} <= set(props)
    import jsonschema
    ok = {"core_cut_keepout": "reach", "core_m6_clear": True, "clock_pin_reconcile": {"m": "p.json"}}
    for k, v in ok.items():
        jsonschema.validate(v, props[k])
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate("everything", props["core_cut_keepout"])
