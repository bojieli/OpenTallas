#!/usr/bin/env python3
"""Count the register stages of one elaborated S81 service slice and compare them with the common stage set.

  svc_stage_count.py --netlist KIT/1_synth_odb.v [...] --slice even --srxa 0x458A [--bits svc_stage_bits.json]      for a synthesised block
  svc_stage_count.py --flat FLAT.il --merged MERGED.il --top MODULE [--srxa N] [--set NAME=N ...] [--json OUT]

FLAT is the slice flattened to single-bit flops without unused ones (yosys: proc; flatten; memory_map of the
delay lines; simplemap; opt_clean), MERGED the same
after opt_merge + opt_clean, i.e. after synthesis has folded flops that carry equal values.  Exit 1 when a stage count differs from the set, or when the merge removed a register of
a stage group that is not explained (EXPLAINED below: names and the reason).  All 16 slices of a die share one schedule, so every
slice, odd or even, must print the same counts.
"""
import argparse
import collections
import json
import re
import sys

SET = dict(SRX=16, XSX=12, PVX=13, SRL=16, WTX=12, TGX=10, LSX=15, SETAP_D=18, PTAP_D=14, SELX=15, PBX=15, MWX=13, EIX=24)
FF = re.compile(r"^\$(_?S?A?DFF|_?ALDFF|dffsr|_?DFFSR)", re.I)
SIG = re.compile(r"([\\$]\S+)(?: \[(\d+)(?::(\d+))?\])?")
# (group, name pattern relative to the slice, how the depth is read)
#   index: number of distinct values of the marked index;  line:W: bits of one delay line / W
RULES = [
    ("SRX", r"u_eng\.g_srx\.g_st\[(\d+)\]\.g_n\[\d+\]\.g_r\.d$", "index"),
    ("SRX", r"u_eng\.g_srx\.g_lt\.g_st\[(\d+)\]\.g_n\[\d+\]\.g_r\.w$", "index"),
    ("XSX", r"u_eng\.g_v1\.g_xsc\[(?P<k>\d+)\]\.g_s\[(\d+)\]\.y$", "tile"),
    ("PVX", r"u_eng\.g_pvx\.g_k\[(?P<k>\d+)\]\.g_s\[(\d+)\]\.y$", "index"),
    ("PVX", r"u_eng\.g_pvx\.v$", "line:1"),
    ("SELX", r"g_selx\.v$", "line:1"),
    ("SELX", r"g_selx\.u_d\.g_reg\.r\[\d+\]$", "sum:512"),
    ("MWX", r"g_mwx\.g_s\[(\d+)\]\.v$", "index"),
    ("EIX", r"g_eix\.g_([ab]\[\d+\])\.[cv]$", "index"),
    ("SRL", r"u_smh\.u_lv\..*line$", "line:4"),
    ("SRL", r"u_smh\.u_ld\..*line$", "line:1024"),
    ("SRL", r"u_smh\.u_od\..*line$", "line:256"),
    ("SRL", r"u_smh\.u_ov\..*line$", "line:1"),
    ("SRL", r"u_smh\.u_fv\..*line$", "line:8"),
    ("SRL-2", r"u_smh\.u_mv\..*line$", "line:6"),
    ("WTX", r"g_wtx\.g_s\[(\d+)\]\.(?:g_r\.d|g_k\.u_d)$", "index"),
    ("TGX", r"u_tgt\.g_rdx\.xv$", "line:1"),
    ("TGX", r"u_tgt\.g_rdx\.u_d\.g_reg\.r\[\d+\]$", "sum:256"),
    ("LSX", r"g_lsx\.g_s\[(\d+)\]\.d$", "index"),
    ("SETAP_D", r"g_setap\[(\d+)\]\.d$", "index"),
    ("PTAP_D", r"g_ptap\[(\d+)\]\.d$", "index"),
    ("PBX", r"g_pbx\.v$", "line:1"),
    ("PBX", r"g_pbx\.u_d\.g_reg\.r\[\d+\]$", "sum:256"),
]
# kept-hierarchy registers: instances of ot_hdc_v41x_kreg, which no merge can fold
KREG = [
    ("MWX", r"g_mwx\.g_s\[(\d+)\]\.u_[qprs]$", 4), ("EIX row index", r"g_eix\.g_a\[(\d+)\]\.g_n\[\d+\]\.u_rc$", 4),
    ("LSX valid", r"g_lsx\.g_h\[\d+\]\.g_s\[(\d+)\]\.u_v$", 8), ("LSX tag", r"g_lsx\.g_h\[\d+\]\.g_s\[(\d+)\]\.u_t$", 8),
    ("SRX controls", r"g_srx\.g_st\[(\d+)\]\.g_n\[0\]\.g_r\.g_k\.u_c$", 1),
    ("SRL skip word", r"u_smh\.g_skc\[(\d+)\]\.u_r$", 1), ("SRL lane copies", r"u_smh\.g_kl\[(\d+)\]\.u_[vd][12]$", 4),
    ("SRL divide copies", r"u_smh\.g_kp\[(\d+)\]\.u_[vd][12]$", 4),
]
TILE_KREG = [("SRX load valid", r"g_trep\[\d+\].*\.g_kv\.g_l\[\d+\]\.u_lv$", 0), ("SRX issue valid", r"g_trep\[\d+\].*\.g_kv\.g_i\[\d+\]\.u_iv$", 0),
             ("SRX tile controls", r"g_trep\[\d+\].*\.g_s\[\d+\]\.u_c$", 0)]
FACE_KREG = r"g_do\[\d+\]\.g_on\.g_k\[\d+\]\.u_[vd][01]$"
KREG_FIX = {"EIX row index": 9, "SRL lane copies": 8, "SRL divide copies": 4}
KREG_DEPTH = {"MWX": "MWX", "LSX valid": "LSX", "LSX tag": "LSX", "SRL skip word": "SRL", "SRX controls": "SRX"}
EXPLAINED = [
    (r"u_smh\.u_(tv|td|rv|rd|tdd|mv|md|mp)\.", "the shared SRL chains run in parallel to the chains of the root and the operand row: "
     "same value, same depth, the copies that matter are the kept ones at the end"),
]


def load(path, top):
    """-> (wire widths, [(name, bit)] of every flop output, kreg instance names) of the flattened module"""
    wid, ffs, kregs, inside, typ, inst = {}, set(), [], False, None, None
    with open(path) as f:
        for line in f:
            if line.startswith("module "):
                inside = line.split()[1] == "\\" + top
            elif not inside:
                continue
            elif line.startswith("  wire "):
                m = re.search(r"\bwidth (\d+)\b", line)
                wid[line.split()[-1]] = int(m[1]) if m else 1
            elif line.startswith("  cell "):
                typ, inst = line.split()[1:3]
                if "ot_hdc_v41x_kreg" in typ:
                    kregs.append(inst.lstrip("\\"))
            elif line.startswith("    connect \\Q ") and FF.match(typ or ""):
                for n, hi, lo in SIG.findall(line.split(None, 2)[2]):
                    h = int(hi) if hi else wid.get(n, 1) - 1
                    for b in range(int(lo) if lo else (h if hi else 0), h + 1):
                        ffs.add((n.replace("$flatten", "").replace("$memory", "").replace("\\", ""), b))
    if not wid:
        raise SystemExit(f"{path}: module {top} not found")
    return ffs, kregs


def srxa_depth(srxa, srx, k):
    a = (srxa >> (4 * k)) & 15
    return srx - (a or srx)


def trunk(srxa, srx):
    """the relay trunk ends at the deepest tap of the four tiles; synthesis removes the stages behind it"""
    return max((srxa >> (4 * k)) & 15 or srx for k in range(4))


def count(flat, kregs, want, srxa):
    bits = collections.Counter(n for n, _ in flat)
    bits.update(kregs)                               # an instance counts once: only the stage index is read from it
    rows, bad = [], 0
    for group, pat, how in RULES:
        rx, hit = re.compile(pat), collections.defaultdict(set)
        total = 0
        for n, c in bits.items():
            m = rx.search(n)
            if not m:
                continue
            total += c
            k = m.groupdict().get("k")
            idx = [g for g in m.groups() if g is not None and g != k] or [m.groups()[-1]] if m.groups() else [n]
            hit[k].add(idx[-1])
        base = group.split("-")[0]
        need = (trunk(srxa, want["SRX"]) if group == "SRX" else want[base]) - (2 if group == "SRL-2" else 0)
        if how in ("index", "tile"):
            got = {k: len(v) for k, v in hit.items()} or {None: 0}
            exp = {k: need + (srxa_depth(srxa, want["SRX"], int(k)) if how == "tile" else 0) for k in got}
            ok = got == exp and (how != "tile" or len(got) == 4)
            got, exp = sorted(got.values()), sorted(exp.values())
            got, exp = (got[0], exp[0]) if len(set(got)) == 1 and len(set(exp)) == 1 else (got, exp)
        else:
            w = int(how.split(":")[1])
            got, exp = total / w, need
            got = int(got) if got == int(got) else round(got, 3)
            ok = got == exp
        rows.append(dict(group=group, where=pat, stages=got, expected=exp, bits=total, ok=ok))
        bad += not ok
    tiles = sum((srxa >> (4 * k)) & 15 or want["SRX"] for k in range(4))
    for name, pat, _ in TILE_KREG:
        n = sum(bool(re.search(pat, i)) for i in kregs)
        rows.append(dict(group=name + " (kept)", where=pat, stages=n, expected=tiles, bits=None, instances=n, ok=n == tiles))
        bad += n != tiles
    n = sum(bool(re.search(FACE_KREG, i)) for i in kregs)       # 8 per child face, 1 .. 4 faces by the slice's place in the tree
    rows.append(dict(group="stream child faces (kept)", where=FACE_KREG, stages=n / 8, expected="0 .. 4 faces", bits=None, instances=n, ok=n % 8 == 0 and n <= 32))
    bad += not rows[-1]["ok"]
    for name, pat, per in KREG:
        rx, idx, n = re.compile(pat), set(), 0
        for i in kregs:
            m = rx.search(i)
            if m:
                idx.add(m[1]); n += 1
        need = trunk(srxa, want["SRX"]) if name == "SRX controls" else want.get(KREG_DEPTH.get(name, ""), len(idx))
        ok = n > 0 and len(idx) == need and n == per * len(idx)
        rows.append(dict(group=name + " (kept)", where=pat, stages=len(idx), expected=need, bits=None, instances=n, ok=ok))
        bad += not ok
    return rows, bad


def canon(name):
    return re.sub(r"[^A-Za-z0-9]+", "_", name)


def canon_rx(pat):
    """a RULES / KREG pattern for the names of a mapped netlist, where bind and synthesis turn every separator into '_'"""
    p = pat.replace(r"\.(?:g_r\.d|g_k\.u_d)$", r"_(?:g_r_d|g_k_u_d)$").replace(r"\..*line$", r"_(?:\w+_)?line$").replace(r"\[", "_").replace(r"\]", "")
    p = p.replace(r".*\.", r"\w*_").replace(r"\.", "_").replace("(?P<k>", "(?P<k>")
    p = p.replace(r"u_d_g_reg_r_\d+", r"u_d_(?:g_reg_r_\d+|q)")       # the last stage of a delay line carries the name of its output
    return re.compile(r"(?:^|_)" + p.lstrip("_").replace("$", r"(?:_q)?$"))


def netlist(paths):
    """registers of mapped netlists (1_synth_odb.v) -> {canonical register name: set of bits}"""
    regs = collections.defaultdict(set)
    rx = re.compile(r"^\s*DFF\w+\s+\\?(\S+?)(?:\[(\d+)\])?(?:\$_\w+_)?\s*\(")
    for p in paths:
        with open(p) as f:
            for line in f:
                m = rx.match(line) if "DFF" in line else None
                if m:
                    regs[canon(m[1]).replace("_driver_", "_")].add(int(m[2] or 0))
    return regs


def count_netlist(regs, want, srxa):
    """per group (stages found, expected, bits); a group without any register is reported as absent (ok None)"""
    rows, bad = [], 0
    for group, pat, how in RULES:
        rx, hit, bits = canon_rx(pat), collections.defaultdict(set), 0
        for n, b in regs.items():
            m = rx.search(n)
            if not m:
                continue
            bits += len(b)
            if how.startswith("line"):
                hit[None].update(range(max(b) // int(how.split(":")[1]) + 1))
            elif how.startswith("sum"):
                hit[None].add(n)
            else:
                k = m.groupdict().get("k")
                hit[k].add([g for i, g in enumerate(m.groups(), 1) if g is not None and i != rx.groupindex.get("k")][-1])
        if not hit:
            rows.append(dict(group=group, where=pat, stages=None, ok=None, bits=0))
            continue
        need = (trunk(srxa, want["SRX"]) if group == "SRX" else want[group.split("-")[0]]) - (2 if group == "SRL-2" else 0)
        got = {k: len(v) for k, v in hit.items()}
        exp = {k: need + (srxa_depth(srxa, want["SRX"], int(k)) if how == "tile" else 0) for k in got}
        rows.append(dict(group=group, where=pat, stages=sorted(got.values()), expected=sorted(exp.values()), bits=bits, ok=got == exp))
        bad += got != exp
    tiles = sum((srxa >> (4 * k)) & 15 or want["SRX"] for k in range(4))
    for name, pat, total in TILE_KREG + [(n, p, None) for n, p, _ in KREG]:
        rx, inst, idx, bits = canon_rx(pat), set(), set(), 0
        per = next((c for n, _, c in KREG if n == name), None)
        for n, b in regs.items():
            m = rx.search(n)
            if m:
                inst.add(n); bits += len(b)
                idx.update(m.groups()[:1])
        if not inst:
            rows.append(dict(group=name + " (kept)", where=pat, stages=None, ok=None, bits=0))
            continue
        need = tiles if per is None else trunk(srxa, want["SRX"]) if name == "SRX controls" else per * (want[KREG_DEPTH[name]] if name in KREG_DEPTH else KREG_FIX[name])
        rows.append(dict(group=name + " (kept)", where=pat, stages=len(inst), expected=need, bits=bits, ok=len(inst) == need))
        bad += len(inst) != need
    return rows, bad


def cut_row(names, odd):
    """the attention seam of an odd slice (dsdv_svc_att_cut around the attention share): its registers must exist there and nowhere else"""
    n = sum(bool(re.search(r"(?:^|[._])u_att[._]u_a[._]", x)) for x in names)
    ok = (n > 0) == odd
    print(("ok   " if ok else "BAD  ") + f"attention seam wrapper: {'present' if n else 'absent'}, expected {'present (odd slice)' if odd else 'absent (even slice)'}")
    return ok


def main_netlist(a, want):
    regs = netlist(a.netlist)
    rows, bad = count_netlist(regs, want, a.srxa)
    bad += not cut_row(regs, a.slice == "odd")
    ref = json.load(open(a.bits)) if a.bits else {}
    for r in rows:
        if r["ok"] is None:
            bad += not a.partial
            print(("--   " if a.partial else "BAD  ") + f"{r['group']:26} not in this netlist")
            continue
        e = ref.get(r["group"] + "|" + r["where"])
        if isinstance(e, dict):                          # bits a stage: groups whose number of stages follows the slice type's taps
            e = e["per_stage"] * sum(r["expected"] if isinstance(r["expected"], list) else [r["expected"]])
        low = e is not None and r["bits"] < 0.98 * e
        bad += low
        print(("ok   " if r["ok"] and not low else "BAD  ") + f"{r['group']:26} " + ("instances" if "kept" in r["group"] else "stages")
              + f" {r['stages']} expected {r['expected']} bits {r['bits']}" + (f" reference {e}" if e is not None else ""))
    print("note: the softmax root's own delay lines (u_smh.u_tdd, u_td, u_tv, u_rd, u_rv) share the trunk u_mp / u_md / u_mv by design; "
          "the lane and divide cores take the kept copies g_kl / g_kp")
    found = sum(r["ok"] is not None for r in rows)
    if not found:
        bad += 1
        print("no stage register found: wrong netlist, or the block was bound without the stage set")
    print("PASS" if not bad else f"FAIL ({bad})")
    if a.json:
        with open(a.json, "w") as f:
            json.dump(dict(netlist=a.netlist, set=want, srxa=a.srxa, rows=rows, ok=not bad), f, indent=1)
    return 1 if bad else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--flat")
    ap.add_argument("--merged")
    ap.add_argument("--top")
    ap.add_argument("--netlist", nargs="+", metavar="1_synth_odb.v", help="mapped netlist(s) of one slice after synthesis (all blocks of a split slice together)")
    ap.add_argument("--partial", action="store_true",
                    help="the netlist holds only a part of the slice (one half): stage groups that are absent are named, not failed.  "
                         "Then the other half has to be counted too")
    ap.add_argument("--bits", help="reference bits per group, svc_stage_bits.json; a group more than 2 %% below it fails (folded registers)")
    ap.add_argument("--srxa", type=lambda x: int(x, 0), default=0, help="the slice type's OT_SVC_SRXA")
    ap.add_argument("--slice", choices=("odd", "even"), required=True, help="odd slices carry the attention seam wrapper (one register more each way)")
    ap.add_argument("--set", nargs="*", default=[], metavar="NAME=N")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    want = dict(SET)
    for s in a.set:
        k, v = s.split("=")
        want[k] = int(v)
    if a.netlist:
        return main_netlist(a, want)
    if not (a.flat and a.merged and a.top):
        ap.error("give --netlist, or --flat, --merged and --top")
    flat, k0 = load(a.flat, a.top)
    merged, k1 = load(a.merged, a.top)
    rows, bad = count(flat, k0, want, a.srxa)
    bad += not cut_row({n for n, _ in flat}, a.slice == "odd")
    pats = [re.compile(p) for _, p, _ in RULES] + [re.compile(r"\.g_(srx|trep|xsc|pvx|selx|mwx|eix|wtx|rdx|lsx|setap|ptap|pbx)[\[.]|^u\.g_(wtx|lsx|setap|ptap|pbx)[\[.]|^u\.g_do\[|u_smh\.u_(tv|td|rv|rd|tdd|mv|md|mp)\.")]
    lost = collections.Counter(re.sub(r"\[\d+\]", "[*]", n) for n, _ in flat - merged if any(p.search(n) for p in pats))
    un = {n: c for n, c in lost.items() if not any(re.search(p, n) for p, _ in EXPLAINED)}
    for r in rows:
        print(("ok  " if r["ok"] else "BAD ") + f"{r['group']:24} stages {r['stages']} expected {r['expected']} "
              + (f"bits {r['bits']}" if r["bits"] is not None else f"instances {r['instances']}"))
    print(f"kept registers before / after the merge: {len(k0)} / {len(k1)}")
    for n, c in sorted(lost.items(), key=lambda x: -x[1]):
        print(("merged, explained " if n not in un else "MERGED ") + f"{c} bits {n}")
    print(f"flops before / after the merge: {len(flat)} / {len(merged)}")
    if len(merged) >= len(flat):
        bad += 1
        print("BAD  the merge folded nothing at all: not a merged netlist")
    bad += len(un) + (len(k0) != len(k1))
    print("PASS" if not bad else f"FAIL ({bad})")
    if a.json:
        with open(a.json, "w") as f:
            json.dump(dict(top=a.top, set=want, srxa=a.srxa, rows=rows, lost=lost, unexplained=un, kept=[len(k0), len(k1)], ok=not bad), f, indent=1)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
