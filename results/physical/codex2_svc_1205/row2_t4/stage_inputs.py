"""Stage the pinned t4 baseline in a new private scratch replay directory."""
import argparse
import hashlib
import os
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("artifacts", type=Path, help="verified original CODEX2-SVC timing artifact directory")
args = parser.parse_args()
root = Path.cwd().resolve()
inputs = args.artifacts.resolve()
if inputs == root or not str(root).startswith("/srv/opentallas-scratch"):
    raise SystemExit("Run from a separate private scratch replay directory")
def pin(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
    return h.hexdigest()
def link(src, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if not os.path.samefile(src, target):
            raise ValueError(f"Refuse to overwrite {target}")
    else:
        os.link(src, target)
for line in (root/"pinned-inputs.sha256").read_text().splitlines():
    digest, name = line.split(maxsplit=1)
    path = inputs/name
    if pin(path) != digest:
        raise ValueError(f"Input identity mismatch at {path}")
    link(path, root/name)
for dirname in ("macro3", "select2", "pclone", "integrated"):
    link(root/"pclone/seat", root/dirname/"seat")
for dirname in ("pg","fstart","last","ff"):
    (root/dirname).mkdir(exist_ok=True)
