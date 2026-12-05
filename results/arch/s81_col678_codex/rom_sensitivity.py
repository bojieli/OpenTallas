"""Replay a built binary with deterministic contents for four unnamed ROM files."""
import random
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
arm = sys.argv[2]
assert arm in ("old", "fixed")
out = root / arm / "rom_sensitivity"
out.mkdir(exist_ok=True)
rng = random.Random(1205)
for suffix in ("_0", "_1", "b_0", "b_1"):
    # VERILOG pads an empty packed INSTANCE string to a space. Both macro widths
    # can read the narrower physical row width (72 bits x 8 words per row).
    (out / f" {suffix}.viamap.hex").write_text(
        "".join(f"{rng.getrandbits(576):0144x}\n" for _ in range(512)))
for original in (root / "input/vec").iterdir():
    alias = out / original.name
    if not alias.exists():
        alias.symlink_to(original)
args = (root / "input/vec/ARGS").read_text().split()
args = [f"+OT_ROM_DIR={out}" if a.startswith("+OT_ROM_DIR=") else a for a in args]
binary = root / arm / f"lock_{arm}/obj/Vtb_s81_station_stage"
with (out / "run.log").open("w") as log:
    subprocess.run([str(binary), *args, "+HOP_N=1500"], stdout=log, stderr=subprocess.STDOUT, check=True)
result = (out / "run.log").read_text()
baseline = (root / arm / f"lock_{arm}/run.log").read_text()
def measurements(log):
    return [line for line in log.splitlines() if line.startswith(("CFG samples=", "STAGE_LOCKSTEP"))]
assert "$readmem file not found" not in result
assert len(measurements(result)) == 2 and measurements(result) == measurements(baseline)
print(*measurements(result), sep="\n")
