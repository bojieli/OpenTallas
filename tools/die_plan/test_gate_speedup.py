"""GATE-SPEEDUP (OWNER 11-29): what blocks stays blocking, report-only never blocks, the touched-type scope is conservative.
Seeded defects that must still be caught: abutment error, unconnected pin, latency mismatch, a touched type's neighbour is in the scope."""
import copy
import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import check  # noqa: E402
import gate_policy as GP  # noqa: E402
import gate_scope as GS  # noqa: E402
import plan_gate_pre as G  # noqa: E402
import publish_gate as PG  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def port(p, pid):
    return next(x for x in p["ports"] if x["id"] == pid)


def part(p, n):
    return next(x for x in p["partitions"] if x["name"] == n)


def abutment_break(p):
    part(p, "pb").update(origin_um=[2600.64, 0.0])


def unconnected_pin(p):
    p["ports"] = [x for x in p["ports"] if x["id"] != "din"]
    p["lanes"] = [x for x in p["lanes"] if "din" not in x["ports"]]


def latency_mismatch(p):
    k = next(iter(p["latency"]["lanes"]))
    v = p["latency"]["lanes"][k]
    p["latency"]["lanes"][k] = (v + 1) if isinstance(v, int) else dict(v, cycles=v["cycles"] + 1)


def g0_errors(mut):
    p = copy.deepcopy(EX)
    mut(p)
    R, _ = check.run(p, completeness=True)
    return [(i["check"], i["msg"]) for i in R.errors()]


# ------------------------------------------------------------------ G0 (die rules) still blocks the seeded defects
@pytest.mark.parametrize("mut,word", [(abutment_break, "do not abut"), (unconnected_pin, "unbound"), (latency_mismatch, "latency")])
def test_g0_catches_the_seeded_defect(mut, word):
    got = g0_errors(mut)
    assert any(word in c or word in m for c, m in got), got


def static_tree(tmp_path, plan):
    """a publishable mini tree: its tools are this checkout, one landing_evidence view for the hash check"""
    t = tmp_path / "tree"
    (t / "physical" / "v" / "landing_evidence").mkdir(parents=True)
    (t / "physical" / "v" / "landing_evidence" / "manifest.json").write_text(json.dumps({"sha256": {}}))
    (t / "physical" / "v" / "provenance.json").write_text("{}")
    (t / "tools").symlink_to(HERE.parent)
    d = t / "physical" / "die_plan" / "tiny"
    d.mkdir(parents=True)
    (d / "plan.json").write_text(json.dumps(plan))
    return t, d / "plan.json"


@pytest.mark.parametrize("mut", [abutment_break, unconnected_pin, latency_mismatch])
def test_publish_static_blocks_the_seeded_defect(tmp_path, mut):
    p = copy.deepcopy(EX)
    mut(p)
    tree, plan = static_tree(tmp_path, p)
    res = PG.run_static(str(tree), str(plan), work=str(tmp_path / "w"))
    res["dry_gen"] = {"verdict": "PASS"}
    bad = PG.blocking_failures(res)
    assert bad and (("pre_g0" in bad) or ("schema" in bad)), (bad, res.get("schema"), res.get("pre_g0"))


# ------------------------------------------------------------------ report-only vs blocking
def test_report_only_findings_are_demoted(monkeypatch):
    monkeypatch.delenv("OT_LATENCY_STRICT", raising=False)
    lines = ["FAIL RSTREACH t: reach", "FAIL ROWS-NO-PROOF rows", "FAIL ABSPATH-OUTSIDE x", "FAIL R8STALE lane", "FAIL DEPTH-UNCHECKED d",
             "FAIL INOUTLINE t", "FAIL TOOLSTALE f", "FAIL RESET-RECEIPT-UNCHECKED x",
             "FAIL ISTPRICE lane dn", "FAIL ISTCYC lane", "FAIL FIXEDCYC lane"]
    assert all(x.startswith("WARN REPORT-ONLY ") for x in GP.demote(lines))


def test_blocking_findings_stay_fail(monkeypatch):
    monkeypatch.setenv("OT_LATENCY_STRICT", "1")
    lines = ["FAIL ISTPRICE lane dn", "FAIL ISTCYC lane", "FAIL FIXEDCYC lane", "FAIL ROWSINK x", "FAIL MODULES m", "FAIL SEATMATCH s",
             "FAIL GENDRY t", "FAIL GENDRY-SKIPPED 1", "FAIL LANDREMAP t", "FAIL DERIVEDNAME t", "FAIL ENTRYFOOT t", "FAIL TAPNAME t",
             "FAIL TAPOFF-MISSING t", "FAIL RESETPUB t", "FAIL SCHEMA-INVALID p", "FAIL INPUT-MISSING f", "FAIL PRE-INPUT-STOP 1",
             "FAIL PRE-DIFF-UNCHECKED b", "FAIL TOOLS-SKEW m", "FAIL TOOLROOT x", "FAIL GEOM-STATION-IN-CORE t", "FAIL MACROGHOST t",
             "FAIL ADV-SITE-OFF-OUTLINE t", "FAIL ADV-PHASE-BIND NO-BIND 1", "FAIL DEADIN t", "FAIL RELAYSINK t", "FAIL VIEW-NOOBS m",
             "FAIL LEAFPARAM p", "FAIL STARTSETTLE s", "FAIL COMPOSEDROP x", "FAIL SOMETHING-NEW unknown classes block"]
    assert GP.demote(lines) == lines


def test_every_report_only_class_is_a_known_class_or_token():
    for c in GP.SKIP_IN_BLOCK:
        assert c in G.CLASSES and c in GP.REPORT_ONLY, c
    for c in ("ISTPRICE", "ISTCYC", "FIXEDCYC", "GENDRY", "SCHEMA", "INPUT", "GEOM", "LANDREMAP", "MODULES", "ROWSINK"):
        assert c not in GP.REPORT_ONLY and c not in GP.SKIP_IN_BLOCK


def test_block_tier_does_not_run_the_report_classes(monkeypatch):
    monkeypatch.setenv("OT_LATENCY_STRICT", "1")
    seen = {}

    def fake(tree, plan, sidecar, asbuilt, compose_tree, baseline, proofs, rows_files, skip, *a, **k):
        seen["skip"] = set(skip)
        return ["FAIL ISTPRICE lane x", "FAIL ROWS-NO-PROOF r"]
    monkeypatch.setattr(G, "_check_unscoped", fake)
    out = G.check("t", "p", tier="block")
    assert set(GP.SKIP_IN_BLOCK) <= seen["skip"] and "ADVISORY" in seen["skip"]
    assert out == ["FAIL ISTPRICE lane x", "WARN REPORT-ONLY ROWS-NO-PROOF r"]
    G.check("t", "p")                                      # a function caller (bind) keeps its own skip list; findings still demoted
    assert seen["skip"] == set()


def test_blocking_failures_of_a_record():
    ok = {c: {"verdict": "PASS"} for c in PG.CHECKS}
    assert PG.blocking_failures(ok) == []
    rep = dict(ok, apply_guard={"verdict": "REPORT"}, foreign_tree={"verdict": "ADVISORY"}, bound_params={"verdict": "ADVISORY"},
               topology={"verdict": "UNKNOWN"})
    assert PG.blocking_failures(rep) == []
    for name in ("dry_gen", "pre_g0", "hashes", "schema", "contained", "topology", "peer_abi", "apply_guard"):
        assert PG.blocking_failures(dict(rep, **{name: {"verdict": "FAIL"}})) == [name]
    assert PG.blocking_failures({}) == list(PG.CHECKS)


def test_only_a_review_wait_leaves_the_apply_guard():
    def plan(skip=None, waits=None):
        return dict(state_items=1, dies={"d": dict(ok=True, picks=["b"], skip=skip or {}, visual_waits=waits or {})})
    wait = {"a": "WAIT-PLAN-VISUAL: missing verdict"}
    assert PG.apply_guard_verdict(plan(waits=wait), "d", ["a", "b"])["verdict"] == "REPORT"
    signed = {"signed off on block x": ["c"]}
    assert PG.apply_guard_verdict(plan(skip=signed, waits=wait), "d", ["a", "b", "c"])["verdict"] == "FAIL"


def test_derived_drop_crash_still_blocks_in_the_block_tier():
    lines = G.promote_crashes([f"WARN {c} not checked: KeyError: 'sp5'" for c in ("RSTREACH", "DERIVEDNAME", "ENTRYFOOT")], env={})
    got = GP.demote(lines)
    assert got[0].startswith("WARN REPORT-ONLY RSTREACH") and got[1].startswith("FAIL DERIVEDNAME-UNCHECKED")
    assert got[2].startswith("FAIL ENTRYFOOT-UNCHECKED")
    src = (HERE / "plan_gate_pre.py").read_text()
    assert 'findings += [f"WARN {c} not checked' in src


def test_advisory_tokens_report_but_the_two_blocking_adv_checks_do_not():
    assert GP.demote(["FAIL ADV-SOFTREACH-UNCHECKED x", "FAIL STRAP-REACH s"])[0].startswith("WARN REPORT-ONLY")
    assert GP.demote(["FAIL STRAP-REACH s"])[0].startswith("WARN REPORT-ONLY")
    keep = ["FAIL ADV-SITE-OFF-OUTLINE-UNCHECKED x", "FAIL ADV-PHASE-BIND-UNCHECKED y"]
    assert GP.demote(keep) == keep


def test_full_check_alerts_when_it_could_not_judge():
    rec = dict(die="d", tree="/t", plan_sha256="a" * 64, checks={"topology": {"verdict": "UNKNOWN"}, "pre_g0": {"verdict": "PASS"}}, blocking=[])
    assert PG.not_judged(rec) and "NOT JUDGED" in PG.alert_text(rec)
    import publish_apply as PA
    body = PA.full_check_script("/c", "L", "d", "/t")
    assert "without a verdict" in body and "post.sh" in body
    import subprocess
    for out, alerts in (('{"verdict": "FAIL"}', False), ("Traceback", True)):             # a dead check alerts; a verdict does not
        got = subprocess.run(["bash", "-c", body.replace("bash /c/bin/post.sh", "echo POSTED"), "full-check", "printf", "%s", out],
                             capture_output=True, text=True).stdout
        assert ("POSTED" in got) is alerts, got


def test_report_only_policy_is_part_of_the_pre_level_signature(monkeypatch):
    before = G.gate_levels_sig()
    monkeypatch.setattr(GP, "REPORT_ONLY", dict(GP.REPORT_ONLY, EXTRA="x"))
    assert G.gate_levels_sig() != before


def test_cheap_failure_stops_before_the_long_steps(tmp_path, monkeypatch):
    tree, plan = static_tree(tmp_path, EX)
    calls = []
    real = PG._sub
    monkeypatch.setattr(PG, "_sub", lambda argv, cwd, *a: calls.append(argv) or real(argv, cwd, *a))
    res = PG.run_static(str(tree), str(plan), plan_sha256="0" * 64, work=str(tmp_path / "w"))
    assert res["hashes"]["verdict"] == "FAIL" and res["pre_g0"]["skipped"] and len(calls) == 1      # schema only


# ------------------------------------------------------------------ scope
def die(n=6):
    """a chain t0 - t1 - ... - t5, instances 10 um apart (no abutment)"""
    types = {f"t{i}": dict(module=f"m{i}", outline_um=[100.0, 100.0], v=0) for i in range(n)}
    parts = [dict(name=f"p{i}", type=f"t{i}", origin_um=[i * 200.0, 0.0], orient="R0") for i in range(n)]
    ports = [dict(id=f"e{i}", src=dict(part=f"p{i}", bus="o"), dst=dict(part=f"p{i + 1}", bus="i"), width=8) for i in range(n - 1)]
    lanes = [dict(id=f"L{i}", ports=[f"e{i}"]) for i in range(n - 1)]
    return dict(partition_types=types, partitions=parts, ports=ports, lanes=lanes,
                latency=dict(lanes={f"L{i}": dict(cycles=3) for i in range(n - 1)}), clock=dict(tap_offset=dict(per_port_ps={})),
                budgets=dict(some_types=[]), reset=dict(hop_um=275))


def closed(mut, n=6):
    a, b = die(n), die(n)
    mut(b)
    return GS.closure(a, b)


def test_one_type_change_takes_its_neighbours_only():
    c = closed(lambda p: p["partition_types"]["t2"].update(v=1))
    assert not c["all"] and c["touched"] == ["t2"] and c["types"] == ["t1", "t2", "t3"]


def test_lane_latency_change_takes_both_ends_and_their_neighbours():
    c = closed(lambda p: p["latency"]["lanes"]["L3"].update(cycles=4))
    assert not c["all"] and set(c["touched"]) == {"t3", "t4"} and set(c["types"]) == {"t2", "t3", "t4", "t5"}


def test_type_keyed_global_rows_and_type_lists_map_to_types():
    c = closed(lambda p: p["clock"]["tap_offset"]["per_port_ps"].update(t0={"i": 3}))
    assert not c["all"] and c["touched"] == ["t0"]
    c = closed(lambda p: p["budgets"].update(some_types=["t5"]))
    assert not c["all"] and c["touched"] == ["t5"]


@pytest.mark.parametrize("mut", [lambda p: p["reset"].update(hop_um=250), lambda p: p.update(land_reach=dict(enable=1)),
                                 lambda p: p["latency"].update(internal_pipe_ack=1), lambda p: p["latency"]["lanes"].update(zz=dict(cycles=1)),
                                 lambda p: p["clock"].update(tap_window=1)])
def test_unbounded_change_is_the_whole_die(mut):
    c = closed(mut)
    assert c["all"] and len(c["types"]) == 6 and c["why"]


def test_shared_hard_core_and_module():
    a, b = die(), die()
    for p in (a, b):
        p["partition_types"]["t5"]["hard_cores"] = [dict(module="core_x", origin_um=[0, 0])]
        p["partition_types"]["t0"]["hard_cores"] = [dict(module="core_x", origin_um=[0, 0])]
    b["partition_types"]["t0"]["hard_cores"] = [dict(module="core_x", origin_um=[1, 0])]
    c = GS.closure(a, b)
    assert "t5" in c["shared"] and {"t0", "t1", "t5"} <= set(c["types"])


def test_abutting_type_is_a_neighbour():
    a, b = die(), die()
    for p in (a, b):
        p["ports"], p["lanes"], p["latency"] = [], [], {"lanes": {}}
        part(p, "p4").update(origin_um=[300.0, 0.0])        # p4 abuts p1 (200..300)
    b["partition_types"]["t1"]["v"] = 1
    assert "t4" in GS.closure(a, b)["neighbours"]


def test_unresolved_port_or_unreadable_plan_is_the_whole_die():
    c = closed(lambda p: p["ports"].append(dict(id="zz", src=dict(part="nowhere"), dst=dict(part="nowhere2"))))
    assert c["all"]
    assert GS.closure({"partition_types": 5}, die())["all"]


def test_row_gate_auto_scope_takes_neighbours_and_never_less_than_touched():
    import row_gate as RG
    b = die()
    p = die()
    p["partition_types"]["t2"]["v"] = 1
    types, rec = RG.auto_scope(b, p)
    assert types == ["t1", "t2", "t3"] and not rec["unbounded"]
    p["reset"]["hop_um"] = 250
    types, rec = RG.auto_scope(b, p)
    assert set(RG.touched_bound_types(p, b)) <= set(types) and types == ["t1", "t2", "t3"] and rec["unbounded"] and rec["why"]


def test_topology_jobs():
    assert PG.topology_jobs({"OT_PUBGATE_TOPOLOGY_JOBS": "4"}) == "4"
    assert PG.topology_jobs({"OT_HEAVY_THREADS": "32"}) == "32"
    assert PG.topology_jobs({}, ncpu=96) == "24" and PG.topology_jobs({}, ncpu=8) == "8"


# ------------------------------------------------------------------ the form replay stops on the first blocking failure
def test_replay_preflight_and_abort(tmp_path):
    import form_replay as FR
    S = FR.Steps(tmp_path, tmp_path, dict(os.environ))
    import threading
    import time
    t0 = time.time()
    ths = [threading.Thread(target=S.run, args=("bind", [sys.executable, "-c", "import time; time.sleep(60)"])),
           threading.Thread(target=S.run, args=("g0", [sys.executable, "-c", "import time,sys; time.sleep(1); sys.exit(1)"]))]
    for t in ths:
        t.start()
    for t in ths:
        t.join()
    assert time.time() - t0 < 30 and S.rec["g0"]["verdict"] == "FAIL" and S.rec["bind"]["verdict"] == "SKIPPED"
    from types import SimpleNamespace as NS
    args = NS(plan="p.json", asbuilt="a.json", base="b.json", remap_base=None, rt=str(tmp_path), out=str(tmp_path / "fresh"))
    assert any("input missing" in x for x in FR.preflight(args, tmp_path, {}))
    (tmp_path / "REPLAY.json").write_text('{"verdict": "PASS"}')
    args.out = str(tmp_path)
    assert any("fresh dir" in x for x in FR.preflight(args, tmp_path, {}))
