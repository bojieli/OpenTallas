#!/usr/bin/env python3
"""OT_SVC_PBRA / OT_SVC_PBWA against the P path without them, lock-step.  Both sides are the text of dsdv_svc_rs.sv itself: from the SE row
conversion up to the fold root, with the register lines of that path from the slice's control block.
  pbuf_lock.py OUTDIR [cases...]       run from the repository root; exit 0 = every case as expected"""
import re
import subprocess
import sys
import os
from pathlib import Path

D = Path("rtl/dsrom_sys/s81_dv/svc_rs")
BASE = {"OT_SVC_H8": "1", "OT_SVC_ATT_MEM_MACRO": "1", "OT_SVC_PBX": "15"}
#        name      defines of the new side                              expected
CASES = {**{f"ra{n}": ({"OT_SVC_PBRA": n}, 1) for n in range(11)},
         **{f"wa{m}": ({"OT_SVC_PBRA": 8, "OT_SVC_PBWA": m}, 1) for m in (1, 6, 8, 14)},
         "wa8only": ({"OT_SVC_PBWA": 8}, 1),
         "mut_late1": ({"OT_SVC_PBRA": 8, "OT_SVC_PBRA_MUT": -1}, 0),
         "early1": ({"OT_SVC_PBRA": 8, "OT_SVC_PBRA_MUT": 1}, 1),            # the one cycle of slack at the end of a row
         "mut_early2": ({"OT_SVC_PBRA": 8, "OT_SVC_PBRA_MUT": 2}, 0),
         "mut_wa": ({"OT_SVC_PBRA": 8, "OT_SVC_PBWA": 8, "OT_SVC_PBWA_MUT": 1}, 0)}


def side(name, text, defs):
    a, b = text.index("    // (1) SE e rows -> BF16 -> pbuf"), text.index("    // (3) fold root:")
    body = text[a:b]
    want = ["if (sm_st) begin sek <=", "else if (pb_w) pb_n <=", "if (e_v && pb_n == 6'd40) p_f <=", "pl_v <= pfire;", "if (go) pk <= 8'd0;", "if (p_missing) p_f <="]
    ctl = [next(l for l in text.splitlines() if l.strip().startswith(w)) for w in want]
    bad = "            if (pbra_bad) p_f <= 1'b1;\n" if "OT_SVC_PBRA" in defs else ""
    return "".join(f"`define {k} {v}\n" for k, v in defs.items()) + f"""module {name} (
    input wire ck, rn, go, pon, hsel, sm_st, w_v, input wire [3:0] sm_kind, tile, input wire [511:0] w_d,
    input wire [9:0] tjob, input wire [15:0] jcs, pio,
    output reg pl_v, output wire [LW-1:0] pl_o, output wire f, output wire [5:0] n);
    localparam integer H = 8, LW = H*132 + 20;
    reg [LW-1:0] pl_d; assign pl_o = pl_d; assign f = p_f; assign n = pb_n;
{body}
    always @(posedge ck or negedge rn)
        if (!rn) begin sek <= 1'b0; pb_n <= 6'd0; pk <= 8'd0; pl_v <= 1'b0; p_f <= 1'b0; end
        else begin
""" + "\n".join(ctl) + "\n" + bad + "        end\nendmodule\n" + "".join(f"`undef {k}\n" for k in defs)


TB = """`timescale 1ns/1ps
module tb;
    localparam integer LW = 8*132 + 20;
    reg ck = 0; always #1 ck = ~ck;
    reg rn = 0, go = 0, sm_st = 0, w_v = 0; reg [3:0] sm_kind = 0; reg [511:0] w_d = 0; reg [9:0] tjob = 128; reg [15:0] jcs = 16'hffff, pio = 300;
    wire hsel = 1'b1; wire pon = pio != 0; reg [3:0] tile = 5;
    wire av, bv, af, bf; wire [LW-1:0] ad, bd; wire [5:0] an, bn;
    side_a a (.ck(ck), .rn(rn), .go(go), .pon(pon), .hsel(hsel), .sm_st(sm_st), .w_v(w_v), .sm_kind(sm_kind), .tile(tile), .w_d(w_d), .tjob(tjob), .jcs(jcs), .pio(pio),
              .pl_v(av), .pl_o(ad), .f(af), .n(an));
    side_b b (.ck(ck), .rn(rn), .go(go), .pon(pon), .hsel(hsel), .sm_st(sm_st), .w_v(w_v), .sm_kind(sm_kind), .tile(tile), .w_d(w_d), .tjob(tjob), .jcs(jcs), .pio(pio),
              .pl_v(bv), .pl_o(bd), .f(bf), .n(bn));
    always @(posedge ck) jcs <= !rn ? 16'hffff : go ? 16'd1 : jcs == 16'hffff ? jcs : jcs + 1'b1;
    integer chk = 0, bad = 0, beats = 0, nz = 0, flt = 0, jobs = 0, seed;
    always @(negedge ck) if (rn) begin
        chk++; if (av !== bv || af !== bf || an !== bn || (av && ad !== bd)) bad++;
        if (av) begin beats++; if (ad[LW-21:0] != 0) nz++; end
        if (af) flt++;
    end
    task automatic step(input integer n); repeat (n) @(posedge ck); #0.1; endtask
    integer nr, gap, early; reg [9:0] nt; reg [15:0] np;
    initial begin
        if (!$value$plusargs("seed=%d", seed)) seed = 1; void'($urandom(seed));
        step(5); rn = 1; step(5);
        for (int j = 0; j < 60; j++) begin
            // PIO is written with the GO frame, at least 8 cycles before go
            nt = (j % 4 == 0) ? 10'd640 : 10'(1 + $urandom % 640); nr = (32'(nt) + 15) / 16;
            early = j % 5 == 1;                                         // the first P beat right after its row, the rows still coming in
            np = early ? 16'd60 : 16'(16 + nr * 3 + 40 + $urandom % 80);
            // the last job's clock is past every beat of the new one (else the old share fires beats of its own before go, on both sides)
            while (32'(jcs) < 32'(np) + 2 * ((32'(nt) + 3) / 4) + 2) step(1);
            tjob = nt; pio = np; tile = 4'($urandom); step(8);
            go = 1; step(1); go = 0;
            sm_st = 1; sm_kind = 4; step(1); sm_st = 0; sm_kind = 0; step(early ? 34 : 1 + $urandom % 6);
            for (int r = 0; r < nr; r++) begin
                w_v = 1; for (int i = 0; i < 16; i++) w_d[32*i +: 32] = $urandom; step(1); w_v = 0; w_d = {16{$urandom}};
                gap = early ? 7 : $urandom % 3; step(gap);
            end
            while (32'(jcs) < 32'(pio) + 2 * ((32'(tjob) + 3) / 4) + 12) step(1);
            if (j % 9 == 7) begin                                       // reset in the middle of the next job's beats
                while (32'(jcs) < 32'd40 + 2 * ((32'(tjob) + 3) / 4) + 2) step(1);
                pio = 16'd40; step(8); go = 1; step(1); go = 0; step(40 + 32'($urandom % 60)); rn = 0; step(3); rn = 1; step(2 + 32'($urandom % 4));
            end
            jobs++;
        end
        $display("PBUF_LOCK seed=%0d jobs=%0d checks=%0d beats=%0d nonzero=%0d fault_cycles=%0d mismatches=%0d %s", seed, jobs, chk, beats, nz, flt, bad,
                 bad == 0 && beats > 3000 && nz > 3000 ? "EQUAL" : bad == 0 ? "EMPTY" : "DIFFERENT");
        $finish;
    end
endmodule
"""


def main():
    out = Path(sys.argv[1]).resolve()
    text = (D / "dsdv_svc_rs.sv").read_text()
    vl = os.environ.get("VERILATOR", str(Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"))
    mods = "\n".join(re.search(rf"^module {m} .*?^endmodule", text, re.S | re.M).group(0) for m in ("dsdv_svc_p_source", "dsdv_svc_pbra", "dsdv_svc_pbwa"))
    rc = 0
    for c in sys.argv[2:] or CASES:
        new, want = CASES[c]
        o = out / c
        o.mkdir(parents=True, exist_ok=True)
        muts = {k: v for k, v in new.items() if k.endswith("_MUT")}
        (o / "dut.sv").write_text("".join(f"`define {k} {v}\n" for k, v in muts.items()) + mods + "\n" + side("side_a", text, BASE) +
                                  side("side_b", text, {**BASE, **{k: v for k, v in new.items() if k not in muts}}) + TB)
        p = subprocess.run([vl, "--binary", "--timing", "-j", "4", "-Wno-fatal", "-Wno-lint", "-Wno-style", "-Wno-TIMESCALEMOD", "--top-module", "tb", "-Mdir", str(o / "obj"),
                            str(o / "dut.sv"), str(D / "dsdv_svc_mem_ar.sv"), "rtl/hdc/v41x/ot_hdc_v41x_kreg.sv", "rtl/hdc/v41x/ot_hdc_v41x_attn_tile.sv", "rtl/hdc/ot_hdc_delay.sv",
                            "physical/asap7_memory_macros_v2/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v",
                            "physical/asap7_memory_macros_v2/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v"], capture_output=True, text=True)
        if p.returncode:
            print(c, "BUILD FAILED\n", "\n".join(l for l in p.stderr.splitlines() if "%Error" in l)[:1500])
            rc = 1
            continue
        for seed in (1, 2, 3):
            log = subprocess.run([str(o / "obj/Vtb"), f"+seed={seed}"], capture_output=True, text=True).stdout
            (o / f"run{seed}.log").write_text(log)
            line = next((l for l in log.splitlines() if l.startswith("PBUF_LOCK")), "no result")
            chk = sum(l.startswith(("SVC_PBRA_ADDRESS", "SVC_PBWA_WRITE")) for l in log.splitlines())
            ok = line.endswith("EQUAL") and chk == 0 if want else line.endswith("DIFFERENT")
            print(f"{'ok ' if ok else 'BAD'} {c} {line} rtl_checks={chk}")
            rc |= not ok
    print("PBUF_LOCK", "FAIL" if rc else "PASS")
    return rc


if __name__ == "__main__":
    sys.exit(main())
