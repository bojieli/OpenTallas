"""Prepare target-complete parent models and a full parent netlist with synthetic fclk ties removed."""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path
import re
import sys

sys.dont_write_bytecode=True
import focus

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inventory",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--parts",type=Path,default=focus.P/"parts")
    p.add_argument("--threads",type=int,default=6)
    a=p.parse_args()
    data=json.loads(a.inventory.read_text())
    text=(focus.P/"top_rst.v").read_text()
    rx=re.compile(r"^    (\S+) (\S+) \(\n.*?\n    \);",re.S|re.M)
    missing=[]
    mods=set()
    def clean(m):
        mods.add(m[1])
        def drop(pin):
            missing.append(f"{m[2]}/{pin[1]}")
            return f".{pin[1]}()"
        return re.sub(r"\.(fclk_in\w*)\(clk\)",drop,m[0])
    a.out.mkdir(exist_ok=True, parents=True)
    clean_text=rx.sub(clean,text)
    (a.out/"top.v").write_text(clean_text)
    (a.out/"coverage.json").write_text(json.dumps(dict(instances=len(rx.findall(text)),types=len(mods),
             omitted_synthetic_fclk=sorted(missing)),indent=2)+"\n")
    (a.out/"targets.json").write_text(json.dumps(sorted(data),indent=2)+"\n")
    i,o=defaultdict(set),defaultdict(set)
    for r in data.values():
        i[r["dst_type"]].add(r["dst_pin"])
        o[r["src_type"]].add(r["src_pin"])
    focus.cells=focus.libcache.cached(focus.sta.read_liberty_cells,focus.sta.corner_libs("TT",focus.P/"libs/std",focus.parent_hold.lib_args(focus.P)))
    jobs=[(m,i[m],o[m],a.parts,a.out/"parts") for m in sorted(mods, key=lambda m:-(a.parts/m/"6_final.v").stat().st_size)]
    print("TARGETS",len(data),"PARTS",len(jobs),"MISSING_FCLK",len(missing),flush=True)
    with ProcessPoolExecutor(max_workers=a.threads,mp_context=multiprocessing.get_context("fork")) as pool:
        for _ in pool.map(focus.reduce_module,jobs):
            pass
