"""rt_current: the 'follow rt/current' value of a die tools pin (SHARED-CODE 11-28, OWNER ruling "no pinned versions; one shared code base").

A die tools pin (kit_wave.json dies.<die>.tools_sha, a candidate marker / config tools_sha, gen_tools_pin) may be the word "current"
(also "rt/current"): it then means the rt snapshot rt/current points at NOW, resolved at the moment of use (a gate,
an apply, a launch).  A running kit keeps the snapshot its launch resolved (spec.json tools_rt / tools_sha), so following main never
moves a kit under its feet.  A 12-40 hex value is still honoured as given (report it as a pin; only the owner ruling's exceptions keep one).

  is_follow(v)            True for the follow words
  resolve(v, rt_root)     follow word -> the full sha of rt/current (from rt/<sha12>.manifest.json, else the 12-hex dir name);
                          anything else -> v unchanged ('' when v is empty)
  current_sha(rt_root)    the full sha of rt/current ('' when it cannot be read)"""
import json
import os
import re

RT_ROOT = os.environ.get("OT_RT_ROOT") or "/srv/opentallas-scratch2/claude/rt"
FOLLOW = ("current", "rt/current")
_HEX12 = re.compile(r"[0-9a-f]{12}")


def is_follow(v):
    return isinstance(v, str) and v.strip().lower() in FOLLOW


def current_sha(rt_root=None):
    root = rt_root or RT_ROOT
    try:
        name = os.path.basename(os.path.realpath(os.path.join(root, "current")))
    except OSError:
        return ""
    if not _HEX12.fullmatch(name):
        return ""
    try:
        with open(os.path.join(root, f"{name}.manifest.json"), encoding="utf-8") as f:
            sha = str(json.load(f).get("sha") or "")
        if sha.startswith(name):
            return sha
    except (OSError, ValueError, AttributeError):
        pass
    return name


def resolve(v, rt_root=None):
    if is_follow(v):
        return current_sha(rt_root)
    return "" if v is None else v
