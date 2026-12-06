import json
from pathlib import Path
import pya
recipes=json.loads(Path("recipes.json").read_text())
for k in ("merged","parent_only"):
    ly=pya.Layout()
    ly.read("/feedback/"+k+".oas")
    for r in recipes:
        ly.top_cell().shapes(ly.layer(int(r["layer"][1:])*10,0)).insert(pya.Box(*(v*4 for v in r["rect_nm"])))
    ly.write("trial_"+k+".oas")
