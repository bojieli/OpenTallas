"""host_idle must let the token guard finish every step, and must not be high while a step's data are on the way.

As built (12-25) host_idle was a constant 0: m_rready and m_bready are tied to 1 and were taken for "traffic", and
!inflight waits for the very release the guard only gives after host_idle.  Verilator runs the closed loop for each copy.
Run: python3 -m pytest rtl/qwen_sys/host_integrated_20261014/test_host_idle.py   (VERILATOR may name the program)
"""
import concurrent.futures as cf, os, re, shutil, subprocess
from pathlib import Path
import pytest

HERE = Path(__file__).resolve().parent
Q = HERE.parent
RTL = Q.parent
C = Q / "host_cluster_20261017"
COPIES = [HERE / "ot_host_if_pb2_observed.sv", C / "prompt_pd/ot_host_if_pb2_observed_pd.sv",
          C / "prompt_safe/ot_host_if_pb2_observed_ps.sv", C / "prompt_safe2/ot_host_if_pb2_observed_ps2.sv"]
PS3 = C / "prompt_safe3/ot_host_if_pb2_observed_ps3.sv"      # not in any die: idle there means "no context open"
H = Q / "host_20261013"
MEM = "ot_sram_1r1w_32x546_m1_p192_mir"
SRC = [RTL.parent / "physical/asap7_memory_macros" / MEM / (MEM + ".v"),
       RTL / "lib/ot_reset_sync.sv", RTL / "physical/ot_qwen_host_ctl.sv", H / "qkd_host_csr_service_pins.sv",
       H / "qkd_host_ctl_service_pins.sv", H / "qkd_host_pin_channel.sv", H / "qkd_host_rst_role_pins.sv",
       H / "qkd_host_sys_csr_service.sv", HERE / "qkd_host_fullcontrol_observed.sv", HERE / "qkd_host_if_pins_observed.sv",
       HERE / "qkd_host_native_token_endpoint_cancel.sv", Q / "mu_qwen_20261018/qkd_host_native_token_endpoint_cancel_mu.sv",
       C / "prompt_pd/ot_hkv_cnt_la.sv", C / "prompt_safe/ot_hkv_prompt_mem.sv",
       Q / "ot_qwen_sys_rst_seq.sv", Q / "system_20261008/ot_qfd_pkgctl.sv"]
LINE = "host_idle<=d_st==D_IDLE&&ev_n==0&&sq_head==sq_tail;"
OLD = ("host_idle<=!inflight&&i_st==I_IDLE&&d_st==D_IDLE&&ev_n==0&&!m_arvalid&&!m_rready&&!m_awvalid&&!m_wvalid"
       "&&!m_bready&&sq_head==sq_tail;")
RUNS = [f"+USERS={u} {a}".strip() for u in (1, 2, 4)
        for a in ("", "+MLAT=20", "+MLAT=60 +SLOW", "+MLAT=20 +RSTMID", "+MLAT=20 +CANCEL")]
VERILATOR = os.environ.get("VERILATOR") or shutil.which("verilator")
need = pytest.mark.skipif(not VERILATOR, reason="verilator not found")


def build(tmp, copy, line=LINE):
    text = copy.read_text()
    assert copy == PS3 or text.count(LINE) == 1, copy
    text = re.sub(r"\bot_host_if_pb2_observed_(pd|ps3|ps2|ps)\b", "ot_host_if_pb2_observed", text.replace(LINE, line))
    dut = tmp / "dut.sv"
    dut.write_text(text)
    subprocess.run([VERILATOR, "--binary", "--timing", "-O1", "-Wno-fatal", "-Wno-lint", "-Wno-style", "-Wno-MULTIDRIVEN",
                    "-Wno-UNOPTFLAT", "-Wno-WIDTH", "--top-module", "tb_host_idle_loop", "--Mdir", str(tmp / "o"), "-o", "s",
                    str(HERE / "tb_host_idle_loop.sv"), str(dut), *map(str, SRC)], check=True, capture_output=True)
    return tmp / "o/s"


def run(sim, args):
    p = subprocess.run([str(sim), *args.split()], capture_output=True, text=True, timeout=120)
    return p.returncode == 0 and re.search(r"^PASS", p.stdout, re.M) is not None, p.stdout + p.stderr


def runs(sim, which=RUNS):
    with cf.ThreadPoolExecutor(8) as ex:
        return dict(zip(which, ex.map(lambda a: run(sim, a), which)))


@need
@pytest.mark.parametrize("copy", COPIES, ids=lambda p: p.stem)
def test_every_step_finishes_and_idle_is_never_early(tmp_path, copy):
    bad = {a: out[-600:] for a, (ok, out) in runs(build(tmp_path, copy)).items() if not ok}
    assert not bad, bad


@need
def test_old_line_hangs(tmp_path):
    res = runs(build(tmp_path, COPIES[0], OLD), ["+USERS=1", "+USERS=4", "+USERS=1 +MLAT=20 +CANCEL"])
    assert not any(ok for ok, _ in res.values())
    assert "steps started 1 retired 1 expected 4" in res["+USERS=1"][1]


@need
def test_ps3_is_not_for_this_guard(tmp_path):
    """Known limit, not a wish: with "no context open" the guard and the host wait for each other. Fix both before using ps3."""
    assert not run(build(tmp_path, PS3), "+USERS=1")[0]


@need
@pytest.mark.parametrize("line", ["host_idle<=1;", LINE.replace("d_st==D_IDLE&&", ""), LINE.replace("ev_n==0&&", "")])
def test_a_too_loose_line_is_caught(tmp_path, line):
    res = runs(build(tmp_path, COPIES[0], line), ["+USERS=4", "+USERS=4 +MLAT=20"])
    assert any("ERR EARLY" in out for _, out in res.values())
