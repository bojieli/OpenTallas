"""Make the six STM model variants with rising CA ring writers for a static parent trial."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("parts",type=Path)
p.add_argument("inventory",type=Path)
p.add_argument("out",type=Path)
a=p.parse_args()
rows=json.loads(a.inventory.read_text())
types={v["dst_type"] for k,v in rows.items() if "_sc->sl_" in k and "_stm/" in k and v["dst_pin"] in ("x_fe_i","x_fe_p1_i","x_fe_fw_p1_i","l9_eo_l9_wi_i")}
if len(types)!=6:
    raise ValueError(types)
a.out.mkdir(exist_ok=False,parents=True)
report={}
for src in sorted(a.parts.iterdir()):
    dst=a.out/src.name
    if src.name not in types:
        dst.symlink_to(src.resolve(),target_is_directory=True)
        continue
    dst.mkdir()
    for inp in src.iterdir():
        if inp.name!="6_final.v":
            (dst/inp.name).symlink_to(inp.resolve())
    counts=Counter()
    with (src/"6_final.v").open() as fi,(dst/"6_final.v").open("x") as fo:
        for ln in fi:
            m=re.match(r"  DFFLQNx[123]_ASAP7_75t_[RL] \\u_bound\.u_cland_(\w+)/u_ring\.",ln)
            if m and not m[1].startswith("monitor_") and "fclk_in_" in ln:
                ln=ln.replace("  DFFLQN","  DFFHQN",1)
                counts[m[1]]+=1
            fo.write(ln)
    required={v["dst_pin"] for k,v in rows.items() if v["dst_type"]==src.name and "_sc->sl_" in k and "_stm/" in k and v["dst_pin"] in ("x_fe_i","x_fe_p1_i","x_fe_fw_p1_i","l9_eo_l9_wi_i")}
    if not required<=counts.keys():
        raise ValueError(f"{src.name} untouched ring(s) {required-counts.keys()}")
    report[src.name]=counts
(a.out.parent/"ring_swaps.json").write_text(json.dumps(report,indent=2)+"\n")
