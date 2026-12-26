"""ot_s81_rxv_live: unit bench, four broken copies that must fail, and the switch in every MU72 end slice wrapper."""
import pathlib, re, shutil, subprocess, sys
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[5]
MU72 = ROOT / "rtl/dsrom_sys/s81_dv/slice/mu72"
BOUND = ROOT / "physical/die_plan/s81/bind/source_modules/portfix178"   # the copies the die bind reads
DUT = MU72 / "ot_s81_rxv_live.sv"
_v = pathlib.Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"
VERILATOR = str(_v) if _v.exists() else shutil.which("verilator")

BROKEN = {   # name: (text, replacement); each text must occur exactly once
    "fixed count from the own release": ("if (!(live_q && en_i))", "if (!en_i)"),
    "count goes on after a link loss": ("if (!(live_q && en_i)) cnt <= {CW{1'b0}};", "if (!(live_q && en_i)) cnt <= cnt;"),
    "one clock too early": ("cnt == CW'(LIVE-1)", "cnt == CW'(LIVE-2)"),
    "closes again when the link drops": ("if (!en_o) begin", "if (!live_q) begin en_o <= 1'b0; cnt <= {CW{1'b0}}; end else if (!en_o) begin"),
}


def run(tmp, text):
    dut = tmp / "dut.sv"
    dut.write_text(text)
    b = subprocess.run([VERILATOR, "--binary", "--timing", "-Wno-fatal", "-Wno-lint", "--top-module", "tb_s81_rxv_live",
                        "-Mdir", str(tmp / "o"), str(dut), str(pathlib.Path(__file__).with_name("tb_s81_rxv_live.sv"))],
                       capture_output=True, text=True)
    assert b.returncode == 0, b.stderr[-2000:]
    return subprocess.run([str(tmp / "o/Vtb_s81_rxv_live")], capture_output=True, text=True).stdout


@pytest.mark.skipif(VERILATOR is None, reason="no verilator")
def test_unit(tmp_path):
    assert "PASS rxv_live" in run(tmp_path, DUT.read_text())


@pytest.mark.skipif(VERILATOR is None, reason="no verilator")
@pytest.mark.parametrize("name", BROKEN)
def test_broken_copy_fails(tmp_path, name):
    old, new = BROKEN[name]
    t = DUT.read_text()
    assert t.count(old) == 1
    out = run(tmp_path, t.replace(old, new))
    assert "FAIL rxv_live" in out, out[-500:]


def wrappers():
    for d in (MU72, BOUND):
        for f in sorted(d.glob("ot_s81sl_slice_lep*_mu_72.sv")):
            yield pytest.param(f, id=f"{d.name}-{f.stem}")


@pytest.mark.parametrize("f", list(wrappers()))
def test_every_lane_has_the_switch(f):
    """On: each lane's rx[0] comes from its own gate, on the clock and reset of that lane.  Off: the plain rxv."""
    t = f.read_text()
    lanes = re.findall(r"^    dsfd_coll_lane_\w+ .*u_ln(\d) \(\.ck\((\w+)\), \.rs\((\w+)\)", t, re.M)
    assert len(lanes) in (2, 4)
    blk = r"`ifdef OT_S81SL_RXV_LIVE\n(.*?)(?:`else\n(.*?))?`endif\n"
    on = re.sub(blk, lambda m: m[1], t, flags=re.S)
    off = re.sub(blk, lambda m: m[2] or "", t, flags=re.S)
    assert "rxg" not in off and "ot_s81_rxv_live" not in off and "OT_S81SL_RXV_LIVE" not in off
    for i, ck, rs in lanes:
        word = f"assign lrx{i} = {{rx{i}[512], rx{i}[513], rx{i}[511:0], n{i}%s}};"
        assert off.count(word % "rxv") == 1
        assert on.count(word % "rxg") == 1 and word % "rxv" not in on
        gate = (f"ot_s81_rxv_live #(.LIVE(256)) u_rxg{i} (.ck({ck}), .rs({rs}), .live(rx{i}[513]), "
                f".en_i(n{i}rxv), .en_o(n{i}rxg));")
        assert on.count(gate) == 1
        assert on.index("wire " + rs if "wire " + rs in on else rs) < on.index(gate)
