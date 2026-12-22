"""DIE tap terminals: put the instance's own clock terminal on its die clock-tree tap net (HEAD/QC/KV/S81 share this).

The die clock tree ends in output ports  t_<instance>__<pin>  of module ctree (pin = clk or clk_tN).  Before this module the port was only a
placed die pin (M9/M8 stub at the tap xy); the instance terminal of the same name sat on no net, so nothing routed to it and no net check saw it
(HEAD 12-22: 14171 of 14171 instance clock terminals on no net).  connect() adds `.<pin>(t_<instance>__<pin>)` to the instance line of the die
route netlist.  A tap whose instance or terminal does not exist is an ERROR (never skipped): the report lists it and raise MissingTerminal."""
import re

TAP = re.compile(r"^t_(.+)__(clk(?:_t\d+)?)$")
INST = re.compile(r"^(\s*)(\w+)\s+(\\?\S+)\s*\((.*)\);\s*$")


class MissingTerminal(ValueError):
    pass


def tap_ports(ports):
    """[(port, instance, pin)] of the tap ports among `ports`"""
    out = []
    for p in ports:
        m = TAP.match(p)
        if m:
            out.append((p, m.group(1), m.group(2)))
    return out


def connect(rbody, ports, view_pins=None, allow_missing=False):
    """rbody: instance part of the die route netlist (text).  ports: ctree port names.  view_pins: {module: set(pin)} (None: no pin check here).
    -> (new rbody, report dict).  Raises MissingTerminal unless allow_missing."""
    taps = tap_ports(ports)
    by_inst = {}
    for p, i, pin in taps:
        by_inst.setdefault(i, []).append((pin, p))
    lines = rbody.split("\n")
    seen, miss, dup = set(), [], []
    for k, line in enumerate(lines):
        m = INST.match(line)
        if not m or m.group(3) not in by_inst:
            continue
        mod, inst, body = m.group(2), m.group(3), m.group(4)
        have = set(re.findall(r"\.(\w+)\s*\(", body))
        add = []
        for pin, port in by_inst[inst]:
            if pin in have:
                dup.append((inst, pin)); continue
            if view_pins is not None and pin not in view_pins.get(mod, ()):
                miss.append((inst, pin, "view has no such pin")); continue
            add.append(f".{pin}({port})")
        seen.add(inst)
        if add:
            lines[k] = f"{m.group(1)}{mod} {inst} ({body}, {', '.join(add)});" if body.strip() else f"{m.group(1)}{mod} {inst} ({', '.join(add)});"
    for inst, tl in by_inst.items():
        if inst not in seen:
            miss += [(inst, pin, "no such instance in the die netlist") for pin, _ in tl]
    rep = dict(taps=len(taps), connected=len(taps) - len(miss) - len(dup), missing=miss[:50], n_missing=len(miss), already_connected=dup[:50], n_already=len(dup))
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
