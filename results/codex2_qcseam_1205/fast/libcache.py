"""Cache the die_sta pin/sequence table by ordered Liberty content hashes."""
import hashlib
import json
import os
from pathlib import Path

HOME = Path(__file__).resolve().parent / "libcache"


def cached(reader, libs):
    hashes=[]
    for name in libs:
        with open(name,"rb") as f:
            hashes.append(hashlib.file_digest(f,"sha256").digest())
    token=hashlib.sha256(b"".join(hashes)).hexdigest()
    HOME.mkdir(exist_ok=True)
    dest=HOME/f"{token}.json"
    if dest.exists():
        table=json.loads(dest.read_text())
        for x in table.values():
            x["clock"]=set(x["clock"])
        return table
    table=reader(libs)
    temp=HOME/f"{token}.{os.getpid()}.tmp"
    temp.write_text(json.dumps(table,default=sorted,separators=(",",":")))
    temp.replace(dest)
    return table
