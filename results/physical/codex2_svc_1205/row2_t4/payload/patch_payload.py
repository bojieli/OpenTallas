"""Enable a combinational SID-ROM payload selector; OFF elaborates the original ports and RTL."""
from pathlib import Path
import sys

def one(s, a, b):
    assert s.count(a)==1, (s.count(a), a)
    return s.replace(a,b)

def patch_parent(s):
    decl="    wire [3:0] tile = role[3:0], chm = role[7:4];"
    s=one(s,decl,decl+"""
`ifdef OT_SVC_EARLY_PAYLOAD
    // Only the SRAM write data uses the combinational decode of the static SID.
    wire [21:0] sm_payload_role = rs_role(sid);
`endif""")
    old="u_tgt (.clk(ck), .rst_n(rst), .head(tile),"
    return one(s, old,old+"""
`ifdef OT_SVC_EARLY_PAYLOAD
            .payload_head_hi(sm_payload_role[0]),
`endif
           """)

def patch_target(s):
    old="    input wire [3:0] head,"
    s=one(s,old,old+"""
`ifdef OT_SVC_EARLY_PAYLOAD
    input wire payload_head_hi,
`endif""")
    old="    wire [255:0] payload = hd[0] ? wp_d[511:256] : wp_d[255:0];"
    s=one(s,old,"""`ifdef OT_SVC_EARLY_PAYLOAD
    wire payload_hi = (HEAD >= 0) ? 1'(HEAD) : payload_head_hi;
    wire [255:0] payload = payload_hi ? wp_d[511:256] : wp_d[255:0];
`else
"""+old+"\n`endif")
    old="        wire sow_hs;"
    if old in s:
        s=one(s,old,"""`ifdef OT_SVC_EARLY_PAYLOAD
        wire sow_h = payload_hi;
`else
"""+old)
        old="        wire sow_h = (HEAD >= 0) ? 1'(HEAD) : sow_hs;"
        s=one(s,old,old+"\n`endif")
    return s

if __name__=="__main__":
    target,parent=map(Path,sys.argv[1:])
    for p,fn in ((target,patch_target),(parent,patch_parent)):
        p.write_text(fn(p.read_text()))
