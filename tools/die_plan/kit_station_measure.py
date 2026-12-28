#!/usr/bin/env python3
"""QC-KIT-MEASURE: count the register stages a hardened kit really holds between each block port bit and the logic
behind it, on the kit's SYNTHESIZED netlist (1_synth_odb.v, flat, gate level).

From an output port bit the walk goes back through assigns, buffers and inverters and through flip-flops whose instance
is a station (u_bout / u_bin / u_ist / u_lpad / u_lob / u_ft / u_fx / u_pd), one stage per flip-flop, and stops at the first
other driver: a macro pin, a logic gate, a flip-flop of the block's own logic, a constant or an input port.  The stop is
reported, so the die check can require it to be the instance it expects.  Nothing is taken from names alone: a station
that is not connected in series, not synthesized (disabled code, unused module) or on another bit is not counted.

usage: kit_station_measure.py NETLIST.v [--lef MACRO.lef ...] -o OUT.json
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

STATION = re.compile(r"u_(bout|bin|ist|lpad|lob|ft|fx|pd\d*)_\w+")
WIRE_CELL = re.compile(r"(INV|BUF|HB\d|CKINVDC|CKBUF|DLY)\w*_ASAP7\w*")
FLOP = re.compile(r"(DFF|SDF)\w*_ASAP7\w*")
STD = re.compile(r"\w+_ASAP7\w*")
STD_OUT = ("Y", "Q", "QN", "CON", "SN", "GCLK", "H", "L")
ID = r"(?:\\\S+|[A-Za-z_][\w$]*)"
TOK = re.compile(rf"\s*(\d+'[bhd][0-9a-fxz_]+|{ID}|\[\s*-?\d+\s*(?::\s*-?\d+\s*)?\]|[{{}},])", re.I)


class Netlist:
    def __init__(self, text, pins=None, top=None):
        """pins: {macro: {pin base name: 'INPUT'|'OUTPUT'}} from LEF; top: the block's module -- only its body is read
        (a module of the file that the top does not hold adds nothing)"""
        self.pins = pins or {}
        self.range = {}                  # name -> (msb, lsb)
        self.inputs, self.outputs = [], []
        self.drv = {}                    # bit -> ('assign', bit) | ('cell', inst, pin)
        self.cells = {}                  # inst -> (type, {pin: [bits]})
        self.multi = set()
        self._loads = None
        text = re.sub(r"\(\*.*?\*\)|/\*.*?\*/|//[^\n]*", " ", text, flags=re.S)
        mods = {m[1].lstrip("\\"): m[0] for m in re.finditer(rf"\bmodule\s+({ID})\s*(?:\(.*?\))?\s*;.*?\bendmodule\b",
                                                             text, re.S)}
        if top is None and len(mods) == 1:
            top = next(iter(mods))
        if top not in mods:
            raise ValueError(f"kit_station_measure: netlist holds no module {top} (holds {sorted(mods)[:4]})")
        self.top = top
        body = mods[top]
        body = body[body.index(";") + 1:body.rindex("endmodule")]
        stmts = body.split(";")
        for s in stmts:                  # declarations first: widths are needed to expand expressions
            m = re.match(rf"\s*(input|output|inout|wire)\s+(?:\[(\d+):(\d+)\]\s*)?({ID})\s*$", s)
            if m:
                n = m[4].lstrip("\\")
                if m[2] is not None:
                    self.range[n] = (int(m[2]), int(m[3]))
                if m[1] == "input":
                    self.inputs.append(n)
                if m[1] == "output":
                    self.outputs.append(n)
        for s in stmts:
            s = s.strip()
            if not s or re.match(r"(input|output|inout|wire)\b", s):
                continue
            if s.startswith("assign"):
                lhs, rhs = s[6:].split("=", 1)
                for a, b in zip(self.bits(lhs), self.bits(rhs)):
                    self._drive(a, ("assign", b))
                continue
            m = re.match(rf"({ID})\s+({ID})\s*\((.*)\)\s*$", s, re.S)
            if not m:
                raise ValueError("kit_station_measure: unread statement: " + s[:80])
            typ, inst = m[1].lstrip("\\"), m[2].lstrip("\\")
            conn = {}
            for pm in re.finditer(rf"\.\s*({ID})\s*\(((?:[^()]|\([^()]*\))*)\)", m[3]):
                conn[pm[1].lstrip("\\")] = self.bits(pm[2])
            self.cells[inst] = (typ, conn)
            for pin, bits in conn.items():
                if self._is_out(typ, pin):
                    for i, b in enumerate(bits):
                        self._drive(b, ("cell", inst, pin, i, len(bits)))

    def _is_out(self, typ, pin):
        if STD.fullmatch(typ):
            return pin in STD_OUT
        d = self.pins.get(typ)
        if d is None:
            raise ValueError(f"kit_station_measure: no pin directions for macro {typ} (give its LEF)")
        return d.get(pin) == "OUTPUT"

    def _drive(self, bit, how):
        if bit in self.drv and self.drv[bit] != how:
            self.multi.add(bit)
        self.drv[bit] = how

    def bits(self, expr):
        """expression -> list of bits, LSB first"""
        toks, pos = [], 0
        expr = expr.strip()
        while pos < len(expr):
            m = TOK.match(expr, pos)
            if not m:
                raise ValueError("kit_station_measure: unread expression: " + expr[:80])
            toks.append(m[1])
            pos = m.end()
        out, i = self._term(toks, 0)
        if i != len(toks):
            raise ValueError("kit_station_measure: unread expression: " + expr[:80])
        return out

    def _term(self, toks, i):
        if i >= len(toks):
            return [], i
        t = toks[i]
        if t == "{":
            parts, i = [], i + 1
            while toks[i] != "}":
                p, i = self._term(toks, i)
                parts.append(p)
                if toks[i] == ",":
                    i += 1
            return [b for p in reversed(parts) for b in p], i + 1
        m = re.fullmatch(r"(\d+)'([bhd])([0-9a-fxz_]+)", t, re.I)
        if m:
            w, base, v = int(m[1]), m[2].lower(), m[3].replace("_", "").lower()
            if set(v) & set("xz"):
                return ["const:x"] * w, i + 1
            n = int(v, {"b": 2, "h": 16, "d": 10}[base])
            return [f"const:{(n >> k) & 1}" for k in range(w)], i + 1
        name = t.lstrip("\\")
        if i + 1 < len(toks) and toks[i + 1].startswith("["):
            sel = toks[i + 1][1:-1].split(":")
            hi, lo = int(sel[0]), int(sel[-1])
            return [f"{name}[{k}]" for k in range(lo, hi + 1)], i + 2
        if name in self.range:
            hi, lo = self.range[name]
            return [f"{name}[{k}]" for k in range(lo, hi + 1)], i + 1
        return [name], i + 1

    # -------------------------------------------------------------------------------------------- the walk
    def walk(self, bit, limit=4096):
        """-> (stages, stop) from a net bit back through station registers.  stop = ['macro', inst, pin, bit] |
        ['flop', inst] | ['gate', inst] | ['port', bit] | ['const', v] | ['undriven'] | ['multi'] | ['loop']"""
        stages, stations, seen = 0, [], set()
        while len(seen) < limit:
            if bit.startswith("const:"):
                return stages, ["const", bit[6:]]
            if bit in seen:
                return stages, ["loop"]
            seen.add(bit)
            if bit in self.multi:
                return stages, ["multi"]
            d = self.drv.get(bit)
            if d is None:
                base = bit.split("[")[0]
                return stages, (["port", bit] if base in self.inputs else ["undriven"])
            if d[0] == "assign":
                bit = d[1]
                continue
            _, inst, pin, i, width = d
            typ, conn = self.cells[inst]
            if WIRE_CELL.fullmatch(typ):
                bit = conn["A"][0]
                continue
            if FLOP.fullmatch(typ):
                if not is_station(inst):
                    return stages, ["flop", inst]
                stages += 1
                bit = conn["D"][0]
                continue
            if STD.fullmatch(typ):
                return stages, ["gate", inst]
            return stages, ["macro", inst, pin, i]
        return stages, ["loop"]

    def walk_in(self, bit, limit=4096):
        """forward from an input port bit -> [[stages, stop], ...], one per place the bit ends up (all branches):
        ['macro', inst, pin, bit] | ['flop', inst] | ['gate', inst] | ['port', bit]; None past `limit` nets"""
        if self._loads is None:
            self._loads = {}
            for b, d in self.drv.items():
                if d[0] == "assign":
                    self._loads.setdefault(d[1], []).append(("assign", b))
            for inst, (typ, conn) in self.cells.items():
                for pin, bits in conn.items():
                    if not self._is_out(typ, pin):
                        for i, b in enumerate(bits):
                            self._loads.setdefault(b, []).append(("cell", inst, pin, i))
        ends, todo, seen = [], [(bit, 0)], set()
        while todo:
            b, n = todo.pop()
            if (b, n) in seen:
                continue
            seen.add((b, n))
            if len(seen) > limit:
                return None
            if b.split("[")[0] in self.outputs:
                ends.append([n, ["port", b]])
            for d in self._loads.get(b, ()):
                if d[0] == "assign":
                    todo.append((d[1], n))
                    continue
                _, inst, pin, i = d
                typ, conn = self.cells[inst]
                if WIRE_CELL.fullmatch(typ):
                    todo.extend((o, n) for p, bits in conn.items() if self._is_out(typ, p) for o in bits)
                elif FLOP.fullmatch(typ):
                    if pin != "D":
                        ends.append([n, ["gate", inst]])
                    elif not is_station(inst):
                        ends.append([n, ["flop", inst]])
                    else:
                        todo.extend((o, n + 1) for p, bits in conn.items() if p in ("Q", "QN") for o in bits)
                elif STD.fullmatch(typ):
                    ends.append([n, ["gate", inst]])
                else:
                    ends.append([n, ["macro", inst, pin, i]])
        return sorted(ends, key=repr)

    def port_bits(self, name):
        if name in self.range:
            hi, lo = self.range[name]
            return [f"{name}[{k}]" for k in range(lo, hi + 1)]
        return [name]


def is_station(inst):
    """the instance holding a flip-flop: the last hierarchy component before the register name of a flat name
    'a.b.u_ist_x_0/q[3]$_DFF_P_'"""
    parts = inst.split("/")[0].split(".")
    if len(parts) > 1 and "$" in parts[-1]:          # 'u_x.u_lob_y.q$_DFF_P_': the register, not an instance
        parts.pop()
    return bool(STATION.fullmatch(parts[-1]))


def lef_pins(paths):
    out = {}
    for p in paths:
        macro = pin = None
        for line in Path(p).read_text(errors="replace").splitlines():
            t = line.split()
            if not t:
                continue
            if t[0] == "MACRO":
                macro = t[1]
                out[macro] = {}
            elif t[0] == "PIN" and macro:
                pin = t[1].split("[")[0]
            elif t[0] == "DIRECTION" and macro and pin:
                out[macro][pin] = t[1].rstrip(";")
    return out


def measure_inputs(netlist):
    """-> {input port: [walk_in() per bit, LSB first]}"""
    return {p: [netlist.walk_in(b) for b in netlist.port_bits(p)] for p in netlist.inputs}


STRAP_PAD = re.compile(r"(?:u_bound\.)?u_r8b_strap_r8pad_(\w+)")    # one count-strap landing pad at the block's level


def _cell_value(typ, pin):
    """value of output `pin` of a standard cell from pin values pin(name); None when the function is not known here"""
    kind = typ.split("_ASAP7")[0]
    if re.fullmatch(r"(INV|CKINVDC)x\w+", kind):
        return 1 - pin("A")
    if re.fullmatch(r"(BUF|HB\d|CKBUF|DLY)\w*", kind):
        return pin("A")
    m = re.fullmatch(r"(AND|NAND|OR|NOR|XOR|XNOR)([2-5])x\w+", kind)
    if m:
        v = [pin(c) for c in "ABCDE"[:int(m[2])]]
        r = sum(v) % 2 if m[1] in ("XOR", "XNOR") else (min(v) if "AND" in m[1] else max(v))
        return 1 - r if m[1] in ("NAND", "NOR", "XNOR") else r
    m = re.fullmatch(r"(AO|OA|AOI|OAI)([1-5]{2,3})x\w+", kind)
    if m:
        inner, outer = (min, max) if m[1].startswith("AO") else (max, min)
        r = outer(inner(pin(f"{g}{i + 1}" if w != "1" else g) for i in range(int(w))) for g, w in zip("ABC", m[2]))
        return 1 - r if m[1].endswith("I") else r
    return None


def strap_data_bit(netlist, bit, pad, limit=4096):
    """the one block input bit that the strap pad `pad` hands to net `bit` at EVERY strap setting, else None.
    The whole backward cone is followed (every gate input, flop D only, never a clock).  Only buffers, stations, the pad's
    own flops and gates of that one pad may be passed; its ends must be constants, bits of the pad's own select strap and
    exactly one other input port bit.  The cone is then evaluated with flops transparent for every setting of the strap
    bits and both data values: the output must equal the data every time, so a leg tied, strapped or inverted is refused; every
    bit of the select port must be in the cone, so a tied select is refused.  A cell of unknown function gives None."""
    m = STRAP_PAD.fullmatch(pad)
    if not m:
        return None
    select = "strap_r8pad_" + m[1]
    data, straps, order, state, todo = set(), set(), [], {}, [(bit, None)]
    while todo:
        b, how = todo.pop()
        if how is not None:                      # all inputs of b are done
            state[b] = 2
            order.append((b, how))
            continue
        if b.startswith("const:") or state.get(b) == 2:
            continue
        if state.get(b) == 1 or len(state) >= limit or b in netlist.multi:
            return None                          # a loop, too big, or doubly driven
        state[b] = 1
        d = netlist.drv.get(b)
        if d is None:
            base = b.split("[")[0]
            if base not in netlist.inputs:
                return None
            (straps if base == select else data).add(b)
            state[b] = 2
            continue
        if d[0] == "assign":
            how, deps = ("assign", d[1]), [d[1]]
        else:
            _, inst, out, _, _ = d
            typ, conn = netlist.cells[inst]
            ins = {p: v for p, v in conn.items() if not netlist._is_out(typ, p)}
            if FLOP.fullmatch(typ):
                own = inst.startswith((pad + "/", pad + ".", pad + "_f.", pad + "_f/"))
                if not (own or is_station(inst)) or set(ins) != {"CLK", "D"} or out not in ("Q", "QN"):
                    return None
                how, deps = ("flop", out, ins["D"][0]), [ins["D"][0]]
            elif WIRE_CELL.fullmatch(typ) or (STD.fullmatch(typ) and inst.split("/")[0] == pad):
                how = ("cell", typ, {p: v[0] for p, v in ins.items()})
                deps = list(how[2].values())
            else:
                return None
        todo.append((b, how))
        todo += [(x, None) for x in deps]
    if len(data) != 1 or not straps or straps != set(netlist.port_bits(select)) or len(straps) > 8:
        return None                          # every select bit steers the mux: none tied off or left out
    src, straps = next(iter(data)), sorted(straps)
    for setting in range(1 << len(straps)):
        for dv in (0, 1):
            val = {s: (setting >> i) & 1 for i, s in enumerate(straps)}
            val[src] = dv
            get = lambda x: int(x[6:]) if x.startswith("const:") else val[x]
            for b, how in order:
                if how[0] == "assign":
                    val[b] = get(how[1])
                elif how[0] == "flop":
                    val[b] = 1 - get(how[2]) if how[1] == "QN" else get(how[2])
                else:
                    try:
                        val[b] = _cell_value(how[1], lambda p: get(how[2][p]))
                    except KeyError:             # a pin the function needs is not connected
                        return None
                    if val[b] is None:
                        return None
            if get(bit) != dv:
                return None
    return src


def measure(netlist):
    """-> {output port: [[stages, stop] per bit, LSB first]}.  A walk that ends on a strap pad gate that passes one block
    input bit at every strap setting gets that bit as the stop's third item (["gate", inst, bit]); the stages stay the stations
    in front of the pad."""
    out = {}
    for p in netlist.outputs:
        out[p] = []
        for b in netlist.port_bits(p):
            stages, stop = netlist.walk(b)
            if stop[0] == "gate":
                src = strap_data_bit(netlist, b, stop[1].split("/")[0])
                if src is not None:
                    stop = stop + [src]
            out[p].append([stages, stop])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("netlist")
    ap.add_argument("--lef", nargs="*", default=[])
    ap.add_argument("--top")
    ap.add_argument("-o", "--out", required=True)
    a = ap.parse_args(argv)
    data = Path(a.netlist).read_bytes()
    n = Netlist(data.decode(errors="replace"), lef_pins(a.lef), a.top)
    res = dict(schema="opentallas.die_plan.kit_station_measure.v1", netlist=str(Path(a.netlist).resolve()),
               netlist_sha256=hashlib.sha256(data).hexdigest(),
               lef_sha256={str(p): hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in a.lef},
               outputs=measure(n), inputs=measure_inputs(n))
    Path(a.out).write_text(json.dumps(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
