#!/usr/bin/env python3
"""LEC-FLOP-SCAN (read-only): flop classes of a gate netlist against the clock edges / latches its RTL declares.

lec.py before FLOP-ATTR-1 (PR #1191) ignored the clock edge of a matched register, so a netlist that holds negative-edge
flops (ASAP7 DFFLQN / SDFL...) although the RTL has no falling-edge clock is a suspect EQUIVALENT.  The cheap check, no LEC run:

  gate netlist   count the ASAP7 sequential instances per class: pos (DFFH* DFFASRH* SDFH*), neg (DFFL* SDFL*),
                 latch (DLL* DHL*), other (ICG*, unknown DFF*)
  kit RTL        VERILOG_FILES of kit/config.mk: falling-edge clock terms (`negedge x` that is the only edge term or a clock-like name,
                 or a direct DFFL* instance) and latch usage (always_latch, ot_dp_lk, DLL/DHL instances)
  verdict        OK          no negative-edge flop in the netlist, or one with a cause in the RTL
                 SUSPICIOUS  negative-edge flops and no falling-edge clock / DFFL instance in the RTL
                 UNREACHABLE netlist (or, when negative-edge flops exist, the RTL) not readable here
The scan reads files only and writes nothing but its stdout table.

    lec_flop_class_scan.py UNITS.tsv > table.tsv       UNITS.tsv: unit<TAB>record path<TAB>lec.json path[<TAB>netlist<TAB>kit]  (# comments)
    lec_flop_class_scan.py --netlist N.v [--kit KIT]    one netlist
"""
import argparse
import hashlib
import json
import mmap
import os
import re
import sys

SEQ = re.compile(rb"(?m)^[ \t]*(DFF\w+?|SDF\w+?|DHL\w+?|DLL\w+?|ICG\w+?)_ASAP7_75t_[RLS]+[ \t\r\n(]")
FLOP_EDGE = re.compile(r"^(?:DFFASR|DFF|SDF)([HL])")
COLUMNS = ["unit", "record", "lec_json", "netlist", "netlist_sha", "sha_check", "pos", "neg", "latch", "other",
           "rtl_negedge_clk", "rtl_latch", "rtl_files", "lec_verdict", "verdict", "note"]


def classify_cell(t):
    """ASAP7 cell base name (no _ASAP7 suffix) -> 'pos' | 'neg' | 'latch' | 'other'"""
    if t.startswith(("DHL", "DLL")):
        return "latch"
    m = FLOP_EDGE.match(t)
    if m:
        return "pos" if m.group(1) == "H" else "neg"
    return "other"


def count_netlist(path):
    """-> Counter of classes plus per-type counts {'pos': n, ...}, {cell type: n}"""
    cls, types = {"pos": 0, "neg": 0, "latch": 0, "other": 0}, {}
    with open(path, "rb") as f:
        if os.fstat(f.fileno()).st_size == 0:
            return cls, types
        with mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
            for m in SEQ.finditer(mm):
                t = m.group(1).decode()
                types[t] = types.get(t, 0) + 1
                cls[classify_cell(t)] += 1
    return cls, types


RESETLIKE = re.compile(r"rst|reset|clr|clear", re.I)
CLOCKLIKE = re.compile(r"clk|clock|(?:^|[._])ck(?:$|[._\d])", re.I)
COMMENT = re.compile(r"//[^\n]*|/\*.*?\*/", re.S)
SENS = re.compile(r"@\s*\(([^)]*)\)")
NEG_TERM = re.compile(r"\bnegedge\s+([\w.\[\]$]+)")
LATCH_USE = re.compile(r"\balways_latch\b|\bot_dp_lk\b|\bD[LH]Lx\d_ASAP7|\blatch\b\s*\(")
DIRECT_NEG = re.compile(r"\b(?:DFF|SDF)(?:ASR)?L\w*_ASAP7")


def rtl_usage(text):
    """RTL text -> (falling-edge clock terms, latch uses).  `negedge rst_n` / reset-like names are asynchronous
    resets, not clocks; a DFFL* instance is a falling-edge flop by itself."""
    t = COMMENT.sub(" ", text)
    neg = 0
    for lst in SENS.findall(t):
        has_pos = re.search(r"\bposedge\b", lst) is not None
        # beside a posedge term a negedge is an asynchronous reset unless its name is a clock; alone it is the clock
        neg += sum(1 for n in NEG_TERM.findall(lst)
                   if not RESETLIKE.search(n) and (CLOCKLIKE.search(n) or not has_pos))
    neg += len(DIRECT_NEG.findall(t))
    return neg, len(LATCH_USE.findall(t))


def kit_rtl_files(kit):
    """VERILOG_FILES of kit/config.mk with /work mapped to the kit -> (existing files, missing files)"""
    cfg = os.path.join(kit, "config.mk")
    have, miss = [], []
    try:
        txt = open(cfg, errors="replace").read()
    except OSError:
        return have, ["config.mk"]
    txt = re.sub(r"\\\n", " ", txt)
    m = re.search(r"(?m)^\s*(?:export\s+)?VERILOG_FILES\s*[:+?]?=\s*(.*)$", txt)
    if not m:
        return have, ["VERILOG_FILES"]
    for tok in m.group(1).split():
        p = os.path.join(kit, tok[len("/work/"):]) if tok.startswith("/work/") else tok
        (have if os.path.isfile(p) else miss).append(p)
    return have, miss


def decide(neg_flops, neg_rtl, rtl_known):
    """-> (verdict, note)"""
    if neg_flops == 0:
        return "OK", "no negative-edge flop in the netlist"
    if neg_rtl > 0:
        return "OK", f"{neg_flops} negative-edge flops; the RTL has {neg_rtl} falling-edge clock term(s)"
    if not rtl_known:
        return "UNREACHABLE", f"{neg_flops} negative-edge flops but the RTL is not readable"
    return "SUSPICIOUS", f"{neg_flops} negative-edge flops and no falling-edge clock in the RTL"


def scan_one(netlist, kit=None, want_sha=False, expect_sha=None):
    """-> dict with the COLUMNS fields that depend on files"""
    r = dict(netlist=netlist, netlist_sha="-", sha_check="-", pos=0, neg=0, latch=0, other=0, rtl_negedge_clk="-",
             rtl_latch="-", rtl_files="-", note="")
    if not netlist or not os.path.isfile(netlist):
        r.update(verdict="UNREACHABLE", note="netlist not found on this host")
        return r
    cls, _ = count_netlist(netlist)
    r.update(cls)
    if want_sha or expect_sha:
        h = hashlib.sha256()
        with open(netlist, "rb") as f:
            for blk in iter(lambda: f.read(1 << 22), b""):
                h.update(blk)
        r["netlist_sha"] = h.hexdigest()
        if expect_sha:
            r["sha_check"] = "match" if h.hexdigest() == expect_sha else "MISMATCH"
    neg_rtl, lat_rtl, known = 0, 0, False
    if kit:
        files, miss = kit_rtl_files(kit)
        known = bool(files) and not miss
        for p in files:
            n, l = rtl_usage(open(p, errors="replace").read())
            neg_rtl += n
            lat_rtl += l
        r["rtl_files"] = f"{len(files)}/{len(files) + len(miss)}"
        if files:
            r["rtl_negedge_clk"], r["rtl_latch"] = neg_rtl, lat_rtl
    r["verdict"], r["note"] = decide(cls["neg"], neg_rtl, known)
    if r["sha_check"] == "MISMATCH":
        r["note"] += "; netlist sha differs from lec.json"
    return r


def resolve(lec_json, record):
    """lec.json (+ the record path) -> (kit dir, netlist path) found on this host, else (None, expected path)"""
    try:
        rec = json.load(open(lec_json))
    except (OSError, ValueError):
        return None, None, {}
    nl = rec.get("netlist") or ""
    rel = nl[len("/work/"):] if nl.startswith("/work/") else None
    cands, d = [], os.path.dirname(os.path.abspath(lec_json))
    for base in (os.path.dirname(d), d, os.path.dirname(os.path.dirname(d)),
                 os.path.dirname(os.path.dirname(record)) if record else None, os.path.dirname(record) if record else None):
        if base and base not in cands:
            cands.append(base)
    for k in cands:
        if rel and os.path.isfile(os.path.join(k, rel)):
            return k, os.path.join(k, rel), rec
        if not rel and os.path.isfile(nl):
            return k, nl, rec
    return None, (os.path.join(cands[0], rel) if rel else nl), rec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("units", nargs="?")
    ap.add_argument("--netlist")
    ap.add_argument("--kit")
    ap.add_argument("--sha", action="store_true", help="sha256 every netlist (default: only to check lec.json's sha)")
    a = ap.parse_args(argv)
    out = sys.stdout
    out.write("\t".join(COLUMNS) + "\n")
    if a.netlist:
        r = scan_one(a.netlist, a.kit, a.sha)
        r.update(unit="-", record="-", lec_json="-", lec_verdict="-")
        out.write("\t".join(str(r.get(c, "-")) for c in COLUMNS) + "\n")
        return 1 if r["verdict"] == "SUSPICIOUS" else 0
    if not a.units:
        ap.error("UNITS.tsv or --netlist")
    bad = 0
    for ln in open(a.units):
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.rstrip("\n").split("\t")
        unit, record, lec, nl_over, kit_over = (f + ["", "", "", "", ""])[:5]
        kit, nl, rec = resolve(lec, record)
        if nl_over:                          # explicit netlist (and kit) of an archived record
            kit, nl = kit_over or kit, nl_over
        r = scan_one(nl, kit, a.sha, rec.get("netlist_sha256"))
        r.update(unit=unit, record=record, lec_json=lec, lec_verdict=rec.get("verdict", "-"))
        if not rec:
            r["note"] = "lec.json not readable on this host; " + r["note"]
        bad += r["verdict"] == "SUSPICIOUS"
        out.write("\t".join(str(r.get(c, "-")) for c in COLUMNS) + "\n")
        out.flush()
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
