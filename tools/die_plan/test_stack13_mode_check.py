import stack13_mode_check as M

S13 = {"layer_budget": {"die_layers": ["M12", "M13"]}, }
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
    assert M.plan_mode({"die": {}}) == (False, True)


def test_layer_budget_m12_without_grid_is_stack13():
    assert M.plan_mode({"layer_budget": {"die_layers": ["M12", "M13"]}}) == (True, False)


def test_s81_shape_die_pg_grid_is_read():
    plan = {"die": {"pg": {"grid": [{"layer": "M8"}, {"layer": "M9"}], "domains": []}}}
    assert M.plan_mode(plan) == (False, True)
