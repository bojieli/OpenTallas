"""One time per seam, for both sides (plan clock.seam_sum; TOOLFIX 12-25, COORD).

A seam holds in setup when the sender's latest arrival at the port is not later than what the receiver's constraints assume there:
period - output delay <= input delay.  Until now each side took its own share of the period (0.2 T on both sides of an ordinary bus, a cut of the receiver's
input delay that an ordinary-bus sender never followed), so both kits could pass and the seam fail.  With the key, both kits read ONE time from this table:

  both sides to be built   the shared time: ft_ps at an ft slot input, bus_ps at an ordinary bus
  finished sender          its built arrival is the new receiver's input delay
  finished receiver        its built need is the new sender's limit
  both finished            nothing is written; pairs() lists the seam

clock.seam_sum = {ft_ps, bus_ps, pin_lead_ps {TYPE: {tt, ff}}, lead_ff_per_tt, floor_ps (default 100), wire_ps_per_um (default 0.65), wire_ps {PORT ID: ps}, built: {TYPE: {"out": {PORT: {max, min}},
"in": {PORT: {max, min}}}}}.  The wire between two blocks that do not touch belongs to the sum: sender + wire + receiver = period.  Its length is the distance of the two
outlines; above one hop (cbc_rules.REACH_UM_PER_HOP) the seam needs its own value in wire_ps, else the generator stops.
A type named in "built" is finished.  Its times are ps at the port after the clock reaches the block's CLOCK PIN (field zero: "clock pin", refused without it):
the real clock inside a finished block is not the planned one, and a time against the planned virtual clock would hide that.  max belongs to TT, min to FF; each is
worst over bits and copies and holds the finished block's own tap window and its half of the clock uncertainty (from the slack).  The new block's own window is in its
own clock constraints.

The die tree delivers to every block at its own target: arrival at the clock pins = common register time minus the block's lead (COORD 12-25).  pin_lead_ps {TYPE:
{tt, ff}} is that lead; ff is what the tree delivers there when it is set for tt, not the inner delay at ff.  A block without an entry has its planned insertion as
lead (ff = lead_ff_per_tt x tt, the ratio of the die tree; the plan must name it).  For a block to be built that is the target; for a FINISHED one it is an assumption: named NOT CHECKED,
and a counting kit with such a neighbour stops (OT_BIND_TRIAL=1, a trial that never counts, goes on).
out = the latest / earliest arrival the sender delivers, in = the latest / earliest arrival the receiver takes.  A finished type without an
entry for a port counts with the limits of today's generator and is named as not checked.  Inputs landing on a forwarded clock and die pads are not timed on vclk and stay out.

OT_SEAM_SUM_WARN=TYPE:PORT[,TYPE:PORT] (C1X-A 12-26, COORD; default unset = every finding stops): a finding at a NAMED port of the kit's type is a warning.  The
constraint keeps the calculated time, however short, so placement and routing work on the path; the kit SDC and the log name the seam, the time and what is missing.
A named port that does not exist or has nothing to warn about stops, so an entry cannot outlive its reason.  A missing pin_lead_ps always stops.
TYPE:PORT=PS also gives the wire delay (ps, late corner) of the LONG seams at that port, which have no clock.seam_sum.wire_ps in a frozen plan; without PS they are priced at
their full length.  A value at a port without such a seam, or one below that price, stops: the switch cannot make a seam look shorter than the plan's own rate."""
import hashlib
import json
import math
import os
import re
import sys
from pathlib import Path

import bind_release
import cbc_rules
import gen_rtl

FLOOR_PS = 100.0
WARN_ENV = "OT_SEAM_SUM_WARN"


LEAD_FIX = "OT_SEAM_LEAD_FIX"
LEAD_FIX_FORMAT = "seam-lead-fix-1"


def lead_fix_spec(env=None):
    """OT_SEAM_LEAD_FIX = "/PATH:SHA256" -> (path, sha256); None when unset (the default: the plan's own numbers)"""
    raw = ((os.environ if env is None else env).get(LEAD_FIX) or "").strip()
    if not raw:
        return None
    m = re.fullmatch(r"(/[^@:,\s]+):([0-9a-f]{64})", raw)
    if not m:
        raise SystemExit(f"seam_sum: {LEAD_FIX}={raw!r} is not /absolute/path:<64-digit sha256>")
    return m.groups()


def _plan_sha(P):
    import kit_istations
    path = getattr(P, "path", None)
    if kit_istations.PLAN_SHA256:                            # gen phys: the plan file this kit is generated from
        return kit_istations.PLAN_SHA256
    return hashlib.sha256(Path(path).read_bytes()).hexdigest() if path and Path(path).is_file() else None


def _lead_fix(P, c, path, sha):
    """clock.seam_sum with outdated pin_lead_ps numbers replaced from a released file (DIE-S81 12-26: nine slice types kept 250 ps after their row and the die
    tree went to 450).  The plan and its sha are untouched.  A lead belongs to every neighbour's limits too, so the file is for ALL kits of the plan.
    Refused (SystemExit): other bytes, another plan, a type that is not in the plan or is finished, a tt that is not the row's own clock.insertion_ps, an ff off lead_ff_per_tt."""
    def no(why):
        raise SystemExit(f"seam_sum: {LEAD_FIX} {path}: {why}")
    b = Path(path).read_bytes() if Path(path).is_file() else no("no such file")
    if hashlib.sha256(b).hexdigest() != sha:
        no(f"has sha256 {hashlib.sha256(b).hexdigest()[:12]}, named was {sha[:12]}")
    doc = json.loads(b)
    if doc.get("format") != LEAD_FIX_FORMAT:
        no(f"format {doc.get('format')!r}, expected {LEAD_FIX_FORMAT!r}")
    plan = _plan_sha(P)
    if not plan or doc.get("base_plan_sha256") != plan:
        no(f"is for plan {str(doc.get('base_plan_sha256'))[:12]}, this kit builds from {str(plan)[:12]}")
    if not c:
        no("the plan has no clock.seam_sum")
    new = doc.get("pin_lead_ps")
    if not isinstance(new, dict) or not new:
        no("names no type")
    for t, v in sorted(new.items()):
        if t not in P.types:
            no(f"{t} is not a type of the plan")
        if t in c.get("built", {}):
            no(f"{t} is a finished type, its lead is a measured value")
        if not isinstance(v, dict) or set(v) != {"tt", "ff"} or not all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) for x in v.values()):
            no(f"{t} needs exactly the numbers tt and ff")
        row = (P.types[t].get("clock") or {}).get("insertion_ps")
        if not isinstance(row, (int, float)) or abs(v["tt"] - row) > 1.0:
            no(f"{t} tt {v['tt']} is not its row's clock.insertion_ps {row}")
        if not c.get("lead_ff_per_tt") or abs(v["ff"] - c["lead_ff_per_tt"] * v["tt"]) > 1.0:
            no(f"{t} ff {v['ff']} is not lead_ff_per_tt {c.get('lead_ff_per_tt')} x {v['tt']}")
    old = c.get("pin_lead_ps") or {}
    P.__dict__["_seam_sum_fix_note"] = (f"# {LEAD_FIX} {sha[:16]} on plan {plan[:16]}: pin_lead_ps tt/ff "
                                        + ", ".join(f"{t} {old.get(t, {}).get('tt', 'none')}/{old.get(t, {}).get('ff', 'none')} -> {v['tt']:g}/{v['ff']:g}" for t, v in sorted(new.items())) + "\n")
    print(P.__dict__["_seam_sum_fix_note"][2:].rstrip(), flush=True)
    return dict(c, pin_lead_ps={**old, **{t: dict(v) for t, v in new.items()}})


def cfg(P):
    """clock.seam_sum of the plan, the one reader of this module (generator, its check and sdc_lint)"""
    c, spec = P.clock.get("seam_sum"), lead_fix_spec()
    if not spec:
        return c
    got = P.__dict__.get("_seam_sum_fixed")
    if got is None or got[0] != spec:
        got = P.__dict__["_seam_sum_fixed"] = (spec, _lead_fix(P, c, *spec))
    return got[1]


def _slots(P, tn):
    return {gen_rtl.sv_id(s["name"]) for s in P.types[tn].get("ft_slots", [])}


def _is_ft(P, tn, port, side):
    tail = "_i" if side == "in" else "_o"
    return port.endswith(tail) and port[:-2] in _slots(P, tn)


def legacy_ps(P, tn, port, side):
    """what today's generator writes for this port, as a time at the port: side "out" the arrival it allows, side "in" the arrival it assumes"""
    import gen_phys as G
    T, sh = float(P.die["period_ps"]), G.ft_hop_in_share(P)
    if side == "out":
        return T - (G.plain_seam_split(P, tn)["out"].get(tn, {}).get(port, sh * T) if _is_ft(P, tn, port, side) else G.IO_BUDGET * T)
    raw = G.IO_BUDGET * T
    if _is_ft(P, tn, port, side):
        raw = G.plain_seam_split(P, tn)["in"].get(tn, {}).get(port)
        if raw is None:
            raw = G._ft_in_max_ps(P, (1 - sh) * T, port=port, tn=tn)
    return raw + G.tap_window_io_shift(P, tn)[0]


def _seams(P):
    """[(port id, sender type, sender port, receiver type, receiver port)] of the seams timed on vclk"""
    got = P.__dict__.get("_seam_sum_seams")
    if got is not None:
        return got
    import gen_phys as G
    import landing_contract as LC
    ring, out = {}, []
    for pid, pr in P.ports.items():
        s, d = pr["src"], pr["dst"]
        if G.DIE_PART in (s["part"], d["part"]):
            continue
        st, rt = P.parts[s["part"]]["type"], P.parts[d["part"]]["type"]
        sb, db = gen_rtl.sv_id(s["bus"]), gen_rtl.sv_id(d["bus"])
        if rt not in ring:
            ring[rt] = {x.split("[")[0] for _c, sel in LC.ring_input_ports(P, rt) for x in sel}
        if db not in ring[rt]:
            out.append((pid, st, sb, rt, db))
    P.__dict__["_seam_sum_seams"] = out
    return out


def _gap_um(P, pid):
    """distance of the two outlines of a seam"""
    a, b = (P.rect(P.ports[pid][e]["part"]) for e in ("src", "dst"))
    return sum(max(0.0, b[k] - a[k + 2], a[k] - b[k + 2]) for k in (0, 1))


def wire_ps(P, pid):
    """the wire between the two outlines of a seam, ps (0 when they touch)"""
    c, pr = cfg(P) or {}, P.ports[pid]
    if pid in (c.get("wire_ps") or {}):
        return float(c["wire_ps"][pid])
    um = _gap_um(P, pid)
    if um > cbc_rules.REACH_UM_PER_HOP + 1e-6:
        raise ValueError(f"seam {pid}: {um:.1f} um between {pr['src']['part']} and {pr['dst']['part']}, more than one hop ({cbc_rules.REACH_UM_PER_HOP:g} um): "
                         "enter its wire delay in clock.seam_sum.wire_ps")
    return float(c.get("wire_ps_per_um", cbc_rules.SEAM_PS_PER_UM)) * um


def _wire(P, pid):
    """(ps, [what is missing]): a long seam without its own value is priced at its full length, or at the value named for one of its ports (WARN_ENV), and named"""
    try:
        return wire_ps(P, pid), []
    except ValueError as e:
        est, pr = float((cfg(P) or {}).get("wire_ps_per_um", cbc_rules.SEAM_PS_PER_UM)) * _gap_um(P, pid), P.ports[pid]
        named = {v for x in ("src", "dst") for v in [warn_ports(P.parts[pr[x]["part"]]["type"]).get(gen_rtl.sv_id(pr[x]["bus"]))] if v is not None}
        if not named:
            return est, [f"{e}; timed with {est:.1f} ps, its full length at the plan's rate"]
        if len(named) > 1 or min(named) < est:
            raise ValueError(f"{WARN_ENV}: seam {pid} is named with {', '.join('%g' % v for v in sorted(named))} ps; one value of at least {est:.1f} ps (full length at the plan's rate) is needed")
        v = named.pop()
        return v, [f"{e}; timed with {v:g} ps from {WARN_ENV}"]


def warn_ports(tn, env=None):
    """{port of type tn whose findings warn: wire delay of its long seams in ps, or None} (WARN_ENV); a malformed entry stops"""
    out = {}
    for e in filter(None, (x.strip() for x in (os.environ if env is None else env).get(WARN_ENV, "").split(","))):
        m = re.fullmatch(r"(\w+):(\w+)(?:=(\d+(?:\.\d+)?))?", e)
        if not m or (m[1] == tn and m[2] in out):
            raise ValueError(f"{WARN_ENV}: {e!r} is not TYPE:PORT or TYPE:PORT=PS" + (", or names a port twice" if m else ""))
        if m[1] == tn:
            out[m[2]] = float(m[3]) if m[3] else None
    return out


def insertion_ps(P, tn, corner):
    """clock pin to register of the constraints: the finished block's own value when the table gives it, else the plan's"""
    import gen_phys as G
    own = ((cfg(P) or {}).get("built", {}).get(tn) or {}).get("planned_insertion_ps") or {}
    return float(own[corner] if corner in own else G.insertion_binding(P, tn)[corner])


def lead_ps(P, tn, corner):
    """how long before the common register time the die clock reaches the block's clock pins"""
    c = cfg(P)
    own = (c.get("pin_lead_ps") or {}).get(tn)
    if own:
        return float(own[corner])
    if corner == "ff" and c.get("lead_ff_per_tt"):
        return float(c["lead_ff_per_tt"]) * insertion_ps(P, tn, "tt")
    return insertion_ps(P, tn, corner)


IN_BITS = "OT_SEAM_IN_BITS"


def in_bits_spec(tn, env=None):
    """OT_SEAM_IN_BITS = "TYPE:PORT:BIT[+BIT...]@/PATH:SHA256[,...]" -> {port: ((bit, ...), path, sha256)} of type tn; {} when unset (the default: one limit per port)"""
    out = {}
    for e in filter(None, (x.strip() for x in ((os.environ if env is None else env).get(IN_BITS) or "").split(","))):
        m = re.fullmatch(r"(\w+):(\w+):(\d+(?:\+\d+)*)@(/[^@:,\s]+):([0-9a-f]{64})", e)
        if not m:
            raise SystemExit(f"seam_sum: {IN_BITS}: {e!r} is not TYPE:PORT:BIT[+BIT...]@/absolute/path:<64-digit sha256>")
        if m[1] == tn:
            if m[2] in out:
                raise SystemExit(f"seam_sum: {IN_BITS} names {tn} {m[2]} twice")
            out[m[2]] = (tuple(sorted({int(b) for b in m[3].split("+")})), m[4], m[5])
    return out


def _in_bits(P, tn, port, r, bits, path, sha):
    """(limit of the whole port, {bit: limit}, note): one finished sender delivers few bits of a bus late (leaf t2 ft1_o -> leaf t1 ft5_i, 12-26: bit 485 at 1250.5 ps,
    most bits near 609).  The file has the measured time of EVERY bit after the sender's clock pin; the named bits get their own limit, all others the latest of the
    others.  The largest time must be the built value of the table, so the table still decides and an old measurement is refused."""
    def no(why):
        raise SystemExit(f"seam_sum: {IN_BITS} {tn} {port} {path}: {why}")
    b = Path(path).read_bytes() if Path(path).is_file() else no("no such file")
    if hashlib.sha256(b).hexdigest() != sha:
        no(f"has sha256 {hashlib.sha256(b).hexdigest()[:12]}, named was {sha[:12]}")
    seams = _index(P)[0].get((tn, port)) or no("no such seam input")
    snd = {(x[1], x[2]) for x in seams}
    if len(snd) != 1:
        no(f"has {len(snd)} different senders, the file can only speak for one")
    (st, sb), c = snd.pop(), cfg(P)
    built = _built(c, st, "out", sb)
    if not built:
        no(f"its sender {st} {sb} has no built value in the table")
    text = b.decode()
    if not re.search(rf"^# database {re.escape(st)} [0-9a-f]{{64}}\s*$", text, re.M) or "zero = clock pin" not in text:
        no(f"the head must name '# database {st} <sha256>' and 'zero = clock pin'")
    t = {}
    for ln in text.splitlines():
        f = ln.split("\t")
        if not ln.strip() or ln.startswith("#") or f[0] == "port":
            continue
        if len(f) != 4 or f[0] != sb or f[3] != "ok" or not f[1].isdigit() or int(f[1]) in t or not re.fullmatch(r"-?\d+(\.\d+)?", f[2]):
            no(f"line {ln!r} is not '{sb}<tab>new bit<tab>ps<tab>ok'")
        t[int(f[1])] = float(f[2])
    width = {int(P.ports[x[0]]["width"]) + bool(gen_rtl.S.has_epoch(P.ports[x[0]])) for x in seams if P.ports[x[0]].get("width")}      # the epoch bit is a bit of the port
    if sorted(t) != list(range(len(t))) or len(t) < 2 or (width and width != {len(t)}):
        no(f"has {len(t)} bit(s), the port has {'/'.join(map(str, sorted(width))) or 'an unknown number'}: every bit needs its time")
    top = max(t.values())
    if abs(top - float(built["max"])) > 0.1:
        no(f"latest bit {top:g} ps, the table's built value of {st} {sb} is {float(built['max']):g} ps")
    if not set(bits) < set(t):
        no(f"bit(s) {bits} are not single bits of the port")
    rest = max(v for k, v in t.items() if k not in bits)
    if min(t[k] for k in bits) <= rest:
        no(f"bit {min(bits, key=t.get)} is not later than the others ({rest:g} ps): it needs no limit of its own")
    lim = lambda v: r["max"] - (top - v)                      # wire and clock leads as in the port's own limit
    return lim(rest), {k: lim(t[k]) for k in bits}, f"{IN_BITS} {sha[:16]} {tn} {port}: {len(t)} bits of {st} {sb}, all but {len(bits)} at {lim(rest):.1f} ps"


def missing_lead(P, tn=None):
    """[finished type]: no lead in the table although it has a seam with a block to be built (tn = only the seams of that type)"""
    c = cfg(P)
    fin, have = c.get("built", {}), c.get("pin_lead_ps") or {}
    return sorted({t for _i, st, _b, rt, _d in _seams(P) if (st in fin) != (rt in fin) and (tn is None or tn in (st, rt)) for t in (st, rt) if t in fin and t not in have})


def _move(P, frm, to, corner):
    """add this to a time after the clock pin of block frm: the time after the planned virtual clock of block to"""
    return lead_ps(P, to, corner) - lead_ps(P, frm, corner) - insertion_ps(P, to, corner)


def _built(c, tn, side, port):
    return ((c["built"].get(tn) or {}).get(side) or {}).get(port) or {}


def off_clock(P):
    """[(type, side, port)]: measured ports whose seams are not timed on the common clock (the receiver lands on a forwarded clock, or a die pad): named, not used"""
    known, out = {("out", r[1], r[2]) for r in _seams(P)} | {("in", r[3], r[4]) for r in _seams(P)}, []
    for tn, row in (cfg(P) or {}).get("built", {}).items():
        out += [(tn, side, port) for side in ("out", "in") for port in row.get(side) or {} if tn in P.types and (side, tn, port) not in known and (side, tn, port) in _ports(P)]
    return out


def _ports(P):
    """{(side, type, port)} of every port of the die"""
    got = P.__dict__.get("_seam_sum_ports")
    if got is None:
        got = P.__dict__["_seam_sum_ports"] = {(side, P.parts[pr[end]["part"]]["type"], gen_rtl.sv_id(pr[end]["bus"])) for pr in P.ports.values()
                                               for side, end in (("out", "src"), ("in", "dst")) if pr[end]["part"] in P.parts}
    return got


def check_table(P):
    """every name in the table is a type and a port of that type: a wrong name would silently fall back to the shared time"""
    c = cfg(P)
    ids = {r[0] for r in _seams(P)}
    bad = [f"wire_ps {i}" for i in c.get("wire_ps") or {} if i not in ids]
    bad += [tn for tn in [*c.get("built", {}), *(c.get("pin_lead_ps") or {})] if tn not in P.types]
    for tn, row in c.get("built", {}).items():
        if (row.get("in") or row.get("out")) and row.get("zero") != "clock pin":
            bad.append(f"{tn}: field zero must say \"clock pin\", the times are read from there")
        for side in ("out", "in"):
            for port, v in (row.get(side) or {}).items():
                if tn in P.types and (side, tn, port) not in _ports(P):
                    bad.append(f"{tn} {side} {port}")
                if "min" in v and v["min"] > v["max"]:
                    bad.append(f"{tn} {side} {port}: min {v['min']:g} > max {v['max']:g}")
    if bad:
        raise ValueError("clock.seam_sum: wrong entry (every name must be a type and a port of it): " + "; ".join(bad[:10]))


def _index(P):
    """({receiver: [seam]}, {sender: [seam]}), after one check of the table"""
    got = P.__dict__.get("_seam_sum_index")
    if got is None:
        check_table(P)
        got = ({}, {})
        for r in _seams(P):
            got[0].setdefault(r[3:5], []).append(r)
            got[1].setdefault(r[1:3], []).append(r)
        P.__dict__["_seam_sum_index"] = got
    return got


def _receiver(P, rt, db):
    """input of a block to be built: the latest sender decides; a sender still to be built counts with the shared time.  An earliest arrival counts only when every
    sender of the port has one."""
    memo = P.__dict__.setdefault("_seam_sum_rx", {})
    if (rt, db) in memo:
        return memo[(rt, db)]
    c = cfg(P)
    out = dict(max=float("-inf"), min=None, src=set(), err=[])
    mins = []
    for i, st, sb, _r, _d in _index(P)[0][(rt, db)]:
        w, err = _wire(P, i)
        if st in c["built"]:
            b = _built(c, st, "out", sb)
            hi = (float(b["max"]) if b else legacy_ps(P, st, sb, "out") + insertion_ps(P, st, "tt")) + _move(P, st, rt, "tt") + w
            lo, src = b["min"] + _move(P, st, rt, "ff") if "min" in b else None, "built" if b else "limit"
        else:
            hi, lo, src = float(c["ft_ps"] if _is_ft(P, rt, db, "in") else c["bus_ps"]), None, "shared"
        out["max"] = max(out["max"], hi)
        out["src"].add(src)
        out["err"] += err
        mins.append(lo)
    if all(m is not None for m in mins):
        out["min"] = min(map(float, mins))
    memo[(rt, db)] = out
    return out


def _sender(P, st, sb):
    """output of a block to be built: the strictest receiver decides, and never looser than today"""
    memo = P.__dict__.setdefault("_seam_sum_tx", {})
    if (st, sb) in memo:
        return memo[(st, sb)]
    c = cfg(P)
    out = dict(max=legacy_ps(P, st, sb, "out"), min=None, src=set(), by=None, err=[])
    for i, _s, _b, rt, db in _index(P)[1][(st, sb)]:
        w, err = _wire(P, i)
        lo = None
        if rt in c["built"]:
            b = _built(c, rt, "in", db)
            hi = (float(b["max"]) if b else legacy_ps(P, rt, db, "in") + insertion_ps(P, rt, "tt")) + _move(P, rt, st, "tt")
            lo, src = b["min"] + _move(P, rt, st, "ff") if "min" in b else None, "built" if b else "limit"
        else:
            hi, src = _receiver(P, rt, db)["max"] + insertion_ps(P, rt, "tt") + _move(P, rt, st, "tt"), "shared"
        if hi - w < out["max"]:
            out["max"], out["by"] = hi - w, (i, rt, db, src)
        if lo is not None:
            out["min"] = float(lo) if out["min"] is None else max(out["min"], float(lo))
        out["src"].add(src)
        out["err"] += err
    memo[(st, sb)] = out
    return out


def limits(P, tn):
    """{"in": {port: {max, min}}, "out": {port: {max, min}}} for a type to be built: times at the port after the type's own virtual clock (min None = today's).  {} without the key or for a finished type."""
    c = cfg(P)
    if not c or tn in c.get("built", {}):
        return {}
    T, floor = float(P.die["period_ps"]), float(c.get("floor_ps", FLOOR_PS))
    rx, tx = _index(P)
    lost = missing_lead(P, tn)
    if lost and not bind_release.is_trial():
        raise ValueError(f"{tn}: NOT CHECKED, clock.seam_sum.pin_lead_ps has no entry (when the die clock reaches the pins) for the finished neighbour(s) {', '.join(lost)}")
    out = {"in": {p: _receiver(P, t, p) for t, p in rx if t == tn}, "out": {p: _sender(P, t, p) for t, p in tx if t == tn}}
    for p, (bits, path, sha) in in_bits_spec(tn).items():
        r = out["in"].get(p) or {"max": 0.0}
        base, late, note = _in_bits(P, tn, p, r, bits, path, sha)
        out["in"][p] = dict(r, base=base, bits=late, note=note)      # max stays the latest bit: every check of the port still sees it
    named, used = warn_ports(tn), set()
    idle = {p for p, v in named.items() if v is not None and not any(r["err"] for side in out.values() for q, r in side.items() if q == p)}
    if idle:
        raise ValueError(f"{WARN_ENV} gives a wire delay at {tn} {', '.join(sorted(idle))}: no long seam without its own value there")

    def finding(p, r, text, short=None):
        if p not in named:
            raise ValueError(text)
        used.add(p)
        r.setdefault("warn", []).append(f"{tn} {p} {r['max']:.1f} ps" + (f", short by {short:.1f} ps" if short is not None else "") + f": {text}")

    err = sorted({e for side in out.values() for p, r in side.items() if p not in named for e in r["err"]})
    if err:                                                  # only the types at a long seam stop, not the whole die
        raise ValueError("; ".join(err))
    for side in ("in", "out"):
        out[side] = {p: dict(r) for p, r in out[side].items()}      # the memo rows stay as they are
        for p, r in out[side].items():
            for e in r["err"]:
                finding(p, r, e)
    for p, r in out["out"].items():
        if r["max"] < floor:
            i, rt, db, src = r["by"]
            finding(p, r, f"seam {i}: {tn} {p} would have {r['max']:.1f} ps from its clock to the port (at least {floor:g}), because {rt} {db} takes no later arrival "
                          f"({'its built value' if src == 'built' else 'the limit of the generator, no built value in the table'}); enter the measured value in clock.seam_sum.built or change the seam",
                    floor - r["max"])
    for p, r in out["in"].items():
        if r["max"] > T - floor:
            finding(p, r, f"seam input {tn} {p} would arrive at {r['max']:.1f} ps of {T:g}: a finished sender is too late for a register in the next block; the seam needs another change",
                    r["max"] - (T - floor))
    if set(named) - used:
        raise ValueError(f"{WARN_ENV} names {tn} {', '.join(sorted(set(named) - used))}: no such seam port, or nothing to warn about")
    return out


def _sel(P, tn, port):
    w = {gen_rtl.sv_id(b["name"]): int(b.get("width", 1)) for b in P.types[tn].get("buses", [])}
    return port + ("[*]" if w.get(port, 2) > 1 else "")


def sdc_lines(P, tn):
    """the seam table's lines of a kit SDC (they stand after every other delay on these ports); "" without the key"""
    import gen_phys as G
    lim = limits(P, tn)
    if not lim or not (lim["in"] or lim["out"]):
        return ""
    T = float(P.die["period_ps"])
    grp = {}
    for side, cmd in (("in", "set_input_delay"), ("out", "set_output_delay")):
        for p, r in lim[side].items():
            grp.setdefault((cmd, "-max", round(r.get("base", r["max"]) if side == "in" else T - r["max"], 4)), []).append(p)
            if r["min"] is None:
                continue
            v = r["min"] if side == "in" else min(-r["min"], G.hold_out_min_sdc_ps(P, tn))
            grp.setdefault((cmd, "-min", round(v, 4)), []).append(p)
    miss = sorted({f"{b[0]} {b[1]} {b[2]}" for b in unchecked(P, tn)})
    warns = [w for side in ("in", "out") for _p, r in sorted(lim[side].items()) for w in r.get("warn", [])]
    for w in warns:
        print(f"seam_sum WARN {w}", file=sys.stderr, flush=True)
    return (f"# clock.seam_sum: one time per seam for both sides, {len(lim['in'])} input(s), {len(lim['out'])} output(s), "
            f"{len(miss)} port(s) of finished neighbours without a built value\n"
            + "".join(f"# seam_sum WARN {w}\n" for w in warns)
            + P.__dict__.get("_seam_sum_fix_note", "")
            + "".join(f"# seam_sum NOT CHECKED: {m}\n" for m in miss + [f"{t} pin_lead_ps, its planned insertion is assumed" for t in missing_lead(P, tn)])
            + "".join(f"{cmd} {k} {G.t_lib(v):.4f} -clock vclk [get_ports {{{' '.join(_sel(P, tn, p) for p in sorted(ps))}}}]\n" for (cmd, k, v), ps in sorted(grp.items()))
            + "".join(f"# {r['note']}\n" + "".join(f"set_input_delay -max {G.t_lib(round(v, 4)):.4f} -clock vclk [get_ports {{{p}[{b}]}}]\n" for b, v in sorted(r["bits"].items()))
                      for p, r in sorted(lim["in"].items()) if r.get("bits")))


def unchecked(P, tn=None):
    """[(finished type, side, port, port id)]: seams with a block to be built whose finished side has no built value (tn = only the seams of that type)"""
    c, out = cfg(P), []
    fin = (c or {}).get("built", {})
    for i, st, sb, rt, db in _seams(P) if c else ():
        if (st in fin) == (rt in fin) or (tn is not None and tn not in (st, rt)):
            continue
        t, side, port = (st, "out", sb) if st in fin else (rt, "in", db)
        if not _built(c, t, side, port):
            out.append((t, side, port, i))
    return out


def check_sdc(P, tn, text):
    """the finished SDC text of a kit against the table: the LAST -max delay on every seam port must be the table's.  -> [finding]"""
    import re
    import gen_phys as G
    lim = limits(P, tn)
    if not lim:
        return []
    last, one = {}, {}                                       # one: {(port, bit)}: a line on one bit; a later line on the whole port takes it back
    for m in re.finditer(r"^set_(input|output)_delay -max (\S+) -clock (\S+) (.*)$", text, re.M):
        side = "in" if m[1] == "input" else "out"
        for x in (m[4].split("{")[1].split("}")[0].split() if "get_ports" in m[4] else list(lim[side])):
            p, _, b = x.partition("[")
            if b[:-1].isdigit() and side == "in" and lim["in"].get(p, {}).get("bits"):
                one[(p, int(b[:-1]))] = (float(m[2]) / G.t_lib(1.0), m[3])
                continue
            last[(side, p)] = (float(m[2]) / G.t_lib(1.0), m[3])
            if side == "in":
                one = {k: v for k, v in one.items() if k[0] != p}
    T, bad = float(P.die["period_ps"]), []
    for side in ("in", "out"):
        for p, r in lim[side].items():
            got = last.get((side, p))
            t = None if got is None else got[0] if side == "in" else T - got[0]
            for b, v in sorted((r.get("bits") or {}).items()):
                g = one.get((p, b))
                if g is None or g[1] != "vclk" or abs(g[0] - v) > 0.1:
                    bad.append(f"{tn} {p}[{b}]: the kit's last max delay on this bit is {'missing' if g is None else '%.1f ps on %s' % g}, its limit is {v:.1f}")
            if t is None or got[1] != "vclk" or (t < r.get("base", r["max"]) - 0.1 if side == "in" else t > r["max"] + 0.1):
                bad.append(f"{tn} {p}: the kit's last max delay means {'nothing' if t is None else '%.1f ps on %s' % (t, got[1])} at the port, the seam table {r['max']:.1f}")
    return bad


def pairs(P):
    """every seam timed on the common clock: [(port id, sender type, port, receiver type, port, arrival, need, gap, state)], both times after each block's own clock pin, the gap counts the difference of the two pins (without the key: planned insertions evened by the tree); gap > 0 = the sender may be later than the
    receiver assumes; state: both finished / sender finished / receiver finished / both new"""
    c = cfg(P)
    fin = (c or {}).get("built", {})
    out = []
    for i, st, sb, rt, db in _seams(P):
        a = _built(c, st, "out", sb).get("max") if st in fin else None
        n = _built(c, rt, "in", db).get("max") if rt in fin else None
        if a is None:
            a = (legacy_ps(P, st, sb, "out") if not c or st in fin else _sender(P, st, sb)["max"]) + insertion_ps(P, st, "tt")
        if n is None:
            n = (legacy_ps(P, rt, db, "in") if not c or rt in fin else _receiver(P, rt, db)["max"]) + insertion_ps(P, rt, "tt")
        shift = lead_ps(P, rt, "tt") - lead_ps(P, st, "tt") if c else insertion_ps(P, rt, "tt") - insertion_ps(P, st, "tt")
        out.append((i, st, sb, rt, db, round(a, 1), round(n, 1), round(a + shift + _wire(P, i)[0] - n, 1),
                    {(1, 1): "both finished", (1, 0): "sender finished", (0, 1): "receiver finished", (0, 0): "both new"}[(st in fin, rt in fin)]))
    return out


def main(argv=None):
    import argparse
    import collections
    import schema
    ap = argparse.ArgumentParser(description="list the seams of a plan whose sender may arrive later than the receiver assumes")
    ap.add_argument("plan")
    ap.add_argument("--all", action="store_true", help="also the seams that add up")
    a = ap.parse_args(argv)
    P = schema.Plan(json.load(open(a.plan)), a.plan)
    rows = pairs(P)
    n = collections.Counter((r[8], r[7] > 0.05) for r in rows)
    print("# port\tsender type\tport\treceiver type\tport\tarrival_ps\tneed_ps\tgap_ps\tstate")
    for r in sorted(rows, key=lambda r: -r[7]):
        if a.all or r[7] > 0.05:
            print("\t".join(map(str, r)))
    print("# " + "; ".join(f"{s}: {n[(s, True)]} with a gap, {n[(s, False)]} add up" for s in sorted({k[0] for k in n})))
    long = sorted({e for r in rows for e in _wire(P, r[0])[1]})
    for e in long:
        print("# LONG " + e)
    lost = missing_lead(P) if cfg(P) else []
    for t in lost:
        print(f"# NOT CHECKED, no pin_lead_ps: {t}")
    for t, side, port in off_clock(P):
        print(f"# not used, no seam on the common clock: {t} {side} {port}")
    miss = unchecked(P)
    for m in miss:
        print("# NOT CHECKED, no built value: %s %s %s (seam %s)" % m)
    print(f"# {len(miss)} seam(s) of a block to be built with a finished one that has no built value")
    return 1 if miss or long or lost or any(r[7] > 0.05 and r[8] != "both finished" for r in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())
