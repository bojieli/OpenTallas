#!/usr/bin/env python3
"""ot_netlist_canon.py -- canonical synthesis netlist (NETLIST-CANON-1129, C-PLACE-NONDETERMINISM, PILOT-TOOLPLACE 11-29).

    ot_netlist_canon.py NETLIST.v [--out OUT.v] [--check]

Same RTL + settings must give a byte-identical 1_2_yosys.v.  Yosys does not: the order and the numbering of
internal (auto-named) objects differ run to run (HEAD hd_lep0N_w: 150 of 456,988 lines; same structure after
stripping digits and sorting), so global placement starts from another point (HPWL +-14 %, place WNS +-120 ps).

The pass rewrites the written netlist, per module:
  * every yosys auto name (a simple identifier _<digits>_, write_verilog's rename of private $-names; never a
    port) gets a name from the STRUCTURE only: an iterative refinement (Weisfeiler-Lehman style) over the
    statements it occurs in -- cell type, pin, public net names, declaration, position in assign / concat --
    until the partition is stable; ids then numbered in colour order;
  * the pins of an instance are sorted by name; declarations, instances and assigns are sorted by their
    canonical text (other statements -> module kept in order, rename only, logged);
  * self-check before replacing the file: the output is a bijective renaming of the input (same statement
    multiset with auto names masked, same ports); on any failure the netlist is left untouched and a
    NETLIST-CANON SKIPPED line says why (never fails synthesis).
Residual ties (structurally indistinguishable auto objects) are counted in the log line; they are the only
place where run-to-run order can still leak through.
Pure stdlib (runs on the flow image's python3).  OT_NETLIST_CANON=0 in the flow disables the call (ot_synth_canon.tcl)."""
import argparse
import hashlib
import os
import re
import sys

TOK = re.compile(r'(?P<ws>\s+)|(?P<bc>/\*.*?\*/)|(?P<lc>//[^\n]*)|(?P<str>"(?:\\.|[^"\\\n])*")|(?P<esc>\\\S+)'
                 r"|(?P<id>[A-Za-z_$][A-Za-z0-9_$]*)|(?P<num>[0-9]+'[sS]?[bodhBODH][0-9a-fA-FxXzZ_?]+|[0-9]+|'[sS]?[bodhBODH][0-9a-fA-FxXzZ_?]+)"
                 r"|(?P<p>\(\*|\*\)|.)", re.S)
AUTO = re.compile(r"_[0-9]+_\Z")
AUTO_IN = re.compile(r"(?<![A-Za-z0-9_$\\])_[0-9]+_(?![A-Za-z0-9_$])")
DECL = {"wire", "reg", "input", "output", "inout", "tri", "supply0", "supply1", "wand", "wor"}
PARAM = {"parameter", "localparam", "defparam"}


class Skip(Exception):
    pass


def tokens(text):
    out = []
    for m in TOK.finditer(text):
        k = m.lastgroup
        if k in ("ws",):
            continue
        out.append((k, m.group(), m.start(), m.end()))
    return out


def split(text):
    """-> list of parts: ("text", s) between modules, ("module", header, [stmts], tail); a stmt = (kind, text)"""
    toks = tokens(text)
    parts, i, pos, n = [], 0, 0, len(toks)
    while i < n:
        k, v, s, e = toks[i]
        if k == "id" and v == "module":
            # attributes right before 'module' belong to the header
            hs = s
            j = i - 1
            if j >= 0 and toks[j][1] == "*)":
                d = j
                while d >= 0 and toks[d][1] != "(*":
                    d -= 1
                if d >= 0:
                    hs = toks[d][2]
            if hs > pos:
                parts.append(("text", text[pos:hs]))
            # header up to the first ';' at depth 0
            j = i
            while j < n and toks[j][1] != ";":
                j += 1
            if j >= n:
                raise Skip("module header has no ';'")
            header = text[hs:toks[j][3]]
            ports = {t[1] for t in toks[i:j] if t[0] in ("id", "esc")}
            if any(AUTO.match(x.lstrip("\\")) for x in ports):
                raise Skip("a port is named like a yosys auto name")
            stmts, st, j = [], toks[j][3], j + 1
            while j < n and not (toks[j][0] == "id" and toks[j][1] == "endmodule"):
                if toks[j][1] == ";":
                    stmts.append(text[st:toks[j][3]])
                    st = toks[j][3]
                j += 1
            if j >= n:
                raise Skip("module without endmodule")
            if text[st:toks[j][2]].strip():
                raise Skip("text after the last statement of a module")
            parts.append(("module", header, stmts, ports, text[st:toks[j][3]]))
            pos = toks[j][3]
            i = j + 1
            continue
        i += 1
    parts.append(("text", text[pos:]))
    return parts


def classify(toks):
    """statement kind from its tokens (attributes skipped)"""
    i = 0
    while i < len(toks) and toks[i][1] == "(*":
        while i < len(toks) and toks[i][1] != "*)":
            i += 1
        i += 1
    if i >= len(toks):
        return "other", i
    v = toks[i][1]
    if v in DECL:
        return "decl", i
    if v in PARAM:
        return "param", i
    if v == "assign":
        return "assign", i
    if toks[i][0] in ("id", "esc") and v not in ("always", "initial", "generate", "function", "task", "specify", "begin", "end"):
        return "inst", i
    return "other", i


def sort_pins(text, toks, i0):
    """instance text with its .PIN(expr) list sorted by pin name (text pieces kept); None when not the plain form"""
    # find the '(' that opens the connection list: after type, optional #(...), instance name
    i = i0 + 1
    if i < len(toks) and toks[i][1] == "#":
        d, i = 0, i + 1
        while i < len(toks):
            if toks[i][1] == "(":
                d += 1
            elif toks[i][1] == ")":
                d -= 1
                if d == 0:
                    break
            i += 1
        i += 1
    i += 1                                         # instance name
    if i >= len(toks) or toks[i][1] != "(":
        return None
    open_i, d, pieces, cur, j = i, 0, [], None, i
    close_i = None
    while j < len(toks):
        v = toks[j][1]
        if v == "(":
            d += 1
        elif v == ")":
            d -= 1
            if d == 0:
                close_i = j
                break
        elif v == "," and d == 1:
            pieces.append(cur)
            cur = None
            j += 1
            continue
        if d >= 1 and j > open_i and cur is None:
            cur = [j, j]
        if cur is not None:
            cur[1] = j
        j += 1
    if close_i is None:
        return None
    if cur is not None:
        pieces.append(cur)
    if not pieces or any(p is None or toks[p[0]][1] != "." for p in pieces):
        return None
    keyed = [(toks[p[0] + 1][1], text[toks[p[0]][2]:toks[p[1]][3]]) for p in pieces]
    if [k for k, _ in keyed] == sorted(k for k, _ in keyed):
        return text
    if len({k for k, _ in keyed}) != len(keyed):
        return None
    lead = text[:toks[open_i][3]]
    sep = text[toks[pieces[0][1]][3]:toks[pieces[1][0]][2]] if len(pieces) > 1 else ""
    head_ws = text[toks[open_i][3]:toks[pieces[0][0]][2]]
    tail = text[toks[pieces[-1][1]][3]:]
    return lead + head_ws + sep.join(t for _, t in sorted(keyed)) + tail


def canon_module(header, stmts, ports):
    """-> (new stmt list, ndistinct, nauto, ties, sorted?)"""
    parsed = []
    for s in stmts:
        t = tokens(s)
        kind, i0 = classify(t)
        if kind == "inst":
            s2 = sort_pins(s, t, i0)
            if s2 is not None and s2 is not s:
                s, t = s2, tokens(s2)
        autos = []
        for x in t:
            if x[0] == "id" and AUTO.match(x[1]) and x[1] not in ports:
                autos.append((x[2], x[3], x[1]))
            elif x[0] == "bc":                     # write_verilog notes a renamed cell's private name: \acc_reg[0]  /* _214_ */
                autos += [(x[2] + m.start(), x[2] + m.end(), m.group()) for m in AUTO_IN.finditer(x[1]) if m.group() not in ports]
        parsed.append([kind, s, autos])
    ids = sorted({a[2] for p in parsed for a in p[2]})
    if not ids:
        return [p[1] for p in parsed], 0, 0, 0, True
    idx = {a: k for k, a in enumerate(ids)}
    # template of each statement: the text with each auto name replaced by a placeholder
    tmpl_txt = []
    for p in parsed:
        s, out, last = p[1], [], 0
        for a, b, _ in p[2]:
            out.append(s[last:a])
            out.append("\x00")
            last = b
        out.append(s[last:])
        tmpl_txt.append("".join(out).strip())
    tid = {t: k for k, t in enumerate(sorted(set(tmpl_txt)))}
    occ = [[] for _ in ids]                        # id -> [(stmt index, slot)]
    slots = []
    for si, p in enumerate(parsed):
        sl = [idx[x[2]] for x in p[2]]
        slots.append(sl)
        for k, a in enumerate(sl):
            occ[a].append((si, k))
    stid = [tid[t] for t in tmpl_txt]
    col = [0] * len(ids)
    ncol = 1
    for _ in range(64):
        ssig = [(stid[si], tuple(col[b] for b in sl)) for si, sl in enumerate(slots)]
        srank = {x: r for r, x in enumerate(sorted(set(ssig)))}
        sr = [srank[x] for x in ssig]
        sig = [(col[a], tuple(sorted((sr[si], k) for si, k in occ[a]))) for a in range(len(ids))]
        rank = {s: r for r, s in enumerate(sorted(set(sig)))}
        new = [rank[s] for s in sig]
        n2 = len(rank)
        col = new
        if n2 == ncol:
            break
        ncol = n2
    order = sorted(range(len(ids)), key=lambda a: (col[a], ids[a]))
    ties = len(ids) - ncol
    w = len(str(len(ids)))
    name = {ids[a]: "_%0*d_" % (w, r) for r, a in enumerate(order)}
    out_stmts = []
    for p in parsed:
        s, out, last = p[1], [], 0
        for a, b, v in p[2]:
            out.append(s[last:a])
            out.append(name[v])
            last = b
        out.append(s[last:])
        out_stmts.append((p[0], "".join(out)))
    kinds = {k for k, _ in out_stmts}
    if "other" in kinds:
        return [s for _, s in out_stmts], ncol, len(ids), ties, False
    by = {k: sorted(s.strip() for kk, s in out_stmts if kk == k) for k in ("param", "decl", "inst", "assign")}
    return ["\n  " + s for k in ("param", "decl", "inst", "assign") for s in by[k]], ncol, len(ids), ties, True


def mask(text):
    return re.sub(r"(?<![A-Za-z0-9_$\\])_[0-9]+_(?![A-Za-z0-9_$])", "_X_", text)


def modname(header):
    m = re.search(r"\bmodule\s+(\\\S+|[A-Za-z_$][A-Za-z0-9_$]*)", header)
    return m.group(1) if m else "?"


def canon_text(text):
    if re.search(r"\\_[0-9]+_\s", text):
        raise Skip("an escaped identifier is named like a yosys auto name")
    parts = split(text)
    out, stat = [], {"modules": 0, "auto": 0, "ties": 0, "unsorted": []}
    for p in parts:
        if p[0] == "text":
            out.append(p[1])
            continue
        _, header, stmts, ports, tail = p
        new, ncol, nauto, ties, srt = canon_module(header, stmts, ports)
        stat["modules"] += 1
        stat["auto"] += nauto
        stat["ties"] += ties
        if not srt:
            stat["unsorted"].append(modname(header))
        # self-check: a pure renaming (statement multiset with auto names masked, pins order-free)
        a = sorted(_norm(s) for s in stmts)
        b = sorted(_norm(s) for s in new)
        if a != b:
            raise Skip(f"self-check failed in module {modname(header)}")
        out.append(header)
        out.extend(new)
        out.append("\n" + tail.strip() if not tail.startswith("\n") else tail)
    return "".join(out), stat


def _norm(s):
    t = tokens(mask(s))
    kind, i0 = classify(t)
    if kind == "inst":
        s2 = sort_pins(mask(s), t, i0)
        if s2 is not None:
            return " ".join(x[1] for x in tokens(s2))
    return " ".join(x[1] for x in t)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("netlist")
    ap.add_argument("--out")
    ap.add_argument("--check", action="store_true", help="write nothing; report")
    a = ap.parse_args(argv)
    src = open(a.netlist, encoding="utf-8", errors="surrogateescape").read()
    h0 = hashlib.sha256(src.encode("utf-8", "surrogateescape")).hexdigest()[:12]
    try:
        new, st = canon_text(src)
        again, _ = canon_text(new)
        if again != new:
            raise Skip("not idempotent")
    except Skip as e:
        print(f"NETLIST-CANON SKIPPED {a.netlist}: {e} (netlist left as written)")
        return 0
    h1 = hashlib.sha256(new.encode("utf-8", "surrogateescape")).hexdigest()[:12]
    print(f"NETLIST-CANON ok {a.netlist}: modules {st['modules']} auto names {st['auto']} residual ties {st['ties']}"
          + (f" order kept (non-netlist statements) in {','.join(st['unsorted'][:4])}" if st["unsorted"] else "")
          + f" sha256 {h0} -> {h1}")
    if a.check:
        return 0
    dst = a.out or a.netlist
    tmp = dst + ".canon.tmp"
    with open(tmp, "w", encoding="utf-8", errors="surrogateescape") as f:
        f.write(new)
    os.replace(tmp, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
