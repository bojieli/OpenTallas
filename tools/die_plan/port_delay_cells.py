"""port_delay_cells.py -- opt-in OT_GEN_PORT_DELAY_CELLS=<folder> (generation environment): hold cells by construction at the ports of S81 streets.

A street captures its inputs on its own clock; data from a finished neighbour can arrive before the hold edge.  <folder>/<type>.tsv lists the ports
that need delay (port<TAB>HB4+HB1; "#" lines are comments).  The chain is put beside the port's first register before detailed placement and is dont_touch,
so that later timing repair neither removes nor resizes it.  Unset = nothing is written, the kit is byte-identical.
A type without a list, an unknown port or bit, an unknown cell or a second line for the same port stops the generation."""
import hashlib
import json
import re
import shutil
from pathlib import Path

KEY = "OT_GEN_PORT_DELAY_CELLS"
SCRIPT, TABLE, RECORD, HOOK = "port_delay_cells.tcl", "port_delay_cells.tsv", "port_delay_cells.json", "face_flops_release.tcl"
CELLS = ("HB1", "HB2", "HB3", "HB4")
MOST = 8
LINE = "\nsource /work/port_delay_cells.tcl\n"


def ports(wrapper):
    """{port: width or None for a scalar} of the module header"""
    text = re.sub(r"//[^\n]*|/\*.*?\*/", "", wrapper, flags=re.S)
    head = text[:text.index(");")]
    return {n: (int(m) + 1 if m else None) for m, n in re.findall(r"\b(?:input|output)\s+(?:wire\s+)?(?:\[(\d+):0\]\s*)?(\w+)", head)}


def read(path, known):
    """checked rows [(port, chain)]"""
    rows, seen = [], set()
    for no, ln in enumerate(Path(path).read_text().splitlines(), 1):
        if not ln.strip() or ln.startswith("#"):
            continue
        q = ln.split("\t")
        m = re.fullmatch(r"(\w+)(?:\[(\d+)\])?", q[0]) if len(q) == 2 else None
        if not m or m[1] not in known or (known[m[1]] is None) != (m[2] is None) or (m[2] is not None and int(m[2]) >= known[m[1]]):
            raise SystemExit(f"{KEY}: {path}:{no}: {ln!r} names no port bit of the module")
        if re.match(r"(?:f?clk|arst|rst)", m[1]):
            raise SystemExit(f"{KEY}: {path}:{no}: {m[1]} is a clock or reset port")
        chain = q[1].split("+")
        if not 1 <= len(chain) <= MOST or any(c not in CELLS for c in chain):
            raise SystemExit(f"{KEY}: {path}:{no}: chain {q[1]!r}, allowed 1 to {MOST} of {', '.join(CELLS)}")
        if q[0] in seen:
            raise SystemExit(f"{KEY}: {path}:{no}: second line for {q[0]}")
        seen.add(q[0])
        rows.append((q[0], q[1]))
    return rows


def install(kd, tn, module, value, tool_dir=None):
    """value = the raw setting (None = unset).  Call when config.mk, the RTL and face_flops_release.tcl are in the kit.  -> the record or None"""
    if value is None:
        return None
    if not tn.startswith("street_stn__"):
        raise SystemExit(f"{KEY}: {tn} is not a street")
    kd, src = Path(kd), Path(value) / f"{tn}.tsv"
    if not src.is_file():
        raise SystemExit(f"{KEY}: no list {src}; a street without cells needs a list with comments only")
    rows = read(src, ports((kd / "rtl" / f"{module}.sv").read_text()))
    hook = kd / HOOK
    if not hook.is_file() or LINE in hook.read_text():
        raise SystemExit(f"{KEY}: {HOOK} is missing or already carries the step")
    shutil.copyfile(src, kd / TABLE)
    shutil.copyfile(Path(tool_dir or Path(__file__).resolve().parent) / SCRIPT, kd / SCRIPT)
    sha = {f: hashlib.sha256((kd / f).read_bytes()).hexdigest() for f in (TABLE, SCRIPT)}
    rec = {"option": KEY, "type": tn, "ports": len(rows), "cells": sum(len(c.split("+")) for _, c in rows), "sha256": sha}
    (kd / RECORD).write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
    with hook.open("a") as f:
        f.write(LINE)
    with (kd / "config.mk").open("a") as f:
        f.write(f"export {KEY} = {rec['ports']}:{rec['cells']}\n")
    return rec
