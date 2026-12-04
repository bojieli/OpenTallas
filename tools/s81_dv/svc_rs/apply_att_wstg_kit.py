#!/usr/bin/env python3
"""apply OT_SVC_ATT_WSTG to the KIT's dsdv_svc_att.sv (main's att + the row overlay OT_SVC_ATT_LAND_SRAM, not on main).
usage: apply_wstg_kit.py KIT_ATT.sv OUT.sv   (reuses tools/s81_dv/svc_rs/apply_att_wstg.py, same dir)"""
import os, re, shutil, sys, tempfile, importlib.util
src, out = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
code = open(os.path.join(here, 'apply_att_wstg.py')).read()
# 1. header block anchor: the kit has no LOOPX block, so the comment goes before the module
code = code.replace('''rep("""`ifdef OT_SVC_ATT_LOOPX
`define OT_SVC_LX_L5""", """''', '''rep("""module dsdv_svc_att #(""", """''', 1)
code = code.replace('''`ifdef OT_SVC_ATT_LOOPX
`define OT_SVC_LX_L5""")''', '''module dsdv_svc_att #(""")''', 1)
# 2. the flop-form land block carries `ifndef OT_SVC_ATT_LAND_SRAM guards in the kit
a = code.index('i0 = s.index("""        // landing writes: PC responses, ROWS')
b = code.index('rep("""        if (RX && sw_step')
code = code[:a] + r'''i0 = s.index("""        // landing writes: PC responses, ROWS""")
i2 = s.index("""        // S81-ROWX held list""")
old_land = s[i0:i2]
assert "hold[k] <= qr_data" in old_land and "OT_SVC_ATT_LAND_SRAM" in old_land, old_land
s = s[:i0] + """        // landing writes (face bundles lw / ws / rl; the response's first beat stays in hold)
        for (k = 0; k < 2; k = k + 1) begin
`ifndef OT_SVC_ATT_LAND_SRAM
            if (lw_v[k]) land[lw_a[k]] <= lw_d[k];
`endif
            if (ws_v[k]) wsc[256 * ws_i[k] +: 256] <= lw_d[k];
            if (qrv[k] && qr_tag[17*k+15 +: 2] == 2'd2 && qr_beat[4*k +: 4] == 4'd0) hold[k] <= qr_data[256*k +: 256];
        end
`ifndef OT_SVC_ATT_LAND_SRAM
        if (rl_wv) land[rl_wa] <= {112'd0, rl_wd};
`endif
""" + s[i2:]
# the SRAM landing store's three write ports take the same face bundles
i0 = s.index("    for (genvar pc = 0; pc < 2; pc = pc + 1) begin : g_land_pc")
i2 = s.index("    reg [NL-1:0] land_window, land_need;")
assert "land_we[2] = rw_v" in s[i0:i2]
s = s[:i0] + """    for (genvar pc = 0; pc < 2; pc = pc + 1) begin : g_land_pc
        assign land_we[pc] = lw_v[pc];
        assign land_wa[10*pc +: 10] = lw_a[pc];
        assign land_wd[256*pc +: 256] = lw_d[pc];
    end
    assign land_we[2] = rl_wv;
    assign land_wa[20 +: 10] = rl_wa;
    assign land_wd[512 +: 256] = {112'd0, rl_wd};

""" + s[i2:]
''' + code[b:]
# x_k / hold declarations are shared with main
shutil.copy(src, out)
sys.argv = ['apply', out]
exec(compile(code, 'apply_att_wstg_kit', 'exec'))
s = open(out).read()
if 'OT_SVC_ATT_WSTG_MUTSEL' not in s:
    old = """`ifdef OT_SVC_ATT_WSTG_MUT
    localparam integer WSM = `OT_SVC_ATT_WSTG_MUT;
`else"""
    assert s.count(old) == 1
    s = s.replace(old, """`ifdef OT_SVC_ATT_WSTG_MUTSEL
    integer WSM;
    initial if (!$value$plusargs("WSMUT=%d", WSM)) WSM = 0;
`elsif OT_SVC_ATT_WSTG_MUT
    localparam integer WSM = `OT_SVC_ATT_WSTG_MUT;
`else""")
    open(out, 'w').write(s)
print('wrote', out)
