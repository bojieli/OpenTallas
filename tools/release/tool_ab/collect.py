#!/usr/bin/env python3
"""collect.py KIT (tool_ab.py measure, on the kit host): parse KIT/tool_ab/* + the GRT log into one metrics JSON on stdout."""
import hashlib
import json
import re
import sys
from pathlib import Path

TT = re.compile(r"OT_TT_SETUP_REPAIR measure TT setup wns (-?[\d.]+) tns (-?[\d.]+)")
HOP = re.compile(r"OT_POSTPLACE_WORST .*?hop_um=([\d.]+)")
TOTAL = re.compile(r"^Total\s+\d+\s+\d+\s+[\d.]+%\s+\d+\s*/\s*\d+\s*/\s*(\d+)", re.M)


def text(p):
    try:
        return Path(p).read_text(errors="replace")
    except OSError:
        return ""


def stages_of(kit):
    o = Path(kit) / "tool_ab"
    out = {}
    for s, db in (("place", "3_place.odb"), ("cts", "4_cts.odb"), ("grt", "5_1_grt.odb")):
        if not list(Path(kit).glob(f"run/results/asap7/*/base/{db}")):
            continue
        m = {}
        t = text(o / f"{s}_tt.log")
        if TT.search(t):
            m["setup_wns_ps"], m["setup_tns_ps"] = (float(x) for x in TT.findall(t)[-1])
        if HOP.search(t):
            m["hop_um"] = float(HOP.findall(t)[-1])
        for c in ("tt", "ff"):
            try:
                g = json.loads(text(o / f"{s}_gate_{c}.json"))
            except ValueError:
                continue
            if c == "ff" and g.get("hold_wns_est_ps") is not None:
                m["hold_wns_ps"] = float(g["hold_wns_est_ps"])
        try:
            h = json.loads(text(o / f"{s}_hops.json"))
            m.update({k: h[k] for k in ("max_net_um", "nets_over_405um")})
        except (ValueError, KeyError):
            pass
        out[s] = m
    ov = []
    for p in sorted(Path(kit).glob("run/logs/asap7/*/base/5_1_grt*.log"), key=lambda p: p.stat().st_mtime):
        ov += TOTAL.findall(text(p))
    if ov:
        out.setdefault("grt", {})["overflow"] = float(ov[-1])
    return out


def kit_signature(kit):
    """sha of what a knob can change at generation: config.mk and the kit's tcl hooks, without paths of this arm"""
    h = hashlib.sha256()
    k = str(Path(kit))
    attempt = str(Path(kit).parent.parent)
    for p in sorted(Path(kit).glob("*.tcl")) + sorted(Path(kit).glob("*.sdc")) + [Path(kit) / "config.mk"]:
        if p.is_file():
            h.update(p.name.encode() + text(p).replace(k, "K").replace(attempt, "A").encode())
    return h.hexdigest()[:16]


def collect(kit):
    shas, refreshed = [], set()
    for ln in text(Path(kit) / "flow_refresh.jsonl").splitlines():
        try:
            r = json.loads(ln)
            shas.append(f"{r['stage']}:{r['sha'][:12]}")
            refreshed.update(str(x["file"]) for x in r.get("replaced") or [])
        except (ValueError, KeyError, TypeError):
            pass
    tools = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()[:12] for p in Path(kit).iterdir() if p.suffix in (".py", ".tcl", ".sh") and p.is_file()}
    return {"stages": stages_of(kit), "kit_sig": kit_signature(kit), "flow_shas": sorted(set(shas)), "refreshed": sorted(refreshed), "tool_files": tools}


if __name__ == "__main__":
    print(json.dumps(collect(sys.argv[1])))
