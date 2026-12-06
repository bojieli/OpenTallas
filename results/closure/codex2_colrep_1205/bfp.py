import hashlib
import json
import sys
from pathlib import Path
sys.path.insert(0, '/src')
from merged_net_witness_odb import block_of, owners
from merged_net_witness import write_witness, sha256_file
from merged_gds_drc import apply_witness, judge
master = "ot_s81_cfg7_seq_bfp"
meta = json.loads(Path("run_meta.json").read_text())
dbpath = "db/" + master + ".odb"
digest = sha256_file(dbpath)
assert digest == json.loads(Path("cfg_ref.gds.json").read_text())["db_sha256"]
assert meta["core_sha256"][master] == "3a3dd1e7d23d07c6e250350009f051bfbd0fe0608ffcc59f252a14397826aa86"
assert json.loads(Path("cfg_xor.json").read_text()) == [[i,0,0] for i in (19,20,21,25,30,35,40,45,50,55,60,65,70,75,80,85,90)]
rows = json.loads(Path("with_nnfd.json").read_text()) + json.loads(Path("net_ownership.json").read_text())
targets = [r for r in rows if r["master"] == master]
assert len(targets) == 47
parent = block_of("db/parent.odb")
child = block_of(dbpath)
for row, nets in zip(targets, owners(child, [(r["layer"],r["local"]) for r in targets], True)):
    row["child_nets"] = nets
    row["core_odb"] = dbpath
    inst = parent.findInst(row["inst"])
    row["pin_binding"] = {}
    for term in child.getBTerms():
        if term.getNet() and term.getNet().getName() in nets:
            it = inst.findITerm(term.getName())
            row["pin_binding"][term.getName()] = dict(core_net=term.getNet().getName(), parent_net=it.getNet().getName() if it and it.getNet() else None)
digests = {r["master"]:meta["core_db_sha256"][r["master"]] for r in rows if r.get("core_odb")}
digests[master] = digest
assert all(digests.values())
Path("bfp_ownership.json").write_text(json.dumps(targets,indent=1))
write_witness(".", rows, meta["parent_def_sha256"], digests)
v = judge(apply_witness(json.loads(Path("raw_compare.json").read_text()),Path("."),meta["parent_def_sha256"]),json.loads(Path("parent_cells.json").read_text()))
Path("verdict.json").write_text(json.dumps(v,indent=1))
print(v,flush=True)
