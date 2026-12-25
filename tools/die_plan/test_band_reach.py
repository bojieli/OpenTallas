"""BANDREACH 12-16 (KV-PV2NE, COORD): a landing ring band's far hop to its REAL port window, and a stale recorded entry pin.

The fixtures are deliberately LOADABLE plans (schema / die / partitions / partition_types / ports / lanes), so that
clock_landing_plan's window fills really run.  An earlier draft used toy plans without a `die`: both fills raised, every
assertion still passed because it only looked at FAIL lines, and the gate's promote_crashes would have turned the resulting
WARN *-UNCHECKED into a FAIL on the very plans asserted to be clean.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import band_reach as BR  # noqa: E402
import pre_diff as PD  # noqa: E402

W, H = 2000.0, 1000.0
# the flag this class used to block under.  Kept ONLY so the tests can prove setting it does nothing (COORD 12-16: not
# blocking-under-a-flag that someone will set).  band_reach.py no longer reads any env.
DEAD_BLOCK_ENV = {"OT_PRE_BANDREACH_BLOCK": "1"}


def _plan(rect, window=(100.0, 200.0), face="S", recorded=None, bits=1056, rects=None, band="i_b", ports=()):
    """one type with a type-local bus window and one band; `ports` only for the port-fill form"""
    b = dict(rect_um=rect, max_pin_to_band_hop_um=12.5)
    if rects:
        b["rects_um"] = rects
    src = [dict(name=band, pin_xy_um=list(recorded))] if recorded else []
    buses = [dict(name=band, width=bits, face=face, window_um=list(window))] if window else []
    return dict(schema="x", die=dict(name="d", outline_um=[4000.0, 2000.0], reach_um=405.0),
                partitions=[dict(name="p", type="t", origin_um=[0.0, 0.0], orient="R0")],
                partition_types=dict(t=dict(
                    outline_um=[W, H], buses=buses,
                    clock=dict(landing_contract=dict(bands={band: b}, collector_local_sources=src)))),
                ports=list(ports), lanes=[])


def _run(tmp_path, plan, name="p.json", env=None, all_types=False):
    f = tmp_path / name
    f.write_text(json.dumps(plan))
    return BR.findings(str(f), all_types=all_types, env=env if env is not None else {})


def _fails(out):
    return [x for x in out if x.startswith("FAIL") or x.startswith("WARN")]


# ----------------------------------------------------------------- the fills really run on these fixtures
def test_the_window_fills_run_and_report_no_limit(tmp_path):
    out = _run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0]))
    assert [x for x in out if "UNCHECKED" in x] == []
    assert [x for x in out if x.startswith("LIST BANDREACH-LIMIT")] == []
    assert any("1 band(s) measured" in x for x in out)


def test_the_real_port_window_form_is_measured(tmp_path):
    """the KV form this class exists for: the bus declares its geometry only on the die port, not on the type"""
    port = dict(id="pt1", face="S", window_um=[100.0, 200.0],
                src=dict(part="__die__", bus="i_b"), dst=dict(part="p", bus="i_b"))
    # no type-local window at all: only _fill_port_windows can supply it
    plan = _plan([500.0, 0.0, 600.0, 10.0], window=None, ports=[port])
    out = _run(tmp_path, plan)
    assert [x for x in out if x.startswith("LIST BANDREACH-LIMIT")] == []
    # the die port is on S, so the part sees the OPPOSITE face: window 100-200 on N, pin (150, 1000)
    hop = [x for x in out if x.startswith("LIST BANDREACH-HOP")]
    assert len(hop) == 1 and "pin 150,1000" in hop[0]
    assert any(x.startswith("WARN BANDREACH t/i_b") and "N-face port window" in x for x in out)


def test_a_fill_that_cannot_run_is_a_limit_not_an_unchecked(tmp_path):
    """promote_crashes turns any WARN naming an exception into FAIL <CLASS>-UNCHECKED and the whole PRE into exit 1"""
    plan = _plan([140.0, 0.0, 160.0, 30.0])
    plan.pop("die")                                   # schema.Plan cannot load it, so both fills raise
    out = _run(tmp_path, plan)
    assert [x for x in out if "UNCHECKED" in x] == []
    assert len([x for x in out if x.startswith("LIST BANDREACH-LIMIT")]) == 2
    assert all("did not run" in x for x in out if x.startswith("LIST BANDREACH-LIMIT"))


# ----------------------------------------------------------------- the measurement
def test_far_hop_is_to_the_far_corner():
    assert BR.far_hop([140.0, 0.0, 160.0, 30.0], [150.0, 0.0]) == 40.0
    assert BR.far_hop([500.0, 0.0, 600.0, 10.0], [150.0, 0.0]) == 460.0


def test_a_band_in_reach_has_no_finding(tmp_path):
    assert _fails(_run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0]))) == []


def test_a_band_over_reach_is_reported_with_type_and_band_as_subject(tmp_path):
    out = _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]))
    f = [x for x in out if x.startswith("WARN BANDREACH ")]
    assert len(f) == 1 and PD.subject(f[0]) == ("BANDREACH", "t/i_b") and "1056 bits" in f[0]
    hop = [x for x in out if x.startswith("LIST BANDREACH-HOP")]
    assert len(hop) == 1 and "far hop 460 um" in hop[0] and "by 57.2" in hop[0] and "records 12.5" in hop[0]


def test_many_rect_band_takes_the_worst_rect(tmp_path):
    out = _run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0], rects=[[140.0, 0.0, 160.0, 30.0], [500.0, 0.0, 600.0, 10.0]]))
    assert any("far hop 460 um" in x for x in out)


def test_monitor_bands_and_rectless_bands_are_skipped(tmp_path):
    assert _fails(_run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0], band="monitor_0"), "m.json")) == []
    p = _plan([500.0, 0.0, 600.0, 10.0])
    p["partition_types"]["t"]["clock"]["landing_contract"]["bands"]["i_b"].pop("rect_um")
    assert _fails(_run(tmp_path, p, "r.json")) == []


def test_unused_types_are_skipped_unless_all_types(tmp_path):
    p = _plan([500.0, 0.0, 600.0, 10.0])
    p["partitions"] = [dict(name="p", type="other", origin_um=[0.0, 0.0], orient="R0")]
    p["partition_types"]["other"] = dict(outline_um=[W, H])
    assert _fails(_run(tmp_path, p, "u.json")) == []
    assert any(x.startswith("WARN BANDREACH t/i_b") for x in _run(tmp_path, p, "u.json", all_types=True))


def test_a_bus_with_no_window_is_counted_not_guessed(tmp_path):
    """The windowless band must produce no finding of its own -- never a guessed window.  A SECOND, measurable band is in
    the fixture on purpose: with only the windowless one the run measures nothing and is vacuous, which is a true but
    different finding, and asserting its absence here would have tested the wrong thing."""
    p = _plan([140.0, 0.0, 160.0, 30.0])                       # in reach, measurable: keeps the run non-vacuous
    p["partition_types"]["t"]["clock"]["landing_contract"]["bands"]["i_nowin"] = dict(
        rect_um=[500.0, 0.0, 600.0, 10.0], max_pin_to_band_hop_um=12.5)
    out = _run(tmp_path, p, "nowin.json")
    assert _fails(out) == []                                   # no band finding, and no VACUOUS: one band WAS measured
    assert any("1 band(s) have no type-local port window" in x for x in out)
    assert any(x.startswith("LIST BANDREACH-SUMMARY 1 band(s) measured of 2 declared") for x in out)


# ----------------------------------------------------------------- the pin sub-class
def test_stale_on_face_pin_is_its_own_finding(tmp_path):
    out = _run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0], recorded=(60.0, 0.0)))
    pin = [x for x in out if x.startswith("WARN BANDREACH-PIN ")]
    assert len(pin) == 1 and PD.subject(pin[0]) == ("BANDREACH-PIN", "t/i_b")
    assert "on the S face but outside it" in pin[0]
    assert [x for x in out if x.startswith("WARN BANDREACH t/")] == []        # separate findings


def test_a_pin_on_another_face_is_stale_not_interior(tmp_path):
    """the worst case: the band changed face and collector_local_sources kept the old pin"""
    out = _run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0], recorded=(150.0, H)))
    pin = [x for x in out if x.startswith("WARN BANDREACH-PIN ")]
    assert len(pin) == 1 and "on another face entirely" in pin[0]


def test_an_in_window_pin_and_an_interior_pin_do_not_fail(tmp_path):
    assert _fails(_run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0], recorded=(150.0, 0.0)), "in.json")) == []
    interior = _run(tmp_path, _plan([140.0, 0.0, 160.0, 30.0], recorded=(150.0, 400.0)), "int.json")
    assert _fails(interior) == [] and any("1 interior pin(s)" in x for x in interior)


def test_an_interior_pin_does_not_hide_an_over_reach_band(tmp_path):
    out = _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0], recorded=(150.0, 400.0)))
    assert any(x.startswith("WARN BANDREACH t/i_b") for x in out)
    assert [x for x in out if x.startswith("WARN BANDREACH-PIN ")] == []


def test_pin_class_on_each_face():
    assert BR.pin_class(None, "S", (W, H), (100.0, 200.0)) == "none"
    assert BR.pin_class([150.0, 0.0], "S", (W, H), (100.0, 200.0)) == "onface_inside"
    assert BR.pin_class([60.0, 0.0], "S", (W, H), (100.0, 200.0)) == "onface_STALE"
    assert BR.pin_class([150.0, H], "N", (W, H), (100.0, 200.0)) == "onface_inside"
    assert BR.pin_class([0.0, 150.0], "W", (W, H), (100.0, 200.0)) == "onface_inside"
    assert BR.pin_class([W, 650.0], "E", (W, H), (100.0, 200.0)) == "onface_STALE"
    assert BR.pin_class([150.0, H], "S", (W, H), (100.0, 200.0)) == "offface_STALE"
    assert BR.pin_class([0.0, 150.0], "S", (W, H), (100.0, 200.0)) == "offface_STALE"
    assert BR.pin_class([500.0, 400.0], "S", (W, H), (100.0, 200.0)) == "interior"


# ----------------------------------------------------------------- severity and PRE-DIFF
def test_this_class_refuses_on_nothing_under_any_env(tmp_path):
    """COORD 12-16: report-only, and NOT blocking-under-a-flag.  The measure cannot separate a real band from a sound one
    (i_kvs_hroot_Q_o_cN scores identically at 1547.1 um where it is REAL and where it is SOUND), so no threshold is right."""
    warn = _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]), "w.json")
    assert any(x.startswith("WARN BANDREACH t/i_b") for x in warn)
    assert [x for x in warn if x.startswith("FAIL")] == []
    assert any("refuses on nothing" in x for x in warn)
    # the old flag is gone, not merely defaulted off: setting it must change nothing at all
    assert _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]), "b.json", env=DEAD_BLOCK_ENV) == warn
    assert "OT_PRE_BANDREACH_BLOCK" not in Path(BR.__file__).read_text()


def test_an_improved_hop_does_not_change_the_line(tmp_path):
    """PRE-DIFF blocks on CHANGED, so a hop that merely improved must not alter the finding text"""
    worse = _run(tmp_path, _plan([500.0, 0.0, 700.0, 10.0]), "worse.json")
    better = _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]), "better.json")
    fw = [x for x in worse if x.startswith("WARN BANDREACH t/")]
    fb = [x for x in better if x.startswith("WARN BANDREACH t/")]
    assert fw == fb                                        # identical: PRE-DIFF inherits, never blocks an improvement
    assert [x for x in worse if x.startswith("LIST BANDREACH-HOP")] != \
           [x for x in better if x.startswith("LIST BANDREACH-HOP")]      # the magnitude is still reported


def test_pre_diff_inherits_a_base_band_and_sees_a_new_one(tmp_path):
    """C5 itself carries 213 over-reach bands, so a report built on it must inherit them rather than re-listing them.
    Nothing here blocks any more; the property under test is that the DIFF stays readable."""
    base = [x for x in _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]), "base.json") if x.startswith("WARN")]
    same = [x for x in _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0]), "same.json") if x.startswith("WARN")]
    better = [x for x in _run(tmp_path, _plan([500.0, 0.0, 550.0, 10.0]), "bet.json") if x.startswith("WARN")]
    fresh = [x for x in _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0], band="i_c"), "new.json")
             if x.startswith("WARN")]
    for rows, what in ((same, "an unchanged band"), (better, "an improved hop")):
        d = PD.diff(rows, base)
        assert d["inherited"] and not d["new"] and not d["changed"], what
    d3 = PD.diff(fresh, base)
    assert d3["new"] and not d3["inherited"]


def test_the_plan_file_is_not_mutated(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_plan([500.0, 0.0, 600.0, 10.0])))
    before = f.read_bytes()
    BR.findings(str(f), env={})
    assert f.read_bytes() == before


# ----------------------------------------------------------------- wiring and CLI
def test_gate_wiring_registers_the_class():
    import gate_policy as GP
    import plan_gate_pre as PGP
    assert "BANDREACH" in PGP.CLASSES
    # COORD 12-16: the CLASS must be registered report-only, not merely default to WARN.  gate_policy's rule is that a class
    # absent from REPORT_ONLY blocks, so this assertion is the one that keeps the fleet safe if a FAIL line ever reappears.
    assert GP.token_class("BANDREACH") == "BANDREACH"
    assert GP.token_class("BANDREACH-PIN") == "BANDREACH"
    assert GP.token_class("BANDREACH-VACUOUS") == "BANDREACH"
    assert GP.token_class("BANDREACH-UNCHECKED") == "BANDREACH"
    assert GP.demote(["FAIL BANDREACH t/i_b: x"]) != ["FAIL BANDREACH t/i_b: x"]
    assert not any(x.startswith("FAIL") for x in GP.demote(["FAIL BANDREACH t/i_b: x"]))
    assert "BANDREACH" in GP.SKIP_IN_BLOCK               # and the block tier does not even run it


def test_cli_tsv_argument_handling(tmp_path, capsys):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_plan([500.0, 0.0, 600.0, 10.0])))
    out = tmp_path / "o.tsv"
    assert BR.main([str(f), "--tsv", str(out)]) == 0
    head = out.read_text().splitlines()
    assert head[0].split("\t") == BR.TSV_KEYS and len(head) == 2
    assert BR.main([str(f), "--tsv"]) == 2              # a path-less --tsv is refused, not an IndexError
    assert BR.main(["--tsv", str(out)]) == 2            # and the tsv path is not mistaken for a plan


def test_a_plan_with_no_band_at_all_is_not_a_defect(tmp_path):
    """"zero examined must FAIL" read literally would refuse every band-free plan -- most of S81.  Nothing to measure is
    not the same fact as a check that measured nothing, and only the second is a defect."""
    empty = _plan([140.0, 0.0, 160.0, 30.0])
    empty["partition_types"]["t"]["clock"]["landing_contract"]["bands"] = {}
    out = _run(tmp_path, empty, "e.json")
    assert any(x.startswith("LIST BANDREACH-SUMMARY 0 band(s) measured of 0 declared") for x in out)
    assert any("nothing to check" in x for x in out)
    assert not any("BANDREACH-VACUOUS" in x for x in out)
    assert _fails(out) == []


def test_a_run_that_measured_none_of_its_declared_bands_is_reported_as_vacuous(tmp_path):
    """COORD's vacuous-check rule, the case that IS a defect: the plan declares a band this check is meant to measure and
    the run measured none of them, so the absence of a finding proves nothing about reach."""
    out = _run(tmp_path, _plan([500.0, 0.0, 600.0, 10.0], window=None), "v.json")
    assert any(x.startswith("WARN BANDREACH-VACUOUS") and "declares 1 measurable band" in x for x in out)
    assert any(x.startswith("LIST BANDREACH-SUMMARY 0 band(s) measured of 1 declared") for x in out)
    # it is a WARN, not a FAIL: a FAIL here would be demoted by the class's own report-only registration and block nothing,
    # which is the very "check that looks like it blocks and cannot" the rule exists to stop.  See the module doc.
    assert [x for x in out if x.startswith("FAIL")] == []


def test_the_die_name_is_carried_for_the_census_merge_key(tmp_path):
    f = tmp_path / "d.json"
    f.write_text(json.dumps(_plan([500.0, 0.0, 600.0, 10.0])))
    rows, _notes, _declared = BR.measure(str(f))
    assert [r["die"] for r in rows] == ["d"]
    p = _plan([500.0, 0.0, 600.0, 10.0])
    p["die"] = {"outline_um": [4000.0, 2000.0], "reach_um": 405.0}       # no name: blank, never a guess from the path
    f2 = tmp_path / "d2.json"
    f2.write_text(json.dumps(p))
    assert [r["die"] for r in BR.measure(str(f2))[0]] == [""]
