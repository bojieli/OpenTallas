#!/usr/bin/env python3
"""KV-HGRR2 merged leaf checks (Verilator).  usage: run_merged.py OUTDIR [-j N]
bench   tb_qkd_astk_ep_s_e_hgrr2 (the leaf bench with its two stated masks), all 8 straps; mutant TMUT 1 must FAIL.
miter   tb_hgrr2_miter: original main leaf vs merged leaf, all 8 straps under the contract; +VIOL=1 (contract broken on purpose) straps 0, 5:
        every violation reported.  One mutant of every part must FAIL (strap 0), and removing the checker's report must FAIL in VIOL mode.
PASS = all runs as stated."""
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE.parent))
import build_leaves as B  # noqa: E402

V = os.environ.get("VERILATOR", str(Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"))
M = "physical/qkd_astk_strip/macros"
SRC = ["rtl/hdc/ot_hdc_delay.sv", "rtl/hdc/ot_hdc_fp32_add_lat.sv", "rtl/hdc/ot_hdc_fp32_add_lat_nr.sv", "rtl/hdc/ot_hdc_prefix.sv",
       "rtl/hdc/ot_hdc_fastfp.sv", "rtl/hdc/ot_hdc_fp32_mul_lat.sv", "rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv",
       M + "/ot_sram_1r1w_256x128_m1_r2c2/ot_sram_1r1w_256x128_m1_r2c2.v", M + "/ot_sram_1r1w_64x128_m1_r2c2/ot_sram_1r1w_64x128_m1_r2c2.v"]
MUT = {"A1_first_ja": ("first_ja <= sq_p5 == 3'd0;", "first_ja <= sq_p5 == 3'd1;"),
       "A1_start_a_late": ("else start_a <= qi[0];", "else start_a <= qq[0];"),
       "A1_k_sc_late": ("k_sc <= kk; end", "k_sc <= k; end"),
       "A2_bpos_late": ("{1'b0, a2_k_d, S4, a2_gam_d, Q4} < qi[14:1]", "{1'b0, b_k, S4, b_gam, Q4} < qi[14:1]"),
       "A2_trig_late": ("trig_q <= start_a ? a2_trig_start : a2_trig_run;", "trig_q <= schedule_active && schedule_age == exp_age - 16'd1;"),
       "A2_quiet_late": ("a2_loud_d = start ? (8'(DT + 16) != 8'd0) : (stl[7:1] != 7'd0);", "a2_loud_d = stl != 8'd0;"),
       "A2_jsel_wrong": ("jsel_q <= 8'd1 << so_q[3:1];", "jsel_q <= 8'd1 << so_q[4:2];"),
       "A3_addr_not_staged": (".w_addr_in(scw_a)", ".w_addr_in(sc_wa[7:0])"),
       "A3_erow_copy_late": ("rqw_q[9:1] <= ri[9:1];", "rqw_q[9:1] <= rq[9:1];"),
       "A3_fault_unstaged": ("f | se_fq;", "f | se_f;")}
VMUT = {"G_report_removed": ("cal_bad || guard_f ||", "cal_bad ||")}


def build(d, tb, top, files, extra=()):
    d.mkdir(parents=True, exist_ok=True)
    cmd = [V, "--binary", "-j", "2", "--timing", "-Wno-fatal", "-Wno-lint", "-Wno-style", "-Wno-MULTIDRIVEN", "--top-module", top,
           "-Mdir", str(d / "obj"), "-o", "Vtb", *extra, str(HERE / tb), *map(str, files)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    (d / "build.log").write_text(r.stdout + r.stderr)
    return None if r.returncode else d / "obj/Vtb"


def run(d, exe, tag, *args):
    log = subprocess.run([str(exe), *args], capture_output=True, text=True, cwd=d).stdout
    (d / f"{tag}.log").write_text(log)
    return log


def main(argv):
    out = Path(argv[0]).resolve()
    j = int(argv[argv.index("-j") + 1]) if "-j" in argv else 6
    new = (HERE.parent / "leaves/qkd_astk_ep_s_e.sv").read_text()
    base = (ROOT / B.EP).read_text()
    for m in re.findall(r"^module\s+(\w+)", base, re.M):
        base = re.sub(rf"\b{m}\b", m + "_ref", base)
    lib = [ROOT / s for s in SRC]
    out.mkdir(parents=True, exist_ok=True)
    (out / "dut.sv").write_text(new)
    (out / "ref.sv").write_text(base)
    jobs = [("bench", "tb_qkd_astk_ep_s_e_hgrr2.sv", "tb_qkd_astk_ep_s_e", [out / "dut.sv"], ()),
            ("bench_tmut", "tb_qkd_astk_ep_s_e_hgrr2.sv", "tb_qkd_astk_ep_s_e", [out / "dut.sv"], ("-GTMUT=1",)),
            ("miter", "tb_hgrr2_miter.sv", "tb_hgrr2_miter", [out / "ref.sv", out / "dut.sv"], ())]
    for name, (o, n) in list(MUT.items()) + list(VMUT.items()):
        assert new.count(o) == (2 if o == ".w_addr_in(scw_a)" else 1), (name, new.count(o))   # both score memories share the address pin text
        (out / f"{name}.sv").write_text(new.replace(o, n))
        jobs.append((name, "tb_hgrr2_miter.sv", "tb_hgrr2_miter", [out / "ref.sv", out / f"{name}.sv"], ()))

    def one(job):
        name, tb, top, files, extra = job
        d = out / name
        exe = build(d, tb, top, files + lib, extra)
        if exe is None:
            return [(name, False, "BUILD_FAIL")]
        res = []
        if name in ("bench", "miter"):
            for q in range(8):
                log = run(d, exe, f"sqv{q}", f"+SQV={q}")
                res.append((f"{name} SQV {q}", bool(re.search(r"^PASS", log, re.M)), log))
            if name == "miter":
                for q in (0, 5):
                    log = run(d, exe, f"viol{q}", f"+SQV={q}", "+VIOL=1")
                    res.append((f"miter VIOL SQV {q}", bool(re.search(r"^PASS", log, re.M)), log))
        else:
            log = run(d, exe, "mut", "+SQV=5" if name == "bench_tmut" else "+SQV=0", *(["+VIOL=1"] if name in VMUT else []))
            res.append((f"mutant {name} caught", bool(re.search(r"^FAIL", log, re.M)), log))
        subprocess.run(["rm", "-rf", str(d / "obj")])
        return res
    ok = True
    with ThreadPoolExecutor(j) as ex:
        for res in ex.map(one, jobs):
            for tag, good, log in res:
                ok &= good
                info = " | ".join(x.split("- ")[0].strip() for x in log.splitlines() if x.startswith(("PASS", "FAIL", "MASKED", "COUNT", "BUILD")))
                print(f"{'ok ' if good else 'BAD'} {tag}: {info}", flush=True)
    print("MERGED CHECKS", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
