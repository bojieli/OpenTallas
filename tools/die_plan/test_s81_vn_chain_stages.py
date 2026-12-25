"""S81 leaf norm unit: extra register stages on the partial sum from ot_s81sl_vn_a to ot_s81sl_vn_b (parameter CXS).

The miter bench runs ot_s81sl_vn_sp against the unsplit ot_s81sl_vn on random norms, reads, gains and rstd loads.  With CXS
stages every port must still agree on its edge, and p_v / p_d must leave exactly CXS edges later, with no fault.
Red controls: only the valid delayed, and the stages present while the bench expects none.
"""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
S = "rtl/dsrom_sys/s81_dv/slice/"
SRC = ["rtl/lib/ot_rst_relay.sv", "rtl/hdc/ot_hdc_delay.sv", "rtl/hdc/ot_hdc_sfu.sv", "rtl/hdc/ot_hdc_fastfp.sv",
       "rtl/hdc/ot_hdc_fastfp_lat_f12.sv", "rtl/hdc/ot_hdc_fp32_f12.sv", "rtl/hdc/ot_hdc_fp32_mul_lat.sv",
       "rtl/hdc/ot_hdc_fp32_add_lat.sv", "rtl/hdc/ot_hdc_prefix.sv", "rtl/hdc/ot_hdc_fpu.sv",
       "rtl/hdc/ot_hdc_fp32_mul_pipe.sv", "rtl/proto/ot_fp32_add_rne_pipe.sv", "rtl/hdc/v41x/ot_dsrom_fp32_add_l6.sv",
       "rtl/hdc/v41x/ot_dsrom_su_norm.sv", "rtl/hdc/v41x/ot_dsrom_su_f12.sv", "rtl/hdc/v41x/ot_dsrom_su_add6.sv",
       "rtl/hdc/v41x/ot_hdc_v41x_spshort.sv", S + "ot_s81sl_vp.sv", S + "ot_s81sl_vn.sv",
       "rtl/hdc/v41x/ot_hbm_norm_split.sv", S + "test/tb_s81sl_vn_spmiter.sv"]
_V = Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"
VERILATOR = str(_V) if _V.exists() else shutil.which("verilator")
pytestmark = pytest.mark.skipif(not VERILATOR, reason="needs verilator")
SRAM = """module ot_sram_1r1w_128x256_m1_r2c2 (input clk, input r_ce_in, input [6:0] r_addr_in, output reg [255:0] rd_out,
    input w_ce_in, input [6:0] w_addr_in, input [255:0] wd_in, input [255:0] w_mask_in,
    input [1:0] rr_en, input [13:0] rr_addr, input [1:0] cr_en, input [15:0] cr_sel);
    reg [255:0] m [0:127]; integer i; initial for (i = 0; i < 128; i = i + 1) m[i] = 0;
    always @(posedge clk) begin
        if (r_ce_in) rd_out <= m[r_addr_in];
        if (w_ce_in) m[w_addr_in] <= (m[w_addr_in] & ~w_mask_in) | (wd_in & w_mask_in);
    end
endmodule
"""


def run(tmp, stages, defs=(), expect=None):
    sram = tmp / "sram.v"
    sram.write_text(SRAM)
    top = "tb_s81sl_vn_spmiter"
    par = [f"-GCXS={stages}", "-GCYC=20000"]
    if expect is not None:
        par.append(f"-GEXP={expect}")
    r = subprocess.run([VERILATOR, "--binary", "--timing", "-j", "4", "-Wno-fatal", "-Wno-lint", "-Wno-style", "--top-module", top,
                        "--Mdir", str(tmp / "o"), "-o", "sim", *par, *(f"-D{d}" for d in defs), str(sram),
                        *(str(ROOT / f) for f in SRC)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-1500:]
    r = subprocess.run([str(tmp / "o" / "sim"), "+verilator+seed+7"], capture_output=True, text=True, timeout=900)
    m = re.search(r"MITER (PASS|FAIL) vn split cycles (\d+) mismatches (\d+)", r.stdout)
    assert m, r.stdout[-800:]
    act = re.search(r"p_v (\d+) y_v (\d+) hq_v (\d+)", r.stdout)
    assert min(map(int, act.groups())) > 0, act.group(0)
    return m.group(1), int(m.group(3)), r.stdout




@pytest.mark.parametrize("stages", [0, 1, 2])
def test_result_moves_by_the_stage_count_and_nothing_else(tmp_path, stages):
    v, n, log = run(tmp_path, stages)
    assert (v, n) == ("PASS", 0), log[-800:]


def test_valid_delayed_alone_fails(tmp_path):
    v, n, _ = run(tmp_path, 1, ["OT_S81SL_SPMUT_CXV"])
    assert v == "FAIL" and n > 0


def test_bench_sees_a_wrong_stage_count(tmp_path):
    v, n, _ = run(tmp_path, 1, expect=0)
    assert v == "FAIL" and n > 0
