"""Write the planned clock pin sites for direct audit in the extracted ODB."""
import json
import re
from pathlib import Path

plan = json.loads(Path("kit/plan_pins.json").read_text())
for pin in plan["pins"]:
    name = pin["name"]
    if re.fullmatch(r"clk(?:_[tc]\d+)?|fclk_in_\S+", name):
        print(name, pin["layer"], pin["x"], pin["y"])
