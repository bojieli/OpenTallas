import os, shutil
from pathlib import Path
out=Path(__file__).resolve().parent
root=out.parents[1]
source=root/"seam-hold/route"
kit=out/"kit"
kit.mkdir(exist_ok=True)
def link(a,b):
    a,b=Path(a),Path(b)
    if b.exists():
        if os.path.samefile(a,b): return
        raise ValueError(f"unrelated destination {b}")
    os.link(a,b)
for f in (source/"kit").iterdir():
    if f.is_file():
        link(f,kit/f.name)
for sub in ["nomcap","reset_contract","rtl","macros"]:
    directory=(root/"seam-extra-synth/kit" if sub=="macros" else source/"kit")/sub
    shutil.copytree(directory,kit/sub,copy_function=link,dirs_exist_ok=True)
shutil.copytree(source/"views",out/"views",copy_function=link,dirs_exist_ok=True)
r=kit/"run/results/asap7/dp_kv3_pv_v2/base"
r.mkdir(parents=True,exist_ok=True)
for n in ["4_cts.sdc","clock_period.txt","ot_clock_taps.json","ot_tap_chain_groups.tsv"]:
    link(source/n,r/n)
link(out.parent/"composite.odb",r/"4_cts.stock.odb")
assert float((r/"clock_period.txt").read_text().strip())==833
