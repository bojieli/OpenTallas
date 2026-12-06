"""Keep original RCX branches only for native wires retained in the new tile."""
from pathlib import Path
import re

wanted = set(Path("retained.txt").read_text().splitlines())
normalize = lambda name: name.replace("\\", "")
wanted = {normalize(name) for name in wanted}
kept = set()
name_map = {}
header = True
copy = True
with Path("native.spef").open() as src, Path("retained.spef").open("x") as out:
    for line in src:
        if header and (m := re.fullmatch(r"\*(\d+) (\S+)\s*", line)):
            name_map["*"+m[1]] = normalize(m[2])
        if line.startswith("*D_NET "):
            header = False
            field = line.split()[1]
            net = name_map.get(field, normalize(field))
            copy = net in wanted
            if copy:
                assert net not in kept
                kept.add(net)
        if copy:
            out.write(line)
if len(kept) < 0.98 * len(wanted):
    raise SystemExit(f"Only {len(kept)}/{len(wanted)} retained wires resolve in the control SPEF")
print(f"RCX overlay {len(kept)} of {len(wanted)} wires. Remaining nets use global-guide estimates.")
