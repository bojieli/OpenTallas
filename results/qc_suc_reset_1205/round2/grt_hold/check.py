from pathlib import Path
import re
base = Path(__file__).parent
def reported_minimum(path):
    values = re.findall(r"([-+0-9.]+)\s+slack \((?:MET|VIOLATED)\)", path.read_text())
    return min(map(float,values))
pairs = {p.name[6:]: (reported_minimum(p), reported_minimum(base/("after_"+p.name[7:]))) for p in base.glob("before_*.txt")}
assert len(pairs) == 4
for name,(before,after) in pairs.items():
    assert before < after
    assert (after < 0) == (name == "_all.txt")
assert pairs["_all.txt"] == (-103.172,-83.429)
assert (base/"guide_check.txt").read_text().strip() == "GUIDE_CHECK source 658216 dirty 13 added 10 output 658226"
print("Reproduced FF guide-based diagnostic and guide counts. Routed FF is pending.")
