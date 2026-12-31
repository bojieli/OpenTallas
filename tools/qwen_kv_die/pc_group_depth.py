#!/usr/bin/env python3
"""pc_group_depth: register depth of the slg <-> kvpc group buses of the BOUND kv3_pc types (KV-LD-BOUND 12-25).

  pc_group_depth.py FILE.sv ...                        one JSON line per bound pc RTL: go / back / sum of the four cores
  pc_group_depth.py table --plan PLAN --out JSON --sources OUT/asbuilt_sources.json --rtl TYPE=FILE.sv ...
                                                       the table kv_static_programme.py reads (OT_KV_PC_GROUP_DEPTHS)
go   = slg.o_pc<q> -> kvpc<q>.i_grp_c / _f ; back = kvpc<q>.o_grp_c / _f -> slg.i_pc<q> ; both bit by bit through ot_dp_dly[_keep] and
assigns.  Exit 1, never a 0, for: bits of one bus with different depths, _c / _f halves that differ, a missing part, a constant or a chain
through any other cell.  Unequal CORES are no reading error here (see "equal"); the boot compiler refuses them.
ld_max = 32 / 16 when the landing calendar of the type is built with LDX = 2 / 1, else 8 (LD field [9:4] / [8:4] / [7:4] of
landing word 3),
read in the RTL that bind elaborated.
core_edges = registers inside the bound core between the two, counted in its RTL (CORE_RTL); LD = core_edges + go + back.
Counting by lane KV-PC-ROWS (KV-PC-ROWS-pcdepth.py 2808be5aa86a)."""
import argparse
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

sys.setrecursionlimit(100000)
def conns(b):
    """named port connections of one instance text -> {port: expr}"""
    out = {}; i = 0
    while True:
        m = re.compile(r"\.(\w+)\s*\(").search(b, i)
        if not m: return out
        d = 1; j = m.end()
        while d: d += {"(": 1, ")": -1}.get(b[j], 0); j += 1
        out[m[1]] = b[m.end():j - 1].strip(); i = j
def split(s):
    o, d, c = [], 0, ""
    for ch in s:
        if ch in "{[(": d += 1
        if ch in "}])": d -= 1
        if ch == "," and d == 0: o.append(c); c = ""
        else: c += ch
    return o + [c]
def run(path):
    t = open(path).read(); sha = hashlib.sha256(t.encode()).hexdigest(); t = re.sub(r"//[^\n]*|/\*.*?\*/", "", t, flags=re.S)
    w = {}
    for m in re.finditer(r"\b(?:wire|output|input|reg|logic)\b[^;,()\[\]]*?(?:\[(\d+):(\d+)\])?\s*([A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*)\s*(?==|;|,|\))", t):
        for n in re.split(r"\s*,\s*", m[3]): w.setdefault(n, int(m[1]) + 1 if m[1] else 1)
    def bits(e):                                        # LSB first list of (net, bit) or None
        e = e.strip()
        if e.startswith("{"):
            x = e[1:-1].strip(); r = re.match(r"^(\d+)\s*(\{.*\})$", x, re.S)
            if r: return bits(r[2]) * int(r[1])
            o = []
            for p in reversed(split(x)): o += bits(p)
            return o
        r = re.match(r"^(\d+)'[bhd]", e)
        if r: return [None] * int(r[1])
        r = re.match(r"^(\w+)(?:\[(\d+)(?::(\d+))?\])?$", e)
        if not r: raise ValueError("expr " + e[:80])
        if r[2] is None: return [(r[1], i) for i in range(w[r[1]])]
        lo = int(r[3] if r[3] is not None else r[2]); return [(r[1], i) for i in range(lo, int(r[2]) + 1)]
    drv = {}; inst = {}
    for m in re.finditer(r"\bot_dp_dly(?:_keep)?\s*#\(([^;]*?)\)\s*\)\s*(\w+)\s*\(([^;]*)\);", t):
        D = int(re.search(r"\.D\((\d+)", m[1] + ")")[1]); c = conns(m[3])
        if not re.search(r"slg|grp|kvpc", c["d"] + c["q"]): continue
        for a, b in zip(bits(c["q"]), bits(c["d"])): drv[a] = (b, D, m[2])
    for m in re.finditer(r"\bassign\s+([^=;]+)=([^;]+);", t):
        if not re.search(r"slg|grp|kvpc", m[0]): continue
        try: L, R = bits(m[1]), bits(m[2])
        except (ValueError, KeyError): continue
        for a, b in zip(L, R): drv.setdefault(a, (b, 0, "assign"))
    for m in re.finditer(r"\b(\w+)\s+(?:#\((?:[^;]*?)\)\s*)?(u_slg|slg|(?:u_)?kvpc[0-3](?:_f)?)\s*\((\s*\..*?)\);", t, re.S): inst[m[2].replace("u_", "")] = (m[1], conns(m[3]))
    src = {}
    for i, (mod, c) in inst.items():
        for p, e in c.items():
            if re.match(r"o_pc[0-3]$|o_grp_[cf]$", p):
                for k, b in enumerate(bits(e)): src[b] = (i, p, k)
    def back(b):
        d = 0; names = []
        while b is not None and b not in src:
            if b not in drv: return ("OPEN", b), d, names
            b, D, n = drv[b]; d += D; names += [n] * bool(D)
        return (src[b][:2] if b else ("const", "")), d, names
    rows = {}; odd = []
    for q in range(4):
        g = collections.defaultdict(collections.Counter)
        for i, p in ((f"kvpc{q}", "i_grp_c"), (f"kvpc{q}_f", "i_grp_f"), ("slg", f"i_pc{q}")):
            for k, b in enumerate(bits(inst[i][1][p])):
                s, d, n = back(b); key = p if p[0] == "i" and "grp" in p else "from_" + s[1] if s[0].startswith("kvpc") else "other"
                exp = ("slg", f"o_pc{q}") if "grp" in p else None
                if (exp and s != exp) or (not exp and s not in ((f"kvpc{q}", "o_grp_c"), (f"kvpc{q}_f", "o_grp_f"))): odd.append((q, p, k, s)); continue
                g[key][(d, sum(1 for x in n if x.startswith("u_y_xd")))] += 1
        rows[q] = {k: [[d, xd, c] for (d, xd), c in sorted(v.items())] for k, v in g.items()}
    return dict(file=path, sha=sha, slg=inst["slg"][0], kvpc=inst["kvpc0"][0], cores=rows, unexpected=len(odd), unexpected_first=[str(o) for o in odd[:4]])


CAL = "qkd_kv_landing_cal"


def bind_modules(sources):
    """{module: body} of the RTL one bind elaborated (OUT/asbuilt_sources.json: full + lib, sha256); a file that changed since, or a group /
    calendar module defined twice, is an error"""
    j = json.loads(Path(sources).read_text())
    mods = {}
    for f in [*j["full"], *j["lib"]]:
        raw = Path(f).read_bytes()
        want = (j.get("sha256") or {}).get(f)
        if want and hashlib.sha256(raw).hexdigest() != want:
            raise ValueError(f"{f}: changed since the bind")
        t = re.sub(r"//[^\n]*|/\*.*?\*/", "", raw.decode(errors="replace"), flags=re.S)
        for m in re.finditer(r"^\s*module\s+(\w+)\b(.*?)^\s*endmodule", t, re.S | re.M):
            if m[1].startswith(("qkd_kvs_grp", CAL)):
                if m[1] in mods:
                    raise ValueError(f"module {m[1]} defined twice in the bind sources")
                mods[m[1]] = m[2]
    return mods


def ld_max(slg, mods):
    """LD range of the landing calendar below group module slg: 32 with .LDX(2) on it, 16 with .LDX(1), 8 with .LDX(0) or none"""
    seen = []
    while True:
        if slg not in mods or slg in seen:
            raise ValueError(f"no landing calendar below group module {[*seen, slg]}")
        seen.append(slg)
        cal = re.findall(r"^\s*" + CAL + r"\s*(#\s*\((?:[^()]|\([^()]*\))*\))?\s*\w+\s*\(", mods[slg], re.M)
        if len(cal) > 1:
            raise ValueError(f"{slg}: {len(cal)} landing calendars")
        if cal:
            v = re.findall(r"\.LDX\s*\(([^)]*)\)", cal[0])
            if len(v) > 1 or (v and v[0].strip() not in ("0", "1", "2")):
                raise ValueError(f"{slg}: LDX values {v}")
            return {"1": 16, "2": 32}.get(v[0].strip() if v else "0", 8)
        sub = set(re.findall(r"^\s*(qkd_kvs_grp\w*)\s+(?:#\s*\([^;]*?\)\s*)?\w+\s*\(", mods[slg], re.M))
        if len(sub) != 1:
            raise ValueError(f"{slg}: group modules below it {sorted(sub)}")
        slg = sub.pop()


CORE_RTL = Path(__file__).resolve().parents[2] / "results/kv_host_regen_1/rtl_rf3"      # source of the hardened split cores
SLOTS = "qkd_static_kv_return_slots_mc"


def nocomment(p):
    return re.sub(r"//[^\n]*|/\*.*?\*/", "", Path(p).read_text(), flags=re.S)


def regs_between(text, q, d, where):
    """number of `x <= y;` registers from d to q (reset values ignored); anything but one single-source chain is an error"""
    n = 0
    while q != d:
        src = {s for s in re.findall(r"\b" + re.escape(q) + r"\s*<=\s*([^;]+?)\s*;", text) if s != "0"}
        if len(src) != 1 or not re.fullmatch(r"\w+", next(iter(src))) or n > 64:
            raise ValueError(f"{where}: no plain register chain {d} -> {q} ({sorted(src)[:3]})")
        q = src.pop()
        n += 1
    return n


def module_edges(mod, rtl=None):
    """registers of one split core from its pin i_grp_f to its pin actual_valid: the pin registers before the return slot + the slot's own"""
    d = Path(rtl or CORE_RTL) / mod
    if not (d / f"{mod}.sv").is_file():
        raise ValueError(f"{mod}: no core RTL {d}/{mod}.sv to count its registers in")
    top = nocomment(d / f"{mod}.sv")
    m = re.findall(r"wire \[127:0\] i_grp = \{23'd0, (\w+), 71'd0\};", top)
    if len(m) != 1 or not re.search(r"wire expected_put = i_grp\[94\];", top) or not re.search(r"\.expected_put\(expected_put\)", top):
        raise ValueError(f"{mod}: i_grp_f -> expected_put not in the known form")
    return regs_between(top, m[0], "i_grp_f", mod) + regs_between(nocomment(d / f"{SLOTS}.sv"), "actual_valid", "expected_put", SLOTS)


def core_edges(path):
    """fixed return edges of the four bound cores, counted in the core RTL; missing source, unknown form or unequal cores = error"""
    found = re.findall(r"^\s*(\w+)\s+(?:#\s*\([^;]*?\)\s*)?(?:u_)?(kvpc[0-3]_f)\s*\(", nocomment(path), flags=re.M)
    if sorted(i for _, i in found) != [f"kvpc{q}_f" for q in range(4)]:
        raise ValueError(f"return halves of the four cores: found {found}")
    n = {k: module_edges(k) for k in {k for k, _ in found}}
    if len(set(n.values())) != 1:
        raise ValueError(f"cores with different return edges {n}")
    return next(iter(n.values()))


def read(f, mods=None):
    """one bound pc file; ld_max only with the modules of its bind (bind_modules)"""
    try:
        r = run(f); e = []
        if r["unexpected"]:
            e.append(f"{r['unexpected']} bit(s) not traced to the expected core port: {r['unexpected_first']}")
        for q, c in r["cores"].items():
            if set(c) != {"i_grp_c", "i_grp_f", "from_o_grp_c", "from_o_grp_f"}:
                e.append(f"core {q}: parts found {sorted(c)}")
            for k, v in c.items():
                if len({x[0] for x in v}) != 1:
                    e.append(f"core {q} {k}: bits with different depths {v}")
        if not e:
            d = {q: {k: v[0][0] for k, v in c.items()} for q, c in r["cores"].items()}
            for q, c in d.items():
                if c["i_grp_c"] != c["i_grp_f"] or c["from_o_grp_c"] != c["from_o_grp_f"]:
                    e.append(f"core {q}: parts c and f differ {c}")
            r["go"] = [c["i_grp_c"] for c in d.values()]
            r["back"] = [c["from_o_grp_c"] for c in d.values()]
            r["sum"] = [a + b for a, b in zip(r["go"], r["back"])]
            r["equal"] = {k: len(set(r[k])) == 1 for k in ("go", "back", "sum")}
            if mods is not None:
                r["ld_max"] = ld_max(r["slg"], mods)
            r["core_edges"] = core_edges(f)
        r["errors"] = e
    except Exception as x:       # noqa: BLE001  any unreadable file is an error record, never a depth
        r = dict(file=f, errors=[repr(x)[:300]])
    return r


def table(argv):
    ap = argparse.ArgumentParser(prog="pc_group_depth.py table")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--rtl", action="append", default=[], metavar="TYPE=FILE", required=True)
    ap.add_argument("--sources", required=True, help="asbuilt_sources.json of the bind the RTL comes from")
    a = ap.parse_args(argv)
    raw = open(a.plan, "rb").read()
    want = {p["type"] for p in json.loads(raw)["partitions"] if p["type"].startswith("kv3_pc")}
    rtl = dict(x.split("=", 1) for x in a.rtl)
    bad = [f"{t}: no bound RTL given" for t in sorted(want - set(rtl))] + [f"{t}: not placed in the plan" for t in sorted(set(rtl) - want)]
    types = {}
    try:
        mods = bind_modules(a.sources)
    except (OSError, KeyError, ValueError) as x:
        bad.append(f"{a.sources}: {x!r}"[:300])
        mods = {}
    for t in sorted(want & set(rtl)):
        r = read(rtl[t], mods)
        if r["errors"]:
            bad += [f"{t}: {e}" for e in r["errors"]]
            continue
        types[t] = {k: r[k] for k in ("go", "back", "core_edges", "ld_max")} | dict(rtl_sha256=r["sha"])
    for b in bad:
        print("ERROR", b)
    if bad:
        return 1
    with open(a.out, "w") as f:
        json.dump(dict(schema="opentallas.kv_pc_group_depth.v1", plan_sha256=hashlib.sha256(raw).hexdigest(), types=types), f, indent=1)
    uneq = [t for t, r in types.items() if len(set(r["go"])) > 1 or len(set(r["back"])) > 1]
    print(f"TABLE {a.out}: {len(types)} types, {len(uneq)} with unequal cores (the boot compiler refuses them)")
    return 0


def main(argv):
    if argv[:1] == ["table"]:
        return table(argv[1:])
    rs = [read(f) for f in argv]
    for r in rs:
        print(json.dumps(r))
    return 1 if not rs or any(r["errors"] for r in rs) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
