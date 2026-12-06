"""Resolve generated delay SRAMs from the RTL-generation receipt for static macro checks."""
import argparse
import json
import sys
from pathlib import Path
parser=argparse.ArgumentParser(description=__doc__)
for key in ("tools","kit","plan","report"):
    parser.add_argument(key,type=Path)
a=parser.parse_args()
sys.path.insert(0,str(a.tools.resolve()))
import kit_dly_ram as ram
import kit_contract as contract
p=contract._MacroPlan(a.kit,a.plan,directory=False)
t=p.type_entry.copy()
r=json.loads((a.kit/"dly_ram.json").read_bytes())
snap={row["inst"]:row for row in json.loads((a.kit/"macro_grid_snap.json").read_bytes())["macros"]}
size=contract._lef_sizes(a.kit,contract._mk(a.kit))[ram.MACRO]
entries=[]
for inst,master,lef,lib,x,y,orient in ram.macros_of([chip for f in r["files"].values() for chip in f["rams"]]):
    s=snap[inst]
    assert master==s["master"] and orient==s["orient"] and [x,y]==s["plan_um"]
    entries.append(dict(inst=inst,module=master,outline_um=list(size),origin_um=[x,y],orient=orient,lef=lef,lib=lib))
assert len(entries)==len(snap)==7
p.type_entry=dict(t,contents=t["contents"]+entries)
sites=[]
boxes,error=contract.macro_boxes(a.kit,p,sites_out=sites)
assert not error,error
out=dict(generated_srams=len(entries),physical_macros=len(sites),actual_sram_size_um=list(size))
for fn in (contract.macro_channels,contract.clock_entry_clear,contract.macro_pin_grid):
    errors,info=fn(a.kit,p)
    out[fn.__name__]=dict(errors=errors,info=info)
    print(fn.__name__,len(errors),str(errors[:2])[:380],flush=True)
a.report.write_text(json.dumps(out,indent=2)+"\n")
