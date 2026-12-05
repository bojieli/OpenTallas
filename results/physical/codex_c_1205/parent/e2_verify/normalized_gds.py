"""Hash all bytes of a GDS stream except its BGNLIB and BGNSTR date fields."""
import hashlib
import json
import struct
import sys

def digest(path):
    sha=hashlib.sha256()
    records=0
    stamps=0
    with open(path,"rb") as f:
        while header:=f.read(4):
            if len(header)!=4:
                raise ValueError("short GDS header")
            length, typ, dtype=struct.unpack(">HBB",header)
            if length<4:
                raise ValueError(f"invalid GDS record in {path}")
            body=f.read(length-4)
            if len(body)!=length-4:
                raise ValueError("short GDS record")
            if typ in (1,5):
                assert dtype==2 and len(body)==24
                body=bytes(24)
                stamps+=1
            sha.update(header)
            sha.update(body)
            records+=1
    return {"path":path,"sha256_without_dates":sha.hexdigest(),"records":records,"timestamp_records":stamps}

items=[digest(f) for f in sys.argv[1:]]
same=len({a["sha256_without_dates"] for a in items})==1
print(json.dumps({"identical_except_timestamps":same,"streams":items},indent=2))
raise SystemExit(0 if same else 1)
