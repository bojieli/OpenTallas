"""bridge_cts.py -- opt-in OT_GEN_BRIDGE_CTS=1 (generation environment): three extra clock-tree steps for the five S81 phy_bridge kits.

Installed: POST_CTS_TCL names bridge_cts_post.tcl, which runs short_branch, the kit's unchanged cts_post.tcl, rrl_pad and port_hold in this order.
The kit records the option and the sha256 of each script in bridge_cts.json.  Unset = nothing is written, the kit is byte-identical.
Every other type and every other value stops the generation: the steps are measured on phy_bridge__eng only (SVC-LO-C 12-25)."""
import hashlib
import json
import re
import shutil
from pathlib import Path

KEY = "OT_GEN_BRIDGE_CTS"
TYPES = ("phy_bridge__2", "phy_bridge__4", "phy_bridge__6", "phy_bridge__8_12", "phy_bridge__eng")
WRAPPER = "bridge_cts_post.tcl"
SCRIPTS = (WRAPPER, "bridge_cts_short_branch.tcl", "bridge_cts_rrl_pad.tcl", "bridge_cts_port_hold.tcl")
RECORD = "bridge_cts.json"
BASE = "/work/cts_post.tcl"


def install(kd, tn, value, tool_dir=None):
    """value = the raw setting of OT_GEN_BRIDGE_CTS (None = unset).  Call after config.mk and cts_post.tcl are in the kit.  -> the record or None"""
    if value is None:
        return None
    if value != "1":
        raise SystemExit(f"{KEY}={value!r}: only 1 is allowed (leave it unset for off)")
    if tn not in TYPES:
        raise SystemExit(f"{KEY}=1: {tn} is not one of {', '.join(TYPES)}")
    kd, src = Path(kd), Path(tool_dir or Path(__file__).resolve().parent)
    cfg = kd / "config.mk"
    last = None
    for ln in cfg.read_text().splitlines():
        m = re.match(r"^(?:override\s+)?export\s+POST_CTS_TCL\s*:?=\s*(\S+)\s*$", ln)
        if m:
            last = m.group(1)
    if last != BASE:                      # another chain owns the hook: the wrapper would drop it
        raise SystemExit(f"{KEY}=1: the kit's POST_CTS_TCL is {last}, expected {BASE}")
    if not (kd / "cts_post.tcl").is_file():
        raise SystemExit(f"{KEY}=1: cts_post.tcl is not in the kit")
    sha = {}
    for f in SCRIPTS:
        shutil.copyfile(src / f, kd / f)
        sha[f] = hashlib.sha256((kd / f).read_bytes()).hexdigest()
    rec = {"option": KEY, "value": "1", "type": tn, "scripts_sha256": sha}
    (kd / RECORD).write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
    with cfg.open("a") as f:
        f.write(f"override export POST_CTS_TCL = /work/{WRAPPER}\nexport {KEY} = 1\n")
    return rec
