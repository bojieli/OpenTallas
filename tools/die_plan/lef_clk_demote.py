#!/usr/bin/env python3
"""lef_clk_demote.py IN.lef OUT.lef : PLACE-KV-PC 12-09. LEF-file form of KV-PC kvpc_clk_patch.tcl: remove the false blanket PORT of the
PC core clock pin and add its area (opened around the real pin, same rectangles as the tcl) as M5 OBS. Fails unless every false PORT is found."""
import re, sys
SPEC = {"qkd_kvs_pcc": ("ft_ck_i_1", [(90060, 63749, 93036, 63803)], [(90192, 63749, 93036, 63803)]),
        "qkd_kvs_pcf": ("ck[0]", [(44700, 132287, 45516, 133777), (44700, 133856, 45516, 135025)],
                        [(44700, 132287, 45516, 133584), (44700, 133584, 45216, 133777), (44700, 133856, 45216, 134256), (44700, 134256, 45516, 135025), (45456, 133584, 45516, 133777), (45456, 133856, 45516, 134256)])}

def main(src, dst):
    t = open(src).read(); name = re.search(r"^MACRO (\S+)", t, re.M)[1]; pin, bad, add = SPEC[name]
    m = re.search(r"(\n\s*PIN " + re.escape(pin) + r"\s*\n)(.*?)(\n\s*END " + re.escape(pin) + r"\s*\n)", t, re.S); body = m[2]; n = 0
    for b in bad:
        pat = re.compile(r"\n\s*PORT\s*\n\s*LAYER M5 ;\s*\n\s*RECT\s+([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ;\s*\n\s*END")
        for p in pat.finditer(body):
            if tuple(int(round(float(v) * 1000)) for v in p.groups()) == b: body = body.replace(p[0], "", 1); n += 1; break
    assert n == len(bad), "found %d of %d false ports" % (n, len(bad))
    assert "PORT" in body, "no real port left"
    t = t[:m.start(2)] + body + t[m.end(2):]
    tail = "\n  END\nEND " + name; i = t.rindex(tail)
    obs = "\n    LAYER M5 ;" + "".join("\n     RECT  %.3f %.3f %.3f %.3f ;" % tuple(v / 1000.0 for v in r) for r in add)
    open(dst, "w").write(t[:i] + obs + t[i:])
    print("LEF-CLK-DEMOTE %s %s: removed %d false PORT(s), added %d M5 OBS" % (name, pin, n, len(add)))


if __name__ == "__main__":
    main(*sys.argv[1:3])
