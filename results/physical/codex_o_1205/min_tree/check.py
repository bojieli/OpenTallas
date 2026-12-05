"""Check the current hard-macro minimum-tree reference against both actual STA runs."""
from pathlib import Path
import re
here=Path(__file__).resolve().parent
for advance,worst,violators,launch in [(0,-12.846,81,165.291781),(290,-244.651,625,-124.708230)]:
    log=(here/f"advance-{advance}.log").read_text()
    assert "SO PERIOD clk 833.000000" in log
    assert f"reference min_tree used_ps {launch:.6f}" in log
    assert f"SO STD_NVIOL_MIN {violators}\n" in log
    for tag,expected in [("BOUNDARY_ONLY",-12.846),("ALL_PATHS",worst)]:
        match=re.search(r"([-\d.]+)\s+slack \(",log.split(tag+"\n",1)[1])
        assert float(match[1])==expected
print("PASS: current armC minimum-tree reference, both shifts and path scopes")
