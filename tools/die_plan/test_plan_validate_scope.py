"""PLAN-SCOPE 12-24 (COORD): OT_PLAN_VALIDATE_SCOPE=type for TRIAL kits: port-geometry errors of blocks that are neither the kit's type nor a direct partner
are set aside (printed, plan_validate_foreign.json, DO_NOT_COUNT_PLAN_ERRORS); everything else refuses as today; default unchanged."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys  # noqa: E402
import gen_rtl  # noqa: E402
import schema as S  # noqa: E402

RAW = {
    "partitions": [{"name": "a0", "type": "TA"}, {"name": "b0", "type": "TB"}, {"name": "c0", "type": "TC"}, {"name": "d0", "type": "TD"}, {"name": "a1", "type": "TA"}, {"name": "e0", "type": "TE"}],
    "ports": [
        {"id": "own_p", "src": {"part": "a0", "bus": "o"}, "dst": {"part": "b0", "bus": "i"}},       # touches the own type TA
        {"id": "partner_p", "src": {"part": "b0", "bus": "o"}, "dst": {"part": "c0", "bus": "i"}},   # touches the direct partner b0 (TB) of own_p
        {"id": "far_p", "src": {"part": "c0", "bus": "o"}, "dst": {"part": "d0", "bus": "i"}},       # TC -> TD: no end on TA or TB
        {"id": "far_q", "src": {"part": "d0", "bus": "o"}, "dst": {"part": "d0", "bus": "i"}},
        {"id": "a1_p", "src": {"part": "e0", "bus": "o"}, "dst": {"part": "a1", "bus": "i"}},          # only the SECOND instance of TA
        {"id": "lane_a", "src": {"part": "d0", "bus": "o"}, "dst": {"part": "c0", "bus": "i"}},        # on a lane that also has a port of own a0
        {"id": "lane_b", "src": {"part": "a0", "bus": "o"}, "dst": {"part": "e0", "bus": "i"}},
    ],
    "lanes": [{"id": "L1", "ports": ["lane_a", "lane_b"]}, {"id": "L2", "ports": ["far_p"]}],
}
GEOM = {
    "no_geometry": "port far_p: no pin geometry (give face/layers/window_um on the port, or face/window_um/layers on the src or dst type's bus / slot)",
    "conflict": "port far_p: port geometry ('E', [1.0, 2.0], ['M5'], 'lsb_low') != dst type geometry ('W', [1.0, 2.0], ['M5'], 'lsb_low') in the die frame",
    "window": "port far_p: window lo >= hi",
    "layer_missing": "port far_p: layer M12 not in die.layers",
    "layer_dir": "port far_p: layer M5 is V, a E face needs H",
    "envelope": "port far_p: window_um [1.0, 2.0] is not the envelope of its segments [[1.0, 1.5], [1.6, 2.1]]",
    "overlap": "port far_p: segments [0,5] and [4,9] overlap",
    "segments_pins": "port far_p: segments carry 3 pins, the port has 4",
    "pin_count": "port far_p: pin_um has 3 coordinates, the port has 4 pins",
    "off_tracks": "port far_p: pin_um[2] = 10.01 is off the M5 tracks",
    "outside": "port far_p: pin_um[2] = 10.01 outside window [1.0, 2.0]",
    "stripe": "port far_p: pin_um[2] = 10.01 sits on a M5 PG stripe band",
    "shares": "port far_p: pin_um[2] = 10.01 shares a M5 track",
    "tracks": "port far_p: 40 bits on M5 need 40 tracks, window has 30 off the PG stripes (90 in all)",
}


@pytest.mark.parametrize("name", sorted(GEOM))
def test_every_port_geometry_text_of_a_foreign_port_is_set_aside(name):
    mine, foreign = S.split_foreign_port_errors([GEOM[name]], ["TA"], RAW)
    assert (mine, foreign) == ([], [GEOM[name]])


def test_own_partner_and_unmapped_errors_still_refuse():
    own = "port own_p: window lo >= hi"
    partner = "port own_p: window lo >= hi"                  # the other end of an own<->partner port: refuses (see test_both_ends)
    unknown = "port ghost: window lo >= hi"                  # cannot be mapped to a port of the plan
    other_text = "port far_p: window lo >= hi, and more"     # not one of the exact geometry texts
    for e in (own, partner, unknown, other_text):
        assert S.split_foreign_port_errors([e], ["TA"], RAW) == ([e], []), e


def test_every_error_class_other_than_port_geometry_refuses_as_today():
    errs = ["port far_p: width 4 != src bus 'o' width 8", "port far_p: in 0 lanes (each port belongs to exactly one lane)",
            "port far_p: both ends on DIE", "port far_p: src bus 'o' is dir in, needs out", "lane L1: unknown port 'x'",
            "partition d0: bus 'i' is unbound (no port; tie-offs are not allowed)", "type TA: boom", "clock.spine.topology link_htree needs clock.spine.feed",
            "port far_p: src partition 'zz' unknown"]
    assert S.split_foreign_port_errors(errs, ["TA"], RAW) == (errs, [])


def test_a_partner_port_that_does_not_touch_the_own_type_is_set_aside():
    e = "port partner_p: window lo >= hi"                    # b0 -> c0: b0 is a partner of own a0, but this port never enters TA's kit
    assert S.split_foreign_port_errors([e], ["TA"], RAW) == ([], [e])


def test_both_ends_of_an_own_partner_port_refuse():
    e = "port own_p: window lo >= hi"
    assert S.split_foreign_port_errors([e], ["TA"], RAW) == ([e], [])        # own end a0 (src)
    assert S.split_foreign_port_errors([e], ["TB"], RAW) == ([e], [])        # own end b0 (dst): the same port seen from the other type
    e2 = "port a1_p: window lo >= hi"
    assert S.split_foreign_port_errors([e2], ["TA"], RAW) == ([e2], [])      # own end on the dst side


def test_an_own_type_with_several_instances_refuses_when_only_the_second_has_the_bad_port():
    e = "port a1_p: window lo >= hi"                          # a1 is the second TA partition; a0 has no error
    assert S.split_foreign_port_errors([e], ["TA"], RAW) == ([e], [])
    assert S.split_foreign_port_errors([e], ["TC"], RAW) == ([], [e])        # not a TC port


def test_a_port_between_two_other_blocks_on_a_lane_through_the_own_type_is_set_aside_and_the_own_port_of_that_lane_refuses():
    ea, eb = "port lane_a: window lo >= hi", "port lane_b: window lo >= hi"
    assert S.split_foreign_port_errors([ea, eb], ["TA"], RAW) == ([eb], [ea])     # both on lane L1: lane_a ends on d0 and c0 (foreign), lane_b on a0 (own)
    assert S.split_foreign_port_errors([ea], ["TD"], RAW) == ([ea], [])           # TD owns d0 = lane_a's own end
    e = "port far_p: window lo >= hi"                         # lane L2 has no port of TA
    assert S.split_foreign_port_errors([e], ["TA"], RAW) == ([], [e])
    assert S.split_foreign_port_errors([e], [], RAW) == ([e], [])            # no selection: nothing is foreign


def test_an_error_on_a_shared_lane_between_other_blocks_refuses_without_the_scope(monkeypatch, tmp_path):
    """the kit is not a DO_NOT_COUNT kit (no scope): the same port error stops the generation"""
    e = "port lane_a: window lo >= hi"
    _stub_validate(monkeypatch, [e])
    with pytest.raises(gen_rtl.GenError, match="lane_a"):
        gen_rtl.write_rtl(RAW, tmp_path / "o", types=["TA"], validate_types=["TA"])


def test_scope_mode_default_and_opt_in():
    assert S.plan_scope_mode({}, False, None) == ""
    assert S.plan_scope_mode({"OT_PLAN_VALIDATE_SCOPE": "type"}, True, ["TA"]) == "type"
    for env, trial, types in (({"OT_PLAN_VALIDATE_SCOPE": "type"}, False, ["TA"]), ({"OT_PLAN_VALIDATE_SCOPE": "type"}, True, None),
                              ({"OT_PLAN_VALIDATE_SCOPE": "Type"}, True, ["TA"]), ({"OT_PLAN_VALIDATE_SCOPE": "1"}, True, ["TA"])):
        with pytest.raises(ValueError):
            S.plan_scope_mode(env, trial, types)


def _stub_validate(monkeypatch, errs):
    monkeypatch.setattr(S, "validate", lambda raw: list(errs))


def test_write_rtl_default_refuses_a_foreign_geometry_error_as_today(monkeypatch, tmp_path):
    _stub_validate(monkeypatch, [GEOM["window"]])
    with pytest.raises(gen_rtl.GenError, match="plan invalid"):
        gen_rtl.write_rtl(RAW, tmp_path / "o", types=["TA"], validate_types=["TA"])


def test_write_rtl_with_foreign_out_sets_the_foreign_error_aside_and_goes_on(monkeypatch, tmp_path):
    _stub_validate(monkeypatch, [GEOM["window"]])
    sink = []
    try:
        gen_rtl.write_rtl(RAW, tmp_path / "o", types=["TA"], validate_types=["TA"], foreign_out=sink)
    except gen_rtl.GenError as e:
        assert "plan invalid" not in str(e)
    except Exception:           # the stub plan has no more: the validation is passed
        pass
    assert sink == [GEOM["window"]]


def test_write_rtl_with_foreign_out_still_refuses_an_own_error(monkeypatch, tmp_path):
    _stub_validate(monkeypatch, [GEOM["window"], "port own_p: window lo >= hi"])
    sink = []
    with pytest.raises(gen_rtl.GenError, match="own_p"):
        gen_rtl.write_rtl(RAW, tmp_path / "o", types=["TA"], validate_types=["TA"], foreign_out=sink)


def test_write_phys_in_scope_mode_sets_aside_in_the_kit_rtl_branch_and_refuses_an_own_error(monkeypatch, tmp_path, capsys):
    """the real write_phys (gtypes == [] branch): scope on, trial: a foreign error is printed and the run goes on to the next step (a sentinel); an own error refuses"""
    class Sentinel(Exception):
        pass
    monkeypatch.setenv("OT_PLAN_VALIDATE_SCOPE", "type")
    monkeypatch.setattr(gen_phys, "_bound_kit_plan", lambda *a, **k: (_ for _ in ()).throw(Sentinel()))
    monkeypatch.setattr(gen_phys, "tap_grid_density", lambda *a, **k: None)
    filelist = tmp_path / "fl.f"
    filelist.write_text("")
    raw = dict(RAW, partition_types={"TA": {}, "TB": {}, "TC": {}, "TD": {}}, die={})
    monkeypatch.setattr(S, "validate", lambda r: [GEOM["window"]])
    monkeypatch.setattr(S, "Plan", lambda r, p=None: type("P", (), {"types": {}, "raw": r, "die": {}})())
    with pytest.raises(Sentinel):
        gen_phys.write_phys(raw, tmp_path / "o", types=["TA"], kit_rtl={"TA": str(filelist)}, trial=True, master_slice=None)
    assert "port-geometry error(s) outside" in capsys.readouterr().err
    monkeypatch.setattr(S, "validate", lambda r: [GEOM["window"], "port own_p: window lo >= hi"])
    with pytest.raises(gen_rtl.GenError, match="own_p"):
        gen_phys.write_phys(raw, tmp_path / "o", types=["TA"], kit_rtl={"TA": str(filelist)}, trial=True, master_slice=None)
    monkeypatch.delenv("OT_PLAN_VALIDATE_SCOPE")
    with pytest.raises(gen_rtl.GenError, match="plan invalid"):               # default: unchanged, the foreign error refuses
        monkeypatch.setattr(S, "validate", lambda r: [GEOM["window"]])
        gen_phys.write_phys(raw, tmp_path / "o", types=["TA"], kit_rtl={"TA": str(filelist)}, trial=True, master_slice=None)


def test_write_phys_scope_without_trial_refuses(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_PLAN_VALIDATE_SCOPE", "type")
    monkeypatch.setattr(S, "validate", lambda r: [])
    with pytest.raises(ValueError, match="TRIAL"):
        gen_phys.write_phys(dict(RAW, partition_types={"TA": {}}, die={}), tmp_path / "o", types=["TA"], trial=False, master_slice=True)


def test_the_kit_gets_the_receipt_and_the_marker(tmp_path):
    kit = tmp_path / "kit" / "TA"
    S.write_foreign_receipt(kit, "ab" * 32, [GEOM["window"], GEOM["layer_dir"]])
    d = json.loads((kit / "plan_validate_foreign.json").read_text())
    assert d["plan_sha256"] == "ab" * 32 and d["errors"] == [GEOM["window"], GEOM["layer_dir"]] and d["scope"] == "type"
    assert (kit / "DO_NOT_COUNT_PLAN_ERRORS").is_file() and "2 port-geometry error(s)" in (kit / "DO_NOT_COUNT_PLAN_ERRORS").read_text()


def test_gen_phys_writes_the_receipt_into_every_selected_kit():
    src = Path(gen_phys.__file__).read_text()
    assert "S.write_foreign_receipt(kits[-1], _plan_sha(raw, plan_path), foreign_errs)" in src
    assert "foreign_out=foreign_errs if plan_scope == \"type\" else None" in src


def test_write_phys_writes_the_marker_and_the_receipt_into_the_kit(monkeypatch, tmp_path):
    """gap 1 (PR-REVIEW, COORD): the real write_phys runs the kit loop; a foreign error in scope mode leaves DO_NOT_COUNT_PLAN_ERRORS and
    plan_validate_foreign.json in the kit (removing the write_foreign_receipt call must turn this red).  Heavy kit steps are stubbed; the loop,
    the splitter and the receipt call are the real code."""
    kit_dir = tmp_path / "kit_TA"
    wrapper = tmp_path / "ta.sv"
    wrapper.write_text("module ta; endmodule\n")
    filelist = tmp_path / "fl.f"
    filelist.write_text(str(wrapper) + "\n")

    class P:
        types = {"TA": {"module": "ta"}}
        parts = {"a0": {"type": "TA"}}
    monkeypatch.setenv("OT_PLAN_VALIDATE_SCOPE", "type")
    monkeypatch.setattr(S, "validate", lambda r: [GEOM["window"]])            # a foreign error (far_p): scope mode sets it aside
    monkeypatch.setattr(S, "Plan", lambda r, p=None: type("PL", (), {"types": P.types, "raw": r, "die": {}, "parts": P.parts})())
    monkeypatch.setattr(gen_phys, "_bound_kit_plan", lambda *a, **k: (P, {}))
    monkeypatch.setattr(gen_phys, "write_type_kit", lambda *a, **k: str(kit_dir))
    for name in ("kit_bump_ports", "kit_rtl_defines", "kit_spare_out_bits", "kit_dead_inputs", "kit_rtl_land_slots"):
        monkeypatch.setattr(gen_phys, name, lambda *a, **k: None)
    import count_strap_evidence
    monkeypatch.setattr(count_strap_evidence, "write_for_kit", lambda *a, **k: None)
    import bound_reset_contract as BRC
    monkeypatch.setattr(BRC, "kit", lambda *a, **k: None)
    monkeypatch.setattr(gen_phys, "install_bound_native_reset", lambda *a, **k: None)
    raw = dict(RAW, partition_types={"TA": {}}, die={})
    try:
        gen_phys.write_phys(raw, tmp_path / "o", types=["TA"], kit_rtl={"TA": str(filelist)}, trial=True, master_slice=None)
    except Exception as e:
        # anything after the kit loop is out of this test's scope; the kit loop itself must have run
        assert "plan invalid" not in str(e), e
    marker = kit_dir / "DO_NOT_COUNT_PLAN_ERRORS"
    assert marker.is_file(), "the kit loop did not leave the marker"
    d = json.loads((kit_dir / "plan_validate_foreign.json").read_text())
    assert d["errors"] == [GEOM["window"]] and d["scope"] == "type" and len(d["plan_sha256"]) == 64
    assert "1 port-geometry error(s)" in marker.read_text()


def test_a_port_end_on_a_partition_that_is_not_in_the_plan_refuses_in_the_splitter():
    """gap 2 (PR-REVIEW, COORD): an end on an unknown partition cannot be shown foreign, so the splitter itself refuses (not only validate())"""
    raw = dict(RAW, ports=RAW["ports"] + [{"id": "ghost_end", "src": {"part": "zz9", "bus": "o"}, "dst": {"part": "d0", "bus": "i"}},
                                          {"id": "no_dst", "src": {"part": "d0", "bus": "o"}}])
    for pid in ("ghost_end", "no_dst"):
        e = "port %s: window lo >= hi" % pid
        assert S.split_foreign_port_errors([e], ["TA"], raw) == ([e], [])
