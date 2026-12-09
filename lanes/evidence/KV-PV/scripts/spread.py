#!/usr/bin/env python3
"""spread.py KIT [--dry] : OWNER 12-08 move things apart: widen the join -> upper pair-row channel (measured GRT hot spot of
kv3_pv_v12e): pair rows with y >= 780 um up by D (largest of 64.8..43.2 um that overlaps no macro, 4 um halo), joins up 8.64 um."""
import re, sys, glob, os
K = sys.argv[1].rstrip("/"); dry = "--dry" in sys.argv
size = {}
for f in glob.glob(K + "/macros/**/*.lef", recursive=True):
    for m in re.finditer(r"^MACRO (\S+)\n(.*?)^END \1\b", open(f).read(), re.S | re.M):
        s = re.search(r"SIZE ([\d.]+) BY ([\d.]+)", m[2]); size[m[1]] = (float(s[1]), float(s[2]))
src = "".join(open(f, errors="replace").read() for f in glob.glob(K + "/rtl/*part*.sv"))
rx = re.compile(r"(place_macro -macro_name \{(.+?)\} -location )\{([\d.]+) ([\d.]+)\}(.*)", re.S)
L = open(K + "/macro_place.tcl").readlines(); M = []
for i, l in enumerate(L):
    m = rx.match(l)
    if not m: continue
    n = m[2].replace("\\", "")
    kind = "pair" if re.search(r"u_pvg\d_p\d$", n) else "join" if re.search(r"u_pv_u_g\d_j$", n) else "sram" if "pdram" in n else "cland"
    if kind == "pair": w, h = size["kv3_pv_pair"]
    elif kind == "join": w, h = size["ot_qwen_tp8_pv_join_t"]
    elif kind == "sram": w, h = next(v for k, v in size.items() if k.startswith("ot_sram"))
    else:
        base = n.split("u_bound.")[1]
        mm = re.search(r"\b(kv_cland_\w+)\b[^;]*?\b%s\b" % re.escape(base), src)
        w, h = size[mm[1]] if mm and mm[1] in size else max(v for k, v in size.items() if k.startswith("kv_cland"))
    M.append([i, m, n, kind, float(m[3]), float(m[4]), w, h])
H = float(re.search(r"CORE_AREA = [\d.]+ [\d.]+ [\d.]+ ([\d.]+)", open(K + "/config.mk").read())[1])
def clash(a, b, ay, by, halo=4.0):
    return min(a[4] + a[6], b[4] + b[6]) - max(a[4], b[4]) > -halo and min(ay + a[7], by + b[7]) - max(ay, by) > -halo
pre = {(a[2], b[2]) for a in M for b in M if a[2] < b[2] and clash(a, b, a[5], b[5])}
for k in range(15, 9, -1):
    D = k * 4.32
    ny = {a[2]: a[5] + (D if a[3] == "pair" and a[5] >= 780 else 8.64 if a[3] == "join" else 0) for a in M}
    new = [(a[2], b[2]) for a in M for b in M if a[2] < b[2] and clash(a, b, ny[a[2]], ny[b[2]]) and (a[2], b[2]) not in pre]
    top = max(ny[a[2]] + a[7] for a in M)
    if not new and top <= H: break
else:
    sys.exit("SPREAD %s FAIL no D: clashes %s top %.1f" % (os.path.basename(K), [(x[-30:], y[-30:]) for x, y in new[:3]], top))
joins = [a for a in M if a[3] == "join"]
gap = min((ny[b[2]] - (ny[j[2]] + j[7]) for j in joins for b in M if b[3] == "pair" and ny[b[2]] > ny[j[2]]
           and min(j[4] + j[6], b[4] + b[6]) > max(j[4], b[4])), default=-1)
if not dry:
    for a in M:
        L[a[0]] = "%s{%.4f %.4f}%s" % (a[1][1], a[4], ny[a[2]], a[1][5])
    os.unlink(K + "/macro_place.tcl"); open(K + "/macro_place.tcl", "w").write("".join(L))
print("SPREAD %s D=%.2f join->upper-pair gap %.1f um top %.1f/%.1f" % (os.path.basename(K), D, gap, top, H))
