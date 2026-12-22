"""SVC-LO-STG (SVC-LO-RTL 12-22): the svc_lo staged form is one valued kit define, -DOT_SVC_SRXA=<int>, read by
dsdv_svc_att.sv and handed to the engine's SRXA parameter (per-tile taps of the SRX relay trunk, 0 added cycles).
These are the static contracts around it; the function itself is proven by the lock-step bench
rtl/dsrom_sys/s81_dv/svc_rs/test/svc_srx_lockstep.py --srxa 4951 --ref-current (see run_svc_lo_stg.sh there).
  * the define reaches VERILOG_DEFINES with its value and without a quote (a sized literal would break the kit's make line);
  * without the define nothing of the form is elaborated (off by default);
  * the tap table and the register census the seating plan quotes follow from the engine's own bit map."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as GP  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
ATT = ROOT / "rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv"
ENG = ROOT / "rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv"


def _kit(tmp, defines):
    kd = tmp / "kit"
    kd.mkdir()
    (kd / "kit_rtl.json").write_text(json.dumps({"defines": defines}))
    return kd / "kit_rtl.f", [ATT, ENG]


def test_srxa_define_reaches_the_kit_with_its_value(tmp_path):
    f, files = _kit(tmp_path, ["OT_SVC_SRX=7", "OT_SVC_SRXA=4951", "OT_SVC_BCAST"])
    kd = GP.kit_rtl_defines(f, files)
    assert "OT_SVC_SRXA=4951" in kd and "OT_SVC_SRX=7" in kd
    flags = GP.type_verilog_defines({"verilog_defines": []}, kd)
    assert "-DOT_SVC_SRXA=4951" in flags
    assert not any("'" in x for x in flags)


def test_form_is_off_without_the_define():
    att = ATT.read_text()
    # the only use of SRXA in the wrapper is inside its own ifdef, so an undefined OT_SVC_SRXA elaborates the engine default
    body = re.search(r"`ifdef OT_SVC_SRXA\n(.*?)`endif", att, re.S)
    assert body and ".SRXA(`OT_SVC_SRXA)" in body.group(1)
    assert att.count("OT_SVC_SRXA)") == 1
    eng = ENG.read_text()
    assert re.search(r"parameter \[63:0\] SRXA = 64'd0,", eng)
    # as-built names stay: the shared load line and the stage registers keep their instance paths at SRXA 0
    assert "u_ld (.clk(clk)," in eng and "begin : g_st" in eng and "begin : g_lt0" in eng


def _fused(b, xo, n=8):
    """srx_fused of the engine: fill bit b of a 265-bit row is read by dims xo .. xo + n - 1"""
    if b >= 256:
        return True
    return any(8 * x <= b < 8 * x + 8 or 4 * x <= b < 4 * x + 4 or 128 + 8 * (x // 16) <= b < 136 + 8 * (x // 16)
               for x in range(xo, xo + n))


def trunk_bits(taps, srx=7, nl=4, gw=265):
    """bits the trunk register of stage j must keep = union over the tiles with a_k >= j of
    {20 controls, NL pad flags, own q.k pad flag, own q.k row (GW), NL fill rows trimmed to the tile's 8 dims}"""
    out = []
    for j in range(1, srx + 1):
        tiles = [k for k, a in enumerate(taps) if a >= j]
        fill = sum(1 for b in range(gw) if any(_fused(b, 8 * k) for k in tiles)) * nl
        out.append(20 + nl + len(tiles) + gw * len(tiles) + fill if tiles else 0)
    return out


def test_trunk_census_of_the_posted_seating_plan():
    taps = [(4951 >> (4 * k)) & 15 for k in range(4)]
    assert taps == [7, 5, 3, 1]                       # tile 0 (farthest from the staging SRAM) .. tile 3 (nearest)
    bits = trunk_bits(taps)
    assert bits[0] == 2148                            # stage 1 = today's full bundle (SRXW)
    assert bits == [2148, 1626, 1626, 1136, 1136, 614, 614]
    assert sum(bits) == 8900 and sum(trunk_bits([7, 7, 7, 7])) == 7 * 2148
    # output waits: 7 - a_k stages of {8 x 32 values, 8 flags, valid}
    assert sum((7 - a) * 265 for a in taps) == 3180


def test_no_generate_loop_uses_a_genvar_before_its_declaration():
    """The bind's frontend (slang) refuses `for (gk = 0; ...)` ahead of `genvar gk;` (Verilator and yosys accept it):
    PR #657 put such a loop in the parameter checks and the whole-die elaboration stopped, with the option off."""
    eng = ENG.read_text().split("\n")
    # only names that ARE module genvars somewhere (a function's own loop integer is not one)
    genvars = {x.strip() for l in eng for m in [re.match(r"\s*genvar\s+([^;]+);", l.split("//")[0])] if m for x in m.group(1).split(",")}
    seen, bad = set(), []
    for n, line in enumerate(eng, 1):
        code = line.split("//")[0]
        m = re.match(r"\s*genvar\s+([^;]+);", code)
        if m:
            seen.update(x.strip() for x in m.group(1).split(","))
        for v in re.findall(r"\bfor\s*\(\s*(g[a-z0-9_]*)\s*=", code):
            if v in genvars and v not in seen:
                bad.append((n, v))
    assert not bad, bad
