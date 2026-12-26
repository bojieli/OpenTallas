"""GATE-SCOPE 12-25: what stops a bind that emits only some types, what is listed, what the kit carries and what sign-off accepts.
Plan: ta (bound) - lane - tb; tc touches ta; td drives a clock landing of ta; te parents ta's reset relay; glue = clock and reset root, far; tz far."""
import copy
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind as B  # noqa: E402
import bind_gate_scope as GSC  # noqa: E402
import bound_r8_straps as BRS  # noqa: E402
import plan_gate_pre as G  # noqa: E402
import signoff as SO  # noqa: E402
from test_kit_library_wire import bound, kit, needs_yosys  # noqa: E402,F401
from test_torn_word_kit_marker import _phys  # noqa: E402


def part(n, x, orient="R0"):
    return dict(name="p_" + n[-1] if n[0] == "t" else "p_" + n, type=n, origin_um=[x, 0], orient=orient)


RAW = dict(
    partition_types={n: dict(outline_um=[100, 100], module="m_" + n) for n in ("ta", "tb", "tc", "td", "te", "glue", "tz")},
    partitions=[part("ta", 0), part("tc", 100), part("tb", 5000), part("td", 10000), part("te", 15000), part("glue", 20000), part("tz", 25000)],
    ports=[dict(id="q0", src=dict(part="p_a", bus="o"), dst=dict(part="p_b", bus="i")),
           dict(id="q1", src=dict(part="p_glue", bus="o"), dst=dict(part="p_z", bus="i"))],
    lanes=[dict(id="l0", ports=["q0"]), dict(id="l1", ports=["q1"])],
    clock=dict(source=dict(part="glue_none", bus="x"), landing_network=dict(edges=[
        dict(id="e0", src=dict(part="p_d", bus="fclk"), dst=dict(part="p_a", bus="ck")),
        dict(id="e1", src=dict(part="p_glue", bus="root"), dst=dict(part="p_a", bus="ck2"))])),
    reset=dict(source=dict(part="p_glue", bus="rst"), hop_um=405.0, die_relays=dict(p_a=dict(parent="p_e", site=0, sites_um=[[1, 1]]))))
RAW["clock"]["source"] = dict(part="p_glue", bus="root")

GLUE = ["FAIL LANDREMAP-NOREMAP glue: 1 landing reset reference(s) name a relay with no unique successor",
        "FAIL TAPNAME glue: density base gives 85 taps, so added_taps must be clk_t85..clk_t113; clk_t86 should be clk_t85",
        "FAIL TAPNAME-RETAP glue: clock references name 29 tap(s) that are not taps of the solved base"]


def scope(raw=RAW, bound=("ta",)):
    return GSC.Scope(raw, bound)


def test_neighbours_are_the_direct_ones():
    s = scope()
    assert set(s.why) == {"tb", "tc", "td", "te"}                      # the common root (glue) is no neighbour
    raw = copy.deepcopy(RAW)
    raw["clock"]["landing_network"]["edges"][1]["src"]["bus"] = "fclk_out_a"       # glue drives a landing of its own: that counts
    assert "glue" in scope(raw).why


def test_far_end_of_a_lane_and_a_port_without_a_lane_count():
    raw = copy.deepcopy(RAW)
    raw["partition_types"].update({n: dict(outline_um=[100, 100]) for n in ("tf", "tg")})
    raw["partitions"] += [part("tf", 30000), part("tg", 35000)]
    raw["ports"] += [dict(id="q2", src=dict(part="p_b", bus="o"), dst=dict(part="p_f", bus="i")),
                     dict(id="q3", src=dict(part="p_g", bus="o"), dst=dict(part="p_a", bus="i"))]
    assert set(scope(raw).why) == {"tb", "tc", "td", "te", "tg"}
    raw["lanes"][0]["ports"] = ["q0", "q2"]                        # ta -> tb -> tf
    assert set(scope(raw).why) == {"tb", "tc", "td", "te", "tf", "tg"}


@pytest.mark.parametrize("d,near", [(405, True), (406, False)])
def test_seam_reach_is_one_reset_hop(d, near):
    raw = copy.deepcopy(RAW)
    raw["partitions"][-1]["origin_um"] = [-100 - d, 0]
    assert ("tz" in scope(raw).why) is near


def test_rotated_block_uses_its_turned_outline():
    raw = copy.deepcopy(RAW)
    raw["partition_types"]["tz"]["outline_um"] = [100, 3000]
    raw["partitions"][-1].update(origin_um=[-3200, 0], orient="R90")
    assert "tz" in scope(raw).why


def test_findings_on_another_block_are_listed():
    keep, aside = scope().split(GLUE + ["WARN X glue: y"])
    assert keep == ["WARN X glue: y"] and aside == {"glue": GLUE}
    assert all(x.startswith("NOT JUDGED HERE (glue") for x in GSC.listing(aside))


@pytest.mark.parametrize("line", [
    "FAIL TAPNAME ta: density base gives 85 taps",
    "FAIL TAPNAME tb: density base gives 85 taps",                   # lane partner
    "FAIL TAPNAME tc: density base gives 85 taps",                   # seam
    "FAIL TAPNAME td: density base gives 85 taps",                   # drives a clock landing
    "FAIL RESETID te: the captured bound reset tree is not the tree solved on this plan",      # reset relay parent
    "FAIL SCHEMA-INVALID partition_types.glue: bad", "FAIL SCHEMA-LOAD x", "FAIL INPUT-MISSING plan asset glue", "FAIL TOOLS-SKEW glue: x",
    "FAIL TAPNAME-UNCHECKED glue: density base not solved (KeyError: 'x')", "FAIL PINTRACK not checked: KeyError: glue",
    "FAIL MACROGHOST glue: not checked: OSError", "FAIL RESETID glue: identity UNCHECKED",
    "FAIL SOMETHING-NEW glue: x", "FAIL TAPNAME ghost: x", "FAIL DEADIN glue: x",
    "FAIL ADV-C2-REACH-UNCHECKED baseline unreadable", "FAIL ADV-C2-REACH ta ft2_i 0->1 416.840000000 um > 405 um base=new",
    "FAIL TAPNAME glue: clock leg to block p_a is stale", "FAIL TAPNAME glue: lane l0 is stale",             # names something of the bound type
    "FAIL EMITNAME partitions p_glue and p_z share the bound instance name u (two matches at EMIT)", "FAIL EMITNAME ... 3 more",
    "FAIL KITFIT: 90 finding(s) in all, first 60 listed",
    "FAIL RELAYPLACE hop to p_glue: 9 relay(s) inside a block without proof that its database holds them: #0 (1.000, 2.000) in p_z (tz) ...; move",
    "FAIL RELAYPLACE hop to p_glue: 1 relay(s) inside a block without proof that its database holds them: #0 (1.000, 2.000) in p_a (ta); move",
    "FAIL LANDREMAP RUN landing_remap: python3 -I x.py B P OUT.json --types ta,glue --root . --receipt R.json",
])
def test_these_stop(line):
    assert scope().split([line]) == ([line], {})


@pytest.mark.parametrize("line", [
    "FAIL EMITNAME partition p_glue: the clock-landing pass looks for instance u, bind writes v",
    "FAIL RELAYSINK relay_depth glue: u.x is no leaf", "FAIL RELAYNAMES NAMES glue: relay q x used 2 times (kinds wire)",
    "FAIL GEOM-STATION-IN-CORE type glue: s at (1, 2) lies inside hard core u_x [1, 2, 3, 4]", "FAIL LEAFPARAM glue[0] m: no such RTL master",
    "FAIL KITFIT-HALO type glue: u / v are 1 um apart, halo 4 um", "FAIL ADV-SITE-OFF-OUTLINE glue: 3 object(s) outside",
    "FAIL RELAYPLACE hop to p_glue: 1 relay(s) inside a block without proof that its database holds them: #0 (1.000, 2.000) in p_z (tz); move",
    "FAIL ADV-C2-REACH glue cland_rstart_tx origin->out 2794.816000000 um > 405 um base=new",      # C1X t10 12-25
    "FAIL LANDREMAP RUN landing_remap: python3 -I x.py /q/ta/B.json w/ta/P.json OUT.json --types glue --root . --receipt R.json",
    "FAIL TAPNAME glue: see /srv/x/ta/plan.json",                     # a folder that happens to have the type's name
])
def test_these_are_listed(line):
    assert scope().split([line]) == ([], {"glue": [line]})


# ---- the gate inside the bind
@pytest.fixture
def run(tmp_path, monkeypatch):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(RAW))
    state = SimpleNamespace(lines=list(GLUE), calls=0, a=SimpleNamespace(plan=str(plan), asbuilt=None, out=str(tmp_path / "out"), cmd="bind"))
    (tmp_path / "out").mkdir()

    def check(*a, **k):
        state.calls += 1
        assert not k.get("types")                                   # the whole plan is judged
        return list(state.lines)
    monkeypatch.setattr(G, "check", check)
    monkeypatch.setattr(B, "_pre_record_find", lambda *a, **k: None)
    for v in ("OT_PLAN_GATE_PRE", "OT_PLAN_GATE_BASELINE", "OT_BIND_ONLY_TYPES", "OT_PLAN_GATE_SKIP"):
        monkeypatch.delenv(v, raising=False)
    state.note = tmp_path / "out" / GSC.NOTE

    def go(types=None, **env):
        monkeypatch.delenv("OT_BIND_ONLY_TYPES", raising=False)
        if types:
            monkeypatch.setenv("OT_BIND_ONLY_TYPES", types)
        for k, v in env.items():
            monkeypatch.setenv(k, v)
        return B._plan_gate_pre(state.a)
    state.go = go
    return state


def test_bind_of_one_type_passes_and_lists(run, capsys):
    assert run.go("ta") == 0
    d = json.loads(run.note.read_text())
    assert d["state"] == "done" and d["not_judged"] == {"glue": GLUE} and d["bound"] == ["ta"]
    assert capsys.readouterr().out.count("NOT JUDGED HERE (glue") == 3
    run.note.unlink()
    assert run.go("ta") == 0 and run.calls == 1 and json.loads(run.note.read_text())["not_judged"] == {"glue": GLUE}      # the stamp keeps the list


def test_full_bind_and_bound_neighbour_plan_faults_stop(run):
    assert run.go("ta") == 0
    assert run.go() == 2                                            # the same plan, everything bound
    assert run.go("glue") == 2 and run.go("tz") == 2                 # tz has a lane with glue
    for x in ("FAIL TAPNAME ta: x", "FAIL TAPNAME tc: x", "FAIL SCHEMA-INVALID glue"):
        run.lines = GLUE + [x]
        (Path(run.a.out) / "plan_gate_pre.json").unlink(missing_ok=True)
        assert run.go("ta") == 2, x


def test_released_plan_stops_on_a_class_that_did_not_run_on_any_type(run, capsys):
    """BIND-RELEASE with GATE-SCOPE: a finding set aside must not hide that its class did not run"""
    Path(run.a.plan).with_suffix(".release.json").write_text("{}")
    import bind_release
    assert bind_release.strict(run.a.plan)
    assert run.go("ta") == 0
    d = json.loads((Path(run.a.out) / "plan_gate_pre.json").read_text())
    assert d["complete"] is True and d["scope"]["not_judged"] == {"glue": GLUE}
    assert run.go("ta") == 0 and run.calls == 1                      # a complete stamp is good for a released plan
    gap = "FAIL ADV-C2-REACH glue not checked: KeyError: 'x'"
    run.lines = GLUE + ["FAIL TAPNAME glue: not run"]
    (Path(run.a.out) / "plan_gate_pre.json").unlink()
    assert run.go("ta") != 0 and "PRECHECK-NOT-RUN TAPNAME" in capsys.readouterr().out
    run.lines = GLUE + [gap]
    assert run.go("ta") != 0


def test_incomplete_stamp_does_not_serve_a_released_plan(run):
    assert run.go("ta") == 0
    st = Path(run.a.out) / "plan_gate_pre.json"
    st.write_text(json.dumps(dict(json.loads(st.read_text()), complete=False)))
    assert run.go("ta") == 0 and run.calls == 1
    Path(run.a.plan).with_suffix(".release.json").write_text("{}")
    assert run.go("ta") == 0 and run.calls == 2


def test_a_released_plan_does_not_take_an_older_gate_record(run, monkeypatch, capsys):
    """a record of a standalone gate run does not say which classes ran"""
    monkeypatch.setattr(B, "_pre_record_find", lambda *a, **k: ("old.json", dict(plan_sha256="p" * 64, fails=[], result="pass")))
    assert run.go("ta") == 0 and "PRE-REUSE record old.json" in capsys.readouterr().out                 # not released: taken
    (Path(run.a.out) / "plan_gate_pre.json").unlink()
    Path(run.a.plan).with_suffix(".release.json").write_text("{}")
    assert run.go("ta") == 0 and run.calls == 2 and "PRE-REUSE record" not in capsys.readouterr().out


def test_full_bind_removes_an_old_list(run):
    assert run.go("ta") == 0 and run.note.is_file()
    run.lines = []
    assert run.go() == 0 and not run.note.exists()


def test_stamp_of_an_older_tool_is_not_enough(run):
    assert run.go("ta") == 0
    st = Path(run.a.out) / "plan_gate_pre.json"
    d = json.loads(st.read_text())
    del d["scope"]
    st.write_text(json.dumps(d))
    assert run.go("ta") == 0 and run.calls == 2


def test_unreadable_neighbourhood_judges_everything(run, capsys):
    raw = copy.deepcopy(RAW)
    del raw["partitions"][3]["origin_um"]
    Path(run.a.plan).write_text(json.dumps(raw))
    assert run.go("ta") == 2 and "judges every type" in capsys.readouterr().out


def test_warn_mode_keeps_the_list(run):
    run.lines = GLUE + ["FAIL TAPNAME ta: x"]
    assert run.go("ta", OT_PLAN_GATE_PRE="warn") == 0
    assert json.loads(run.note.read_text())["not_judged"] == {"glue": GLUE}


def test_list_is_pending_while_the_gate_runs(run, monkeypatch):
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", "ta")
    B._gate_scope_pending(run.a)
    assert json.loads(run.note.read_text())["state"] == "pending"
    monkeypatch.delenv("OT_BIND_ONLY_TYPES")
    B._gate_scope_pending(run.a)
    assert not run.note.exists()


def test_pg_run_writes_the_pending_list(run, monkeypatch):
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", "ta")
    monkeypatch.delenv("PYTEST_CURRENT_TEST")
    seen = []
    monkeypatch.setattr(B, "_plan_gate_pre_start", lambda a: seen.append(json.loads(run.note.read_text())["state"]) or True)
    assert B._pg_run(run.a) == 0 and seen == ["pending"]


# ---- the kit and sign-off
def doc(aside, state="done", out="/nonexistent"):
    return GSC.note(RAW, "p" * 64, scope(), aside, out, ("ROWS", "GEOM"), state)


def kit_of(tmp_path, d):
    k = tmp_path / "kit"
    k.mkdir(exist_ok=True)
    (k / "config.mk").write_text("")
    GSC.write_note(k, d)
    return k


def test_list_travels_with_the_kit_rtl_even_beside_a_live_bind(tmp_path):
    GSC.write_note(tmp_path / "out", doc({"glue": GLUE}))
    side = BRS.stage_kit_sidecars(tmp_path / "out", tmp_path / "kd", newer_than=4e9)
    assert GSC.NOTE in side["files"]
    assert GSC.to_kit(tmp_path / "kd" / side["dir"] / GSC.NOTE, tmp_path / "kit") and (tmp_path / "kit" / GSC.NOTE).is_file()
    kj = tmp_path / "kd" / "kit_rtl.json"
    kj.write_text(json.dumps(dict(bind_sidecars=side)))
    assert GSC.kit_rtl_to_kit(kj, tmp_path / "kit2") and (tmp_path / "kit2" / GSC.NOTE).is_file()
    kj.write_text(json.dumps(dict(bind_out=str(tmp_path / "none"), bind_sidecars={})))
    (tmp_path / "kd" / side["dir"] / GSC.NOTE).unlink()
    assert not GSC.kit_rtl_to_kit(kj, tmp_path / "kit2") and not (tmp_path / "kit2" / GSC.NOTE).exists()
    GSC.write_note(tmp_path / "out", doc({}))                       # nothing left unjudged: the kit gets nothing, an old list goes
    assert not GSC.to_kit(tmp_path / "out" / GSC.NOTE, tmp_path / "kit") and not (tmp_path / "kit" / GSC.NOTE).exists()


@needs_yosys
def test_real_kit_rtl_copies_the_list(bound, tmp_path):  # noqa: F811
    GSC.write_note(bound[1], doc({"glue": GLUE}))
    try:
        assert kit(bound, tmp_path / "k") == 0
    finally:
        (bound[1] / GSC.NOTE).unlink()
    assert GSC.kit_rtl_to_kit(tmp_path / "k" / "kit_rtl.json", tmp_path / "kit")


def judged(k, monkeypatch, profile="minimal"):
    """a record whose other gates all pass"""
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    monkeypatch.setattr(SO._SP, "apply", lambda rec: rec.update(verdict="SIGNED", reasons=[], advisories=["other"], local_verdict="SIGNED", release_qualified=True))
    rec = {"corners": {}, "inputs": {"kit": str(k)}}
    SO.evaluate(rec)
    return rec


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
def test_unjudged_findings_on_other_types_are_a_loud_mark(monkeypatch, tmp_path, profile, capsys):
    k = kit_of(tmp_path, doc({}))
    rec = judged(k, monkeypatch, profile)
    assert rec["verdict"] == "SIGNED" and rec["advisories"] == ["other"] and "plan_gate_scope" not in rec["checks"]
    GSC.write_note(k, doc({"glue": GLUE}))
    control, rec = rec, judged(k, monkeypatch, profile)
    c = rec["checks"]["plan_gate_scope"]
    assert rec["verdict"] == rec["local_verdict"] == "SIGNED" and rec["release_qualified"] == control["release_qualified"] and rec["reasons"] == []
    assert c["mark"].startswith("PLAN GATE PARTLY UNJUDGED (plan ") and c["types"] == ["glue"] and c["plan_sha256"] == doc({})["plan_sha256"]
    assert c["plan_sha256"][:12] in c["mark"] and "glue" in c["mark"] and rec["advisories"] == ["other", c["mark"]]
    assert "SIGNOFF MARK PLAN GATE PARTLY UNJUDGED" in capsys.readouterr().out


@pytest.mark.parametrize("profile", ["minimal", "legacy"])
def test_a_finding_on_the_own_type_refuses_and_set_aside_errors_of_others_do_not(monkeypatch, tmp_path, profile):
    import schema
    k = kit_of(tmp_path, doc({}))
    schema.write_foreign_receipt(k, "ab" * 32, ["port x: error"])
    assert judged(k, monkeypatch, profile)["verdict"] == "SIGNED"          # as before: reported; export and count refuse the marker
    schema.mark_do_not_count(k, "the bind is marked DO_NOT_COUNT (V)", ["FAIL VPORT ta"])
    rec = judged(k, monkeypatch, profile)
    assert rec["verdict"] == rec["local_verdict"] == "NOT SIGNED" and rec["release_qualified"] is False
    assert len(rec["reasons"]) == 1 and "FAIL VPORT ta" in rec["reasons"][0]


@pytest.mark.parametrize("open_", [True, False])
def test_generated_kit_carries_it_and_the_record_shows_it(monkeypatch, tmp_path, open_):
    """the real generator loop and the real verdict function"""
    GSC.write_note(tmp_path / "out", doc({"glue": GLUE} if open_ else {}))
    k = _phys(monkeypatch, tmp_path, dict(bind_out=str(tmp_path / "out"))).parent
    assert (k / GSC.NOTE).is_file() is open_
    rec = {"corners": {}, "inputs": {"kit": str(k)}}
    SO.evaluate(rec)
    assert ("plan_gate_scope" in rec["checks"]) is open_ and not any("plan_gate_scope" in r for r in rec["reasons"])
    assert "bind_gate_scope.py" in SO.signoff_bundle_sources()


def problem(k):
    return (SO.gate_scope_mark(k) or {}).get("mark")


def test_mark_of_an_open_kit(tmp_path):
    k = kit_of(tmp_path, doc({"glue": GLUE}))
    assert "glue were not judged; there is no later full gate" in problem(k)
    eco = k / "eco" / "i1"
    eco.mkdir(parents=True)
    (eco / "config_eco.mk").write_text("")
    assert problem(eco)
    (k / GSC.NOTE).write_text("{")
    assert "cannot be read" in problem(k)
    (k / GSC.NOTE).unlink()
    assert problem(k) is None


def test_pending_list_is_settled_from_the_bind_folder(tmp_path):
    out = tmp_path / "out"
    k = kit_of(tmp_path, doc({}, "pending", out))
    assert "had not finished" in problem(k)
    GSC.write_note(out, doc({}, "done", out))
    assert problem(k) is None
    GSC.write_note(out, doc({"glue": GLUE}, "done", out))
    assert "glue" in problem(k)


@pytest.fixture
def clear(tmp_path):
    k = kit_of(tmp_path, doc({"glue": GLUE}))

    def go(raw=None, wrap=None, **over):
        raw = raw or RAW
        plan = tmp_path / "full.json"
        plan.write_text(json.dumps(raw))
        rec = dict(record="PRE-RECORD-1125", types=None, result="PASS", fails=[], skip=["ROWS"], crash_warn=False, plan_sha256=G.file_sha(plan))
        rec.update(over)
        r = tmp_path / "rec.json"
        r.write_text(json.dumps(dict(pre_record=rec, **wrap) if wrap else rec))
        rc = GSC.main(["clear", "--kit", str(k), "--plan", str(plan), "--record", str(r)])
        return rc, problem(k)
    go.kit = k
    return go


def test_later_full_gate_of_a_repaired_plan_clears(clear):
    raw = copy.deepcopy(RAW)
    raw["partition_types"]["glue"]["clock"] = dict(repaired=1)
    assert clear(raw) == (0, None)
    f = clear.kit / GSC.CLEAR                                       # sign-off judges the stored record again
    d = json.loads(f.read_text())
    d["record"]["result"] = "FAIL"
    f.write_text(json.dumps(d))
    assert "did not pass" in problem(clear.kit)


@pytest.mark.parametrize("over", [dict(types=["ta"]), dict(result="FAIL", fails=["FAIL X"]), dict(skip=["ROWS", "SCHEMA"]), dict(plan_sha256="0" * 64),
                                  dict(crash_warn=True), dict(record="other"), dict(wrap=dict(inherited=GLUE))])
def test_other_records_do_not_clear(clear, over):
    rc, why = clear(**over)
    assert rc == 1 and why


@pytest.mark.parametrize("where", ["row", "block", "port", "lane"])
def test_full_gate_of_a_plan_with_a_changed_type_does_not_clear(clear, where):
    raw = copy.deepcopy(RAW)
    {"row": raw["partition_types"]["ta"], "block": raw["partitions"][0], "port": raw["ports"][0], "lane": raw["lanes"][0]}[where]["new"] = 1
    rc, why = clear(raw)
    assert rc == 1 and why
