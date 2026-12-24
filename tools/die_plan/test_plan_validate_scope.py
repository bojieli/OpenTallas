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
    "partitions": [{"name": "a0", "type": "TA"}, {"name": "b0", "type": "TB"}, {"name": "c0", "type": "TC"}, {"name": "d0", "type": "TD"}],
    "ports": [
        {"id": "own_p", "src": {"part": "a0", "bus": "o"}, "dst": {"part": "b0", "bus": "i"}},       # touches the own type TA
        {"id": "partner_p", "src": {"part": "b0", "bus": "o"}, "dst": {"part": "c0", "bus": "i"}},   # touches the direct partner b0 (TB) of own_p
        {"id": "far_p", "src": {"part": "c0", "bus": "o"}, "dst": {"part": "d0", "bus": "i"}},       # TC -> TD: no end on TA or TB
        {"id": "far_q", "src": {"part": "d0", "bus": "o"}, "dst": {"part": "d0", "bus": "i"}},
    ],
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
    partner = "port partner_p: window lo >= hi"            # a port of a direct partner of an own-type port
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


def test_the_selection_and_the_partner_set_decide():
    e = "port far_p: window lo >= hi"
    assert S.split_foreign_port_errors([e], ["TA"], RAW)[1] == [e]          # c0/d0 are not near TA
    # TB (b0) has the partners a0 and c0: far_p touches c0, so it is a port of a direct partner
    assert S.split_foreign_port_errors([e], ["TB"], RAW) == ([e], [])
    assert S.split_foreign_port_errors([e], ["TD"], RAW) == ([e], [])        # far_p touches d0 itself
    assert S.split_foreign_port_errors([e], [], RAW) == ([e], [])            # no selection: nothing is foreign
    own_loop = dict(RAW, ports=RAW["ports"] + [{"id": "loop_a", "src": {"part": "a0", "bus": "o"}, "dst": {"part": "a0", "bus": "i"}}])
    e2 = "port loop_a: window lo >= hi"
    assert S.split_foreign_port_errors([e2], ["TA"], own_loop) == ([e2], [])  # a port on the kit's own partition only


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
