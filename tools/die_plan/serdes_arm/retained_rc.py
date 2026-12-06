# CODEX-R 12-05 (serdes capture-skew ECO "arm4"), packaged verbatim by SERDES-ECO 12-06; see run.py.
"""Keep the extracted SPEF of untouched nets for a pre-route prediction."""
import sys
from pathlib import Path

src, dirty, out = map(Path,sys.argv[1:4])
changed = {name.replace(b"\\",b"") for name in dirty.read_bytes().splitlines()}
ids = set()
in_map = skip = False
kept = dropped = 0
with src.open("rb") as f, out.open("wb") as g:
    for line in f:
        if line.startswith(b"*D_NET "):
            in_map = False
            name = line.split()[1]
            skip = name in ids or name.replace(b"\\",b"") in changed
            dropped += skip
            kept += not skip
        elif line.startswith(b"*NAME_MAP"):
            in_map = True
        elif in_map and line[:1]==b"*" and line[1:2].isdigit():
            index, name = line.rstrip().split(None,1)
            if name.replace(b"\\",b"") in changed:
                ids.add(index)
        if not skip:
            g.write(line)
        if skip and line.startswith(b"*END"):
            skip = False
if not dropped or not kept:
    raise ValueError((dropped,kept))
print(f"Retained {kept} routed sections, dropped {dropped} edited sections")
