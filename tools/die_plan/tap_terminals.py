"""DIE tap terminals: put the instance's own clock terminal on its die clock-tree tap net (HEAD/QC/KV/S81 share this).

The die clock tree ends in output ports  t_<instance>__<pin>  of module ctree (pin = clk or clk_tN).  Before this module the port was only a
placed die pin (M9/M8 stub at the tap xy); the instance terminal of the same name sat on no net, so nothing routed to it and no net check saw it
(HEAD 12-22: 14171 of 14171 instance clock terminals on no net).  connect() adds `.<pin>(t_<instance>__<pin>)` to the instance line of the die
route netlist.  A tap whose instance or terminal does not exist is an ERROR (never skipped): the report lists it and raise MissingTerminal."""
import re

TAP = re.compile(r"^t_(.+)__([A-Za-z]\w*)$")      # EVERY t_<instance>__<pin>: clk, clk_t<k>, clk_c<k>, fclk_in_*, ...; split at the last "__"
INST = re.compile(r"^(\s*)(\w+)\s+(\\?\S+)\s*\((.*)\);\s*$")


class MissingTerminal(ValueError):
    pass


class WrongNet(ValueError):
    pass


class UnmatchedTap(ValueError):
    pass


def tap_ports(ports):
    """[(port, instance, pin)] of the tap ports among `ports`"""
    out = []
    for p in ports:
        m = TAP.match(p)
        if m:
            out.append((p, m.group(1), m.group(2)))
    return out


def connect(rbody, ports, view_pins=None, allow_missing=False, waive=()):
    """rbody: instance part of the die route netlist (text).  ports: ctree port names.  view_pins: {module: set(pin)} (None: no pin check here).
    -> (new rbody, report dict).  Raises MissingTerminal unless allow_missing."""
    taps = tap_ports(ports)
    by_inst = {}
    for p, i, pin in taps:
        by_inst.setdefault(i, []).append((pin, p))
    lines = rbody.split("\n")
    seen, miss, dup, wrong = set(), [], [], []
    for k, line in enumerate(lines):
        m = INST.match(line)
        if not m or m.group(3) not in by_inst:
            continue
        mod, inst, body = m.group(2), m.group(3), m.group(4)
        have = set(re.findall(r"\.(\w+)\s*\(", body))
        add = []
        for pin, port in by_inst[inst]:
            if pin in have:
                cur = re.search(rf"\.{pin}\s*\(\s*([^)\s]*)\s*\)", body).group(1)
                (dup if cur == port else wrong).append((inst, pin, cur))      # already on the RIGHT net: fine; on another net: error
                continue
            if view_pins is not None and pin not in view_pins.get(mod, ()):
                miss.append((inst, pin, "view has no such pin")); continue
            add.append(f".{pin}({port})")
        seen.add(inst)
        if add:
            lines[k] = f"{m.group(1)}{mod} {inst} ({body}, {', '.join(add)});" if body.strip() else f"{m.group(1)}{mod} {inst} ({', '.join(add)});"
    by_net = []
    for inst, tl in by_inst.items():
        if inst not in seen:
            for pin, port in tl:
                # no instance of that NAME: the tap is still joined when an instance terminal of the same pin name is ALREADY on the tap net (real START cells
                # u_st_<id> carry .clk(t_st_<id>__clk) from the provider text; the tap name says st_<id>).  The connection is checked in the netlist text,
                # not inferred from a name mapping; a tap whose net is on no such terminal is still missing.
                if re.search(rf"\.{re.escape(pin)}\s*\(\s*{re.escape(port)}\s*\)", rbody):
                    dup.append((inst, pin, port))
                    by_net.append((inst, pin, port))
                else:
                    miss.append((inst, pin, "no such instance in the die netlist"))
    odd = [p for p in ports if p.startswith('t_') and not TAP.match(p) and p not in set(waive)]
    if odd:
        raise UnmatchedTap(f"{len(odd)} t_ ports are not t_<instance>__<pin> and not waived by name, e.g. {odd[:5]}")
    rep = dict(t_ports=sum(1 for p in ports if p.startswith('t_')), waived=sorted(set(waive) & set(ports)), taps=len(taps), connected=len(taps) - len(miss) - len(wrong), missing=miss[:50], n_missing=len(miss), already_connected=dup[:50], n_already=len(dup), joined_by_net=by_net[:50], n_joined_by_net=len(by_net))
    if wrong:
        raise WrongNet(f"{len(wrong)} instance terminals are already on ANOTHER net than their die tap, e.g. {wrong[:3]}")
    if miss and not allow_missing:
        raise MissingTerminal(f"{len(miss)} die taps have no instance terminal to connect, e.g. {miss[:3]}")
    return "\n".join(lines), rep


def lef_pins(path):
    """pin names of a LEF macro: read until the first OBS (pins come first), one pass"""
    out = set()
    with open(path, errors="replace") as f:
        for line in f:
            s = line.strip()
            if s == "OBS":
                break
            if s.startswith("PIN "):
                out.add(s.split()[1])
    return out


def apply(kit, rbody, cports, out_dir, env=None):
    """THE shared join of every die combo (mk_combo_kv.py, dieclock_route_step.combo(): HEAD, QC gates, KV, S81).  TAP_TERMINALS=connect (default) |
    stub (the old floating die pin only).  View pins are read from KIT/abstracts/<module>.lef when present.  -> new rbody; writes OUT/tap_connect.json."""
    import json, os
    from pathlib import Path
    env = os.environ if env is None else env
    mode = env.get("TAP_TERMINALS", "connect")
    if mode not in ("connect", "stub"):
        raise SystemExit(f"TAP_TERMINALS={mode!r}: connect | stub")
    if mode == "stub":
        return rbody
    mods = set(re.findall(r"^\s*(\w+)\s+\\?\S+\s*\(", rbody, re.M))
    vp = {}
    for m in mods:
        f = Path(kit) / "abstracts" / (m + ".lef")
        if f.exists():
            vp[m] = lef_pins(str(f))
    waive = [w for w in env.get("TAP_WAIVE", "").split(",") if w]
    new, rep = connect(rbody, cports, view_pins=vp or None, allow_missing=env.get("TAP_ALLOW_MISSING") == "1", waive=waive)
    # modules that carry a tap but have no abstracts/<module>.lef: the pin existence is NOT checked there (counted, TAP_VIEW_STRICT=1 = error)
    tapped = {i for _, i, _ in tap_ports(cports)}
    nov = sorted({m for m, i in re.findall(r"^\s*(\w+)\s+\\?(\S+)\s*\(", rbody, re.M) if i in tapped and m not in vp})
    rep["modules_without_view"] = nov
    rep["n_modules_without_view"] = len(nov)
    if nov and env.get("TAP_VIEW_STRICT") == "1":
        raise MissingTerminal(f"{len(nov)} modules with taps have no abstracts/<module>.lef: {nov[:5]}")
    Path(out_dir, "tap_connect.json").write_text(json.dumps(rep, indent=1))
    print("TAP_CONNECT", json.dumps({k: v for k, v in rep.items() if not isinstance(v, list)}))
    return new


def keep_pins(pins, env=None):
    """TAP_STUBS=0 drops the place_pin stub of the tap ports (needs the port to leave the module first: GRT-0042 otherwise); default keeps"""
    import os
    env = os.environ if env is None else env
    if env.get("TAP_TERMINALS", "connect") == "connect" and env.get("TAP_STUBS", "1") == "0":
        return [l for l in pins if not TAP.match(l.split()[2])]
    return pins


def count_t_ports(ctree_v):
    """number of t_ ports of module ctree (the denominator of tapgate --expect-taps)"""
    t = open(ctree_v).read()
    m = re.search(r"module\s+ctree\s*\(([^)]*)\);", t, re.S)
    return sum(1 for p in m.group(1).split(",") if p.strip().startswith("t_"))


if __name__ == "__main__":
    import sys
    if len(sys.argv) == 3 and sys.argv[1] == "--count-t-ports":
        print(count_t_ports(sys.argv[2]))
    else:
        raise SystemExit("usage: tap_terminals.py --count-t-ports ctree.v")
