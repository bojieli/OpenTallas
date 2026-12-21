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
VAR = re.compile(r"^\s*(?:override\s+)?export\s+(DETAIL_PLACEMENT_ARGS|PRE_CTS_TCL)\s*=\s*(.*?)\s*$")


def install(kd):
    if os.environ.get("OT_CTS_ROW_SEED") != "1":
        return False
    kd = Path(kd)
    cfg = kd / "config.mk"
    text = cfg.read_text()
    matches = [m for line in text.splitlines() if (m := VAR.match(line))]
    args = [m[2] for m in matches if m[1] == "DETAIL_PLACEMENT_ARGS"]
    if not args or "-use_diamond_legalizer" not in args[-1].split():
        return False
    chain = [m[2] for m in matches if m[1] == "PRE_CTS_TCL"]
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
