#!/usr/bin/env python3
"""KV-PCIN-R2 12-03: keep the bind's declared transport copies apart (class MERGED-TRANSPORT-COPY).

The bind writes one transport line (ot_dp_dly) per sink: a relay_depth chain u_y_xd_* in front of each core pin, a kept
as-built stage u_d<D>_* per consumer.  When two such lines carry the same bit (one broadcast read command, or position-ID
bits that are equal for two PCs), `opt_merge` inside synth folds them into ONE flop, which then has to drive core pins
0.8-1.1 mm apart (KV kv3_pc: slg.o_pc0/2/3 -> one flop for three PCF macros, TT -283 ps; kv3_pc_v1: kvpc0/kvpc2 pc__pc[0],
-113.6 ps).  Opt-in plan partition_types[T].transport_keep = [regex, ...] (absent = byte-identical kit RTL): each matching
ot_dp_dly instance (full instance name) becomes ot_dp_dly_keep, whose stage registers carry (* keep *), so synthesis keeps
the declared copy.  Same ports, same W / D, same clock: 0 cycles, function unchanged (tools/die_plan/test_kit_transport_keep.py
proves ot_dp_dly == ot_dp_dly_keep with yosys equivalence, and that a mutated cell fails).  A regex that matches no
instance stops the kit.

Plan key transport_keep_relays (S81 T29 12-25; true, or {"except": [type, ...]}) does this for every stage of every relay_depth row without a
list per type: a relay row exists to put a register at a second place, so a synthesis that shares one flop between two rows undoes it.
"""
import re

import bind_pad_tail_split as TS

SCHEMA = "opentallas.kit_transport_keep.v1"
LINE_RE = re.compile(r"^([ \t]*)ot_dp_dly([ \t]+#\(\.W\((\d+)\),[ \t]*\.D\((\d+)\)\)[ \t]+)(\w+)([ \t]*\()", re.M)


class TransportKeepError(ValueError):
    pass


RELAY_STAGES = r"u_y_xd_\w+"            # bind.py / kit_relay_depth.py: one single-stage ot_dp_dly per declared relay stage


def relay_rows(plan, tn):
    """[RELAY_STAGES] when the plan keeps the relay stages of type tn by itself, else []"""
    k = plan.get("transport_keep_relays")
    if not k or not (plan["partition_types"][tn].get("relay_depth")) or (isinstance(k, dict) and tn in (k.get("except") or [])):
        return []
    return [RELAY_STAGES]


def apply(btxt, rows, cells_txt="", auto=()):
    """-> (btxt, report or None).  rows = plan partition_types[T].transport_keep.  The ot_dp_dly_keep module text is appended
    to the bound text when neither it nor cells_txt (the kit's bind_cells.sv) defines it."""
    rows = list(rows) if isinstance(rows, (list, tuple)) else rows
    auto = [r for r in auto if r not in (rows or [])]
    if not rows and not auto:
        return btxt, None
    rows = (rows or []) + auto if isinstance(rows or [], list) else rows
    if not isinstance(rows, list) or not all(isinstance(r, str) and r for r in rows):
        raise TransportKeepError("transport_keep must be a list of instance-name regexes")
    pats = [re.compile(r) for r in rows]
    hits = {r: [] for r in rows}
    bits = [0]

    def sub(m):
        name = m.group(5)
        got = [r for r, p in zip(rows, pats) if p.fullmatch(name)]
        if not got:
            return m.group(0)
        for r in got:
            hits[r].append(name)
        bits[0] += int(m.group(3)) * int(m.group(4))
        return f"{m.group(1)}{TS.KEEP_MODULE}{m.group(2)}{name}{m.group(6)}"

    out = LINE_RE.sub(sub, btxt)
    none = [r for r in rows if not hits[r] and r not in auto]      # a type whose relay rows are all look-ahead / lockup forms has no stage to keep
    # a second application is a no-op: the matched lines already read ot_dp_dly_keep
    if none:
        kept = re.findall(r"^[ \t]*%s[ \t]+#\([^;\n]*?\)\)[ \t]+(\w+)[ \t]*\(" % TS.KEEP_MODULE, btxt, re.M)
        none = [r for r in none if not any(re.fullmatch(r, n) for n in kept)]
    if none:
        raise TransportKeepError(f"transport_keep: no ot_dp_dly instance matches {none}")
    defined = re.compile(r"^\s*module\s+%s\b" % TS.KEEP_MODULE, re.M)
    if not defined.search(out) and not defined.search(cells_txt):
        out = out.rstrip("\n") + "\n\n" + TS.KEEP_CELL
    insts = sorted({n for v in hits.values() for n in v})
    return out, dict(schema=SCHEMA, rows=rows, instances=insts, declared_flop_bits=bits[0], cycles_changed=0)
