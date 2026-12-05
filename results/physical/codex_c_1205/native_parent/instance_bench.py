"""Exercise both deployed strap images, driving the writer START inside its count window."""
import json
import re
import sys
from pathlib import Path
base,kind,target = Path(sys.argv[1]),sys.argv[2],Path(sys.argv[3])
evidence=json.loads((base/"count_strap_evidence.json").read_text())["parent_ties"]
text=(base/"tb.sv").read_text()
assert kind in {"hgi_ES_0","hgi_WS_0"}
for name,vals in evidence.items():
    value=vals[kind]
    if not name.startswith("strap_ca_k_"):
        assert value=="1'b0"
        continue
    lane=name.removeprefix("strap_ca_k_")
    text,n=re.subn("initial "+name+"=2;",f"initial {name}={value};",text)
    assert n==1
    count=int(value.split("'b")[1],2)
    delay=(count-2)%64
    clk="fclk_in_"+lane
    arrival="g.cland_reader_start_"+lane+"_4"
    sig="phase_"+lane
    orig="always @(posedge "+clk+") begin #0.1; cland_fstart_in_"+lane+" <= "+arrival
    prefix=(f"reg [{delay-1}:0] {sig}=0;\nalways @(posedge {clk}) "
            f"{sig} <= {{{sig}[{delay-2}:0], {arrival}}};\n")
    repl=f"always @(posedge {clk}) begin #0.1; cland_fstart_in_{lane} <= {sig}[{delay-1}]"
    assert text.count(orig)==1
    text=text.replace(orig,prefix+repl,1)
target.write_text(text)
