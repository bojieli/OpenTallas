"""ROW-18 opt-in ready relay on the observer's cland_up_ready term (clock_landings.observer_relay / gate_observer,
clock_landing_plan._observer_row / _observer_relay_cycles).  Default (no key) stays byte-identical."""
import pytest
import clock_landing_plan as CP
from clock_landings import LandingError, gate_observer, observer_relay, OBSERVER_RELAY_CYCLES

SPEC = dict(module="qfd_sys_face_lctx3_wrapped", instance_suffix="u_sys_face", fault_port="obs_fault",
            ready_port="seq_cfg_image_ready")
TEXT = "    qfd_sys_face_lctx3_wrapped native_u_sys_face (\n        .obs_fault((a | b)),\n        .seq_cfg_image_ready(c[0])\n    );\n"
OLD_OUT = ("    qfd_sys_face_lctx3_wrapped native_u_sys_face (\n        .obs_fault((((a | b)) | cland_up_fault)),\n"
           "        .seq_cfg_image_ready(((c[0]) & cland_up_ready))\n    );\n")


def test_default_is_byte_identical_to_the_unrelayed_emission():
    assert gate_observer(TEXT, SPEC) == OLD_OUT
    assert gate_observer(TEXT, dict(SPEC, ready_relay=False)) == OLD_OUT


def test_relay_emission_is_one_face_flop_and_the_and_reads_its_q():
    out = gate_observer(TEXT, dict(SPEC, ready_relay=True))
    assert "    wire cland_up_ready_rq;\n    ot_dp_landing_face u_cland_up_ready_rly (.clk(clk), .d(cland_up_ready), .q(cland_up_ready_rq));\n" in out
    assert ".seq_cfg_image_ready(((c[0]) & cland_up_ready_rq))" in out
    assert ".obs_fault((((a | b)) | cland_up_fault))" in out          # fault stays unrelayed
    assert out.count("cland_up_ready)") == 1 and "& cland_up_ready)" not in out   # AND no longer reads the collector directly
    assert out.index("u_cland_up_ready_rly") < out.index("native_u_sys_face")


def test_relay_record_prices_one_status_cycle_and_no_data_cycle():
    r = observer_relay(dict(SPEC, ready_relay=True, ready_relay_xy_um=[10, 20.5]))
    assert (r["status_cycles_added"], r["data_cycles_added"], r["flops"], r["module"]) == (1, 0, 1, "ot_dp_landing_face")
    assert r["xy_um"] == [10.0, 20.5] and OBSERVER_RELAY_CYCLES == 1
    assert "xy_um" not in observer_relay(dict(SPEC, ready_relay=True))
    assert observer_relay(SPEC) is None and observer_relay(dict(SPEC, ready_relay=False)) is None


@pytest.mark.parametrize("bad", [dict(ready_relay="yes"), dict(ready_relay=1), dict(ready_relay_xy_um=[1, 2]),
                                 dict(ready_relay=True, ready_relay_xy_um=[1]), dict(ready_relay=True, ready_relay_xy_um=[1, True]),
                                 dict(ready_relay=True, ready_relay_xy_um=[1, float("nan")])])
def test_bad_relay_rows_fail_closed(bad):
    with pytest.raises(LandingError):observer_relay(dict(SPEC, **bad))
    with pytest.raises(LandingError):gate_observer(TEXT, dict(SPEC, **bad))


def test_relay_name_collision_fails():
    with pytest.raises(LandingError):gate_observer("    wire cland_up_ready_rq;\n" + TEXT, dict(SPEC, ready_relay=True))


def test_plan_passes_the_relay_keys_only_when_the_row_has_them():
    assert CP._observer_row(SPEC) == SPEC
    assert CP._observer_row(dict(SPEC, ready_relay=True, ready_relay_xy_um=[1, 2])) == dict(SPEC, ready_relay=True, ready_relay_xy_um=[1, 2])
    assert CP._observer_row(dict(SPEC, junk=1)) == SPEC


def test_plan_prices_one_cycle_with_the_relay_and_none_without():
    assert CP._observer_relay_cycles(None) == 0 and CP._observer_relay_cycles(SPEC) == 0
    assert CP._observer_relay_cycles(dict(SPEC, ready_relay=False)) == 0
    assert CP._observer_relay_cycles(dict(SPEC, ready_relay=True)) == 1
    with pytest.raises(ValueError):CP._observer_relay_cycles(dict(SPEC, ready_relay="true"))


def test_compose_validates_the_relay_row_before_anything_else():
    with pytest.raises(ValueError, match="ready_relay"):CP.compose({}, {}, observer=dict(SPEC, ready_relay="true"))


def _formal_inputs():
    import os, shutil
    from pathlib import Path
    sv = Path(os.environ.get("LANDING_SV") or Path(__file__).resolve().parents[2] / "rtl/common/ot_dp_clk_landing.sv")
    yosys = os.environ.get("YOSYS") or "/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys"
    if not sv.is_file() or not (Path(yosys).is_file() or shutil.which("yosys")):
        pytest.skip("rtl/common/ot_dp_clk_landing.sv or yosys not available")
    return sv, Path(yosys) if Path(yosys).is_file() else Path(shutil.which("yosys"))


@pytest.mark.parametrize("mutation", [None, "wrong_d", "drop_term", "bypass", "two_flops"])
def test_formal_relay_proof_and_mutations(mutation, tmp_path):
    """tools/die_plan/prove_observer_relay.sh: yosys temporal induction on the REAL collector/face RTL and the tool's own
    gate_observer emission.  No mutation: proven.  Each mutation of the emitted relay text: the proof must fail."""
    import os, subprocess
    from pathlib import Path
    sv, yosys = _formal_inputs()
    sh = Path(__file__).resolve().parent / "prove_observer_relay.sh"
    r = subprocess.run(["bash", str(sh)] + ([mutation] if mutation else []), capture_output=True, text=True,
                       env=dict(os.environ, YOSYS=str(yosys), LANDING_SV=str(sv), WORK=str(tmp_path)))
    assert r.returncode == 0, r.stdout + r.stderr
    assert ("proof PASS" if mutation is None else "proof FAILED (expected)") in r.stdout


def _side(relay):
    bud = dict(raw_reset_release_max_cycles=8, ring_train_max_cycles=21, local_registered_depths={"root": 3, "west": 2},
               ready_at_glue_max_cycles=0, **({"observer_ready_relay_cycles": 1} if relay else {}))
    return dict(collector=dict(root="root", edges=[dict(src="west", dst="root", seam=True, boot_transport_extra_cycles=3)], boot_budget=bud))


def test_every_ready_bound_rederivation_keeps_the_relay_cycle():
    """START-SETTLE (plan_gate_pre.start_settle_bound), the monitor relay reprice and the monleg rebase all re-derive
    boot_budget.ready_at_glue_max_cycles from the collector graph: each must add observer_ready_relay_cycles."""
    import plan_gate_pre as G
    import reach_relay_plan as RP
    base = G.start_settle_bound(_side(False), 8)
    assert G.start_settle_bound(_side(True), 8) == base + 1
    for relay in (False, True):
        side = _side(relay)
        rep = RP.reprice_monitor_budget(side, [dict(src="west", dst="root", bundle="west", relays=2)], raw_release_cycles=8)
        assert rep["root_cycles"] == side["collector"]["boot_budget"]["ready_at_glue_max_cycles"] == base + 2 + relay
