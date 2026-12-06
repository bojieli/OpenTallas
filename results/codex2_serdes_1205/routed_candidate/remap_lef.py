"""Reclassify four same-net obstructions as two contiguous port rectangles."""
import hashlib
from pathlib import Path
import sys

source, dest = map(Path, sys.argv[1:])
original=source.read_bytes()
if hashlib.sha256(original).hexdigest()!="521ab1f5e0e3d680ef1a0648a90f8c509c895e0bb94d12a2f4798fc1be208cab":
    raise ValueError("t13 detailed input abstract mismatch")
p, o=original.decode().split("  OBS\n")
for bit,x,z in [(266,"134.508","134.532"),(414,"177.132","177.156")]:
    a=p.index(f"  PIN cw_q[{bit}]\n")
    b=p.index(f"  END cw_q[{bit}]\n",a)
    s=p[a:b]
    old=f"        RECT  {x} 138.048 {z} 138.24 ;"
    new=f"        RECT  {x} 138.001 {z} 138.24 ;"
    if s.count(old)!=1: raise ValueError("original port geometry differs")
    p=p[:a]+s.replace(old,new)+p[b:]
    index=o.index("    LAYER M5 ;\n")
    m5,end=o[index:].split("\n  END\n",1)
    for y,w in [("138.0010","138.0480"),("138.0480","138.2400")]:
        row=f"     RECT {x}0 {y} {z}0 {w} ;\n"
        if m5.count(row)!=1: raise ValueError("same-net obstruction differs")
        m5=m5.replace(row,"")
    o=o[:index]+m5+"\n  END\n"+end
with dest.open("xb") as f: f.write((p+"  OBS\n"+o).encode())
