from pathlib import Path
import sys
original, replacement, dest = map(Path,sys.argv[1:])
dirty=set(next(line for line in Path("../grt_hold/repair.log").read_bytes().splitlines() if line.startswith(b"LOCAL_GUIDES ")).split()[1:])
def blocks(path):
    with path.open("rb") as f:
        for name in f:
            if not name.strip(): continue
            assert f.readline().strip()==b"("
            shapes=[]
            for line in f:
                if line.strip()==b")": break
                shapes.append(line)
            assert line.strip()==b")" and shapes
            yield name.strip(),shapes
revised={name:shapes for name,shapes in blocks(replacement) if name in dirty}
assert set(revised)==dirty
old_count=0
with dest.open("xb") as out:
    def emit(name,shapes):
        out.write(name+b"\n(\n"); out.writelines(shapes); out.write(b")\n")
    for name,shapes in blocks(original):
        old_count+=1
        emit(name,revised.pop(name,shapes))
    for name,shapes in revised.items(): emit(name,shapes)
print("GUIDE_CHECK source",old_count,"dirty",len(dirty),"added",len(revised),"output",old_count+len(revised))
