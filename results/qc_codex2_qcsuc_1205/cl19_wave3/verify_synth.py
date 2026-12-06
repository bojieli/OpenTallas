"""Prove the historical and R4 synthesis exports differ only at six reset D pins."""
import argparse
import hashlib
import re
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("historic", type=Path)
parser.add_argument("r4", type=Path)
args = parser.parse_args()
old = args.historic.read_bytes()
r4 = args.r4.read_bytes()
print("historic synthesis", hashlib.sha256(old).hexdigest())
print("R4 synthesis", hashlib.sha256(r4).hexdigest())
for tag, tap in (("rsa",16),("rsb",11),("rsbt",57),("rsc",4),("rsh1",58),("rsl1",12)):
    name = rf"\u_bound.u_u_suvm_u_vm8q_u_{tag}.q$_DFF_P_".encode()
    pattern = re.escape(name) + rb"[^;]*?\);"
    matches = list(re.finditer(pattern, old))
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one synthesis declaration for {tag}")
    match = matches[0]
    block = match.group()
    raw = rb".D(\u_bound.rst_n )"
    if block.count(raw) != 1:
        raise ValueError(f"Expected one direct reset on {tag}")
    corrected = block.replace(raw, rf".D(\u_bound.rst_n_t{tap} )".encode())
    old = old[:match.start()] + corrected + old[match.end():]
print("patched historic synthesis", hashlib.sha256(old).hexdigest())
if old != r4:
    raise SystemExit("FAIL: remaining synthesis differences")
print("PASS: exact byte equality after the six D-pin edits")
