"""Private C5 varF8 calendar replay for kvc_wide_parent --c5-programme.

Only the reviewed 93-type reference programme is supported. A new bind or
image needs its own validation. Build the oracle from the recorded compiler
profile and require all 8,192 hardware transactions before emitting any RTL.
"""

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from kvc_wide_parent import ATTN, HUB, digest


ROOT = Path(__file__).resolve().parents[2]
CMP = "img/cmp_mu833/"
PROGRAMME = CMP + "programme.json"
BUNDLE = CMP + "boot_bundle.json"
REPORT = CMP + "report.json"
BOOT = "img/prep/boot_ages_bound_padded.json"
AGES = "img/prep/die_ages_bound_padded.json"
PAIR = "pair_regen.json"
# Complete artifact pins include all vport RT/DQ values and the emitted
# instructions, in addition to the calendar parameters checked below.
PINS = {
    PAIR: "eed39de915aefeb9d207fe4681b97991e8c59fddabc751aede1839579ae5916a",
    BUNDLE: "acffad5122cb18b491f227992035088e6d95a4d3c882c86dff402a58e5790e41",
    PROGRAMME: "4705c6c39738e623ab17b52894f03839d1ac598aba66481c257f2b24acb8e8bb",
    REPORT: "cd347db32b4299c4ba5387687c42d014ea4d884538b592527736c04b04baa6b6",
    AGES: "ae80273b66da6a3e6d517370da172c3c12b8d1a49e1c45f270952e13c2e1cace",
    BOOT: "f92e27276cd79e6302bcc235c804123366fd00f27027ab158d016321df26a5a3",
}
ORACLE = "13c295f21a177d64419d6ae524734e7cadfe15298dc668f4c544557d5bdf79e8"
PROFILE = dict(
    kind="die",
    fr_ofs=-7,
    f_dly=55,
    d_qk=5,
    d_rl=288,
    v_rl=307,
    pv_result_extra=0,
    pv_floor=True,
    astk_zb_add=97,
    attn_service_pad=296,
)
ATTENTION = dict(
    compiled_rx_cmd=2, compiled_tx_first=1929, compiled_end=2176, service_end=1955
)
SEAMS = dict(KST="100,100,98,98,98,77,77", HOST_REC_RT=170, EMB_RT=164, ZB_ADD=97)


def require_fields(obj, expected):
    for field, value in expected.items():
        if type(obj.get(field)) is not type(value) or obj[field] != value:
            raise ValueError(f"unexpected C5 field {field}")


def check_bundle(directory):
    raw = {name: (directory / name).read_bytes() for name in PINS}
    hashes = {name: digest(data) for name, data in raw.items()}
    for name, want in PINS.items():
        if hashes[name] != want:
            raise ValueError(f"stale C5 artifact {name}")
    pair, report, boot = (json.loads(raw[k]) for k in (PAIR, REPORT, BOOT))
    require_fields(
        pair,
        dict(
            schema="opentallas.kv.pair_regen.v1",
            verdict="PASS",
            pad=296,
            F=5,
            H=1467195,
        ),
    )
    require_fields(pair["values"], SEAMS)
    require_fields(
        pair["verify"]["link_check"], dict(verdict="PASS", findings=[], T=293439)
    )
    require_fields(
        report,
        dict(programme_sha256=hashes[PROGRAMME], boot_bundle_sha256=hashes[BUNDLE]),
    )
    require_fields(report["profile"], PROFILE)
    require_fields(report["attention"], ATTENTION)
    require_fields(boot["ages"]["attn"], dict(D_QK=5, D_RL=288, F_DLY=55, PV_LEAD=38))
    if boot["error"] is not None or boot["ages"]["pv"] != {"0": 308, "1": 308}:
        raise ValueError("invalid C5 boot image")
    return report, hashes


def oracle(report):
    sys.path.insert(0, str(ROOT / "tools/qwen_kv_die"))
    import kv_static_programme as compiler

    samples = report["attention"]["samples"]
    rows = []
    for t in range(1, 8193):
        fields = compiler.attention_calendar(t, report["profile"], 1955)
        word = compiler.AC.hexcal(fields)
        if str(t) in samples and samples[str(t)] != dict(cal=word, fields=fields):
            raise ValueError(f"stale programme calendar at context {t}")
        rows.append(f"{t} {word}\n")
    if digest("".join(rows).encode()) != ORACLE:
        raise ValueError("compiler calendar differs from the C5 reference")


# Keep the measured ASTK LMAX and EXP shifts (+16). ZB_ADD already
# accounts for the full shift at Z. Charge the extra 35 cycles of e-read
# latency, and end both PV pairs at the pair-0 age (END_FLOOR).
# For these exact ages the compiler's earliest PV_START is the larger
# of Z - gap and HUB_PUB + 10 - P0. HUB_PUB = Z + 415. Carry the
# nonnegative bias 154 + max(-gap, 425 - P0) through stages 4..6.
EDITS = (
    (".SERVICE_END(1777)", ".SERVICE_END(1955)"),
    ("16'd265+ZB_ADD", "16'd249+ZB_ADD"),
    ("16'(151+5*G3S2)", "16'(167+5*G3S2)"),
    ("12'd153+12'(c_dr)", "12'd188+12'(c_dr)"),
    ("reg v2,f2,big1;", "reg [8:0] gap2,gap3; reg v2,f2,big1;"),
    ("f2<=0;e2<=0;", "f2<=0;e2<=0;gap2<=0;"),
    (
        "f2<=(t1==",
        "gap2 <= t1 < 14'd2048 ? 9'd105 : t1 < 14'd3000 ? 9'd119 : t1 < 14'd5000 ? 9'd133 : 9'd154;\n  f2<=(t1==",
    ),
    ("f3<=0;e3<=0;", "f3<=0;e3<=0;gap3<=0;"),
    ("f3<=f2;e3<=e2;", "f3<=f2;e3<=e2;gap3<=gap2;"),
    ("po1_3<=big1?12'(k_po0+{c1_2,4'd0}):k_po1;", "po1_3<=12'(k_po0+{c0_2,4'd0});"),
    (
        "adj4<=(po0_3<=12'd480)?9'(12'd481-po0_3):9'd0;",
        "adj4<=po0_3<=12'd425+12'(gap3)?9'(12'd579-po0_3):9'd154-gap3;",
    ),
    ("pvo7<=16'(adj6)-16'd64;", "pvo7<=16'(adj6)-16'd154;"),
)


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"expected exactly one occurrence of {old}")
    return text.replace(old, new)


def specialize(text):
    for old, new in EDITS:
        text = replace_once(text, old, new)
    return text


BENCH = """module tb;
  localparam integer STATUS_DELAY=213, ZB_ADD=97, MUT=0;
  reg clk=0, rst_n=0, go=0;
  reg [13:0] ctx=0;
  wire [175:0] cal;
  wire [15:0] epoch, tx_first, end_age, rx_cmd;
  wire fault, done, valid;
  qkd_attn_cal_gen_r17 @PARAMS@ dut(
    .ck(clk), .rst_n(rst_n), .go(go), .ctx_t(ctx), .epoch({2'b0,ctx}),
    .cfg_cal({8'd55,9'd288,8'd5}), .cal(cal), .cal_epoch(epoch),
    .tx_first(tx_first), .rx_cmd(rx_cmd), .end_age(end_age),
    .fault(fault), .done(done), .valid(valid));
  integer i;
  initial begin
    for (i=-6;i<=8203;i=i+1) begin
      rst_n=i>=-2;
      go=i>=1 && i<=8192;
      ctx=go?i:0;
      #5 clk=1;
      #1;
      if (done) begin
        if (epoch!==i-9 || valid!==1 || fault!==0 || rx_cmd!==2 ||
            tx_first!==1929 || end_age!==2176) $fatal(1,"transaction %d",i);
        $display("%0d %044x",epoch,cal);
      end
      #4 clk=0;
    end
  end
endmodule
"""


def simulate(text):
    """Verify all eleven 16-bit fields per context, order and ten-stage latency."""
    module = re.search(r"module qkd_attn_cal_gen_r17 .*?endmodule", text, re.S)[0]
    params = re.search(r"qkd_attn_cal_gen_r17 (#\(.*\))\s+u_attn_cal", text)[1]
    # Icarus requires a constant index on these nested packed slices.
    loop = re.search(
        r"for\(integer s=0;s<4;s=s\+1\)begin\n( +sm3\[s\].*?)\n  end", module, re.S
    )
    module = replace_once(
        module, loop[0], "\n".join(loop[1].replace("[s]", f"[{i}]") for i in range(4))
    )
    with tempfile.TemporaryDirectory() as d:
        Path(d, "tb.sv").write_text(module + "\n" + BENCH.replace("@PARAMS@", params))
        subprocess.run(
            ["iverilog", "-g2012", "-s", "tb", "-o", "sim", "tb.sv"], cwd=d, check=True
        )
        output = subprocess.check_output(["vvp", "sim"], cwd=d)
    if digest(output) != ORACLE:
        raise ValueError("RTL calendar differs from the C5 compiler")


def bind_calendar(directory, replacements):
    report, hashes = check_bundle(directory)
    oracle(report)
    hub = replace_once(
        replacements[HUB].decode(),
        ".STATUS_DELAY(213)) u_kvs_attn",
        ".STATUS_DELAY(213), .ZB_ADD(97)) u_kvs_attn",
    )
    rtl = specialize(replacements[ATTN].decode())
    simulate(rtl)
    replacements[HUB] = hub.encode()
    replacements[ATTN] = rtl.encode()
    return dict(
        artifacts_sha256=hashes,
        oracle_sha256=ORACLE,
        contexts=8192,
        fields=11,
        scope="private varF8 reference only, compute co-bind and physical closure pending",
    )
