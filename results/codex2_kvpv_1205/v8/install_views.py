"""Install SHA-verified opened master LEFs in a fresh native v8e physical kit."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def install(kit,directory,report):
    layers={"kv3_pv_pair":{"M4","M5"},"kv_cland_w1057_ns_94a44":{"M4","M5"},"ot_qwen_tp8_pv_join_t":{"M5"}}
    inventory={}
    pairs=[]
    for source in sorted(directory.glob("*/*.lef")):
        master=source.stem
        rec=json.loads((source.parent/"receipt.json").read_bytes())
        target=kit/"macros"/source.name
        assert set(rec["layers"])==layers[master] and rec["verdict"]=="OK" and not rec.get("pins_without_access"),master
        assert sha(target) in {rec["base_sha256"],rec["out_sha256"]} and sha(source)==rec["out_sha256"],master
        inventory[master]={"base":rec["base_sha256"],"new":rec["out_sha256"],"layers":rec["layers"]}
        pairs.append((source,target))
    assert inventory.keys()==layers.keys()
    for source,target in pairs:
        shutil.copyfile(source,target.with_suffix(".new"))
        target.with_suffix(".new").replace(target)
    report.write_text(json.dumps(inventory,indent=2)+"\n")

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    for var in ("kit","directory","report"):cli.add_argument(var,type=Path)
    a=cli.parse_args()
    install(a.kit,a.directory,a.report)
