#!/usr/bin/env python3
"""kit_dly_trim.py -- build only the bits of a wide delay line that something reads (kit RTL pass, opt-in per type).

Why (measured, kv3_pv_v1n 12-26): the bind pads a whole core bus (512 bits x 194..198 cycles) although the type reads 128 of the 512
bits.  Synthesis removes unread bits only up to the next kept cell: kit_dly_lockup cuts a line of more than 8 stages into segments with
kept latches (ot_dp_lk) between them, so every segment but the last keeps all bits, with their latches and clock load.

What: for every plain wide line `ot_dp_dly #(.W(w), .D(d)) u (.clk, .d(X), .q(Q))` (never ot_dp_dly_keep) with D >= min_d whose q wire
is read only through constant bits / slices, the line, its q wire and every read of Q are rewritten to the read bits, in their order.
Cycles, instance name, clock and stages stay.  Runs on the kit's staged copy of the bound RTL, after the bind and BEFORE kit_dly_ram,
kit_dly_lockup and kit_dly_ap, so those see the narrow line.  Lines feeding lines are followed until nothing changes.

A bit is read when ANYTHING uses it.  All bits count as read (line untouched, reason recorded) for: a use of the whole bus, a computed
index, +: / -: selects, a use by another module's hierarchical name, a module port, a second driver, a name found in another source
file (bind statements, assertions, testbenches: `others`), an instance referenced by a hierarchical name, a macro use on the bus.
A line with no reader at all is left alone too.

Never run = no change; a text without such a line is returned byte-equal.
Usage: kit_dly_trim.py BOUND.sv [--out OUT.sv] [--report R.json] [--others F.sv ...] [--min-d N]
"""
import json
import re
import sys
from pathlib import Path

IDENT = re.compile(r"[A-Za-z_]\w*")
LINE = re.compile(r"(?<![\w$])ot_dp_dly(\s*)#\(([^;]*?)\)(\s*)([A-Za-z_]\w*)(\s*)\(([^;]*)\)\s*;")
DEFAULTS = dict(min_d=2)


class TrimError(Exception):
    pass


def blank(txt):
    """txt with comments and strings blanked, same length"""
    return re.sub(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"', lambda m: re.sub(r"[^\n]", " ", m.group(0)), txt, flags=re.S)


def _port(conn, p):
    m = re.search(r"\.%s\s*\(" % p, conn)
    if not m:
        return None
    i, n = m.end(), 1
    while i < len(conn) and n:
        n += (conn[i] == "(") - (conn[i] == ")")
        i += 1
    return conn[m.end():i - 1].strip()


def _num(par, p):
    m = re.search(r"\.%s\s*\(\s*(\d+)\s*\)" % p, par)
    return int(m.group(1)) if m else None


def runs(bits):
    """sorted bits -> [(hi, lo)] descending"""
    out = []
    for b in sorted(bits, reverse=True):
        if out and out[-1][1] == b + 1:
            out[-1] = (out[-1][0], b)
        else:
            out.append((b, b))
    return out


def pick(expr, w, bits):
    """expression of the chosen bits of a line's d input, or None when its form is not understood"""
    m = re.fullmatch(r"([A-Za-z_]\w*)(?:\s*\[\s*(\d+)\s*:\s*(\d+)\s*\])?", expr)
    if not m:
        return None
    lo = 0
    if m.group(2) is not None:
        hi, lo = int(m.group(2)), int(m.group(3))
        if hi - lo + 1 != w:
            return None
    p = ["%s[%d]" % (m.group(1), a + lo) if a == b else "%s[%d:%d]" % (m.group(1), a + lo, b + lo) for a, b in runs(bits)]
    return p[0] if len(p) == 1 else "{" + ", ".join(p) + "}"


def uses(code, q, w, own):
    """-> (set of read bits, [(start, end, hi, lo)] index spans, (start, end) of the declared range) or (None, reason, None)"""
    live, spans, decl = set(), [], None
    for m in re.finditer(r"(?<![\w$])%s(?![\w$])" % re.escape(q), code):
        if own[0] <= m.start() < own[1]:
            continue
        if code[:m.start()].rstrip().endswith((".", "`")):
            return None, "hierarchical or macro use", None
        st = max(code.rfind(c, 0, m.start()) for c in ";") + 1
        head = code[st:m.start()]
        d = re.fullmatch(r"\s*(?:wire|logic)\s*(\[\s*(\d+)\s*:\s*(\d+)\s*\])\s*", head)
        if d:
            if decl or int(d.group(2)) != w - 1 or int(d.group(3)) != 0 or not re.match(r"\s*;", code[m.end():]):
                return None, "declaration form", None
            decl = (st + d.start(1), st + d.end(1))
            continue
        if re.search(r"(?<![\w$])(?:input|output|inout)\b[^;()]*$", head):
            return None, "module port", None
        if re.match(r"\s*(?:wire|logic|reg)\b[^=]*$", head):
            return None, "declaration form", None
        x = re.match(r"\s*\[\s*(\d+)\s*(?::\s*(\d+)\s*)?\]", code[m.end():])
        if not x:
            return None, "whole bus or computed index", None
        hi = int(x.group(1))
        lo = int(x.group(2)) if x.group(2) is not None else hi
        if hi < lo or hi >= w:
            return None, "index outside the bus", None
        rest = code[m.end() + x.end():]
        if re.match(r"\s*(?:<=|=(?!=))", rest) and not re.search(r"[=(?:]", head.split("assign")[-1]):
            return None, "second driver", None
        if re.search(r"\.(?:q|eq|y|o)\s*\(\s*$", head):
            return None, "possible second driver", None
        live.update(range(lo, hi + 1))
        spans.append((m.end(), m.end() + x.end(), hi, lo))
    if decl is None:
        return None, "no plain declaration", None
    return live, spans, decl


def _once(txt, others, c, log, drop=()):
    code = blank(txt)
    mods = [(m.start(), code.find("endmodule", m.start())) for m in re.finditer(r"(?m)^\s*(?:\(\*[^*]*\*\)\s*)*module\b", code)]
    edits = []
    done = 0
    for m in LINE.finditer(code):
        w, d, inst = _num(m.group(2), "W"), _num(m.group(2), "D"), m.group(4)
        q, x = _port(m.group(6), "q"), _port(m.group(6), "d")
        if not w or w < 2 or not d or d < c["min_d"] or not q or not x:
            continue
        r = dict(inst=inst, W=w, D=d, q=q)
        if not IDENT.fullmatch(q):
            log[inst] = dict(r, why="q is not a plain wire")
            continue
        s, e = next((z for z in mods if z[0] <= m.start() < z[1]), (0, len(code)))
        if any(re.search(r"(?<![\w$])(?:%s|%s)(?![\w$])" % (re.escape(q), re.escape(inst)), o) for o in others):
            log[inst] = dict(r, why="named in another source file")
            continue
        if re.search(r"(?<![\w$])%s\s*\." % re.escape(inst), code):
            log[inst] = dict(r, why="instance named hierarchically")
            continue
        if len(re.findall(r"(?<![\w$])%s(?![\w$])" % re.escape(q), code[:s] + code[e:])) and re.search(r"\.\s*%s(?![\w$])" % re.escape(q), code):
            log[inst] = dict(r, why="hierarchical or macro use")
            continue
        live, spans, decl = uses(code[s:e], q, w, (m.start() - s, m.end() - s))
        if live is None:
            log[inst] = dict(r, why=spans)
            continue
        live -= set(drop)                      # test hook only: a wrong removal must be caught
        if not live or len(live) == w:
            if inst not in log or "bits" not in log[inst]:
                log[inst] = dict(r, why="no reader" if not live else "every bit read")
            continue
        nx = pick(x, w, live)
        if nx is None:
            log[inst] = dict(r, why="d is not a plain wire or slice")
            continue
        idx = {b: i for i, b in enumerate(sorted(live))}
        n = len(live)
        if any(a[1] > m.start() and a[0] < m.end() for a in edits):
            continue
        for a, b, hi, lo in spans:
            if hi not in idx or lo not in idx:
                continue
            edits.append((s + a, s + b, "[%d]" % idx[hi] if hi == lo else "[%d:%d]" % (idx[hi], idx[lo])))
        edits.append((s + decl[0], s + decl[1], "[%d:0]" % (n - 1)))
        ps = m.start(2)
        k = re.search(r"\.W\s*\(\s*\d+\s*\)", m.group(2))
        edits.append((ps + k.start(), ps + k.end(), ".W(%d)" % n))
        cs = m.start(6)
        k = re.search(r"\.d\s*\(", m.group(6))
        a = cs + k.end()
        while code[a].isspace():
            a += 1
        edits.append((a, a + len(x), nx))
        old = log.get(inst, {})
        keep = [old["bits"][b] for b in sorted(live)] if "bits" in old else sorted(live)
        log[inst] = dict(inst=inst, W=old.get("W", w), D=d, q=q, n=n, bits=keep)
        done += 1
        break                                  # one line per pass: the next reads the new text (a line may feed the next)
    for a, b, new in sorted(edits, reverse=True):
        txt = txt[:a] + new + txt[b:]
    return txt, done


def trim(txt, others=(), c=None, drop=()):
    """-> (new text, record).  Byte-equal text when nothing is trimmed."""
    c = {**DEFAULTS, **(c or {})}
    others = [blank(o) for o in others]
    log = {}
    for _ in range(100000):
        txt, n = _once(txt, others, c, log, drop)
        if not n:
            break
    t = [x for x in log.values() if "bits" in x]
    return txt, dict(lines=len(t), stage_bits_before=sum(x["W"] * x["D"] for x in t), stage_bits_after=sum(x["n"] * x["D"] for x in t),
                     trimmed=t, untouched=[x for x in log.values() if "bits" not in x])


def cfg_of(t):
    """plan partition_types[t].dly_trim: absent / false = off; true or {"min_d": n} = on"""
    v = t.get("dly_trim")
    if not v:
        return None
    if v is True:
        return dict(DEFAULTS)
    if not isinstance(v, dict) or set(v) - set(DEFAULTS):
        raise TrimError("dly_trim: true or an object with " + ", ".join(DEFAULTS))
    return {**DEFAULTS, **v}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        raise SystemExit(__doc__)
    a = list(argv)
    opt = {}
    for k in ("--out", "--report", "--min-d"):
        if k in a:
            i = a.index(k)
            opt[k] = a[i + 1]
            del a[i:i + 2]
    others = []
    if "--others" in a:
        i = a.index("--others")
        others = [Path(p).read_text(errors="replace") for p in a[i + 1:]]
        del a[i:]
    if len(a) != 1:
        raise SystemExit("one BOUND.sv expected, got: %s" % a)
    out, rec = trim(Path(a[0]).read_text(), others, dict(min_d=int(opt["--min-d"])) if "--min-d" in opt else None)
    if "--out" in opt:
        Path(opt["--out"]).write_text(out)
    if "--report" in opt:
        Path(opt["--report"]).write_text(json.dumps(rec, indent=1) + "\n")
    for x in rec["trimmed"]:
        print("trim %-44s %4d -> %4d bits x %3d, read %s" % (x["inst"], x["W"], x["n"], x["D"], ["%d:%d" % r for r in runs(x["bits"])][:6]))
    print(json.dumps({k: v for k, v in rec.items() if k not in ("trimmed", "untouched")} | dict(untouched=len(rec["untouched"]))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
