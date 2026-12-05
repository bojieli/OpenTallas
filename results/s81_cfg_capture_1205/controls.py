"""Reverse one open-output capture at a time. Require a detected wrong edge for each."""
from pathlib import Path
import re
import subprocess

bench = Path(__file__).with_name("tb.v").resolve()
source = Path("slice.v").read_text()
names = re.findall(r"(?m)^DFFHQNx1_ASAP7_75t_R (ot_fcap_\d+_ff) ", source)
assert len(set(names)) == len(names) == 18
for name in sorted(names):
    original = "DFFHQNx1_ASAP7_75t_R " + name + " "
    assert source.count(original) == 1
    Path("single_mutant.v").write_text(source.replace(original, original.replace("DFFH", "DFFL")))
    subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", "single_sim",
                    "models.v", "single_mutant.v", bench], check=True)
    trial = subprocess.run(["vvp", "single_sim"], text=True, capture_output=True)
    assert trial.returncode == 1 and "edge mismatch" in trial.stdout, (name, trial)
    count = int(re.search(r"samples=191 errors=(\d+)", trial.stdout)[1])
    assert count > 0
    print(name, count)
