#!/usr/bin/env python3
"""KV-ROM pair link, die side of the crossing (plan partition_types[T].pair_cdc; absent = byte-identical text).

{"elastic_depth": 16,
 "cells": [{"inst": "u_d5_bump_fwd_epoch_o", "cell": "ot_pair_strobe_rx"}, ...],
 "ckrst": {"inst": "u_kv_ckrst", "flush": 512},
 "boot_hold": {"inst": "u_pair_boot_hold", "link": "u_d2d_kv", "rst_n": "i_host_link_rst_n_q[0]", "rom_rst_n": "i_host_die_rst_n_q[0]"},
 "start_out": {"inst": "u_qc_start", "face": "u_sys_face"},
 "rom_out": {"inst": "u_pair_rom_out", "rom_rst_n": "i_host_die_rst_n_q[0]", "fwd_epoch": "d5_d2d_kv_fwd_epoch[0]",
             "fwd_lrst_n": "d5_d2d_kv_fwd_link_rst_n[0]"}}

cells   an emitted delay `ot_dp_dly #(.W(w), .D(d)) <inst> (...)` becomes `<cell> #(.W(w), .D(d)) <inst> (...)`: same ports, same
        depth, same instance name (rtl/qwen_split/ot_pair_ctl_cdc.sv).  A row that matches no such delay is an error, never a no-op.
ckrst   one ot_pair_ckrst_rx (rtl/qwen_split/ot_pair_ckrst_rx.sv): the forwarded clock and reset pads come in, the root of the
        die clock tree and the root of the die reset spine go out.  Its flops run on the partition's `clk`; it has no other reset.
boot_hold  (KV die) one ot_pair_boot_hold (rtl/qwen_split/ot_pair_boot_hold.sv) in front of the link end's host_boot_begin: the first
        epoch strobe waits until the ROM die has left reset.  rst_n / rom_rst_n name signals of the bound text.
start_out  (ROM die) one ot_qc_start_out (rtl/qwen_split/ot_qc_start_out.sv): the face's boot_ok_o becomes the registered output
        qc_start_o, the die-wide START.  The row and the type's pad qc_start_o belong together; one without the other stops the bind.
rom_out    (KV die) one ot_pair_rom_out (rtl/qwen_split/ot_pair_rom_out.sv): the four levels the ROM die needs beside the UCIe macro
        become outputs, and the package's die reset comes in once more beside them (bump_die_rst_n_i, no path across the die).
        fwd_epoch must come from an ot_pair_strobe_tx row of the same type; the ot_dp_dly that ends in fwd_lrst_n gives its last
        register to the cell (one stage less, same date at the pad).  Optional "ck": the clock pin that leaves (default clk),
        "stages": edges from rom_rst_n to its pad.  The row and the type's five pads belong together.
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

ROM_OUT_PORTS = (("input", "bump_die_rst_n_i"), ("output", "bump_rom_ck_o"), ("output", "bump_rom_rst_n_o"),
                 ("output", "bump_rom_fwd_epoch_o"), ("output", "bump_rom_fwd_lrst_n_o"))

START_PORT, START_OK = ("output", "qc_start_o"), "boot_ok_o"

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
    so = row.get("start_out")
    if so:
        text = _start_out(text, so)
    ro = row.get("rom_out")
    if ro:
        text = _rom_out(text, ro)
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
    check_start_pad("this type", t)
    check_rom_pads("this type", t)
    if t["pair_cdc"].get("start_out"):
        check_face(text, t["pair_cdc"]["start_out"], base, ab.get("rtl_roots", ["rtl"]), ab.get("files", []), ab.get("prefer", []))
    return apply(text, t["pair_cdc"])


def check_start_pad(who, t):
    """the plan's pad qc_start_o and the row start_out: both or neither"""
    row = bool((t.get("pair_cdc") or {}).get("start_out"))
    pad = [p for p in t.get("pads") or [] if p["name"] == START_PORT[1]]
    if row != bool(pad):
        raise PairCdcError(f"start_out: {who} has the {'row' if row else 'pad ' + START_PORT[1]} but not the {'pad ' + START_PORT[1] if row else 'row'}")
    if pad and (len(pad) != 1 or pad[0]["dir"] != "out" or pad[0]["width"] != 1):
        raise PairCdcError(f"start_out: {who}: the pad {START_PORT[1]} must be one output of width 1")


def check_rom_pads(who, t):
    """the plan's five pads of rom_out and the row: both or neither"""
    row, want = bool((t.get("pair_cdc") or {}).get("rom_out")), {n: d for d, n in ROM_OUT_PORTS}
    pads = [p for p in t.get("pads") or [] if p["name"] in want]
    if not row and pads:
        raise PairCdcError(f"rom_out: {who} has the pad(s) {[p['name'] for p in pads]} but not the row")
    if row and (sorted(p["name"] for p in pads) != sorted(want) or
                any(p["width"] != 1 or not want[p["name"]].startswith(p["dir"]) for p in pads)):
        raise PairCdcError(f"rom_out: {who} needs the pads {want}, each once with width 1; it has "
                           f"{[(p['name'], p['dir'], p['width']) for p in pads]}")


def _signal(text, key, name):
    if not re.search(r"^\s*(?:input\s+|output\s+)?wire\b[^;\n]*\b" + re.escape(name.split("[")[0]) + r"\b", text, re.M):
        raise PairCdcError(f"rom_out: {key} {name} is no signal of this type")


def _rom_out(text, ro):
    for n in [n for _, n in ROM_OUT_PORTS] + [ro["inst"]]:
        if re.search(r"\b" + re.escape(n) + r"\b", text):
            raise PairCdcError(f"rom_out: the name {n} is already used in this type")
    ck = ro.get("ck", "clk")
    for k, n in (("ck", ck), ("rom_rst_n", ro["rom_rst_n"]), ("fwd_epoch", ro["fwd_epoch"]), ("fwd_lrst_n", ro["fwd_lrst_n"])):
        _signal(text, k, n)
    if not re.search(r"\bot_pair_strobe_tx\b[^;]*\.q\(" + re.escape(ro["fwd_epoch"].split("[")[0]) + r"\)", text):
        raise PairCdcError(f"rom_out: fwd_epoch {ro['fwd_epoch']} is not the output of an ot_pair_strobe_tx (cells row)")
    dly = re.compile(r"(\bot_dp_dly #\(\.W\(1\), \.D\()(\d+)(\)\) \w+ \([^;]*\.q\(" + re.escape(ro["fwd_lrst_n"].split("[")[0]) + r"\)\);)")
    hit = dly.findall(text)
    if len(hit) != 1 or int(hit[0][1]) < 2:
        raise PairCdcError(f"rom_out: fwd_lrst_n {ro['fwd_lrst_n']} must be the output of one ot_dp_dly of width 1 and depth >= 2")
    text = dly.sub(lambda m: f"{m.group(1)}{int(m.group(2)) - 1}{m.group(3)}", text)
    port = re.compile(r"^    input  wire clk\b", re.M)
    if len(port.findall(text)) != 1 or len(re.findall(r"^endmodule\b", text, re.M)) != 1:
        raise PairCdcError("rom_out: expected one module with one plain `clk` input")
    text = port.sub(lambda m: "".join(f"    {port_text(d, n)},\n" for d, n in ROM_OUT_PORTS) + m.group(0), text)
    call = (f"    (* keep = \"true\" *) ot_pair_rom_out #(.STG({ro.get('stages', 6)})) {ro['inst']} (.clk(clk), .ck_i({ck}), "
            f".por_n_i(bump_die_rst_n_i), .rom_rst_n_i({ro['rom_rst_n']}), .fwd_epoch_i({ro['fwd_epoch']}), .fwd_lrst_n_i({ro['fwd_lrst_n']}), "
            ".rom_ck_o(bump_rom_ck_o), .rom_rst_n_o(bump_rom_rst_n_o), .fwd_epoch_o(bump_rom_fwd_epoch_o), "
            ".fwd_lrst_n_o(bump_rom_fwd_lrst_n_o));\n")
    return re.sub(r"^endmodule\b", lambda m: call + m.group(0), text, flags=re.M)


def _face_pat(face):
    return re.compile(r"^    (\w+)((?: #\([^;]*?\))? " + re.escape(face) + r" \()([^;]*?)(\n?[ ]*\);)", re.M | re.S)


def check_face(text, so, root, roots=("rtl",), files=(), prefer=()):
    """the face source the bind selects must have the boot result as a port (a tree with the older face stops here, not in the kit)"""
    import bind_elab as E
    root = Path(root)
    hit = _face_pat(so["face"]).findall(text)
    if len(hit) != 1:
        raise PairCdcError(f"start_out: {len(hit)} instance(s) {so['face']}, expected exactly 1")
    f, _ = E.pick(E.module_index(list(roots), list(files), root), hit[0][0], [str(p) if Path(p).is_absolute() else str(root / p) for p in prefer])
    if not f or not re.search(r"\boutput\s+(?:wire\s+)?" + START_OK + r"\b", E.module_body(f, hit[0][0])):
        raise PairCdcError(f"start_out: {hit[0][0]} ({f}) has no output {START_OK} (mk_glue_start_out.py adds it)")


def _start_out(text, so):
    q, name = so["inst"] + "_ok", START_PORT[1]
    for n in (name, so["inst"], q, START_OK):
        if re.search(r"\b" + re.escape(n) + r"\b", text):
            raise PairCdcError(f"start_out: the name {n} is already used in this type")
    pat = _face_pat(so["face"])
    hit = pat.findall(text)
    if len(hit) != 1:
        raise PairCdcError(f"start_out: {len(hit)} instance(s) {so['face']}, expected exactly 1")
    pins = dict(re.findall(r"\.(ck|rst_n)\(([^()]+)\)", hit[0][2]))
    port = re.compile(r"^    input  wire clk\b", re.M)
    if set(pins) != {"ck", "rst_n"} or len(port.findall(text)) != 1 or len(re.findall(r"^endmodule\b", text, re.M)) != 1:
        raise PairCdcError("start_out: expected one module with one plain `clk` input and a face with .ck() and .rst_n()")
    text = pat.sub(lambda m: f"    wire {q};\n    {m.group(1)}{m.group(2)}{m.group(3)},\n        .{START_OK}({q}){m.group(4)}", text)
    text = port.sub(lambda m: f"    {port_text(*START_PORT)},\n" + m.group(0), text)
    call = (f"    (* keep = \"true\" *) ot_qc_start_out {so['inst']} (.clk({pins['ck'].strip()}), .rst_n({pins['rst_n'].strip()}), "
            f".boot_ok_i({q}), .start_o({name}));\n")
    return re.sub(r"^endmodule\b", lambda m: call + m.group(0), text, flags=re.M)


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
    new = (f"    wire {q};\n    (* keep = \"true\" *) ot_pair_boot_hold #(.HOLD({bh.get('hold', 2048)})) {bh['inst']} (.clk(clk), .rst_n({bh['rst_n']}), "
           f".rom_rst_n({bh['rom_rst_n']}), .req_i({hit[0][1].strip()}), .go_o({q}));\n")
    return pat.sub(lambda m: new + m.group(1) + q + m.group(3), text)


def port_text(direction, name):
    """one port declaration, in the form of the binder's bump ports: the kit's pin placer names a pad pin `name[0]`."""
    return f"{direction:6} wire [0:0] {name}"


def die_ports(types, members):
    """-> [(partition, direction, name)] of the clock / reset receiver and the START output, for the die top.  At most one of each per die."""
    out = [(p, d, n) for p in sorted(members) if (types[p].get("pair_cdc") or {}).get("ckrst") for d, n in CKRST_PORTS]
    if len(out) > len(CKRST_PORTS):
        raise PairCdcError(f"ckrst: more than one receiver on the die: {sorted({p for p, _, _ in out})}")
    for p in sorted(members):
        check_start_pad(p, types[p])
        check_rom_pads(p, types[p])
    so = [(p, *START_PORT) for p in sorted(members) if (types[p].get("pair_cdc") or {}).get("start_out")]
    if len(so) > 1:
        raise PairCdcError(f"start_out: more than one START source on the die: {[p for p, _, _ in so]}")
    ro = [p for p in sorted(members) if (types[p].get("pair_cdc") or {}).get("rom_out")]
    if len(ro) > 1:
        raise PairCdcError(f"rom_out: more than one source of the ROM die's clock and reset on the die: {ro}")
    return out + so + [(p, d, n) for p in ro for d, n in ROM_OUT_PORTS]
