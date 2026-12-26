"""PAD-TABLE-STOP 12-25 (COORD, KV-PV): a landing pad a bind would leave out stops the bind; the last tests run the real binder on the tiny die"""
import hashlib
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind as BD  # noqa: E402
import latency_policy as LP  # noqa: E402
import pad_table_check as P  # noqa: E402
import svc_arrival_check as SAC  # noqa: E402
import test_bind as TB  # noqa: E402
import test_bind_die_pad as TDP  # noqa: E402

SHA, OLD = "a" * 64, "b" * 64


@pytest.fixture(autouse=True)
def own_environment():
    """bind.main() keeps --types / --trial in os.environ: the next bind of this process would be scoped too"""
    before = dict(os.environ)
    yield
    os.environ.clear()
    os.environ.update(before)

PARTS = {"p0": "kv3_pv", "p1": "kv3_hub"}


def row(pad=3, want_bound=11, part="p0", kind="mismatch", **kw):
    return dict(dict(table="pv.json", kind=kind, id="u_s.d[0:3]<-u_t.q@2", lane="L9", rec_source="u_t.q", rec_asbuilt=2, rec_bound=9, bind_source="u_t.q", bind_asbuilt=2,
                     bind_bound=want_bound, bits=4, bit_list=[0, 1, 2, 3], sink="u_s", sink_port="d", sink_part=part, pad=pad), **kw)


def needed(pad):
    return P.Needed([dict(sink="u_s", sink_port="d", sink_bits=[[0, 3]], pad=pad)])


def tab(sha=SHA, **padded):
    return [dict(table="pv.json", plan_sha256=sha, padded=padded or {"p0": 5})]


def check(rows=(), tables=None, own=("kv3_pv",), want=0, **kw):
    return P.check(list(rows), tables or tab(), PARTS, own and set(own), SHA, needed=needed(want), **kw)


def test_a_fresh_table_passes_silently():
    r = check()
    assert not r["stop"] and not r["warn"] and r["tables"][0]["for_this_plan"]


def test_a_stale_entry_with_a_pad_stops_and_says_everything():
    r = check([row(pad=3)], want=1)
    assert len(r["stop"]) == 1 and not r["warn"]
    for x in ("kv3_pv:", "lane L9", "bits 0-3 (4)", "pv.json", "bound 9 pad 3", "bound 11", "needed pad 1"):
        assert x in r["stop"][0], x
    assert not LP.is_advisory(r["stop"][0]), "the latency policy must not take the stop away again"


@pytest.mark.parametrize("pad, want, stops", [(0, 0, False), (0, 2, True), (3, 3, True), (3, 0, True)])
def test_pad_zero_before_and_after_is_a_warning_every_other_stale_entry_stops(pad, want, stops):
    r = check([row(pad=pad)], want=want)
    assert bool(r["stop"]) is stops and bool(r["warn"]) is (not stops)


def test_an_entry_whose_needed_pad_nobody_knows_stops():
    assert "needed pad not known (boom)" in P.check([row(pad=0)], tab(), PARTS, None, SHA, needed=P.Needed(error="boom"))["stop"][0]
    r = P.check([row(pad=0, bit_list=[3, 4])], tab(), PARTS, None, SHA, needed=needed(0))                # bit 4 is in no derived entry
    assert "not known" in r["stop"][0] and "bits 3-4" in r["stop"][0]


def test_a_crossing_bit_without_an_entry_stops_only_when_it_needs_a_pad():
    r = row(pad=None, kind="uncovered", table=None)
    assert "pad no entry" in check([r], want=2)["stop"][0] and not check([r], want=0)["stop"]


@pytest.mark.parametrize("kind", ["no_sink", "not_crossing", "inner_no_leaf", "inner_no_edge"])
def test_a_landing_that_is_gone_stops_only_with_a_pad(kind):
    assert check([row(pad=2, kind=kind)])["stop"] and not check([row(pad=0, kind=kind)])["stop"]
    if kind.startswith("inner"):
        assert check([row(pad=None, kind=kind, landed=4)])["stop"] and not check([row(pad=None, kind=kind, landed=2)])["stop"]


def test_other_types_are_counted_by_name_and_do_not_stop():
    r = check([row(part="p1"), row(part="p1", pad=0)])
    assert not r["stop"] and "kv3_hub 2 (1)" in r["warn"][0] and r["other_types"] == dict(kv3_hub=dict(entries=2, padded=1))
    assert check([row(part="p1")], own=None)["stop"], "a full bind builds every type"
    assert check([row(part="gone")])["stop"], "a partition nobody knows may be ours"


@pytest.mark.parametrize("asked, own", [(None, None), ({"kv3_pv"}, {"kv3_pv"}), ({"kv3_pv__v2"}, {"kv3_pv"}), ({"kv3_*"}, {"kv3_pv", "kv3_hub"}), ({"kv3_pv", "typo"}, None)])
def test_own_types(asked, own):
    assert P.own_types({"kv3_pv", "kv3_hub", "io"}, asked) == own


@pytest.mark.parametrize("sha, says", [(OLD, "was made for plan " + OLD), (None, "names no plan")])
def test_a_table_for_another_plan_or_for_none_stops_where_it_pads(sha, says, monkeypatch):
    monkeypatch.setattr(P, "NO_PLAN_STOPS", True)
    r = check(tables=tab(sha, p0=5, p1=7))
    assert len(r["stop"]) == 1 and says in r["stop"][0] and SHA in r["stop"][0] and "5 of its entries" in r["stop"][0]
    r = check(tables=tab(sha, p1=7))
    assert not r["stop"] and says in r["warn"][0]


def test_until_the_switch_a_table_without_a_plan_is_reported_with_its_count():
    assert P.NO_PLAN_STOPS is False
    r = check(tables=[dict(tab(None, p0=5, p1=7)[0], file="/x/pv.json", sha256="c" * 64)])
    assert not r["stop"] and "5 of its entries" in r["warn"][0]
    assert r["no_plan"] == [dict(table="pv.json", file="/x/pv.json", sha256="c" * 64, padded_entries=5, types=dict(kv3_pv=5))]
    assert check([row(pad=3)], tables=tab(None))["stop"], "a stale pad stops with or without the switch"
    assert not check(tables=tab(OLD))["no_plan"] and check(tables=tab(OLD))["stop"]


def test_a_named_parent_plan_is_accepted_and_hides_no_entry():
    assert not check(tables=tab(OLD), parent=OLD)["stop"]
    assert check([row(pad=3)], tables=tab(OLD), parent=OLD)["stop"]
    assert check(tables=tab(None), parent=None)["no_plan"]


def test_the_marker_reaches_the_kit(tmp_path):
    assert P.MARKER == SAC.PADS_MARKER
    res = check([row()])
    assert P.finish(tmp_path, res, SHA, trial=True) == [] and SAC.bind_do_not_count(tmp_path)["findings"] == res["stop"]
    assert P.finish(tmp_path, res, SHA, trial=False) == res["stop"] and not SAC.bind_do_not_count(tmp_path)
    assert P.finish(tmp_path, check(), SHA, trial=True) == [] and not SAC.bind_do_not_count(tmp_path)      # a trial with nothing stale counts


# ---- pad_table_stop() with the real derivation ------------------------------------------------------------------------
def head(tmp_path, monkeypatch, moved=0, only=None, trial=False, sha=None):
    """four heads (test_land_r8_derive): the table is made on the old lanes, head 2's lane then moves by `moved`"""
    import test_land_r8_derive as TD
    monkeypatch.delenv(SAC.TRIAL_ENV, raising=False)
    monkeypatch.delenv("OT_BIND_ONLY_TYPES", raising=False)
    monkeypatch.setitem(BD._GATE_PLAN, "parent", None)
    if only:
        monkeypatch.setenv("OT_BIND_ONLY_TYPES", only)
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    good = sha or hashlib.sha256(b"{}").hexdigest()
    js = json.loads(TD._table(tmp_path, TD.bus_groups())[1])
    (tmp_path / "t.json").write_text(json.dumps(js))
    errors = BD.AdvisoryErrors()                                              # the list the real bind keeps: it takes latency classes out
    B = SimpleNamespace(errors=errors, warns=[], advisories=errors.advisories, pad_stats=dict(mode="r8", table=str(tmp_path / "t.json"), table_sha="t"),
                        r8_bad=[], types={}, members={f"hc{h}": [] for h in range(4)}, parts={f"hc{h}": dict(type=f"t{h}") for h in range(4)}, bus_groups=lambda: TD.bus_groups(moved), _r8_origin={})
    pads = {}
    for m in js["members"]:
        if m["pad"]:
            pads[m["sink_part"]] = pads.get(m["sink_part"], 0) + 1
        if moved and m["sink"] == "u_h2":
            for a, b in m["sink_bits"]:
                for i in range(a, b + 1):
                    BD.Binder._r8_bad(B, "mismatch", m, i, m["source"], m["asbuilt"], m["bound"] + moved, part="hc2")
    B.r8_tables = [dict(table="t.json", plan_sha256=good, padded=pads)]
    return BD.pad_table_stop(SimpleNamespace(plan=str(plan), trial=trial), TD.RAW, tmp_path, B, hashlib.sha256(b"{}").hexdigest()), B


def test_head_goes_on_with_a_fresh_table(tmp_path, monkeypatch):
    rc, B = head(tmp_path, monkeypatch)
    assert rc is None and not B.errors and not (tmp_path / "bind_report.json").exists() and json.loads((tmp_path / P.RECORD).read_text())["stop"] == []


def test_head_stops_on_a_moved_lane_and_leaves_the_derived_table(tmp_path, monkeypatch, capsys):
    rc, B = head(tmp_path, monkeypatch, moved=1)
    rep = json.loads((tmp_path / "bind_report.json").read_text())
    assert rc == 1 and rep["n_errors"] >= 2 and any(e.startswith("PAD_TABLE_STALE t2: lane L2") and "pad 4" in e and "needed pad 3" in e for e in rep["errors"])
    assert json.loads((tmp_path / "r8_derived.json").read_text())["plan_binding"]["plan_sha256"] == hashlib.sha256(b"{}").hexdigest()
    said = capsys.readouterr().out
    assert "bind: STOP PAD_TABLE_STALE t2" in said and "--parent-plan-sha256" in said


def test_head_of_a_scoped_bind_asks_its_own_types_only(tmp_path, monkeypatch):
    assert head(tmp_path, monkeypatch, moved=1, only="t1")[0] is None
    assert head(tmp_path, monkeypatch, moved=1, only="t2")[0] == 1


def test_head_stops_on_a_table_of_another_plan(tmp_path, monkeypatch):
    rc, B = head(tmp_path, monkeypatch, sha=OLD)
    assert rc == 1 and any(OLD in e for e in B.errors)
    monkeypatch.setitem(BD._GATE_PLAN, "parent", OLD)
    assert BD.pad_table_stop(SimpleNamespace(plan="x", trial=False), {}, tmp_path, B, SHA) is None, "named as the parent plan"


def test_a_trial_goes_on_and_is_marked(tmp_path, monkeypatch):
    rc, B = head(tmp_path, monkeypatch, moved=1, trial=True)
    assert rc is None and not B.errors and SAC.bind_do_not_count(tmp_path)["do_not_count"] is True and B.pad_table_summary["trial"]


GOOD_V = dict(kind="kv_pv_v_landing", pv_rule=dict(version=2, date="2026-12-25", netlist_sha256="c" * 64, extra_stages={"pvw_0.CL0": 2, "pvw_0.CL1": 1, "pvw_1.CL0": 1, "pvw_1.CL1": 0}),
              own_vport=dict(parts=["pv_N_1"], rows=1), coverage=dict(complete=True), members=[dict(id="INNER:pv_N_1:x.pv2<-vport@3")])


@pytest.mark.parametrize("change, says", [
    (dict(pv_rule=None), "rule version None"), (dict(pv_rule=dict(GOOD_V["pv_rule"], version=1)), "rule version 1"), (dict(pv_rule=dict(GOOD_V["pv_rule"], version="2")), "rule version 2"),
    (dict(pv_rule=dict(GOOD_V["pv_rule"], netlist_sha256=None)), "netlist sha256"), (dict(pv_rule=dict(GOOD_V["pv_rule"], extra_stages={})), "four repeater counts"),
    (dict(own_vport=None), "own_vport"), (dict(members=[]), "own_vport"), (dict(own_vport=dict(parts=["pv_N_1"], rows=2)), "own_vport"),
    (dict(coverage=None), "512 banks"), (dict(coverage=dict(complete=False)), "512 banks")])
def test_a_pv_v_table_of_the_older_rule_or_with_gaps_is_refused(change, says):
    assert P.pv_rule_faults(GOOD_V) == [] and P.pv_rule_faults(dict(GOOD_V, kind="other", pv_rule=None)) == []
    faults = P.pv_rule_faults(dict(GOOD_V, **change))
    assert any(says in x for x in faults) and len(faults) == (1 if change.get("pv_rule", 1) else 2)
    t = dict(table="pv_v.json", plan_sha256="d" * 64, padded={}, parts=["pv_N_1", "pv_N_3"], faults=faults)
    types = {"pv_N_1": "kv3_pv_v7", "pv_N_3": "kv3_pv_v5", "hg": "kv3_hg"}
    assert any("pv_v.json" in x and says in x for x in P.check([], [t], types, None, "d" * 64)["stop"])
    assert P.check([], [t], types, {"kv3_pv_v5"}, "d" * 64)["stop"] and not P.check([], [t], types, {"kv3_hg"}, "d" * 64)["stop"]


# ---- the real binder --------------------------------------------------------------------------------------------------
real = pytest.mark.skipif(not TB.HAVE_YOSYS or not hasattr(hashlib, "file_digest"), reason="needs Yosys and python >= 3.11")


def tiny(tmp_path, change=None, args=(), sha=None):
    plan = TB.plan_copy(tmp_path, "die_plan_lanes.json", TDP._plan_edit(tmp_path))
    f = TB.name_plan(plan, tmp_path / "r8.json") and tmp_path / "r8.json"
    js = json.loads(f.read_text())
    for m in js["members"]:
        change and change(m)
    if sha:
        js["plan_binding"]["plan_sha256"] = sha
    f.write_text(json.dumps(js))
    out = tmp_path / "o"
    out.exists() or TB.run(plan, out, "elab")
    return BD.main(["bind", str(plan), "--out", str(out), "--mem", "4", *args]), out


def moved_lane(m):
    if m["sink"] == "snk" and m["pad"]:
        m["bound"] -= 1                      # the table was made when this lane was one cycle shorter


@real
def test_real_bind_fresh_stale_wrong_plan_and_trial(tmp_path):
    rc, out = tiny(tmp_path)
    assert rc == 0 and not TB.report(out)["errors"] and TDP._pads((out / "rtl/bt_ts.sv").read_text()).count(3) == 5
    assert TB.report(out)["pad_table"]["stop"] == 0
    rc, out = tiny(tmp_path, moved_lane)
    assert rc == 1 and any(e.startswith("PAD_TABLE_STALE ts: lane a0s") for e in TB.report(out)["errors"])
    rc, out = tiny(tmp_path, sha=OLD)
    assert rc == 1 and any(OLD in e for e in TB.report(out)["errors"])
    rc, out = tiny(tmp_path, moved_lane, ["--trial"])
    assert rc == 0 and SAC.bind_do_not_count(out) and TB.report(out)["pad_table"]["trial"]
    assert TDP._pads((out / "rtl/bt_ts.sv").read_text()).count(3) == 0       # what went through unseen until now: the pad is simply not there
    assert tiny(tmp_path, moved_lane, ["--types", "ta"])[0] == 0             # the lane lands in ts


@real
def test_real_bind_asks_every_extra_table_for_its_plan(tmp_path, monkeypatch):
    plan = TB.plan_copy(tmp_path, "die_plan_lanes.json", TDP._plan_edit(tmp_path, extra=0))
    TB.name_plan(plan, tmp_path / "r8.json", tmp_path / "r8x.json")
    out = tmp_path / "o"
    assert TB.run(plan, out, "elab", "bind") == 0, TB.report(out)["errors"][:3]
    assert {t["table"]: t["for_this_plan"] for t in json.loads((out / P.RECORD).read_text())["tables"]} == {"r8.json": True, "r8x.json": True}
    x = json.loads((tmp_path / "r8x.json").read_text())
    padded = sum(m["pad"] > 0 for m in x["members"])
    assert padded
    (tmp_path / "r8x.json").write_text(json.dumps({k: v for k, v in x.items() if k != "plan_binding"}))
    assert TB.run(plan, out, "bind") == 0
    said = TB.report(out)["pad_table"]
    assert said["stop"] == 0 and [(t["file"], t["padded_entries"]) for t in said["no_plan"]] == [(str(tmp_path / "r8x.json"), padded)]
    monkeypatch.setattr(P, "NO_PLAN_STOPS", True)
    assert TB.run(plan, out, "bind") == 1
    assert [e for e in TB.report(out)["errors"] if "table r8x.json names no plan" in e and e.startswith("PAD_TABLE_STALE ts:") and f"; {padded} of its entries with pad > 0" in e]


@real
def test_real_bind_refuses_a_pv_v_table_of_the_older_rule(tmp_path):
    plan = TB.plan_copy(tmp_path, "die_plan_lanes.json", TDP._plan_edit(tmp_path, extra=0))
    TB.name_plan(plan, tmp_path / "r8.json", tmp_path / "r8x.json")
    f, out = tmp_path / "r8x.json", tmp_path / "o"
    x = json.loads(f.read_text())
    f.write_text(json.dumps(dict(x, kind="kv_pv_v_landing")))
    assert TB.run(plan, out, "elab", "bind") == 1
    assert any("table r8x.json: PV V table of rule version None" in e for e in TB.report(out)["errors"])
    assert BD.main(["bind", str(plan), "--out", str(out), "--mem", "4", "--types", "ta"]) == 0      # none of its lanes lands in ta


@real
def test_real_bind_tells_two_tables_of_one_name_apart(tmp_path):
    (tmp_path / "x").mkdir()
    plan = TB.plan_copy(tmp_path, "die_plan_lanes.json", TDP._plan_edit(tmp_path, extra=0))
    TB.name_plan(plan, tmp_path / "r8.json", tmp_path / "r8x.json")
    a, b, out = tmp_path / "r8x.json", tmp_path / "x/r8x.json", tmp_path / "o"
    x = json.loads(a.read_text())
    b.write_text(json.dumps(dict(x, members=[])))                                  # a second table of the same name, for this plan
    a.write_text(json.dumps(dict(x, plan_binding=P.plan_binding(OLD))))
    j = json.loads(plan.read_text())
    j["asbuilt"]["land_r8_extra"] = [str(a), str(b)]
    plan.write_text(json.dumps(j))
    TB.name_plan(plan, tmp_path / "r8.json", b)
    assert TB.run(plan, out, "elab", "bind") == 1
    assert any(f"table {a} was made for plan {OLD}" in e for e in TB.report(out)["errors"])
    assert {t["table"]: t["for_this_plan"] for t in json.loads((out / P.RECORD).read_text())["tables"]} == {"r8.json": True, str(a): False, str(b): True}


@real
def test_real_bind_stops_on_a_table_of_another_plan_with_inner_pads_only(tmp_path):
    plan = TB.plan_copy(tmp_path, "die_plan_lanes.json", TDP._plan_edit(tmp_path, extra=0))
    TB.name_plan(plan, tmp_path / "r8.json", tmp_path / "r8x.json")
    f, out = tmp_path / "r8x.json", tmp_path / "o"
    x = json.loads(f.read_text())
    x["members"] = [dict(id="INNER:S:snk.d0<-p0.u_b@0", sink="snk", sink_part="S", sink_port="d0", source="p0.u_b", asbuilt=0, landed=3)]
    said = lambda: [e for e in TB.report(out)["errors"] if "table r8x.json was made for plan " + OLD in e]      # noqa: E731 - the edge itself is not in this die
    f.write_text(json.dumps(x))
    assert TB.run(plan, out, "elab", "bind") == 1 and not said()
    f.write_text(json.dumps(dict(x, plan_binding=P.plan_binding(OLD))))
    assert TB.run(plan, out, "bind") == 1
    assert len(said()) == 1 and "1 of its entries with pad > 0" in said()[0]
