"""KV-PC-HUB item 3: KV pc landing rings (u_bound.u_cland_*, write-enable flops u_wen = ot_meso_wen_ff NEG=WFALL, the
falling-edge half-cycle path from cland_fstart_in_*) -> rising-edge writer at +1 cycle.  Switch: the existing LATCH-FLOP
plan knob clock.latch_flop.ring_write_rise (default off = byte-identical), see kv_pc_ring_write_rise.json.  The RTL form is the
existing ot_dp_clk_landing_ca WFALL parameter (WFALL=0 -> u_wen on the rising edge); the lock-step bench is
rtl/test/meso/wrise/run.sh (pass +1 relation, mutants fail)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clock_landings as CL  # noqa: E402
import latch_flop as LF  # noqa: E402

DELTA = json.loads((HERE / "kv_pc_ring_write_rise.json").read_text())
PC = ("kv3_pc", "kv3_pc_v1")


def plan(on):
    p = {"clock": {"ring_hold": {"sender_ps": 80, "write_edge": "fall"}}}
    if on:
        p["clock"]["latch_flop"] = dict(DELTA["clock"]["latch_flop"], enable=True)
    return p


def test_default_off_keeps_pc_rings_on_the_falling_edge():
    for t in PC:
        assert CL.ring_write_fall(plan(False), t) is True
        assert CL.ring_write_fall(plan(False), t + "__cl254f2e73__r872e39b5a") is True


def test_knob_moves_only_the_pc_types_and_their_split_copies_to_the_rising_edge():
    p = plan(True)
    assert LF.spec(p)["ring_write_rise"] == list(PC)
    for t in PC:
        assert CL.ring_write_fall(p, t) is False
        assert CL.ring_write_fall(p, t + "__cl254f2e73__r872e39b5a") is False
    for other in ("kv3_hub_Eo", "kv3_io_cor", "kv3_sys_SD_v1"):
        assert CL.ring_write_fall(p, other) is True


def test_delta_ships_disabled():
    assert DELTA["clock"]["latch_flop"]["enable"] is False   # a plan owner flips it with the K / latency re-bind (+1 cycle)


def test_bench_is_wired():
    sh = (HERE.parent.parent / "rtl/test/meso/wrise/run.sh").read_text()
    assert "mut_nobump_pc" in sh and "plus1_pc" in sh
