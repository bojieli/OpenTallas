#!/usr/bin/env python3
"""usage: gen_hdr_predecode_tb.py A.sv B.sv TEMPLATE OUT_TB OUT_REF : write the lockstep bench and the renamed B."""
import re, sys
a, b, tmpl, out_tb, out_ref = sys.argv[1:]
NAME = "qkd_host_ctrl_token_service_packet_collected_mu"

def ports(path):
    src = open(path).read()
    head = src[src.index("module " + NAME + " #("):]
    head = head[:head.index(");\n")]
    res = []
    for line in head.split("\n")[1:]:
        d = None
        for tok in line.split("//")[0].split(","):
            tok = tok.strip()
            if not tok:
                continue
            m = re.match(r"(input|output)?\s*(?:wire|reg)?\s*(\[[^\]]+\])?\s*([a-zA-Z_]\w*)$", tok)
            assert m, tok
            if m.group(1):
                d, w = m.group(1), m.group(2) or ""
            elif m.group(2):
                w = m.group(2)
            else:
                d, w = (d or res[-1][0]), res[-1][1]
            res.append((d, (w or "").replace("HCW", "39"), m.group(3)))
    return res

pa, pb = ports(a), ports(b)
assert pa == pb, "port lists differ"
ins = [(w, n) for d, w, n in pa if d == "input" and n != "ck"]
outs = [(w, n) for d, w, n in pa if d == "output"]
conn = lambda p: ",".join(f".{n}({p}_{n})" if d == "output" else f".{n}({n})" for d, w, n in pa)
t = open(tmpl).read()
for k, v in {
    "@INDECL@": "\n".join(f" reg {w} {n};" for w, n in ins),
    "@OUTDECL@": "\n".join(f" wire {w} a_{n}, b_{n};" for w, n in outs),
    "@ACONN@": conn("a"), "@BCONN@": conn("b"),
    "@ACMP@": ",".join(f"a_{n}" for _, n in outs), "@BCMP@": ",".join(f"b_{n}" for _, n in outs),
    "@DIFFS@": "\n".join(f'   if(a_{n}!==b_{n}) $display("DIFF {n} a=%h b=%h",a_{n},b_{n});' for _, n in outs),
}.items():
    t = t.replace(k, v)
open(out_tb, "w").write(t)
ref = open(b).read()
assert ref.count("module " + NAME + " #(") == 1
open(out_ref, "w").write(ref.replace("module " + NAME + " #(", "module " + NAME + "_ref #("))
print(f"outputs compared: {len(outs)} ({', '.join(n for _, n in outs)})")
