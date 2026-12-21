"""Opt-in CTS starting locations for fresh diamond-legalizer kits.

OT_CTS_ROW_SEED=1 at generation embeds the same row allocator used by
OT_DPL_ROW_SEED. Existing cells are obstacles here. The sole eligible set is
newly inserted CLK buffers (TritonCTS clkbuf_* and delaybuf_* BUFx masters).
The original placement hook, legalization arguments and subsequent checks run.
"""
import base64
import os
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
HOOK = "cts_row_seed.tcl"
TARGET = re.compile(r"\b(DETAIL_PLACEMENT_ARGS|PRE_CTS_TCL)\b")
VAR = re.compile(r"\s*(override\s+)?export\s+(DETAIL_PLACEMENT_ARGS|PRE_CTS_TCL)\s*=\s*(.*)")


def _assignments(text):
    """Recognize the generated literal exports only. Never evaluate a kit Makefile."""
    out = {"DETAIL_PLACEMENT_ARGS": [], "PRE_CTS_TCL": []}
    overridden = set()
    continued = False
    depth = 0
    for raw in text.splitlines():
        line = raw.partition("#")[0].strip()
        if re.match(r"(?:ifeq|ifneq|ifdef|ifndef|define)\b", line):
            depth += 1
        if re.match(r"(?:endif|endef)\b", line):
            depth -= 1
        if TARGET.search(line):
            m = VAR.fullmatch(line)
            if not m or depth or continued or "\\" in line or "$" in line:
                raise ValueError(f"OT_CTS_ROW_SEED unsupported Make assignment: {raw}")
            override, key, value = m.groups()
            if override:
                overridden.add(key)
            elif key in overridden:
                raise ValueError(f"OT_CTS_ROW_SEED plain export after override for {key}")
            out[key].append(value)
        continued = raw.rstrip().endswith("\\")
    if continued or depth:
        raise ValueError("OT_CTS_ROW_SEED incomplete Make configuration")
    return out["DETAIL_PLACEMENT_ARGS"], out["PRE_CTS_TCL"]


def install(kd):
    if os.environ.get("OT_CTS_ROW_SEED") != "1":
        return False
    kd = Path(kd)
    cfg = kd / "config.mk"
    text = cfg.read_text()
    args, chain = _assignments(text)
    if not args or "-use_diamond_legalizer" not in args[-1].split():
        return False
    installed = bool(chain and chain[-1] == "/work/" + HOOK)
    if installed:
        chain.pop()
    body = b""
    if chain:
        if not re.fullmatch(r"/work/[A-Za-z0-9_.-]+\.tcl", chain[-1]) or chain[-1] == "/work/" + HOOK:
            raise ValueError("OT_CTS_ROW_SEED requires a literal kit-local PRE_CTS_TCL")
        if not (kd / Path(chain[-1]).name).is_file():
            raise ValueError("OT_CTS_ROW_SEED missing original PRE_CTS_TCL")
        body = f"source {chain[-1]}\n".encode()
    helper = (HERE / "dpl_row_seed.tcl").read_bytes()
    solver = base64.b64encode((HERE / "dpl_row_seed.py").read_bytes())
    body += (HERE / HOOK).read_bytes().replace(b"@ROWS@", helper.replace(b"@PYTHON@", solver))
    dest = kd / HOOK
    if installed:
        if not dest.is_file() or dest.read_bytes() != body:
            raise ValueError("OT_CTS_ROW_SEED requires a fresh kit")
        return True
    st = cfg.stat()
    with dest.open("xb") as f:
        f.write(body)
    cfg.unlink()  # the input might be hardlinked to a different kit
    cfg.write_text(text.rstrip("\n") + f"\noverride export PRE_CTS_TCL = /work/{HOOK}\n")
    for p in (cfg, dest):
        os.utime(p, (st.st_atime, st.st_mtime))
    return True
