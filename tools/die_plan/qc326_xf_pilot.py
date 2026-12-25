"""Replay the reviewed QC326 XF shortcut on the exact private PE + PF3 parent."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
PARENT = "4c247d54c0a4fbc84e9e66dc1d8d33241ab58d8cf36da5c1d0b68b865efad585"
PLACED = "a5abedf9a9f36e348a830f999a56b9aa96624bca827ea71c776467855c2517a6"
ROUTED = "aaa02005521ea318396ba693911e1a0defdad657bbe75827f3c44560580abd36"
LOGIC = "ec386dc09c97ae525d17ed7d728ed8d315653ae1e307673cb4d556bed75e058b"
IMAGE = "sha256:af971398d91e5d154ec40d3df26554efd8790107268a4c7f1e6bb8f222979d34"
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
ASSETS = (
    "apply.tcl", "logic.tcl", "route.tcl", "conns.tsv", "erase.counts",
    "erase.tsv", "install.tsv", "ops.txt", "touched.txt", "clk_freeze.tcl",
)
PLAN = "c693465203e6a16ee1f88ad708eaa7b23a17f742eef5b6514c0e1e39789a2a25"


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def verify(path, expected):
    if digest(path) != expected:
        raise ValueError(f"Unexpected digest for {path}")


def bundle(root):
    files = {name: (root / ("." if name == "clk_freeze.tcl" else "qc326_xf")
                    / name).read_bytes() for name in ASSETS}
    h = hashlib.sha256()
    for name, data in files.items():
        h.update(name.encode() + b"\0" + hashlib.sha256(data).digest())
    if h.hexdigest() != PLAN:
        raise ValueError("Unexpected XF replay bundle")
    return files


def run_stage(parent, out, stage):
    command = [
        "docker", "run", "--rm", "--network", "none", "--cpus=1",
        "--memory=14g", "--memory-swap=14g", "-u", f"{os.getuid()}:{os.getgid()}",
        "-v", f"{parent}:/parent/6_final.odb:ro", "-v", f"{out}:/out",
        "-v", f"{out}/clk_freeze.tcl:/dp/clk_freeze.tcl:ro", "-w", "/out",
        IMAGE, OPENROAD, "-threads", "1", "-no_init", "-exit", stage + ".tcl",
    ]
    with (out / (stage + ".log")).open("xb") as log:
        subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, check=True)


def replay(parent, out):
    parent = parent.resolve(strict=True)
    verify(parent, PARENT)
    files = bundle(HERE)
    out.mkdir(mode=0o700)
    out = out.resolve()
    (out / "DO_NOT_COUNT").touch()
    for name, data in files.items():
        (out / name).write_bytes(data)
    run_stage(parent, out, "apply")
    verify(out / "placed.odb", PLACED)
    verify(out / "candidate.logic", LOGIC)
    run_stage(parent, out, "route")
    verify(out / "final.logic", LOGIC)
    before, after = (sorted((out / n).read_bytes().splitlines())
                     for n in ("terminals.tsv", "final_terms.tsv"))
    if len(set(before)) != 15 or len(before) != 15 or before != after:
        raise ValueError("Changed XF terminal census")
    verify(out / "6_final.odb", ROUTED)
    verify(parent, PARENT)
    receipt = dict(parent=PARENT, placed=PLACED, routed=ROUTED, logic=LOGIC,
                   image=IMAGE, plan=PLAN, signoff=False)
    (out / "replay.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parent", type=Path, help="Exact private PE + PF3 ODB")
    parser.add_argument("out", type=Path, help="New private directory")
    args = parser.parse_args()
    replay(args.parent, args.out)
