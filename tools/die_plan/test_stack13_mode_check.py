import json

import stack13_mode_check as M

S13 = {"die": {"layer_budget": {"die_layers": ["M12", "M13"]}}}
OLD = {"die": {"pg": {"grid": [{"layer": "M8"}, {"layer": "M9"}]}}}
T = {"a": {"reserved": False, "signal_m89": True}, "b": {"reserved": True, "signal_m89": True},
     "c": {"reserved": False, "signal_m89": False}}


def test_old_plan_flags_unreserved_signal_unit_only():
    fails, warns = M.check(OLD, T)
    assert [t for t, _ in fails] == ["a"] and warns == []


def test_stack13_plan_never_fails_and_warns_on_reserved_unit():
    fails, warns = M.check(S13, T)
    assert fails == [] and [t for t, _ in warns] == ["b"]


def test_default_budget_counts_as_m89_die():
    assert M.plan_mode({"die": {}})[:2] == (False, True)


def test_schema_key_is_die_layer_budget_not_top_level():
    top = {"layer_budget": {"die_layers": ["M12", "M13"]}, "die": {}}
    assert M.plan_mode(top)[:2] == (False, True)        # a top-level key is not the schema key
    assert M.plan_mode(S13)[:2] == (True, False)


def test_stack13_plan_with_leftover_m89_grid_disagrees_and_fails():
    plan = {"die": {"layer_budget": {"die_layers": ["M12", "M13"]}, "pg": {"grid": [{"layer": "M8"}],
                                                                             "domains": [{"grid": [{"layer": "M9"}]}]}}}
    fails, _ = M.check(plan, {})
    assert fails and fails[0][0] == "<plan>" and "M8" in fails[0][1]
    assert M.grid_layers(plan) == {"M8", "M9"}


def test_m89_plan_with_m1213_grid_disagrees():
    plan = {"die": {"pg": {"grid": [{"layer": "M12"}]}}}
    assert M.plan_mode(plan)[2]


def _files(tmp_path, plan, tsv):
    p, t = tmp_path / "p.json", tmp_path / "t.tsv"
    p.write_text(json.dumps(plan))
    t.write_text(tsv)
    return str(p), str(t)


def test_main_exit_codes(tmp_path, capsys):
    p, t = _files(tmp_path, OLD, "a\t0\t1\nb\t1\t1\n")
    assert M.main(["x", p, t]) == 1 and "FAIL a" in capsys.readouterr().out
    p, t = _files(tmp_path, S13, "a\t0\t1\n")
    assert M.main(["x", p, t]) == 0


def test_main_two_column_line_is_an_input_error_not_a_fail(tmp_path, capsys):
    p, t = _files(tmp_path, OLD, "a\t0\n")
    assert M.main(["x", p, t]) == M.ERR_INPUT
    assert "INPUT ERROR" in capsys.readouterr().out
    assert M.main(["x", str(tmp_path / "missing.json"), t]) == M.ERR_INPUT
