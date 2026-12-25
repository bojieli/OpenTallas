#!/usr/bin/env python3
"""KV-ROM pair link, die side of the crossing (plan partition_types[T].pair_cdc; absent = byte-identical text).

{"elastic_depth": 16,
 "cells": [{"inst": "u_d5_bump_fwd_epoch_o", "cell": "ot_pair_strobe_rx"}, ...],
 "ckrst": {"inst": "u_kv_ckrst", "flush": 512}}

cells   an emitted delay `ot_dp_dly #(.W(w), .D(d)) <inst> (...)` becomes `<cell> #(.W(w), .D(d)) <inst> (...)`: same ports, same
        depth, same instance name (rtl/qwen_split/ot_pair_ctl_cdc.sv).  A row that matches no such delay is an error, never a no-op.
ckrst   one ot_pair_ckrst_rx (rtl/qwen_split/ot_pair_ckrst_rx.sv): the forwarded clock and reset pads come in, the root of the
        die clock tree and the root of the die reset spine go out.  Its flops run on the partition's `clk`; it has no other reset.
Only legal together with OT_PAIR_ELASTIC on both dies (the synchronised strobe lands on one of two edges): check_store() stops the
bind when the define is missing on the type or in the as-built manifest, and when the landing store's depth differs between the plan
row (elastic_depth), the RTL as the bind elaborates it, and the two tools that judge the link.
"""
import re
import sys
from pathlib import Path

CELLS = ("ot_pair_strobe_tx", "ot_pair_strobe_rx", "ot_pair_rst_rx")
MIN_D = {"ot_pair_strobe_tx": 2, "ot_pair_strobe_rx": 4, "ot_pair_rst_rx": 2}
CKRST_PORTS = (("input", "bump_kv_ck_pad_i"), ("input", "bump_kv_rst_n_pad_i"), ("output", "kv_ck_root_o"), ("output", "kv_die_rst_n_o"))


DEFINE, LAND_FILE = "OT_PAIR_ELASTIC", "rtl/qwen_sys/split_20261014/ot_qwen_slot_land.sv"


class PairCdcError(ValueError):
    pass


def store_depths(row, land_text, asbuilt_defines=()):
    """-> {who: depth} of the landing store.  An as-built -D value overrides the RTL default, as in the elaboration."""
    here = Path(__file__).resolve().parent
    for d in (str(here), str(here.parent / "diecomp")):
        if d not in sys.path:
            sys.path.append(d)
    import pair_link_latency
    import rows_pair_elastic
    m = re.findall(r"^\s*`define\s+OT_PAIR_ELASTIC_DEPTH\s+(\d+)\s*$", land_text, re.M)
    if len(m) != 1:
        raise PairCdcError(f"{LAND_FILE}: expected one default of OT_PAIR_ELASTIC_DEPTH, found {m}")
    ab = [str(x).removeprefix("-D").split("=", 1) for x in asbuilt_defines]
    own = [x[1] for x in ab if x[0] == "OT_PAIR_ELASTIC_DEPTH" and len(x) == 2]
    return {"plan row": int(row["elastic_depth"]), "RTL": int((own or m)[-1]), "rows_pair_elastic.py": rows_pair_elastic.ENTRIES,
            "pair_link_latency.py": pair_link_latency.DEPTH}


def check_store(row, type_defines, asbuilt_defines, root):
    """stops the bind on a missing define or on two different depths; -> the depth"""
    if not row:
        return None
    ab = {str(x).removeprefix("-D").split("=", 1)[0] for x in asbuilt_defines or []}
    for who, have in (("the type's verilog_defines", set(type_defines or [])), ("the as-built defines", ab)):
        if DEFINE not in have:
            raise PairCdcError(f"{DEFINE} is missing in {who} (rows_pair_elastic.py --asbuilt sets both)")
    d = store_depths(row, (Path(root) / LAND_FILE).read_text(), asbuilt_defines or [])
    if len(set(d.values())) != 1:
        raise PairCdcError(f"landing store depth differs: {d}")
    return d["RTL"]


def apply(text, row):
    """bound text of ONE partition type -> the text with the crossing cells.  TEXT is returned unchanged without a row."""
    if not row:
        return text
    seen = set()
    for c in row.get("cells") or []:
        inst, cell = c["inst"], c["cell"]
        if cell not in CELLS:
            raise PairCdcError(f"{inst}: unknown cell {cell}")
        if inst in seen:
            raise PairCdcError(f"{inst}: named twice")
        seen.add(inst)
        pat = re.compile(r"\bot_dp_dly #\(\.W\((\d+)\), \.D\((\d+)\)\) " + re.escape(inst) + r" (?=\()")
        hit = pat.findall(text)
        if len(hit) != 1:
            raise PairCdcError(f"{inst}: {len(hit)} ot_dp_dly instance(s) of that name, expected exactly 1")
        if int(hit[0][1]) < MIN_D[cell]:
            raise PairCdcError(f"{inst}: depth {hit[0][1]} is below the {MIN_D[cell]} stages {cell} needs")
        text = pat.sub(lambda m: f"{cell} #(.W({m.group(1)}), .D({m.group(2)})) {inst} ", text)
    ck = row.get("ckrst")
    if ck:
        for _, n in CKRST_PORTS:
            if re.search(r"\b" + n + r"\b", text):
                raise PairCdcError(f"ckrst: the name {n} is already used in this type")
        port = re.compile(r"^    input  wire clk\b", re.M)
        ends = re.findall(r"^endmodule\b", text, re.M)
        if len(port.findall(text)) != 1 or len(ends) != 1:
            raise PairCdcError("ckrst: expected one module with one plain `clk` input")
        text = port.sub(lambda m: "".join(f"    {port_text(d, n)},\n" for d, n in CKRST_PORTS) + m.group(0), text)
        call = (f"    (* keep = \"true\" *) ot_pair_ckrst_rx #(.FLUSH({ck.get('flush', 512)})) {ck['inst']} (.ck_pad_i(bump_kv_ck_pad_i), "
                ".rst_n_pad_i(bump_kv_rst_n_pad_i), .ck_root_o(kv_ck_root_o), .clk(clk), .die_rst_n_o(kv_die_rst_n_o));\n")
        text = re.sub(r"^endmodule\b", lambda m: call + m.group(0), text, flags=re.M)
    return text


def port_text(direction, name):
    """one port declaration, in the form of the binder's bump ports: the kit's pin placer names a pad pin `name[0]`."""
    return f"{direction:6} wire [0:0] {name}"


def die_ports(types, members):
    """-> [(partition, direction, name)] of the clock / reset receiver, for the die top.  At most one per die."""
    out = [(p, d, n) for p in sorted(members) if (types[p].get("pair_cdc") or {}).get("ckrst") for d, n in CKRST_PORTS]
    if len(out) > len(CKRST_PORTS):
        raise PairCdcError(f"ckrst: more than one receiver on the die: {sorted({p for p, _, _ in out})}")
    return out
