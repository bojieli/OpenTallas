#!/usr/bin/env python3
"""armb.py KIT [--dry] : PD-LINT gate fixes on the PV example: landing macros ft57 and astk_E up 25.92 um (pair channel 8.84 -> 34.8),
landing macro i_pvw d1 6.48 um in from the W die edge (8.65 -> 15.1); landing_contract band rects move with them."""
import json, re, sys, os
K = sys.argv[1].rstrip("/"); dry = "--dry" in sys.argv
MOVE = {"u_cland_ft57_i": (0, 25.92),
        "u_cland_i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data": (0, 25.92),
        "u_cland_i_pvw__u_TNQN_N_rN_b_d1": (6.48, 0)}
rx = re.compile(r"(place_macro -macro_name \{u_bound\.(.+?)\} -location )\{([\d.]+) ([\d.]+)\}(.*)", re.S)
L = open(K + "/macro_place.tcl").readlines(); moved = []
for i, l in enumerate(L):
    m = rx.match(l)
    if m and m[2] in MOVE:
        dx, dy = MOVE[m[2]]; x, y = float(m[3]) + dx, float(m[4]) + dy
        L[i] = "%s{%.4f %.4f}%s" % (m[1], x, y, m[5]); moved.append(m[2])
assert len(moved) == 3, moved
d = json.load(open(K + "/landing_contract.json")); newb = []
for k, v in d["bands"].items():
    inst = v.get("instance")
    if inst in MOVE and "rect_um" in v and "pvw" not in inst:
        dx, dy = MOVE[inst]; r = v["rect_um"]; v["rect_um"] = [round(r[0] + dx, 4), round(r[1] + dy, 4), round(r[2] + dx, 4), round(r[3] + dy, 4)]
        newb.append((inst, v["rect_um"]))
hits = []
others = [(k, v["rect_um"]) for k, v in d["bands"].items() if "rect_um" in v and v.get("instance") not in MOVE]
S = open(K + "/landing_placement.tcl").read()
others += [(m[1], [float(m[j]) for j in (2, 3, 4, 5)]) for m in re.finditer(r"\{(\S+) \{([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)\}", S)]
for inst, r in newb:
    for n, o in others:
        if min(r[2], o[2]) - max(r[0], o[0]) > 0.05 and min(r[3], o[3]) - max(r[1], o[1]) > 0.05: hits.append((inst[:30], n[:50]))
print("moved", len(moved), "bands", [(a[:24], b) for a, b in newb], "site/band overlaps", len(hits), hits[:8])
if not dry:
    for f, txt in (("macro_place.tcl", "".join(L)), ("landing_contract.json", json.dumps(d, indent=1))):
        os.unlink(K + "/" + f); open(K + "/" + f, "w").write(txt)
