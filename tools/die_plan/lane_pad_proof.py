#!/usr/bin/env python3
"""LANDING-DEST-1 proof. Inverse of the lane-pad destination copies: removing every copy and renaming its wires back must give the input text.
usage: proof.py PLAN RTL_DIR ROWS.json  (planted breaks must each be caught)"""
import json, os, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import relay_branch as RB  # noqa: E402

def inverse(pre, post, rep):
    N = RB.Netlist(post); drop = set(); ren = {}; bad = []
    for r in rep:
        o = N.st[N.by_inst[r["relay"]]]; c = N.st[N.by_inst[r["copy"]]]
        ow = [x.strip() for x in o["ports"]["q"].strip("{}").split(",")]
        cw = [x.strip() for x in c["ports"]["q"].strip("{}").split(",")]
        if c["mod"] != "ot_dp_dly_keep" or c["par"] != o["par"]: bad.append(("form", r["copy"], c["par"], o["par"]))
        if set(c["ports"]) != set(o["ports"]) or any(c["ports"][p] != o["ports"][p] for p in c["ports"] if p != "q"):
            bad.append(("inputs", r["copy"]))
        ren.update(zip(cw, ow)); drop.update(c["lines"]); drop.add(c["lines"][0] - 1)
    out = []
    for i, ln in enumerate(N.lines):
        if i in drop or any(re.match(rf"\s*wire .*\b{re.escape(w)};\s+// ", ln) for w in ren if w in ln):
            continue
        for w in set(re.findall(r"\bw_lpad_\w+", ln)) & ren.keys():
            ln = re.sub(rf"\b{w}\b", ren[w], ln)
        out.append(ln)
    norm = lambda t: [re.sub(r"\bot_dp_dly_keep\b", "ot_dp_dly", x) for x in t]
    a, b = norm(pre.split("\n")), norm(out)
    if a != b:
        n = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        bad.append(("text", len(a), len(b), n))
    return bad

def breaks(pre, post, rep):
    c = rep[0]["copy"]; N = RB.Netlist(post); s = N.st[N.by_inst[c]]; i = s["lines"][0]
    def line(f):
        L = post.split("\n"); L[i] = f(L[i]); return "\n".join(L)
    yield "copy depth", line(lambda x: re.sub(r"\.D\((\d+)\)", lambda m: f".D({int(m[1]) - 1})", x))
    yield "copy data", line(lambda x: x.replace(".d({", ".d({1'b0, ", 1))
    w = re.search(r"\bw_lpad_\w+?__dst\d+_\w+_q\b", post)[0]
    other = next(x for x in re.findall(r"\b(i_\w+_q)\b", pre) if not w.endswith(x))
    L = post.split("\n")
    j = next(j for j, ln in enumerate(L) if w in ln and "u_lpad_" not in ln and not ln.lstrip().startswith("wire"))
    L[j] = L[j].replace(w, other, 1); yield "reader on another lane", "\n".join(L)

def main(argv):
    P = json.load(open(argv[0]))["partition_types"]; R = argv[1]; rows = json.load(open(argv[2])); rc = 0
    for t, r in rows.items():
        if not r: continue
        f = next(p for p in (f"{R}/{t}.sv", f"{R}/{t}_part.sv") if os.path.exists(p))
        pre = open(f).read(); post, rep = RB.apply(pre, r)
        bad = inverse(pre, post, rep)
        caught = {n: bool(inverse(pre, m, rep)) and m != post for n, m in breaks(pre, post, rep)}
        ok = not bad and len(caught) == 3 and all(caught.values()); rc |= not ok
        print(t, "copies", len(rep), "OK" if ok else "FAIL", bad[:3], caught)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
