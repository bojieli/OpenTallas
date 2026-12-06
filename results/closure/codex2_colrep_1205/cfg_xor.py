import json
import pya
from pathlib import Path
ref=pya.Layout();ref.read("/out/cfg_ref.gds")
old=pya.Layout();old.read("/out/ot_s81_cfg7_seq_bfp.gds")
assert ref.dbu==old.dbu
res=[]
for num in (19,20,21,25,30,35,40,45,50,55,60,65,70,75,80,85,90):
 def metal(ly):
    # Older exporters kept terminal shapes on 251 alone. Compare the physical drawing metal.
    return (pya.Region(ly.top_cell().begin_shapes_rec(ly.layer(num,0))) + pya.Region(ly.top_cell().begin_shapes_rec(ly.layer(num,251)))).merged()
 reg=metal(ref)^metal(old)
 res.append([num,reg.count(),reg.area()])
Path("/out/cfg_xor.json").write_text(json.dumps(res))
print(res)
