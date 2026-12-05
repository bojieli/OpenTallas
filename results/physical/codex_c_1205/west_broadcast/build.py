"""Generate the zero-added-cycle west broadcast variant from the sealed R5f source and tile generators."""
import argparse
import hashlib
import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path

BROADCAST = re.compile(r"(a_bt|a_be[01]?)_([io])\[(\d+)\]")
R5F = "7d8b4da0ec7d14a7c30e0bcbf7e22a609bb87f5a6d8d7fede0b2de74d86adc10"

def reverse_name(name):
    match = BROADCAST.fullmatch(name)
    if not match:
        return name
    bus, direction, bit = match.groups()
    return f"{bus}_{'i' if direction == 'o' else 'o'}[{bit}]"

def reverse_geometry(pins):
    occupied = {}
    for pin in pins:
        key = (pin["layer"], pin["x"], pin["y"])
        assert key not in occupied, (key,pin,occupied.get(key))
        occupied[key] = pin["name"]
        pin["name"] = reverse_name(pin["name"])
    assert len({p["name"] for p in pins}) == len(pins)
    return pins

def interface(pins, direction):
    result = {}
    for pin in pins:
        m = BROADCAST.fullmatch(pin["name"])
        if not m or m[2] != direction:
            continue
        bus, bit = m[1], int(m[3])
        if bus in ("a_be0","a_be1"):
            bit += 16 if bus=="a_be1" else 0
            bus = "a_be"
        assert pin["x"] == (0 if direction=="i" else 319.68)
        result[bus,bit] = (pin["layer"],pin["y"])
    assert len(result) == 1591
    return result

def tile_variant(repo, out, bind):
    tile = repo / "physical/die_plan/qwen_kvsys/tiles"
    sys.path.insert(0,str(tile))
    source = (tile / "gen_hgcol_even.py").read_text()
    # The result travels W->E in both forms. Only the gather-rank count changes.
    old = "gone = g if far else g[:1]"
    assert source.count(old) == 1
    path = out / "gen_west_even.py"
    path.write_text(source.replace(old,"gone = g[:1] if far else g"))
    spec = importlib.util.spec_from_file_location("west_even",path)
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    text = bind.read_text()
    assert hashlib.sha256(text.encode()).hexdigest() == R5F
    insts = gen.G.instances(text)
    stm, widths = gen.statements(text)
    geometries = []
    for name, pinfile in (("kv3_hgcol_ea","pins.json"),("hgcol_o","pins_o.json"),("kv3_hgcol_ec","pins.json")):
        dst = out / name
        for sub in ("rtl","tb"):
            shutil.copytree(tile/name/sub,dst/sub,dirs_exist_ok=True)
        manifest = json.loads((tile/name/pinfile).read_text())
        pins = reverse_geometry(manifest["pins"])
        (dst/pinfile).write_text(json.dumps(manifest)+"\n")
        geometries.append(pins)
        if name == "hgcol_o":
            continue
        variant = gen.tile_rtl(insts,stm,widths,text,name)
        (dst/"rtl"/(name+".sv")).write_text(variant)
        assert (dst/'tb/gold.sv').read_text()==gen.gold_rtl(insts,stm,widths,text,name)
    for a,b in zip(geometries,geometries[1:]):
        assert interface(a,"o")==interface(b,"i")
    return {"bus_bits":1591,"seams_checked":2,"original_ranks":[3,3],"west_ranks":[[1,2],[3,0]],
            "sha256_bound":R5F}

def stage(kit, generated):
    name = re.search(r"^export DESIGN_NAME = (\w+)$", (kit/"config.mk").read_text(), re.M)[1]
    folder = "hgcol_o" if name=="kv3_hgcol_o" else name
    shutil.copyfile(generated/folder/"rtl"/(name+".sv"),kit/"rtl"/(name+".sv"))
    io = kit/"io.tcl"
    io.write_text(re.sub(r"(-pin_name \{)([^}]+)(\})",lambda m:m[1]+reverse_name(m[2])+m[3],io.read_text()))
    pins = kit/"pins.json"
    p = json.loads(pins.read_text())
    for row in p:
        if row["bit"] is None:
            continue
        name = f"{row['bus']}[{row['bit']}]"
        mapped = reverse_name(name)
        if name!=mapped:
            row["bus"]=mapped.split("[",1)[0]
    pins.write_text(json.dumps(p)+"\n")
    ref = json.loads((generated/folder/("pins_o.json" if folder=="hgcol_o" else "pins.json")).read_text())
    actual = {f"{r['bus']}[{r['bit']}]": (r["x"],r["y"],r["layer"]) for r in p if r["bit"] is not None}
    for r in ref["pins"]:
        if BROADCAST.fullmatch(r["name"]):
            assert actual[r["name"]]==(r["x"],r["y"],r["layer"]),r

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    for a in ("repo","out","bind","kit"):
        parser.add_argument(a,type=Path)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    report=tile_variant(args.repo,args.out,args.bind)
    stage(args.kit,args.out)
    print(json.dumps(report))
