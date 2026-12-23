"""START order simulation (start_order_sim.py): the generated provider RTL + the real landing modules on measured
arrivals must reproduce every ring identity of the bind; a wrong PAD, a late reset or a missing part must fail."""
import copy
import shutil
import subprocess
from pathlib import Path

import pytest

import start_order_sim as SIM
import start_stage_emit as SE
import start_tree_resolve as R
import test_start_tree_resolve_ring as F

RTL = Path(__file__).resolve().parents[2] / "rtl/common/ot_dp_clk_landing_ca.sv"
needs_iverilog = pytest.mark.skipif(shutil.which("iverilog") is None, reason="iverilog not installed")


def vehicle(monkeypatch):
    s, A, tree, cyc, D = F.solved(monkeypatch)
    doc = R.manifest(tree, None, D, cyc, settle=1245)
    arr = cyc.corners["TT"]
    stage_arr = {x["id"]: arr.near(R.centre(x["rect_um"]))[2:4] for x in doc["stages"]}
    relay_arr = {r["id"]: arr.near(R.centre(r["rect_um"]))[2:4] for x in doc["stages"] for r in x.get("reset_relays", ())}
    reset_arr = {x["reset_port"]: 100.0 for x in doc["stages"]}
    part_arr = {q: arr.of_part(q, F.PINS[q])[2:4] for q in F.PINS}
    fall = {q: bool(s["count_aligned"]["regions"][q]["edge_fall"]) for q in F.PINS}
    return s, doc, (fall, part_arr, stage_arr, relay_arr, reset_arr)


def simulate(tmp_path, doc, model, wire=0.0, name="t"):
    tb = tmp_path / f"{name}.v"
    tb.write_text(SIM.testbench(doc, *model, wire, 3, SIM.cycles_needed(doc)))
    sv = tmp_path / f"{name}_provider.sv"
    sv.write_text(SE.manifest_sv(doc))
    vvp = tmp_path / f"{name}.vvp"
    rtl = tmp_path / "landing_modules.sv"
    rtl.write_text(SIM.landing_modules([RTL.read_text()]))
    subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", str(vvp), str(rtl), str(sv), str(tb)], check=True)
    return subprocess.run(["vvp", "-n", str(vvp)], check=True, capture_output=True, text=True).stdout


@needs_iverilog
def test_solved_provider_passes_order_reset_and_stability(monkeypatch, tmp_path):
    s, doc, model = vehicle(monkeypatch)
    runs = {("TT", w): simulate(tmp_path, doc, model, w, f"w{int(w)}") for w in (0.0, R.CLEAN_PS)}
    rep = SIM.judge(s, runs)
    assert rep["verdict"] == "PASS", rep
    assert all(r["started"] == 6 and r["identities"] == 6 and r["reset_late"] == 0 for r in rep["runs"])
    assert rep["unstable_between_wire_delays"]["TT"]["parts"] == 0


@needs_iverilog
def test_wrong_pad_breaks_the_order(monkeypatch, tmp_path):
    s, doc, model = vehicle(monkeypatch)
    bad = copy.deepcopy(doc)
    feed = {o["dst_part"]: o["stage"] for o in bad["die_outputs"]}
    victim = next(x for x in bad["stages"] if x["id"] == feed["b"] and not x["root"])
    assert feed["a"] != feed["b"]                    # b has its own final stage: only b moves
    victim["pad"] += 1                               # mutation: part b starts one cycle late
    rep = SIM.judge(s, {("TT", 0.0): simulate(tmp_path, bad, model)})
    assert rep["verdict"] == "FAIL" and rep["runs"][0]["identity_failures"] >= 1


@needs_iverilog
def test_late_stage_reset_is_reported(monkeypatch, tmp_path):
    s, doc, model = vehicle(monkeypatch)
    bad = copy.deepcopy(doc)
    for x in bad["stages"]:
        if not x["root"]:
            x["reset_source"]["raw_release"] = 5000  # released long after the root's START went out
    rep = SIM.judge(s, {("TT", 0.0): simulate(tmp_path, bad, model)})
    assert rep["verdict"] == "FAIL" and rep["runs"][0]["reset_late"] >= 1


def test_judge_fails_on_missing_part_and_unfinished_sim():
    s = F.side()
    A, _ = R.ring_origins(s)
    ok = "".join(f"ORIGIN {q} {A[q] + 100}\n" for q in F.PINS) + "SIM_END\n"
    assert SIM.judge(s, {("TT", 0.0): ok})["verdict"] == "PASS"
    assert SIM.judge(s, {("TT", 0.0): ok.replace("SIM_END\n", "")})["verdict"] == "FAIL"
    lost = "\n".join(l for l in ok.splitlines() if not l.startswith("ORIGIN f ")) + "\n"
    r = SIM.judge(s, {("TT", 0.0): lost})
    assert r["verdict"] == "FAIL" and r["runs"][0]["first_not_started"] == ["f"]
    late = ok + "RESET_LATE stage s1\n"
    assert SIM.judge(s, {("TT", 0.0): late})["verdict"] == "FAIL"
    moved = ok.replace(f"ORIGIN f {A['f'] + 100}", f"ORIGIN f {A['f'] + 101}")      # f is alone: identities still hold
    r = SIM.judge(s, {("TT", 0.0): ok, ("TT", 83.9): moved})
    assert r["verdict"] == "FAIL" and r["unstable_between_wire_delays"]["TT"]["first"] == ["f"]
    assert SIM.judge(s, {})["verdict"] == "FAIL"                                    # nothing ran: never a pass


def test_landing_modules_are_the_real_text_and_unique():
    text = RTL.read_text()
    cut = SIM.landing_modules([text])
    assert all(f"module {m}" in cut for m in SIM.NEEDED) and "always @(negedge clk) sf <= p_start;" in cut
    assert all(block in text for block in cut.strip().split("\nendmodule\n")[:1])
    with pytest.raises(SIM.SimError, match="2 definitions"):
        SIM.landing_modules([text, text])
