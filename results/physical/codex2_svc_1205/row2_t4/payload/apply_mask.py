"""Extend the early-payload candidate with an independently enabled write-mask check."""
import sys
from pathlib import Path

def patch(s):
    old="    wire [15:0] expected_m = hd[0] ? 16'hff00 : 16'h00ff;"
    assert s.count(old)==1
    new="""`ifdef OT_SVC_EARLY_PAYLOAD
`ifdef OT_SVC_EARLY_MASK
    wire mask_hi = (HEAD >= 0) ? 1'(HEAD) : payload_head_hi;
`ifdef OT_SVC_EARLY_MASK_MUT
    wire [15:0] expected_m = !mask_hi ? 16'hff00 : 16'h00ff;
`else
    wire [15:0] expected_m = mask_hi ? 16'hff00 : 16'h00ff;
`endif
`else
"""+old+"""
`endif
`else
"""+old+"""
`endif"""
    return s.replace(old,new)

if __name__=="__main__":
    p=Path(sys.argv[1]); p.write_text(patch(p.read_text()))
