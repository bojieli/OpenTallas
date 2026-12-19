"""GAP-AUDIT writer contract (R84 K7 / K8 / K9, 12-18), on the REAL lanes/GAP-AUDIT/GAP-UNITS.tsv and owner_override.tsv of 12-18 17:20 PST
(tools/fleet/fixtures/gap_audit/, copied from the hub).

K7  an overflow that is a sum over a truncated congestion report is a lower bound and prints `capped`; an unknown cap status is printed as unknown.
K8  `cong_class:NOT-CONGESTED fix:none` at overflow >= 1000 (svc_lo rs__t4 33,032) is a false zero and prints UNMEASURED / fix:measure.
K9  a class that contradicts the unit's state (kv_leaf t2 RUNNING but DEAD; rs__t5 NEVER-STARTED but RUNNING-IN-PLACE; c1x_t9 in route but RETIRED-REBUILD;
    rs__t3 running but DEAD-AFTER-CTS; pvso_entry t2_rs in grt but RUNNING-IN-FLOORPLAN) is not printed as the class.
Each rule is proven by breaking it in the source (see the PR text).
    python3 -m pytest -q tools/fleet/test_gap_audit_writer.py"""
import csv
import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

FLEET = Path(__file__).resolve().parent
FIX = FLEET / "fixtures" / "gap_audit"
ROWS = [r for r in csv.DictReader([ln for ln in (FIX / "GAP-UNITS.real-1218.tsv").read_text().split("\n") if ln and not ln.startswith("# GAP")], delimiter="\t")]
OVR = [ln.split("\t") for ln in (FIX / "owner_override.real-1218.tsv").read_text().split("\n") if ln and not ln.startswith("#")]
BY = {r["unit"]: r for r in ROWS}


@pytest.fixture(scope="module")
def G(tmp_path_factory):
    home = tmp_path_factory.mktemp("home")
    os.environ["OT_GAP_AUDIT_DIR"] = str(home)
    spec = importlib.util.spec_from_file_location("gap_audit_under_test", FLEET / "gap_audit.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---- K7 ---------------------------------------------------------------------------------------------------------------
def test_real_capped_numbers_print_capped_and_the_unknown_ones_say_so(G):
    cases = [("kv3_pv_v3", "178097")]
    real = [(u, re.search(r"overflow:(\d+)", r["first_blocker"]).group(1), re.search(r"NEXT_ITERATION: ([^|]*?); fix class", r["first_blocker"]).group(1).strip())
            for u, r in BY.items() if "NEXT_ITERATION: rule:" in r["first_blocker"]]
    assert len(real) >= 5 and ("kv3_pv_v3", "178097", "rule:ITER_OVERFLOW overflow:178097 cong_class:DIE-WIDE fix:grow-outline") in real
    for u, n, nit in real:
        capped = G.nit_text(nit + " report_capped:true")
        assert "overflow:%s+ (capped: lower bound, real is higher)" % n in capped and "report_capped" not in capped, (u, capped)
        assert "capped" not in G.nit_text(nit + " report_capped:false") and "unknown" not in G.nit_text(nit + " report_capped:false"), u
        unknown = G.nit_text(nit)                             # the 12-18 rows: the probe wrote no token
        if int(n) >= 1000:
            assert "cap status unknown" in unknown, (u, unknown)
    assert cases[0][0] in BY


def test_a_low_overflow_with_no_token_is_left_alone(G):
    assert G.nit_text("rule:ITER_OVERFLOW overflow:120 cong_class:LOCAL-DENSITY fix:density") == "rule:ITER_OVERFLOW overflow:120 cong_class:LOCAL-DENSITY fix:density"
    assert G.nit_text("") == "" and G.nit_text("rule:X") == "rule:X"


# ---- K8 ---------------------------------------------------------------------------------------------------------------
def test_not_congested_fix_none_at_a_real_overflow_is_measure_not_none(G):
    t4 = BY["svc_lo_dsdv_svc_rs__t4"]["first_blocker"]
    nit = re.search(r"NEXT_ITERATION: ([^|]*?); fix class", t4).group(1)
    assert "cong_class:NOT-CONGESTED fix:none" in nit and "overflow:33032" in nit            # the real string, as the probe copied it
    out = G.nit_text(nit + " report_capped:false")
    assert "NOT-CONGESTED fix:none" not in out and "fix:none" not in out
    assert "cong_class:UNMEASURED(stale kit classifier said NOT-CONGESTED at overflow 33032; ignored) fix:measure" in out, out
    low = "rule:X overflow:999 cong_class:NOT-CONGESTED fix:none report_capped:false"
    assert "fix:none" in G.nit_text(low) and "UNMEASURED" not in G.nit_text(low)            # below CONG_LOW_TOTAL it is a real verdict
    assert "fix:none" in G.nit_text("rule:X overflow:1000 cong_class:LOCAL fix:none report_capped:false")   # only NOT-CONGESTED is rewritten
    assert "UNMEASURED" in G.nit_text("rule:X overflow:1000 cong_class:NOT-CONGESTED fix:none report_capped:false")


def test_the_threshold_is_the_classifiers():
    sys.path.insert(0, str(FLEET.parents[1] / "physical" / "common_flow"))
    import failfast_rules
    spec = importlib.util.spec_from_file_location("ga_const", FLEET / "gap_audit.py")
    src = (FLEET / "gap_audit.py").read_text()
    assert int(re.search(r"^CONG_LOW_TOTAL = (\d+)", src, re.M).group(1)) == failfast_rules.CONG_LOW_TOTAL
    assert spec


# ---- K9 ---------------------------------------------------------------------------------------------------------------
KNOWN = {"ot_s81sl_kv_leaf__t2", "dsdv_slice_c1x_C__t9", "svc_hi_dsdv_svc_pvso_entry__t1", "svc_hi_dsdv_svc_pvso_entry__t2_rs",
         "svc_hi_dsdv_svc_rs__t3", "svc_hi_dsdv_svc_rs__t5", "svc_hi_dsdv_svc_rs__t5_att", "kv3_hub_Wi"}


def test_the_real_mismatches_of_12_18_are_found_and_nothing_else(G):
    got = {u for u, r in BY.items() if G.class_state_conflict(r["class"], r["state"], r["active_stage"])}
    assert got == KNOWN, (sorted(got - KNOWN), sorted(KNOWN - got))
    why = G.class_state_conflict(BY["ot_s81sl_kv_leaf__t2"]["class"], "RUNNING", "place")
    assert "class DEAD but state RUNNING" in why
    assert "RUNNING-IN-PLACE but state NEVER-STARTED" in G.class_state_conflict("RUNNING-IN-PLACE", "NEVER-STARTED", "")
    assert "names stage floorplan but the live job is in grt" in G.class_state_conflict("RUNNING-IN-FLOORPLAN", "RUNNING", "grt")


def computed(r):
    """the class the audit computes from the probes, for a row whose printed class came from an override"""
    if r["state"] in ("RUNNING", "PAUSED"):
        return "RUNNING-IN-%s" % (r["active_stage"] or r["done_stage"]).upper()
    return "DEAD-AFTER-%s-NO-ERROR-LINE" % r["done_stage"].upper() if r["state"] == "DEAD" else "NEVER-STARTED-unknown"


def test_a_contradicting_override_class_is_not_printed(G):
    out = [dict(r, **{"class": computed(r)}) for r in ROWS]
    G.apply_overrides(out, OVR)
    for r in out:
        assert not G.class_state_conflict(r["class"], r["state"], r["active_stage"]), (r["unit"], r["class"])
    by = {r["unit"]: r for r in out}
    t9 = by["dsdv_slice_c1x_C__t9"]
    assert t9["class"] == "RUNNING-IN-SYNTH" and "OVERRIDE-CLASS-IGNORED" in t9["class_check"] and "RETIRED-REBUILD" in t9["class_check"], t9["class_check"]
    t5 = by["svc_hi_dsdv_svc_rs__t5"]
    assert t5["class"] == "NEVER-STARTED-unknown" and "OVERRIDE-CLASS-IGNORED" in t5["class_check"]
    assert t5["live_owner"] and t5["ovr_next"] is not None                   # the override's owner / next action still apply
    ok = by["svc_lo_dsdv_svc_rs__t7"]
    assert ok["class"] == "RUNNING-IN-GRT" and ok["class_check"] == ""           # an agreeing row is untouched
    # an override class that agrees still replaces the computed one
    row = dict(BY["kv3_hub_C"], **{"class": "RUNNING-IN-GRT"})
    G.apply_overrides([row], [["KV", "kv3_hub_C", "RUNNING-IN-GRT", "L", "id", "yes", "n"]])
    assert row["class"] == "RUNNING-IN-GRT" and row["ovr_lane"] == "L"
    row = dict(BY["kv3_hub_C"], **{"class": "RUNNING-IN-GRT"})
    G.apply_overrides([row], [["KV", "kv3_hub_C", "RUNNING-IN-GRT-AND-MORE", "L", "id", "yes", "n"]])
    assert row["class"] == "RUNNING-IN-GRT-AND-MORE" and row["class_check"] == ""


def test_the_dead_unit_blocker_text_goes_through_the_writer_rules(G):
    """the path that printed GAP-UNITS' 178,097 and `NOT-CONGESTED fix:none`: first_blocker of a DEAD-AFTER-*-GRT-OVERFLOW-STOP row"""
    t4 = BY["svc_lo_dsdv_svc_rs__t4"]["first_blocker"]
    nit = re.search(r"NEXT_ITERATION: ([^|]*?); fix class", t4).group(1)
    s = G.grt_stop_blocker("OT_GRT_STOP grt_overflow: stage rc 143 -> 21", nit + "report_capped:true", "epyc7:/x/chain.log | CAPTURE_COMPLETE")
    assert "overflow:33032+ (capped: lower bound" in s and "fix:measure" in s and "fix:none" not in s, s
    assert "not read (older probe" in G.grt_stop_blocker("OT_GRT_STOP", "", "")
    src = (FLEET / "gap_audit.py").read_text()
    assert "first = grt_stop_blocker(lastraw, lastnit, lastlog)" in src            # main() uses it


def test_a_computed_class_that_contradicts_the_state_is_flagged_without_any_override(G):
    row = dict(BY["svc_lo_dsdv_svc_rs__t7"], **{"class": "DEAD-AFTER-CTS-NO-ERROR-LINE"})        # RUNNING in grt
    G.apply_overrides([row], [])
    assert row["class"] == "DEAD-AFTER-CTS-NO-ERROR-LINE" and row["class_check"].startswith("CLASS-STATE-CONFLICT: class DEAD-AFTER-CTS-NO-ERROR-LINE but state RUNNING")


def test_a_live_job_behind_the_newest_database_is_said_so(G):
    row = dict(BY["dsdv_slice_c1x_C__t9"], **{"class": "RUNNING-IN-SYNTH"})        # done grt, live job in synth: a rebuild
    G.apply_overrides([row], [])
    assert "STAGE-BEHIND: live job in synth, newest database stage grt" in row["class_check"]
    col = dict(BY["kv3_hub_C"], done_stage="final", active_stage="synth", **{"class": "RUNNING-IN-SYNTH"})           # the 'column in synth with done_stage final'
    G.apply_overrides([col], [])
    assert "STAGE-BEHIND: live job in synth, newest database stage final" in col["class_check"]
    eco = dict(BY["kv3_pv_v6"])                                                      # real: ECO in route over a final database
    assert (eco["active_stage"], eco["done_stage"]) == ("route", "final")
    G.apply_overrides([eco], [])
    assert "STAGE-BEHIND" not in eco["class_check"]
    same = dict(BY["kv3_hub_C"])
    G.apply_overrides([same], [])
    assert "STAGE-BEHIND" not in same["class_check"]


# ---- the probe (the writer's input) -----------------------------------------------------------------------------------
def probe(tmp_path, cap):
    kit = tmp_path / "a" / "b" / "c" / "d" / "kit"
    kit.mkdir(parents=True)
    (kit / "5_1_grt.log").write_text("x\n")
    (kit / "NEXT_ITERATION.json").write_text('{\n "rule": "ITER_OVERFLOW",\n "overflow": 178097,\n "cong_class": "DIE-WIDE",\n "fix": "grow-outline",\n'
                                            ' "cong": {"total": 1, "report_capped": %s, "class": "DIE-WIDE", "fix": "grow-outline"}\n}\n' % cap)
    lst = tmp_path / "list"
    lst.write_text(str(kit) + "\n")
    r = subprocess.run(["bash", str(FLEET / "host_probe.sh")], capture_output=True, text=True, env=dict(os.environ, GAPLIST=str(lst), PATH=os.environ["PATH"]))
    k = [ln.split("\t") for ln in r.stdout.split("\n") if ln.startswith("K\t" + str(kit) + "\t")]
    assert k and k[0][2] == "OK", r.stdout + r.stderr
    return k[0][9]


def test_the_probe_carries_report_capped_through_to_the_audit(tmp_path, G):
    for cap in ("true", "false"):
        nit = probe(tmp_path / cap, cap)
        assert nit.startswith("rule:ITER_OVERFLOW overflow:178097 cong_class:DIE-WIDE fix:grow-outline") and nit.strip().endswith("report_capped:" + cap), nit
        out = G.nit_text(nit)
        assert ("(capped: lower bound" in out) == (cap == "true"), out
