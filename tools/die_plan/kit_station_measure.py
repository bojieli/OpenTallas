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


STRAP_PAD = re.compile(r"(?:^|\.)u_r8b_strap_r8pad_\w+")          # a count-strap landing pad's own cells
STRAP_PORT = re.compile(r"strap_r8pad_\w+")                          # its select straps


def strap_data_bit(netlist, bit, limit=4096):
    """the one block input bit every data branch of a strap pad's mux comes from, else None.  The whole backward cone of
    `bit` is followed (every gate input, flop D only, never a clock).  Only the pad's own cells, stations and buffers may
    be passed; its ends must be constants, strap_r8pad_* input bits (the select) and exactly one other input port bit.
    A leg wired to any other bit, a second source, a macro, a logic cell outside the pad or an open net gives None."""
    data, seen, todo = set(), set(), [bit]
    while todo:
        b = todo.pop()
        if b.startswith("const:") or b in seen:
            continue
        seen.add(b)
        if len(seen) > limit or b in netlist.multi:
            return None
        d = netlist.drv.get(b)
        if d is None:
            base = b.split("[")[0]
            if base not in netlist.inputs:
                return None
            if not STRAP_PORT.fullmatch(base):
                data.add(b)
            continue
        if d[0] == "assign":
            todo.append(d[1])
            continue
        _, inst, pin, _, _ = d
        typ, conn = netlist.cells[inst]
        if WIRE_CELL.fullmatch(typ):
            todo.append(conn["A"][0])
        elif FLOP.fullmatch(typ) and (STRAP_PAD.search(inst.split("/")[0]) or is_station(inst)):
            todo.append(conn["D"][0])
        elif STD.fullmatch(typ) and not FLOP.fullmatch(typ) and STRAP_PAD.search(inst.split("/")[0]):
            todo += [x for p, bits in conn.items() if not netlist._is_out(typ, p) for x in bits]
        else:
            return None
    return data.pop() if len(data) == 1 else None


def measure(netlist):
    """-> {output port: [[stages, stop] per bit, LSB first]}.  A walk that ends on a strap pad gate whose whole cone comes
    from one block input bit gets that bit as the stop's third item (["gate", inst, bit]); the stages stay the stations
    in front of the pad."""
    out = {}
    for p in netlist.outputs:
        out[p] = []
        for b in netlist.port_bits(p):
            stages, stop = netlist.walk(b)
            if stop[0] == "gate" and STRAP_PAD.search(stop[1].split("/")[0]):
                src = strap_data_bit(netlist, b)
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
