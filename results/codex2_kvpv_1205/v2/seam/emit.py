"""Emit shared seam moves and the native exact-bank Tcl from old and proposed die plans."""
import json,sys,ast,argparse
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument("base",type=Path)
parser.add_argument("directory",type=Path)
args=parser.parse_args()
d=args.directory.resolve()
p=args.base.resolve()
root=Path(__file__).resolve().parents[4]/"tools/die_plan"
sys.path.insert(0,str(root))
import schema,gen_phys
base=schema.Plan(json.loads(p.read_bytes()),p);path=d/"bankplan.json";after=schema.Plan(json.loads(path.read_bytes()),path)
move=[]
for tn in ["kv3_pv_v2","kv3_pv_v3"]:
    old={(b,i):(ly,x,y,f) for b,i,ly,x,y,f in gen_phys.type_pins(base,tn)}
    for b,i,ly,x,y,f in gen_phys.type_pins(after,tn):
        ol,ox,oy,of=old[(b,i)]
        if x!=ox:assert (ly,y,f)==(ol,oy,of);move.append([tn,b,i,ly,ox,x])
(d/"moves.json").write_text(json.dumps(move))
(d/"receipt.json").write_text(json.dumps({"windows_um":[[n,base.ports[n]["window_um"],after.ports[n]["window_um"]] for n in ["L2289_0","L2393_0"]]}))
tree=ast.parse((root/"kit_istations.py").read_text())
head=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(getattr(t,"id","")=="EXACT_BANK_TCL" for t in n.targets))
types=after.types["kv3_pv_v2"]; by_name={s["conn"]:s for s in types["internal_stations"]};stations={}
parts=["# Native exact-bank procedure and calls for the six solved banks.",head]
for dr in "EW":
    bus=f"o_vport_{dr}_N_vo";entry=by_name["bus:"+bus];stations[entry["conn"]]=entry
    banks=[(f"u_ist_{bus}_{i}",sites,"ist") for i,sites in enumerate(entry["bit_sites_um"])]+[(f"u_bout_{bus}",entry["face_bit_sites_um"],"face")]
    for name,sites,tag in banks:
        assert len(sites)==672
        coords=" ".join("{%.9g %.9g}"%tuple(v) for v in sites)
        parts.append(f"is_exact_bank {{{name}}} 671 {{{coords}}} 1.404 0.27 {tag}:{bus} 0")
(d/"banks.tcl").write_text("\n".join(parts)+"\n")
(d/"stations.json").write_text(json.dumps(stations))
print(len(move))
