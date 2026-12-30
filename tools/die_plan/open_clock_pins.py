"""OPEN-CLOCK-PIN gate (die independent).

A hard-core view may have several clock pins (kv3_head_eighth: g_front/g_t_<t>_u_l8/u_stin/u_stk, u_kt).  The die model
connected one of them per instance; synthesis left the others open, STA does not time an open clock pin and nothing
failed (kv3_hgi 434fbb43a9aa: 90 of 110 macro clock pins open).

complete()  : by construction, an unconnected clock pin takes the net of the instance's connected clock pins (only when
              they all name one net; otherwise it stays open and the gate fails).
check_rtl() : every clock input of every instanced view is connected by name to a non-empty expression.

CLI: open_clock_pins.py --plan PLAN.json --base TREE RTL.sv...   (exit 2 on an open pin)
"""
import argparse
import json
import re
import sys
from pathlib import Path

CLOCK_NAME = re.compile(r"^(?:.*_)?[rwh]?(?:clk|ck)$")


def lef_clock_inputs(text):
    """base names (bus index dropped) of the INPUT pins that are USE CLOCK or named like a clock."""
    out = set()
    for m in re.finditer(r"^\s*PIN\s+(\S+)\s*$(.*?)^\s*END\s+\1\s*$", text, re.M | re.S):
        body = m.group(2)
        if not re.search(r"\bDIRECTION\s+INPUT\b", body):
            continue
        base = re.sub(r"\\?\[\d+\\?\]$", "", m.group(1))
        if CLOCK_NAME.match(base) or re.search(r"\bUSE\s+CLOCK\b", body):
            out.add(base)
    return out


def view_clock_pins(plan, base):
    """-> ({module: clock pins}, {module: unreadable view path}) over the hard_cores rows that bind a LEF."""
    pins, missing = {}, {}
    types = plan.get("partition_types") or {}
    for t in list(types.values()) if isinstance(types, dict) else types:
        for hc in (t.get("hard_cores") or []) if isinstance(t, dict) else []:
            if not isinstance(hc, dict) or not hc.get("lef") or not hc.get("module"):
                continue
            lef = Path(str(hc["lef"]))
            lef = lef if lef.is_absolute() else Path(base) / lef
            if lef.is_file():
                pins.setdefault(hc["module"], set()).update(lef_clock_inputs(lef.read_text()))
            else:
                missing[hc["module"]] = str(lef)
    for mod in pins:
        missing.pop(mod, None)
    return pins, missing


def complete(conns, pins):
    """conns [(port, expression)] of one instance -> the same list plus the clock pins it lacked."""
    have = {p: e for p, e in conns}
    nets = {str(have[p]).strip() for p in pins if str(have.get(p, "")).strip()}
    if len(nets) != 1:
        return conns
    net = nets.pop()
    open_ = {p for p in pins if not str(have.get(p, "")).strip()}
    return [(p, e) for p, e in conns if p not in open_] + [(p, net) for p in sorted(open_)]


def _close(text, i):
    """index just past the parenthesis that closes the one opened before text[i]."""
    depth = 1
    while depth and i < len(text):
        depth += {"(": 1, ")": -1}.get(text[i], 0)
        i += 1
    return i


def check_rtl(text, pins, missing=None):
    """-> error strings, one per instance with an open clock pin (or an unreadable view)."""
    text = re.sub(r"//[^\n]*|/\*.*?\*/", "", text, flags=re.S)
    errors = []
    mods = sorted(set(pins) | set(missing or {}))
    if not mods:
        return errors
    head = re.compile(r"(?<![\w.$])(" + "|".join(map(re.escape, mods)) + r")(?![\w$])(?=\s*#|\s+[\\A-Za-z_])")
    for m in head.finditer(text):
        mod, i = m.group(1), m.end()
        if re.search(r"\bmodule\s+$", text[:m.start()][-20:]):
            continue
        p = re.compile(r"\s*#\s*\(").match(text, i)
        if p:
            i = _close(text, p.end())
        n = re.compile(r"\s*(\\\S+|[A-Za-z_][\w$]*)\s*\(").match(text, i)
        if not n:
            continue
        inst, body = n.group(1), text[n.end():_close(text, n.end()) - 1]
        if missing and mod in missing:
            errors.append(f"OPEN_CLOCK_PIN {mod} {inst}: view unreadable, clock pins unknown: {missing[mod]}")
            continue
        have = set()
        for c in re.finditer(r"\.\s*(\\\S+|[A-Za-z_][\w$]*)\s*\(", body):
            expr = body[c.end():_close(body, c.end()) - 1]
            if expr.strip():
                have.add(c.group(1))
        open_ = sorted(pins[mod] - have)
        if open_:
            errors.append(f"OPEN_CLOCK_PIN {mod} {inst}: {len(open_)} of {len(pins[mod])} clock pin(s) open: "
                          + ", ".join(open_[:6]) + (" ..." if len(open_) > 6 else ""))
    return errors


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("rtl", nargs="+")
    a = ap.parse_args(argv)
    pins, missing = view_clock_pins(json.loads(Path(a.plan).read_text()), a.base)
    errors = [f"{f}: {e}" for f in a.rtl for e in check_rtl(Path(f).read_text(), pins, missing)]
    for e in errors:
        print(e)
    print(f"open_clock_pins: {len(errors)} error(s), {len(pins)} view(s)")
    return 2 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
