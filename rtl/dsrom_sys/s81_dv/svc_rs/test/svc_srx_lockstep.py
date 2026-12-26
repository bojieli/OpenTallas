#!/usr/bin/env python3
"""S81-A1 SRX lock-step proof (S81-ARCH-RTL-2 11-11).

Builds tb_svc_srx_attn.sv (Verilator, docker image) for the svc engine configuration of dsdv_svc_att
(H 8, D = TD = 32, NL 4, PWORDS 2, ILV 1, REPL 2, NSTAGE 2, FPL 4, FML 6, TILE_S 1, NARROW 1, MFAN 1, TRX 1, F12 1,
FPLX 5, SC_CRED = PV_CRED = 0) at SRX = 0 (as built, the reference) and SRX = n, runs both on the same random
vectors and checks, beat by beat:
  * every score beat (row, mask, data, flags) is bit-identical, the first job's land exactly n cycles later;
  * every P.V beat (c, data, flags) is bit-identical and lands exactly 2n cycles later (the bench's SU model starts
    the p stream at the last score, i.e. the compiler's PIO move of +n);
  * job / q / kv / p accepts carry the same words in the same order (cycles reported: back-to-back NSTAGE 2 jobs
    are NOT cycle-identical, the double buffer couples the front end to the later P.V drain, measured as end_cycle);
  * the RTL bank-set checker (OT_ATTN_SETCHECK) reports 0 errors.
Each SRXMUT negative control (1 tags not delayed, 2 load line one stage short, 3 tile 0 fill one stage short) must
FAIL.  Usage: svc_srx_lockstep.py --root <repo> --work <dir> --srx 7 [--srxt <hex>] [--dut hdc|s81] [--mut 1,2,3] [--nstage 3]
With --nstage 3 the end_cycle pair should match (the third buffer covers the back-to-back slip).
SVC-LO-STG (SVC-LO-RTL 12-22): --srxa <int> gives the DUT per-tile taps of the relay trunk (engine SRXA, kit define
OT_SVC_SRXA); --ref-current makes the reference the DUT's own configuration at SRXA 0, so nothing may move: every
stream must match in value and cycle (strict lock-step required), also under --bub random input bubbles and across the
--resets mid-run resets; SRXMUT 4 (the last tile's output wait one stage off) and 5 (the last tile's transposer bundle
tapped one stage off its controls) join the controls and every control must break the lock-step.  run_svc_lo_stg.sh.
"""
import argparse, json, os, random, re, shlex, subprocess, sys, hashlib
from pathlib import Path

P = dict(H=8, D=32, TD=32, NL=4, TROWS=640, PWORDS=2, ILV=1, REPL=2, NSTAGE=2, FPL=4, FML=6, TILE_S=1, NARROW=1,
         MFAN=1, F12=1, FPLX=5, TRX=1, SC_CRED=0, PV_CRED=0, NBANKP=0)
TS = [37, 128, 1, 200, 64, 333, 96, 640, 5, 160]
ROWW = 265


GOLD = {}


def vectors(d: Path, seed: int, golden=False, root=None):
    """Random vectors.  As built the expected files hold ONE zero word (NSC = NPV = 1), so the bench's own value checker
    counts every beat as an error in every build: only the stream comparison means anything.  golden: the jobs and their
    expected scores / P.V come from tools/rtl_hdc_v41x_attn_campaign.py (hdc_golden_v41, chunk8), so sc_errors /
    pv_errors of the bench are a real verdict (--golden requires them 0 on the reference and on the DUT)."""
    if golden:
        sys.path.insert(0, str(root / "tools"))
        import numpy as np
        import rtl_hdc_v41x_attn_campaign as C
        rng = np.random.default_rng(seed)
        jobs = [C.random_job(rng, P["H"], P["D"], t, min(t, 128), "wide" if i % 2 == 0 else "coarse") for i, t in enumerate(TS)]
        counts, stats = C.write_jobs(d, jobs, P["H"], P["D"], P["TD"])
        GOLD.update(NSC=counts["NSC"], NPV=counts["NPV"], stats=stats)
        return counts["NKV"], counts["NP"]
    rng = random.Random(seed)
    d.mkdir(parents=True, exist_ok=True)
    H, R = P["H"], P["TD"] // P["H"]
    jobs, kv, q, p = [], [], [], []
    for t in TS:
        jobs.append((len(kv), len(p), t))
        kv += [rng.getrandbits(ROWW) for _ in range(t)]
        q += [rng.getrandbits(P["D"] * 16) for _ in range(H)]
        p += [rng.getrandbits(P["TD"] * 16) for _ in range((t + R - 1) // R)]
    w = lambda n, xs, bits: (d / n).write_text("".join(f"{x:0{(bits + 3) // 4}x}\n" for x in xs))
    w("jobs.hex", [(0 << 128) | (0 << 96) | (pp << 64) | (k << 32) | t for k, pp, t in jobs], 160)
    w("kv.hex", kv, ROWW); w("q.hex", q, P["D"] * 16); w("p.hex", p, P["TD"] * 16)
    w("sc.hex", [0], H * 33); w("pv.hex", [0], H * 33)
    return len(kv), len(p)


def build(a, srx, mut, nkv, np_, ref=False):
    cur = ref and a.ref_current          # --ref-current: the reference is the DUT's own form at SRXA 0 (shift 0)
    if cur:
        srx, ref = a.srx, False
    srxa = 0 if (cur or not srx) else a.srxa
    cc = a.core_copy if srxa else -1     # OT_SVC_CORE_COPY on the DUT only (-1: off, 0: on, 1..3: negative controls)
    tm = a.tile_core and a.tile_mut and not ref and not cur   # --tile-mut: the DUT only, never the --ref-current reference
    xs = bool(a.eng_xs) and not ref
    ns = a.nstage if srx else 2
    band = a.band if srx else 0
    sc = "s" if a.sel_copy else ""
    tag = f"{a.dut}_srx{srx}_m{mut}" + (f"_ns{ns}" if ns != 2 else "") + (f"_band{band}m{a.bandm}t{a.bandt}" if band else "") + ("_hc" if a.hcore else "") + ("_xs" if xs else "") + ("_bc" if (a.bcast and not ref) else "") + (("_tcm" if tm else "_tc") if (a.tile_core and not ref) else "") + (f"_a{srxa}" if srxa else "") + (f"_cc{cc}w{a.cc_w}k{a.cc_mask}{sc}" if cc >= 0 else "") + (f"_b{a.srxb}" if (a.srxb and srxa) else "") + (f"_o{a.srxo}" if (a.srxo and srxa) else "") + (f"_xsx{a.xsx}" if (a.xsx and srx) else "") + (f"_bub{a.bub}" if a.bub else "") + ("_gold" if a.golden else "")
    mpr = -1 if (ref or cur or not a.merge_pr) else (0 if mut == 20 else a.merge_pr)     # --merge-pr: DUT only; control 20 = the source as built
    if mpr >= 0:
        tag += f"_mpr{mpr}"
    if a.analyze_only:
        if not (a.work / f"run_{tag}.log").is_file():
            sys.exit(f"analysis log missing: run_{tag}.log")
        return tag
    if (a.work / f"build_{tag}.rc").is_file() and (a.work / f"build_{tag}.rc").read_text().strip() == "0":
        return tag
    prm = dict(P, NSTAGE=ns, SRX=srx, SRXMUT=0 if mut == 20 else mut, NJOBMAX=len(TS), NKV=nkv, NP=np_, NSC=GOLD.get("NSC", 1), NPV=GOLD.get("NPV", 1), MAXCYC=400000)
    if band:
        # --band: the S81 band form (ot_s81_svc_band); the mutants are the BAND negative controls (BANDMUT 1, 2)
        prm.update(SRXMUT=0, BANDX=band, BANDM=a.bandm, BANDT=a.bandt, BANDMUT=mut)
    if srx and a.srxt:
        prm["SRXT"] = f"1024'h{a.srxt}"
    if srxa:
        prm["SRXA"] = f"64'd{srxa}"
    if a.xsx and srx:
        prm["XSX"] = a.xsx
    if a.bub:
        prm["BUB"] = a.bub
    r = "/work/root"
    ys = ["rtl/hdc/v41x", "rtl/hdc", "rtl/dsrom_sys/s81_svc", "rtl/dsrom_sys/s81_dv"]
    files = ["rtl/hdc/v41x/ot_hdc_v41x_kreg.sv", "rtl/hdc/v41x/ot_hdc_v41x_attn_tile.sv",
             "rtl/hdc/v41x/ot_hdc_v41x_attn_tile_s.sv", "rtl/hdc/ot_hdc_fastfp.sv", "rtl/hdc/ot_hdc_fp32_add_lat.sv",
             "rtl/hdc/ot_hdc_prefix.sv", "rtl/hdc/ot_hdc_fp32_f12.sv", "rtl/hdc/v41x/ot_hdc_v41x_attn_s.sv"]
    if a.dut == "s81":
        if a.hcore:
            files += ["rtl/hdc/v41x/ot_s81c_attn_hcore.sv", "rtl/hdc/v41x/ot_s81c_attn_hcore_h8.sv", "rtl/hdc/v41x/ot_s81c_attn_h8_rt2.sv",
                      "rtl/hdc/v41x/ot_dsrom_su_add6.sv", "rtl/hdc/ot_hdc_delay.sv", "rtl/hdc/v41x/ot_dsrom_su_f12.sv", "rtl/hdc/ot_hdc_fastfp_lat_f12.sv", "rtl/hdc/ot_hdc_fp32_mul_lat.sv"]
        files += ["rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv", "rtl/dsrom_sys/s81_dv/ot_s81_svc_merge_h4.sv",
                  "rtl/dsrom_sys/s81_svc/ot_s81_svc_band.sv"]
    if mpr >= 0:
        # the merge core as hardened with OT_PIN_REGS / OT_RST_LAND: a register at every data input and output, reset two edges later
        src = (a.root / "rtl/dsrom_sys/s81_dv/ot_s81_svc_merge_h4.sv").read_text()
        if src.count("module ot_s81_svc_merge_h4 #(") != 1:
            sys.exit("--merge-pr: module ot_s81_svc_merge_h4 not found exactly once")
        (a.work / "merge_h4_pr.sv").write_text(src.replace("module ot_s81_svc_merge_h4 #(", "module ot_s81_svc_merge_h4__ot_pr_core #(") + """
module ot_s81_svc_merge_h4 #(parameter integer DPT=8, MLEV=5, FPL=4, F12=1)(
    input wire clk,rst_n,iv,ifin, input wire [MLEV-1:0] iblk, input wire [127:0] iy, input wire [3:0] if_,
    output reg ov, output reg [127:0] oy, output reg [3:0] of_);
    reg r0,r1,v,fin; reg [MLEV-1:0] blk; reg [127:0] y; reg [3:0] f; wire cv; wire [127:0] cy; wire [3:0] cf;
    always @(posedge clk) begin r0<=rst_n; r1<=r0; v<=iv; fin<=ifin; blk<=iblk; y<=iy; f<=if_; ov<=cv; oy<=cy; of_<=cf; end
    ot_s81_svc_merge_h4__ot_pr_core #(.DPT(DPT),.MLEV(MLEV),.FPL(FPL),.F12(F12)) u_core
      (.clk(clk),.rst_n(r1),.iv(v),.ifin(fin),.iblk(blk),.iy(y),.if_(f),.ov(cv),.oy(cy),.of_(cf));
endmodule
""")
    if tm:
        # negative control of the per-core sender of TILE_CORE (PAIR 3, g_pr[p].g_c.u_ls): core 3 of the tile is never loaded
        src = (a.root / "rtl/hdc/v41x/ot_s81c_attn_h8_rt2.sv").read_text()
        old = ".d({xv[p]&rq[p],xm[p],"
        if src.count(old) != 1:
            sys.exit("--tile-mut: the sender gate text is not in ot_s81c_attn_h8_rt2.sv exactly once")
        (a.work / "h8_rt2_tcm.sv").write_text(src.replace(old, ".d({xv[p]&rq[p]&(p!=3),xm[p],"))
    cmd = ["verilator", "--cc", "--exe", "--build", "-j", str(a.cpus), "-O2", "-Wno-fatal", "-Wno-WIDTH", "-Wno-UNUSED",
           "-Wno-BLKSEQ", "-Wno-MULTIDRIVEN", "--top-module", "tb_hdc_v41x_attn", "--prefix", "Vtb", "-Mdir",
           f"/work/out/obj_{tag}", "+define+OT_ATTN_SETCHECK",
           *(["+define+SRX_DUT_S81", "+define+OT_SVC_MERGE_H4"] if a.dut == "s81" else []),
           *(["+define+OT_ATTN_HCORE", "+define+OT_S81C_HCORE_CTLA", "+define+OT_S81C_HCORE_RST_TIMED", "+define+OT_SVC_H8", "+define+OT_SVC_H8_REUSE_RT2"] if a.hcore else []),
           *(["+define+OT_SVC_NATIVE_RT2_CALENDAR"] if a.rt2_calendar else []),
           *(["+define+OT_SVC_ENG_XS"] if xs else []),
           *(["+define+OT_SVC_BCAST"] if (a.bcast and not ref) else []),
           *(["+define+OT_S81C_TILE_PAIR", "+define+OT_S81C_TILE_REACH" if a.bandt == 5 else "+define+OT_S81C_TILE_STAGE"] if (a.hcore and band and a.bandt) else []),
           *(["+define+OT_S81C_TILE_PAIR", "+define+OT_S81C_TILE_CORE"] if (a.tile_core and not ref) else []),
           *(["+define+OT_SVC_CORE_COPY", f"+define+OT_SVC_CORE_COPY_MUT={cc}", f"+define+OT_SVC_CC_W={a.cc_w}", f"+define+OT_SVC_CC_MASK={a.cc_mask}", *(["+define+OT_S81C_TILE_SELCOPY"] if a.sel_copy else [])] if cc >= 0 else []),
           *([f"+define+OT_SVC_SRXB={a.srxb}"] if (a.srxb and srxa) else []),
           *([f"+define+OT_SVC_SRXO={a.srxo}"] if (a.srxo and srxa) else []),
           *([f"+define+OT_SVC_MERGE_PR={mpr}"] if mpr >= 0 else []),
           *[x for y in ys for x in ("-y", f"{r}/{y}")],
           *[f"-G{k}={v}" for k, v in prm.items()],
           *["/work/out/h8_rt2_tcm.sv" if (tm and f.endswith("ot_s81c_attn_h8_rt2.sv")) else
             "/work/out/merge_h4_pr.sv" if (mpr >= 0 and f.endswith("ot_s81_svc_merge_h4.sv")) else f"{r}/{f}" for f in files],
           f"{r}/rtl/dsrom_sys/s81_dv/svc_rs/test/tb_svc_srx_attn.sv", f"{r}/rtl/test/hdc_v41_harness.cpp",
           "--x-assign", "fast", "--x-initial", "fast", "--output-split", "20000", "-fno-inline", "-MAKEFLAGS", "OPT_FAST=-O1"]
    dk = ["docker", "run", "--rm", "--memory", "32g", "--cpus", str(a.cpus), "-u", f"{os.getuid()}:{os.getgid()}",
          "-v", f"{a.root}:/work/root:ro", "-v", f"{a.work}:/work/out", "-e", "HOME=/work/out", "-e", "CCACHE_DISABLE=1", "--entrypoint", "bash", a.image, "-c",
          " ".join(shlex.quote(x) for x in cmd) + f" > /work/out/build_{tag}.log 2>&1; echo $? > /work/out/build_{tag}.rc"]
    subprocess.run(dk, check=False)
    rc = (a.work / f"build_{tag}.rc").read_text().strip()
    if rc != "0":
        sys.exit(f"build {tag} failed rc={rc}; see {a.work}/build_{tag}.log")
    return tag


def run(a, tag, rst=()):
    # rst: ((cycle, cycles low), ...) mid-run resets (+rstat<i> / +rstlen<i> of the bench); the log gets its own name
    sfx = "".join(f"_r{c}x{n}" for c, n in rst)
    plus = "".join(f" +rstat{i}={c} +rstlen{i}={n}" for i, (c, n) in enumerate(rst))
    log = a.work / f"run_{tag}{sfx}.log"
    dk = ["docker", "run", "--rm", "--memory", "8g", "--cpus", "1", "-u", f"{os.getuid()}:{os.getgid()}",
          "-v", f"{a.work}:/work/out", "-e", "HOME=/work/out", "-e", "CCACHE_DISABLE=1", "--entrypoint", "bash", a.image, "-c",
          f"timeout 900 /work/out/obj_{tag}/Vtb +dir=/work/out/{'vec_gold' if a.golden else 'vec'}{plus} > /work/out/run_{tag}{sfx}.log 2>&1"]
    if not a.analyze_only:
        subprocess.run(dk, check=False)
    ev = {"BSC": [], "BPV": [], "IJ": [], "IQ": [], "IKV": [], "IP": [], "RST": []}
    summ = {}
    for ln in log.read_text().splitlines():
        f = ln.split()
        if f and f[0] in ev:
            ev[f[0]].append((int(f[1]), " ".join(f[2:])))
        elif ln.startswith("V41XATTN") or ln.startswith("V41XSETCHK"):
            summ[ln.split()[0]] = dict(kv.split("=") for kv in ln.split()[1:])
    return ev, summ


def compare(ref, dut, n, npv=None):
    npv = 2 * n if npv is None else npv
    out = {}
    for k, sh in (("IJ", 0), ("IQ", 0), ("IKV", 0), ("IP", n), ("BSC", n), ("BPV", npv)):
        a, b = ref[k], dut[k]
        ok = len(a) == len(b) and all(x[1] == y[1] and y[0] - x[0] == sh for x, y in zip(a, b))
        bad = next((i for i, (x, y) in enumerate(zip(a, b)) if x[1] != y[1] or y[0] - x[0] != sh), None)
        out[k] = dict(n_ref=len(a), n_dut=len(b), shift=sh, ok=ok, first_bad=bad,
                      data_equal=len(a) == len(b) and all(x[1] == y[1] for x, y in zip(a, b)),
                      first_shift=(b[0][0] - a[0][0]) if a and b else None,
                      deltas=sorted({y[0] - x[0] for x, y in zip(a, b)})[:8])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--srx", type=int, default=7)
    ap.add_argument("--srxt", default="")
    ap.add_argument("--dut", choices=("hdc", "s81"), default="hdc")
    ap.add_argument("--mut", default="1,2,3")
    ap.add_argument("--nstage", type=int, default=2, help="DUT NSTAGE (3 = third staging buffer); the SRX 0 reference stays 2")
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--band", type=int, default=0, help="S81 band form: BANDX = capture depth (1 or 2) on top of --srx; "
                    "--mut then names the BANDMUT controls (1 = tags one stage short, 2 = band 0 merge tags early)")
    ap.add_argument("--bandt", type=int, default=0, help="BANDT: 1 = the S81 tile with its per-core input stage (needs --hcore: adds +define+OT_S81C_TILE_STAGE to the DUT only)")
    ap.add_argument("--rt2-calendar", action="store_true", help="explicit opt-in static native RT2 replay slots; source programme must match")
    ap.add_argument("--hcore", action="store_true", help="build reference and DUT with the S81 H8 RT2 head-core tile (OT_ATTN_HCORE ...)")
    ap.add_argument("--bandm", type=int, default=0, help="BANDM: 1 = merge inputs registered in the band (P.V +1 more)")
    ap.add_argument("--bcast", action="store_true", help="DUT only: +define+OT_SVC_BCAST (SVC-BCAST-STAGE per-tile copies, 0 cycles)")
    ap.add_argument("--eng-xs", action="store_true", help="DUT only: +define+OT_SVC_ENG_XS (two kept engine stages; the SRX signature with n = SRX + 2); the reference stays as built")
    ap.add_argument("--tile-core", action="store_true", help="DUT only (needs --hcore, no --bandt): +define+OT_S81C_TILE_PAIR +define+OT_S81C_TILE_CORE, one tile sender and reset register per core (PAIR 3), 0 cycles: the DUT must keep the same shifts")
    ap.add_argument("--tile-mut", action="store_true", help="with --tile-core: negative control, core 3 never loaded; the run must report FAIL")
    ap.add_argument("--srxa", type=lambda x: int(x, 0), default=0, help="DUT only (--dut s81 --bcast): SVC-LO-STG per-tile taps, 4 bits per tile as one integer (4951 = 0x1357: tiles 0..3 take stages 7, 5, 3, 1); zero added cycles")
    ap.add_argument("--xsx", type=int, default=0, help="with --ref-current: engine XSX (extra tile output stages of the service stage set) on both sides")
    ap.add_argument("--core-copy", type=int, default=-1, choices=range(-1, 13), help="with --srxa: the DUT gets +define+OT_SVC_CORE_COPY (register stages between the relay trunk and the cores, 0 cycles); 1..4, 6..10 = its negative controls, the run must report FAIL (5 changes no cycle)")
    ap.add_argument("--sel-copy", action="store_true", help="with --core-copy: +define+OT_S81C_TILE_SELCOPY (half select and held half per branch, 0 cycles); --core-copy 11, 12 = its controls")
    ap.add_argument("--cc-w", type=int, default=0, help="with --core-copy: OT_SVC_CC_W, the stage list, e.g. 44442")
    ap.add_argument("--cc-mask", type=int, default=240, help="with --core-copy: OT_SVC_CC_MASK, 240 or 204")
    ap.add_argument("--merge-pr", type=int, default=0, choices=(0, 2), help="with --ref-current: the DUT's merge core gets pin registers (+2 edges) and the "
                    "engine OT_SVC_MERGE_PR; P.V must come exactly 2 edges later with equal words; --mut 20 = pinned core with the source as built, must fail")
    ap.add_argument("--srxb", type=lambda x: int(x, 0), default=0, help="with --srxa: OT_SVC_SRXB, 4 bits per tile added to the SRXA digit (DUT only); --mut 9 = the output wait ignores it")
    ap.add_argument("--srxo", type=lambda x: int(x, 0), default=0, help="with --srxa: OT_SVC_SRXO, first stage of each tile's own relay line (4 bits per tile, 0 = shared; DUT only)")
    ap.add_argument("--ref-current", action="store_true", help="the reference is the DUT's own form (same --srx and defines) at SRXA 0 instead of the SRX 0 engine: every stream must then match cycle for cycle (shift 0) and strict lock-step is required")
    ap.add_argument("--bub", type=int, default=0, help="percent random bubbles on every input stream (bench BUB), reference and DUT alike")
    ap.add_argument("--resets", default="", help="with --ref-current: reset scenarios separated by ';', each a comma list of fraction:cycles-low pairs of the reference's no-reset run length, e.g. '0.37:64,0.61:9;0.5:1' (the bench restarts from job 0 after each reset); every scenario runs after the plain pass and must lock-step too")
    ap.add_argument("--golden", action="store_true", help="vectors with expected values of the golden model (tools/rtl_hdc_v41x_attn_campaign.py): the bench value checker must report 0 errors on the reference and the DUT; needs numpy")
    ap.add_argument("--cpus", type=int, default=24, help="threads per build")
    ap.add_argument("--image", default="verilator/verilator:v5.032")
    ap.add_argument("--analyze-only", action="store_true", help="read existing build/run logs without executing tools; requires a fresh --report")
    ap.add_argument("--report", type=Path, help="new report filename under --work (default lockstep.json)")
    a = ap.parse_args()
    a.work = a.work.resolve(); a.work.mkdir(parents=True, exist_ok=True)
    if a.band and a.dut != "s81":
        sys.exit("--band needs --dut s81")
    if (a.tile_core and (a.dut != "s81" or not a.hcore or a.bandt)) or (a.tile_mut and not a.tile_core):
        sys.exit("--tile-core needs --dut s81 --hcore and no --bandt; --tile-mut needs --tile-core")
    if a.srxa and (a.dut != "s81" or not a.bcast or a.band):
        sys.exit("--srxa needs --dut s81 --bcast and no --band")
    if a.xsx and not a.ref_current:
        sys.exit("--xsx needs --ref-current")
    if a.core_copy >= 0 and not (a.srxa and a.hcore and a.ref_current):
        sys.exit("--core-copy needs --srxa, --hcore and --ref-current")
    if (a.merge_pr and not (a.ref_current and a.dut == "s81")) or (not a.merge_pr and "20" in a.mut.split(",")):
        sys.exit("--merge-pr needs --ref-current and --dut s81; --mut 20 needs --merge-pr")
    if a.merge_pr and a.bub:
        sys.exit("--merge-pr needs --bub 0: the bench draws random numbers at every P.V beat, so a later beat changes all bubbles behind it")
    if a.srxo and not a.srxa:
        sys.exit("--srxo needs --srxa")
    if a.srxb and not a.srxa:
        sys.exit("--srxb needs --srxa")
    if a.resets and not a.ref_current:
        sys.exit("--resets needs --ref-current")
    n = a.srx + ((a.band + 1 + a.bandt) if a.band else 0)     # scores +n (band: capture stages + output register)
    if a.eng_xs:
        if a.band or a.dut != "s81":
            sys.exit("--eng-xs needs --dut s81 and no --band")
        n += 2                                                # SVC-ENG-XS: tile input stage + tile output stage
    engine_source = a.root / "rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv"
    fixed_rt2_calendar = a.rt2_calendar and a.hcore and a.dut == "s81" and "ot_s81_svc_rt2_load_calendar u_calendar" in engine_source.read_text()
    # The known phase-zero native load calendar rounds an odd feedback shift
    # to its next II=2 slot. The tile then adds n and the optional merge stage.
    p_feed_shift = 2 * ((n + 1) // 2) if fixed_rt2_calendar else n
    npv = n + p_feed_shift + (a.bandm if a.band else 0)
    if a.ref_current:
        n = p_feed_shift = 0; npv = a.merge_pr                            # same form on both sides: nothing may move
    report = a.work / (a.report or Path("lockstep.json"))
    if a.analyze_only and (a.report is None or report.exists()):
        sys.exit("--analyze-only requires a fresh --report; existing verdicts are preserved")
    if a.analyze_only:
        nkv = sum(TS)
        rows_per_word = P["TD"] // P["H"]
        np_ = sum((t + rows_per_word - 1) // rows_per_word for t in TS)
        if a.golden:                         # the golden counts are part of the verdict: draw the same vectors again (same bytes)
            nkv, np_ = vectors(a.work / "vec_gold", a.seed, True, a.root)
    else:
        nkv, np_ = vectors(a.work / ("vec_gold" if a.golden else "vec"), a.seed, a.golden, a.root)
    from concurrent.futures import ThreadPoolExecutor
    muts = [0] + [int(m) for m in a.mut.split(",") if m]
    with ThreadPoolExecutor(len(muts) + 1) as ex:
        tags = list(ex.map(lambda sm: build(a, sm[0], sm[1], nkv, np_, sm[2]), [(0, 0, True)] + [(a.srx, m, False) for m in muts]))
    ref_tag = tags[0]
    ref, rs = run(a, ref_tag)
    rec = dict(tool="svc_srx_lockstep.py", merge_pr=a.merge_pr, core_copy=a.core_copy, cc_w=a.cc_w, cc_mask=a.cc_mask, sel_copy=a.sel_copy, srxb=a.srxb, srxo=a.srxo, srxa=a.srxa, ref_current=a.ref_current, bub=a.bub, resets=a.resets, tile_core=a.tile_core, tile_mut=a.tile_mut, dut=a.dut, eng_xs=a.eng_xs, srx=a.srx, band=a.band, bandm=a.bandm, bandt=a.bandt, hcore=a.hcore, rt2_calendar=a.rt2_calendar, shift=n, shift_pv=npv, nstage=a.nstage, srxt=a.srxt, seed=a.seed, params=P, T=TS,
               ref=dict(tag=ref_tag, summary=rs, beats_sc=len(ref["BSC"]), beats_pv=len(ref["BPV"])), runs={})
    rec["analyze_only"] = a.analyze_only
    rec["p_feed_shift"] = p_feed_shift
    rec["qualification_scope"] = "engine component only; production programme and physical adoption are separate"
    rec["native_load_calendar"] = dict(ii_cycles=2, first_load_phase=0, replay_phase=1, static=True) if fixed_rt2_calendar else None
    rec["summary_fault_counter_kind"] = "expected golden flags, not observed DUT protocol faults"
    with ThreadPoolExecutor(len(muts)) as ex:
        res = list(ex.map(lambda t: run(a, t), tags[1:]))
    for mut, tag, (ev, s) in zip(muts, tags[1:], res):
        c = compare(ref, ev, n, npv)
        setchk = s.get("V41XSETCHK", {}).get("errors")
        lock = all(v["ok"] for v in c.values()) and setchk in ("0", None)
        data = all(v["data_equal"] for v in c.values()) and setchk in ("0", None)
        first = c["BSC"]["first_shift"] == n and c["BPV"]["first_shift"] == npv
        end = (ref["BPV"][-1][0], ev["BPV"][-1][0]) if ev["BPV"] and ref["BPV"] else None
        rec["runs"][tag] = dict(srxmut=mut, lockstep=lock, data_equal=data, first_job_shift_ok=first, end_cycle=end,
                                setcheck_errors=setchk, summary=s, compare=c)
    m0r = rec["runs"][tags[1]]
    caught = all(not r["data_equal"] for r in rec["runs"].values() if r["srxmut"])
    rst_ok = True
    if a.ref_current:
        # the reference's own p stream moves with nothing here: compare() gave IP the score shift (0), as wanted.
        # strict lock-step is required, and every mutant must break it
        caught = all(not r["lockstep"] for r in rec["runs"].values() if r["srxmut"])
        rec["mutants_break_data"] = {t: (not r["data_equal"]) for t, r in rec["runs"].items() if r["srxmut"]}
        if a.resets:
            length = ref["BPV"][-1][0] if ref["BPV"] else 0
            rec["reset_pass"] = []
            for scen in a.resets.split(";"):
                rst = tuple((int(float(f) * length), int(c)) for f, c in (x.split(":") for x in scen.split(",")))
                rr, sr = run(a, ref_tag, rst)
                rd, sd = run(a, tags[1], rst)
                cut = []
                if a.merge_pr:
                    # a P.V beat the reference shows in its last npv cycles before a reset is still inside the DUT when the
                    # reset comes, so the DUT never shows it: only exactly these beats leave the comparison, and they are recorded
                    lost = lambda c: any(t - npv < c <= t for t, _ in rst)
                    cut = [x for x in rr["BPV"] if lost(x[0])]
                    rr["BPV"] = [x for x in rr["BPV"] if not lost(x[0])]
                cr = compare(rr, rd, 0, npv)
                last = rst[-1][0] + rst[-1][1]
                post = sum(1 for c, _ in rr["BSC"] if c > last), sum(1 for c, _ in rr["BPV"] if c > last)
                ok = (all(v["ok"] for v in cr.values()) and len(rr["RST"]) == len(rst) and len(rd["RST"]) == len(rst)
                      and post[0] > 0 and post[1] > 0)   # the set checker's shadow is not reset: reported only
                rst_ok = rst_ok and ok
                rec["reset_pass"].append(dict(resets=rst, ref_length=length, lockstep=ok, pv_cut_by_reset=[x[0] for x in cut], beats_after_last_reset=post,
                                              resets_seen=(len(rr["RST"]), len(rd["RST"])),
                                              setcheck_errors_ref_dut=(sr.get("V41XSETCHK", {}).get("errors"), sd.get("V41XSETCHK", {}).get("errors")), compare=cr,
                                              summary_ref=sr, summary_dut=sd))
    # PASS = every output / input stream bit-identical in value and order, the first job exactly +n / +2n, the bank-set
    # checker clean, every negative control breaks the data; strict per-beat lock-step (lockstep) is reported, not
    # required: with NSTAGE 2 back-to-back jobs the staging double buffer couples the front end to the later P.V drain
    rec["status"] = "PASS" if (m0r["data_equal"] and m0r["first_job_shift_ok"] and caught and rec["ref"]["beats_pv"] > 0
                               and (not a.ref_current or (m0r["lockstep"] and rst_ok))) else "FAIL"
    if a.golden:
        def val(sm):
            v = sm.get("V41XATTN", {})
            return dict(sc_checked=int(v.get("sc_checked", 0)), sc_errors=int(v.get("sc_errors", -1)), pv_checked=int(v.get("pv_checked", 0)), pv_errors=int(v.get("pv_errors", -1)), timeout=int(v.get("timeout", 1)))
        gv = dict(reference=val(rs), **{t: val(r["summary"]) for t, r in rec["runs"].items()})
        # the bench checks only the beats that arrive and stops at the last P.V beat, so a build that loses beats would be
        # "clean" on errors alone: the checked counts must be exactly the golden's (all scores and all P.V values of the jobs)
        st = GOLD.get("stats") or {}
        clean = lambda x: x["sc_checked"] == st.get("scores", -1) and x["pv_checked"] == st.get("pv", -1) and x["sc_errors"] == 0 and x["pv_errors"] == 0 and x["timeout"] == 0
        # after a mid-run reset the bench starts again from job 0: every value once more, plus those checked before the reset
        clean_rst = lambda x: x["sc_checked"] >= st.get("scores", 1 << 62) and x["pv_checked"] >= st.get("pv", 1 << 62) and x["sc_errors"] == 0 and x["pv_errors"] == 0 and x["timeout"] == 0
        m0t = [t for t, r in rec["runs"].items() if not r["srxmut"]][0]
        rec["golden"] = dict(values=gv, stats=GOLD.get("stats"), reference_clean=clean(gv["reference"]), dut_clean=clean(gv[m0t]),
                             mutants_with_value_errors=[t for t, r in rec["runs"].items() if r["srxmut"] and not clean(gv[t])])
        rst_gold = []
        for r in rec.get("reset_pass", []):
            vr, vd = val(r["summary_ref"]), val(r["summary_dut"])
            rst_gold.append(dict(resets=r["resets"], reference=vr, dut=vd, clean=clean_rst(vr) and clean_rst(vd) and vr == vd))
        rec["golden"]["resets"] = rst_gold
        rec["golden"]["resets_clean"] = all(r["clean"] for r in rst_gold)
        # a value checker that cannot fail proves nothing: at least one negative control must run and show value errors
        rec["golden"]["checker_can_fail"] = bool(rec["golden"]["mutants_with_value_errors"])
        if not (rec["golden"]["reference_clean"] and rec["golden"]["dut_clean"] and rec["golden"]["resets_clean"] and rec["golden"]["checker_can_fail"]):
            rec["status"] = "FAIL"
        print("golden", {k: rec["golden"][k] for k in ("reference_clean", "dut_clean", "resets_clean", "checker_can_fail", "mutants_with_value_errors")}, gv["reference"])
    report.write_text(json.dumps(rec, indent=1) + "\n")
    if a.ref_current:
        print("reset scenarios", [(r["resets"], r["lockstep"]) for r in rec.get("reset_pass", [])], "mutants", {t: (not r["lockstep"]) for t, r in rec["runs"].items() if r["srxmut"]})
    print("status", rec["status"], "data_equal", m0r["data_equal"], "strict_lockstep", m0r["lockstep"], "end_cycle",
          m0r["end_cycle"], "mutants_caught", caught,
          "sc/pv beats", rec["ref"]["beats_sc"], rec["ref"]["beats_pv"])
    sys.exit(0 if rec["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
