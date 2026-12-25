#!/usr/bin/env python3
"""KV-ROM pair link, die side of the crossing (plan partition_types[T].pair_cdc; absent = byte-identical text).

{"elastic_depth": 16,
 "cells": [{"inst": "u_d5_bump_fwd_epoch_o", "cell": "ot_pair_strobe_rx"}, ...],
 "ckrst": {"inst": "u_kv_ckrst", "flush": 512},
 "boot_hold": {"inst": "u_pair_boot_hold", "link": "u_d2d_kv", "rst_n": "i_host_link_rst_n_q[0]", "rom_rst_n": "i_host_die_rst_n_q[0]"}}

cells   an emitted delay `ot_dp_dly #(.W(w), .D(d)) <inst> (...)` becomes `<cell> #(.W(w), .D(d)) <inst> (...)`: same ports, same
        depth, same instance name (rtl/qwen_split/ot_pair_ctl_cdc.sv).  A row that matches no such delay is an error, never a no-op.
ckrst   one ot_pair_ckrst_rx (rtl/qwen_split/ot_pair_ckrst_rx.sv): the forwarded clock and reset pads come in, the root of the
        die clock tree and the root of the die reset spine go out.  Its flops run on the partition's `clk`; it has no other reset.
boot_hold  (KV die) one ot_pair_boot_hold (rtl/qwen_split/ot_pair_boot_hold.sv) in front of the link end's host_boot_begin: the first
        epoch strobe waits until the ROM die has left reset.  rst_n / rom_rst_n name signals of the bound text.
        Optional "cal": "u_dcal" = the link's calendar sequencer: the start is dropped while its sticky fault is up (a link image
        with a wrong base word), host_boot_begin = <hold> && !<fault of cal>.
Only legal together with OT_PAIR_ELASTIC on both dies (the synchronised strobe lands on one of two edges): check_store() stops the
bind when the define is missing on the type or in the as-built manifest, and when the landing store's depth differs between the plan
row (elastic_depth), the RTL as the bind elaborates it, and the two tools that judge the link.
"""
import os
import re
import sys
from pathlib import Path

CELLS = ("ot_pair_strobe_tx", "ot_pair_strobe_rx", "ot_pair_rst_rx")
MIN_D = {"ot_pair_strobe_tx": 2, "ot_pair_strobe_rx": 4, "ot_pair_rst_rx": 2}
CKRST_PORTS = (("input", "bump_kv_ck_pad_i"), ("input", "bump_kv_rst_n_pad_i"), ("output", "kv_ck_root_o"), ("output", "kv_die_rst_n_o"))


DEFINE, LAND_FILE = "OT_PAIR_ELASTIC", "rtl/qwen_sys/split_20261014/ot_qwen_slot_land.sv"


class PairCdcError(ValueError):
    pass


def _depth_of(defines):
    """the OT_PAIR_ELASTIC_DEPTH values a define list sets (a define without a value is 1, as in Verilog)"""
    d = [str(x).removeprefix("-D").split("=", 1) for x in defines or []]
    return [int(x[1]) if len(x) == 2 and x[1].strip().isdigit() else 1 for x in d if x[0].strip() == "OT_PAIR_ELASTIC_DEPTH"]


def store_depths(row, land_text, asbuilt_defines=(), type_defines=()):
    """-> {who: depth} of the landing store.  A -D value (as-built or of the type) overrides the RTL default, as in the
    elaboration and in the kit's synthesis."""
    here = Path(__file__).resolve().parent
    for d in (str(here), str(here.parent / "diecomp")):
        if d not in sys.path:
            sys.path.append(d)
    import pair_link_latency
    import rows_pair_elastic
    m = re.findall(r"^\s*`define\s+OT_PAIR_ELASTIC_DEPTH\s+(\d+)\s*$", land_text, re.M)
    if len(m) != 1:
        raise PairCdcError(f"{LAND_FILE}: expected one default of OT_PAIR_ELASTIC_DEPTH, found {m}")
    d = {"plan row": int(row["elastic_depth"]), "RTL": int(m[-1]), "rows_pair_elastic.py": rows_pair_elastic.ENTRIES,
         "pair_link_latency.py": pair_link_latency.DEPTH}
    for who, defs in (("as-built defines", asbuilt_defines), ("type's verilog_defines", type_defines)):
        own = _depth_of(defs)
        if own:                       # the define guards the RTL default: with it the default is not used
            d.pop("RTL", None)
            d[who] = own[-1]
    return d


def store_users(text, root, roots=("rtl",), files=(), prefer=()):
    """modules below the bound type TEXT that instantiate the landing store under `ifdef OT_PAIR_ELASTIC, in the files the
    bind selects.  Empty = the define selects nothing: the link stays non-elastic (KV tree of 11-16, found 12-25)."""
    import bind_elab as E
    root = Path(root)
    pref = [str(p) if Path(p).is_absolute() else str(root / p) for p in prefer]
    idx = E.module_index(list(roots), list(files), root)
    guard = re.compile(r"`ifdef\s+" + DEFINE + r"\b(?:(?!`(?:else|endif)\b).)*?\b" + Path(LAND_FILE).stem + r"\b", re.S)
    todo, seen, users = sorted(E.instantiated(text, idx)), set(), []
    while todo:
        m = todo.pop()
        if m in seen:
            continue
        seen.add(m)
        f, _ = E.pick(idx, m, pref)
        body = E.module_body(f, m) if f else ""
        if guard.search(body):
            users.append(m)
        todo += [x for x in E.instantiated(body, idx) if x not in seen]
    return sorted(users)


def check_store(row, type_defines, asbuilt_defines, root, users=None):
    """stops the bind when the type lacks the define, when two depths differ, or when no selected source of the type reads the
    define (USERS = store_users(); None = not looked up); -> the depth.  The define need not be die-wide: only the link's slot
    control reads it, a leaf of the bind, and changing the as-built defines would invalidate a frozen split lane reference."""
    if not row:
        return None
    if DEFINE not in {str(x).removeprefix("-D").split("=", 1)[0].strip() for x in type_defines or []}:
        raise PairCdcError(f"{DEFINE} is missing in the type's verilog_defines (rows_pair_elastic.py sets it)")
    if users is not None and not users:
        raise PairCdcError(f"{DEFINE} selects nothing: no module of this type instantiates {Path(LAND_FILE).stem} (older link sources in the bind tree?)")
    d = store_depths(row, (Path(root) / LAND_FILE).read_text(), asbuilt_defines or [], type_defines or [])
    if len(set(d.values())) != 1:
        raise PairCdcError(f"landing store depth differs: {d}")
    return next(iter(d.values()))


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
    bh = row.get("boot_hold")
    if bh:
        text = _boot_hold(text, bh)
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


def bind_text(text, t, ab, base):
    """the binder's one call for a type row T with pair_cdc: the store checks on the sources the bind selects, then the cells"""
    users = store_users(text, base, ab.get("rtl_roots", ["rtl"]), ab.get("files", []), ab.get("prefer", []))
    check_store(t["pair_cdc"], t.get("verilog_defines"), ab.get("defines"), base, users)
    return apply(text, t["pair_cdc"])


def _boot_hold(text, bh):
    q = bh["inst"] + "_go"
    if re.search(r"\b" + re.escape(q) + r"\b", text) or re.search(r"\b" + re.escape(bh["inst"]) + r"\b", text):
        raise PairCdcError(f"boot_hold: the name {bh['inst']} is already used in this type")
    for k in ("rst_n", "rom_rst_n"):
        if not re.search(r"^\s*(?:input\s+|output\s+)?wire\b[^;\n]*\b" + re.escape(bh[k].split("[")[0]) + r"\b", text, re.M):
            raise PairCdcError(f"boot_hold: {k} {bh[k]} is no signal of this type")
    pat = re.compile(r"^(    \w+(?: #\([^;]*?\))? " + re.escape(bh["link"]) + r" \([^;]*?\.host_boot_begin\()([^()]+)(\)[^;]*;)", re.M | re.S)
    hit = pat.findall(text)
    if len(hit) != 1:
        raise PairCdcError(f"boot_hold: {len(hit)} instance(s) {bh['link']} with one host_boot_begin, expected exactly 1")
    gate = ""
    if bh.get("cal"):
        f = cal_faults(text).get(bh["cal"])
        if not f:
            raise PairCdcError(f"boot_hold: cal {bh['cal']} is no calendar sequencer ({CAL_MODULE}*) with a fault output in this type")
        gate = f" && !{f}"
    new = (f"    wire {q};\n    (* keep = \"true\" *) ot_pair_boot_hold #(.HOLD({bh.get('hold', 2048)})) {bh['inst']} (.clk(clk), .rst_n({bh['rst_n']}), "
           f".rom_rst_n({bh['rom_rst_n']}), .req_i({hit[0][1].strip()}), .go_o({q}));\n")
    return pat.sub(lambda m: new + m.group(1) + q + gate + m.group(3), text)


CAL_MODULE = "qkd_d2d_cal_seq"


def cal_faults(text):
    """-> {instance: net} of the fault outputs of the calendar sequencers of a bound type"""
    pat = re.compile(r"\b" + CAL_MODULE + r"\w*\s*(?:#\([^;]*?\)\s*)?(\w+)\s*\(([^;]*);", re.S)
    out = {}
    for inst, body in pat.findall(text):
        m = re.search(r"\.fault\(\s*(\w+(?:\[0\])?)\s*\)", body)
        if m:
            out[inst] = m.group(1)
    return out


def unheld_links(text):
    """-> ["instance (signal)"] of the links of a bound type whose host_boot_begin comes from anywhere but an ot_pair_boot_hold.
    The one gate allowed behind the hold is "&& !<fault of a calendar sequencer>" (boot_hold.cal); any other expression is unheld.
    A constant is no request (link end without a host).  Comments are ignored, so a commented-out hold doesn't count."""
    code = re.sub(r"//[^\n]*|/\*.*?\*/", "", text, flags=re.S)
    held = set()
    for m in re.finditer(r"\bot_pair_boot_hold\b[^;]*?\.go_o\(\s*([^()]+?)\s*\)", code, re.S):
        held.add(m.group(1))
    held |= {f"{h} && !{f}" for h in held for f in cal_faults(code).values()}
    out = []
    for stmt in code.split(";"):
        m = re.search(r"\.host_boot_begin\(\s*([^()]*?)\s*\)", stmt)
        if not m or m.group(1) in held or re.fullmatch(r"\{?\s*\d*'[bdh][0-9a-fA-F_]+\s*\}?|0", m.group(1)):
            continue
        inst = re.search(r"(\w+)\s*\(\s*\.", stmt)
        out.append(f"{inst.group(1) if inst else '?'} ({m.group(1) or 'open'})")
    return out


LINK_PARAMS = ("EPOCH_LRST", "RECOVER_BY_RESET")


def half_reset_links(text):
    """-> ["instance (parameters)"] of the links with a host boot request that are not built for the full reset: EPOCH_LRST (the epoch
    counter clears on the link reset, together with the ROM die's) and RECOVER_BY_RESET (a link fault is left by the full reset only,
    and the link reports it to the host) must both be the constant 1 at the instance.  Comments are ignored."""
    code = re.sub(r"//[^\n]*|/\*.*?\*/", "", text, flags=re.S)
    out = []
    for stmt in code.split(";"):
        m = re.search(r"\.host_boot_begin\(\s*([^()]*?)\s*\)", stmt)
        if not m or re.fullmatch(r"\{?\s*\d*'[bdh][0-9a-fA-F_]+\s*\}?|0", m.group(1)):
            continue
        bad = [p for p in LINK_PARAMS if not re.search(r"\." + p + r"\(\s*(?:\d*'s?[bdh]0*)?1\s*\)", stmt)]
        if bad:
            inst = re.search(r"(\w+)\s*\(\s*\.(?=[a-z])", stmt)
            out.append(f"{inst.group(1) if inst else '?'} ({', '.join(bad)})")
    return out


def require_hold(die, tn, text, env=None):
    """KV die: a type whose link takes the HOST's boot request without a hold loses its only epoch strobe when the ROM die is
    still in reset.  -> None, or the warning of a trial bind that names the override; stops otherwise, full and scoped alike,
    because kits are made from scoped binds."""
    kv = die == "qwen_kvsys"
    msg = []
    bare = unheld_links(text) if kv else []
    if bare:
        msg.append(f"{tn}: {bare} starts the KV-ROM link without ot_pair_boot_hold; the epoch strobe goes out once and is lost while the ROM "
                   "die is in reset (add partition_types[T].pair_cdc.boot_hold)")
    half = half_reset_links(text) if kv else []
    if half:
        msg.append(f"{tn}: {half} not 1 at the KV-ROM link; the ROM die relies on it that the link never resets alone "
                   "(set both in partition_types[T].leaf_params)")
    if not msg:
        return None
    msg = "; ".join(msg)
    if (os.environ if env is None else env).get("OT_PAIR_NO_HOLD_TRIAL") == "1":
        return msg + " -- OT_PAIR_NO_HOLD_TRIAL=1: trial, DO_NOT_COUNT"
    raise PairCdcError(msg + "; a trial bind that is never counted may set OT_PAIR_NO_HOLD_TRIAL=1")


def port_text(direction, name):
    """one port declaration, in the form of the binder's bump ports: the kit's pin placer names a pad pin `name[0]`."""
    return f"{direction:6} wire [0:0] {name}"


def die_ports(types, members):
    """-> [(partition, direction, name)] of the clock / reset receiver, for the die top.  At most one per die."""
    out = [(p, d, n) for p in sorted(members) if (types[p].get("pair_cdc") or {}).get("ckrst") for d, n in CKRST_PORTS]
    if len(out) > len(CKRST_PORTS):
        raise PairCdcError(f"ckrst: more than one receiver on the die: {sorted({p for p, _, _ in out})}")
    return out
