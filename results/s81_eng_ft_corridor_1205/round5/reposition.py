"""Move FT1 stations up the open west side of E before crossing toward north pins."""
import re
from openroad import Design, Tech
tech=Tech()
design=Design(tech)
design.evalTclString("read_db starting.odb")
block=design.getBlock()
pattern=re.compile(r"^u_bound\.u_ft_ft1_o_([1-7])/(?:q\[(\d+)\]|eq)\$_DFF")
bits={}
for inst in block.getInsts():
    match=pattern.match(inst.getName().replace(chr(92),""))
    if match and inst.getMaster().getName().startswith("DFF"):
        stage, bit=match.groups()
        bits.setdefault(int(bit) if bit is not None else -1,{})[int(stage)]=inst
assert len(bits)==1121
with open("reposition.tcl","w") as out:
    for bit,cells in bits.items():
        assert set(cells)==set(range(1,8))
        start_x,start_y=cells[1].getLocation()
        end_x,_=cells[7].getLocation()
        band=bit%24
        end_y=1170000 + band*1350
        bend_x=738000 + (bit%32)*2100
        bend_y=end_y-10000
        assert bend_x<855468 and bend_y>1105932 and end_y<1222560
        for stage in range(2,8):
            frac=(stage-1)/5
            if stage==7:
                x,y=end_x,end_y
            else:
                x=round(start_x+(bend_x-start_x)*frac)
                y=round(start_y+(bend_y-start_y)*frac)
            print("set i [$block findInst {"+cells[stage].getName()+"}]",file=out)
            print("$i setPlacementStatus PLACED",file=out)
            print("$i setLocation",x,y,file=out)
