"""die_name.die_of: the one reader of a plan's die (str, or the {name, label, outline_um} dict of plan_vt2_d / qwen_compute plans)"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_name as D
import halo_check as H
import plan_gate_pre as G
import real_views as V

DICT = {"die": {"name": "s81_head", "label": "x", "outline_um": [1, 1]}}


def test_forms():
    assert D.die_of({"die": "a"}) == "a" and D.die_of(DICT) == "s81_head"
    assert D.die_of({}, "/x/physical/die_plan/dz/p.json") == "dz" and D.die_of({}, "/x/real4/p.json") is None
    assert D.die_of({"die": "a"}, "/x/physical/die_plan/dz/p.json") == "a"                      # key first
    assert D.die_of({"die": "a"}, "/x/physical/die_plan/dz/p.json", prefer="path") == "dz"


@pytest.mark.parametrize("bad", ["", {}, {"name": ""}, {"label": "x"}, {"name": 3}, 7, [], ["a"]])
def test_a_malformed_die_is_an_error_not_no_die(bad):
    with pytest.raises(ValueError):
        D.die_of({"die": bad}, "/x/physical/die_plan/dz/p.json")      # not rescued by the path either


def test_plan_gate_pre_reads_a_dict_die_outside_die_plan(tmp_path):
    p = tmp_path / "core_plan6" / "plan.json"; p.parent.mkdir()
    p.write_text(json.dumps({"die": {"name": "qwen_compute", "label": "q"}}))
    assert G.plan_die(str(p)) == "qwen_compute"
    q = tmp_path / "physical" / "die_plan" / "s81_head" / "plan.json"; q.parent.mkdir(parents=True)
    q.write_text("{}")
    assert G.plan_die(str(q)) == "s81_head" and G.plan_die(str(tmp_path / "missing.json")) == ""


def test_halo_check_kv_plan_with_a_dict_die():
    assert H.is_kv_plan({"die": {"name": "qwen_kvsys", "label": "x"}}) and not H.is_kv_plan(DICT)
    assert H.is_kv_plan({"die": {"name": "qwen_kvsys"}}, "/x/real4/p.json")


def test_real_views_main_with_a_store_refuses_to_skip_it(tmp_path, capsys):
    plan = tmp_path / "p.json"; store = tmp_path / "store"; store.mkdir()
    run = lambda doc: (plan.write_text(json.dumps(doc)), V.main([str(plan), "--out", str(tmp_path / "o"), "--store", str(store)]))[1]
    assert run({"parts": {}}) == 2 and "names no die" in capsys.readouterr().err                # no die at all
    assert run({"die": ""}) == 2 and "die" in capsys.readouterr().err                          # empty string
    assert run({"die": {"label": "x"}}) == 2                                                    # dict without a name
    assert run({"die": {"name": ""}}) == 2
    assert run({"die": {"name": "dz", "label": "x"}}) == 2 and "dz" in capsys.readouterr().err   # no rec_/digest_ for the die: names it


def test_plan_gate_pre_keeps_its_path_first_order(tmp_path):
    q = tmp_path / "physical" / "die_plan" / "dz" / "plan.json"; q.parent.mkdir(parents=True)
    q.write_text(json.dumps({"die": "other"}))
    assert G.plan_die(str(q)) == "dz"


def test_halo_check_raises_naming_the_plan_for_a_malformed_die_even_on_a_kv_path():
    kv = "/x/physical/die_plan/qwen_kvsys/plan.json"
    for bad in ("", {}, {"name": ""}, 7):
        with pytest.raises(ValueError, match="qwen_kvsys/plan.json"):      # never False: the KV halo gate would go silently off
            H.is_kv_plan({"die": bad}, kv)
    assert H.is_kv_plan({"name": "qwen_kvsys"}) is True and H.is_kv_plan({}, kv) is True


def test_real_views_plan_die_resolves_a_relative_plan_path(tmp_path, monkeypatch):
    d = tmp_path / "physical" / "die_plan" / "dz"; d.mkdir(parents=True)
    monkeypatch.chdir(d)
    assert V.plan_die("plan.json", {}) == "dz"


def test_resetpub_solve_says_which_plan_has_the_malformed_die(tmp_path):
    p = tmp_path / "plan.json"; p.write_text(json.dumps({"die": {"label": "x"}}))
    with pytest.raises(SystemExit, match="resetpub_solve:.*plan.json.*non-empty"):
        G.resetpub_solve(str(p), {})
    assert G.resetpub_solve(str(p), {"OT_RESETPUB_SOLVE": "0"}) is False       # the explicit switch still decides first
