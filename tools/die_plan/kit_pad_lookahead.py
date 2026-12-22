#!/usr/bin/env python3
"""SLE-CTL-RTL 12-22: pad look-ahead for a soft leaf of a bound kit (class PAD-LOOKAHEAD, 0 added cycles).

Measured cause (QC sle_ctl__cla4f6f12f, routed, TT -401.21 ps at 833 ps): the R8 alignment pad in front of u_rp ends in
the 7:1 strap tap mux, and ONE pad flop per bit then has to reach every reader of that bit through the leaf's own logic
(chd_q[519]/[518] -> 89 write-select AND3 over the block -> 1024 vtw mux bits -> the first lane station).  The pad stages
are spent as a straight shift chain in front of the leaf, where they shorten nothing.

Opt-in plan partition_types[T].pad_lookahead = [{"inst": "u_rp", "pre": 2, "nc": 536}, ...]  (absent = byte-identical kit
RTL).  For each row, in the private kit copy of the bound module:
  * the instance of a leaf module that has a look-ahead form (LEAVES below) is re-typed to that form with PRE = pre;
  * every R8 strap site that feeds an EARLY port of that leaf loses `pre` stages of its fixed common pad
    (`ot_dp_dly #(.W(W), .D(base)) u_<bank>_f` -> D = base - pre, a plain assign when that is 0).
The look-ahead form reads those ports `pre` cycles early and holds the last `pre` stages itself (one kept chain per
reader, select products registered), so pad + leaf depth per bit = base + count as before: the R8 table, the strap ties,
the ot_dp_dly_cnt banks (r8_strap_lec), bind_latency and every lane are untouched.  The leaf forms live beside this tool
(tools/die_plan/pad_lookahead/); bind.py kit-rtl writes them into the kit as kit_pad_lookahead.sv, a file of its own.
rtl/test/qwen_dv/s8/tb_rp1_la.sv proves the leaf form equal to the leaf behind the removed stages in every cycle; test_kit_pad_lookahead.py proves the
transformed text equal to the untransformed one on a bound-shaped module, for every strap count.

Fail closed (PadLookaheadError names the row): an instance or leaf module the text does not carry, a parameter override
on the instance, an early port bit that is not the output of an R8 strap site, a site whose fixed pad is shorter than
`pre`, a site that any other reader shares, a site that also feeds a bit that is not early.  A row is never dropped
silently.  A second application is a no-op (the instance already has the look-ahead form with the same parameters).
"""
import re
from pathlib import Path

SCHEMA = "opentallas.kit_pad_lookahead.v1"
HERE = Path(__file__).resolve().parent

# leaf module -> its look-ahead form.  early: ports read PRE cycles early over their full width; early_low: (port,
# parameter, min, max) = the low <parameter> bits of that port are early, the rest aligned.
LEAVES = {
    "qfd_dv_s8_rp1": dict(
        la="qfd_dv_s8_rp1_la", src="pad_lookahead/qfd_dv_s8_rp1_la.sv",
        early=("tw_we", "tw_kind", "tw_addr", "tw_data"), early_low=("chd_q", "PRE_NC", 520, 1038),
        widths=dict(chd_q=1038, tw_we=1, tw_kind=2, tw_addr=24, tw_data=1024), forbid=("w519_cp", "w518_cp")),
}

BANK_RE = re.compile(r"^([ \t]*)ot_dp_dly_cnt #\(\.W\((\d+)\), \.DMAX\((\d+)\)(?:, \.CW\(\d+\))?\) (\w+) \(\.clk\(clk\), "
                     r"\.strap_cnt\((\w+)\), \.d\((\w+)\), \.q\((\w+)\)\);", re.M)
FIX_RE = r"^([ \t]*)ot_dp_dly(?:_keep)? #\(\.W\((\d+)\), \.D\((\d+)\)\) (\w+) \(\.clk\(clk\), \.d\((.*?)\), \.q\(%s\)\);(.*)$"


class PadLookaheadError(ValueError):
    pass


def _span(txt, start):
    """index of the ')' that closes the '(' at txt[start]"""
    depth = 0
    for j in range(start, len(txt)):
        if txt[j] == "(":
            depth += 1
        elif txt[j] == ")":
            depth -= 1
            if depth == 0:
                return j
    return -1


def _ports(body):
    """{port: connection expression} of a named-port list"""
    out, i = {}, 0
    for m in re.finditer(r"\.(\w+)\s*\(", body):
        if m.start() < i:
            continue
        e = _span(body, m.end() - 1)
        if e < 0:
            raise PadLookaheadError("unbalanced port list")
        out[m.group(1)] = body[m.end():e].strip()
        i = e
    return out


def _items(expr):
    """connection expression -> [(wire, hi, lo)] LSB first; hi/lo None = the whole wire.  None when not plain."""
    e = expr.strip()
    parts = [e]
    if e.startswith("{") and e.endswith("}"):
        if "{" in e[1:-1]:
            return None
        parts = [x.strip() for x in e[1:-1].split(",")]
    out = []
    for x in reversed(parts):
        m = re.fullmatch(r"([A-Za-z_]\w*)(?:\s*\[\s*(\d+)\s*(?::\s*(\d+)\s*)?\])?", x)
        if not m:
            return None
        hi = int(m.group(2)) if m.group(2) is not None else None
        lo = int(m.group(3)) if m.group(3) is not None else hi
        out.append((m.group(1), hi, lo))
    return out


def _wire_width(txt, w):
    m = re.search(rf"^\s*(?:input\s+wire|output\s+wire|wire|reg)\s*(?:\[\s*(\d+)\s*:\s*(\d+)\s*\])?\s+{re.escape(w)}\s*[;,=]", txt, re.M)
    if not m:
        return None
    return abs(int(m.group(1)) - int(m.group(2))) + 1 if m.group(1) else 1


def apply(btxt, tn, rows, leaf_id, base=None):
    """-> (btxt, leaf source text, report or None).  rows = plan partition_types[T].pad_lookahead; leaf_id(inst) = the
    bound instance name of an as-built leaf; base = the directory holding the look-ahead leaf sources (default: beside
    this tool, because a kit source tree is a pinned snapshot that predates them and the runtime snapshot carries tools/
    only).  The leaf source is returned apart, never appended to btxt: bind.py reads the bound module's ports and
    instances from btxt by line pattern, and the ports of an appended module became bound-only pins of the kit wrapper
    (seen in the live replay of sle_ctl__cla4f6f12f: `ck`, `p1`, `tw_we`, `vtw_we`).  The caller writes it as a kit
    file of its own (kit_pad_lookahead.sv) and enters its modules (modules(text)) in the closure index."""
    if not rows:
        return btxt, "", None
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise PadLookaheadError("pad_lookahead must be a list of {inst, pre[, nc]} rows")
    base = Path(base) if base else HERE
    rep = dict(schema=SCHEMA, type=tn, rows=[], cycles_changed=0)
    append = []
    for r in rows:
        inst, pre = r.get("inst"), r.get("pre")
        name = f"pad_lookahead row {inst!r}"
        if not isinstance(inst, str) or not inst or not isinstance(pre, int) or isinstance(pre, bool) or pre < 1:
            raise PadLookaheadError(f"{name}: needs inst (leaf instance) and pre (integer >= 1)")
        iname = leaf_id(inst)
        m = re.search(rf"^([ \t]*)(\w+)([ \t]*#\((?:[^()]|\([^()]*\))*\))?[ \t]+{re.escape(iname)}[ \t]*\(", btxt, re.M)
        if not m:
            raise PadLookaheadError(f"{name}: no instance {iname} in the bound module")
        mod, param = m.group(2), m.group(3)
        fam = [k for k, v in LEAVES.items() if mod in (k, v["la"])]
        if not fam:
            raise PadLookaheadError(f"{name}: leaf module {mod} has no look-ahead form (known: {sorted(LEAVES)})")
        L = LEAVES[fam[0]]
        pport, pname, pmin, pmax = L["early_low"]
        end = _span(btxt, m.end() - 1)
        ports = _ports(btxt[m.end():end])
        if any(p in ports for p in L["forbid"]):
            raise PadLookaheadError(f"{name}: {iname} connects {[p for p in L['forbid'] if p in ports]}; that form has no look-ahead")
        # ---- the early bits of every port: LSB-first list of (port, wire, hi, lo)
        need = {p: L["widths"][p] for p in L["early"]}
        its = _items(ports.get(pport, ""))
        if its is None:
            raise PadLookaheadError(f"{name}: {iname}.{pport} is not a plain wire / slice / concatenation")
        nc = r.get("nc")
        if nc is None:                       # smallest whole-item prefix that covers the leaf's minimum
            acc = 0
            for w, hi, lo in its:
                acc += (hi - lo + 1) if hi is not None else (_wire_width(btxt, w) or 0)
                if acc >= pmin:
                    break
            nc = acc
        if not isinstance(nc, int) or isinstance(nc, bool) or not pmin <= nc <= pmax:
            raise PadLookaheadError(f"{name}: nc {nc!r} outside {pmin}..{pmax}")
        need[pport] = nc
        want = f"{L['la']} #(.PRE({pre}), .{pname}({nc}))"
        if mod == L["la"]:                   # second application
            if re.sub(r"\s+", "", param or "") != re.sub(r"\s+", "", want[len(L["la"]):]):
                raise PadLookaheadError(f"{name}: {iname} already has the look-ahead form with other parameters{param}")
            rep["rows"].append(dict(inst=inst, instance=iname, module=fam[0], la_module=L["la"], pre=pre, nc=nc, state="bound"))
            _leaf_src(append, base, L, name)
            continue
        if param:
            raise PadLookaheadError(f"{name}: {iname} carries a parameter override{param}; only the default form has a look-ahead form")
        use = {}                             # bank wire -> bits of it that feed early port bits
        for p, width in sorted(need.items()):
            if p not in ports:
                raise PadLookaheadError(f"{name}: {iname} has no .{p} connection")
            items = _items(ports[p])
            if items is None:
                raise PadLookaheadError(f"{name}: {iname}.{p} is not a plain wire / slice / concatenation")
            pos = 0
            for w, hi, lo in items:
                ww = _wire_width(btxt, w)
                if ww is None:
                    raise PadLookaheadError(f"{name}: {iname}.{p}: undeclared wire {w}")
                if hi is None:
                    hi, lo = ww - 1, 0
                n = hi - lo + 1
                if pos < width:
                    if pos + n > width:
                        raise PadLookaheadError(f"{name}: {iname}.{p}[{width - 1}:0] ends inside {w}[{hi}:{lo}]: the early "
                                                "bits must be whole pad banks")
                    use.setdefault(w, set()).update(range(lo, hi + 1))
                elif w in use:
                    raise PadLookaheadError(f"{name}: pad bank {w} feeds early and aligned bits of {iname}.{p}")
                pos += n
            if pos < width:
                raise PadLookaheadError(f"{name}: {iname}.{p} is {pos} bit(s) wide, the leaf reads {width}")
        banks = {b.group(7): b for b in BANK_RE.finditer(btxt)}
        recs, edits = [], []
        for w, bits in sorted(use.items()):
            b = banks.get(w)
            if b is None:
                raise PadLookaheadError(f"{name}: {w} is not the output of an R8 strap-count bank (ot_dp_dly_cnt): no pad "
                                        "stage to take")
            W, dwire = int(b.group(2)), b.group(6)
            if bits != set(range(W)):
                raise PadLookaheadError(f"{name}: {iname} reads {len(bits)} of the {W} bits of bank {w} early; a bank moves whole")
            f = re.search(FIX_RE % re.escape(dwire), btxt, re.M)
            if not f:
                raise PadLookaheadError(f"{name}: bank {w} has no fixed common pad (ot_dp_dly ... .q({dwire})): pad 0 < pre {pre}")
            fb = int(f.group(3))
            if int(f.group(2)) != W:
                raise PadLookaheadError(f"{name}: fixed pad of {w} is {f.group(2)} bit(s) wide, the bank {W}")
            if fb < pre:
                raise PadLookaheadError(f"{name}: fixed common pad of {w} is {fb} stage(s) < pre {pre}")
            # no other reader: the bank wire is read by this instance only, its fixed-pad wire by the bank only
            code = re.sub(r"//[^\n]*", "", btxt[:m.start()]) + re.sub(r"//[^\n]*", "", btxt[end:])
            other = len(re.findall(rf"(?<![\w.]){re.escape(w)}(?!\w)", code))
            if other != 2:                   # its declaration and the bank's .q()
                raise PadLookaheadError(f"{name}: bank {w} has {other - 2} reader(s) besides {iname}; they would see the "
                                        "data early")
            if len(re.findall(rf"(?<![\w.]){re.escape(dwire)}(?!\w)", re.sub(r"//[^\n]*", "", btxt))) != 3:   # declaration, pad .q(), bank .d()
                raise PadLookaheadError(f"{name}: fixed-pad wire {dwire} has another reader")
            if fb == pre:
                new = (f"{f.group(1)}assign {dwire} = {f.group(5)};  // PAD-LOOKAHEAD: the {fb} fixed stage(s) of "
                       f"{f.group(4)} are held by {iname} ({L['la']})")
            else:
                new = f.group(0).replace(f".D({fb}))", f".D({fb - pre}))", 1) + f"  // PAD-LOOKAHEAD: {pre} of {fb} stage(s) held by {iname}"
            edits.append((f.start(), f.end(), new))
            recs.append(dict(bank=w, strap=b.group(5), width=W, dmax=int(b.group(3)), fixed_before=fb, fixed_after=fb - pre,
                             fixed_inst=f.group(4)))
        edits.append((m.start(), m.end(), f"{m.group(1)}{want} {iname} ("))
        for s, e, new in sorted(edits, reverse=True):
            btxt = btxt[:s] + new + btxt[e:]
        _leaf_src(append, base, L, name)
        rep["rows"].append(dict(inst=inst, instance=iname, module=fam[0], la_module=L["la"], pre=pre, nc=nc, state="applied",
                                banks=recs, pad_flop_bits_removed=sum(x["width"] for x in recs) * pre))
    mods = "".join(f"// ---- PAD-LOOKAHEAD leaf form, copied from tools/die_plan/{rel}\n{text.rstrip()}\n\n" for rel, text in append)
    rep["leaf_modules"] = modules(mods)
    return btxt, mods, rep


def _leaf_src(append, base, L, name):
    if L["src"] in [a[0] for a in append]:
        return
    src = base / L["src"]
    if not src.is_file():
        raise PadLookaheadError(f"{name}: look-ahead leaf source {src} not found")
    append.append((L["src"], src.read_text()))


def modules(text):
    """module names defined in a leaf source text (comments stripped)"""
    return re.findall(r"^\s*module\s+(\w+)", re.sub(r"//[^\n]*", "", text), re.M)
