"""Rename buffer instances that shadow a routed RC net of the same name in OpenSTA.

SPEF numeric suffixes are internal nodes. Nonnumeric suffixes on the very same
base are physical cell pins. Rename only the latter and the Verilog instance.
Never change the nets, pin connectivity, RC node identifiers, or RC values.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

WIRE = re.compile(r"^  wire (?:\[[^\]]+\]\s+)?(\w+);$", re.M)
CELL = re.compile(r"^(  (?:BUF|INV|CKINV)[\w$]* )(\w+)( \()",re.M)
PREFIX = "ot_seam_rcbuf_"


def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def fix(src, dst):
    dst.mkdir()
    v = (src/"6_final.v").read_text()
    cells = {m[2] for m in CELL.finditer(v)}
    aliases = cells.intersection(WIRE.findall(v))
    if PREFIX in v:
        raise ValueError("reserved prefix already in input")
    entry={"buffer_instances": sorted(aliases)}
    for extra in src.iterdir():
        if extra.name not in {"6_final.v","6_final.spef"}:
            (dst/extra.name).symlink_to(extra.resolve())
    if not aliases:
        for f in ("6_final.v","6_final.spef"):
            (dst/f).symlink_to((src/f).resolve())
        return entry
    v_new,n = CELL.subn(lambda m: m[1] + (PREFIX if m[2] in aliases else "") + m[2] + m[3], v)
    if sum(v_new.count(" "+PREFIX+k+" (") for k in aliases) != len(aliases):
        raise ValueError("instance rename count mismatch")
    (dst/"6_final.v").write_text(v_new)
    source=src/"6_final.spef"
    dest=dst/"6_final.spef"
    names={k:PREFIX+k for k in aliases}
    refs=Counter()
    with source.open() as fi,dest.open("x") as fo:
        for ln in fi:
            if ln.startswith("*D_NET "):
                break
            m=re.match(r"^(\*\d+) (\S+)\s*$",ln)
            if m and m[2] in aliases:
                names[m[1]]=PREFIX+m[2]
            fo.write(ln)
        else:
            raise ValueError(f"missing *D_NET in {source}")
        fo.write(ln)
        rx=re.compile(r"(?<!\S)("+"|".join(map(re.escape,sorted(names,key=len,reverse=True)))+r"):(?=[^\s\d])")
        def replace(m):
            name=names[m[1]]
            refs[name]+=1
            return name+":"
        for ln in fi:
            fo.write(rx.sub(replace,ln) if (":A" in ln or ":Y" in ln) else ln)
    entry["rewritten_pin_references"]=dict(refs)
    for f in ("6_final.v","6_final.spef"):
        entry[f]={"before":digest(src/f),"after":digest(dst/f)}
    return entry


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("src", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--jobs",type=int,default=1)
    a=p.parse_args()
    a.out.mkdir(exist_ok=False)
    rec={}
    parts=[d for d in a.src.iterdir() if (d/"6_final.v").is_file()]
    parts.sort(key=lambda d:-(d/"6_final.spef").stat().st_size)
    with ProcessPoolExecutor(max_workers=a.jobs) as ex:
        futures={d.name:ex.submit(fix,d,a.out/d.name) for d in parts}
        for name,f in futures.items():
            rec[name]=f.result()
            print(name,len(rec[name]["buffer_instances"]),flush=True)
    (a.out/"alias_manifest.json").write_text(json.dumps(rec,indent=2)+"\n")
