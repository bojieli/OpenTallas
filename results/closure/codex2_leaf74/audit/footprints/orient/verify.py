import sys
from pathlib import Path
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent))
from footprints import moved_box
measured=(d/"pins.tsv").read_text().splitlines()
assert len(measured)==8
for line in measured:
    i,o,*pins=line.split()
    assert list(map(int,pins))==moved_box([1000,2000,2000,3000],10000,20000,21000,45000,i[2:]), (i,o,pins)
print("8/8 DEF orientation transformations agree with OpenDB pin geometry")
