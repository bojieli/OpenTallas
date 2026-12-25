#!/usr/bin/env python3
"""bftile_wrap.py WORK [N=1]: emit the kit-form BFTILE ot_s81_bftile__tN_bound from the proven cut (bftile_cut.py output WORK/bf_rtl) and prove it against the region (TILES2-BFT 12-06; etile_wrap.py retargeted).

Kit form: module ot_s81_bftile__tN_bound; ports by (direction, width): in clk, rst_i (the region reset root), xai_i 283, xbi_i 266, cc_i 15, pl_i 536, fr_i (the frame input, 321 or 198);
out qa_o 283, qb_o 266, qp_o 536, cc_o 15, lane_w_o / lane_e_o 63 (rt_*a / rt_*b), so_o 2.  The 13 hard cores are renamed to the h9_r2 BFTILE plan names (u_u_e13, e13w, e13e, s13, c13_i, t8, t8_payload) so
one core placement plan serves every form; shared reset ranks the cut takes as inputs are replicated INSIDE the tile (the region's own private rank chain copied, root := rst_i).
It is emitted from the PROVEN cut (bftile_cut.py output bf_rtl), by renames and replica cells only.  Proof (the file that goes into the kit is the one proven):
the recomposed region instantiates the emitted _bound through a pure port adapter; check_cut_equivalence.py compares cell/parameter/port-bit/net classes, with
rename.json (core names back to the region's) and dup.json (the replicated rank cells) and its mutation rejection.
  OUT: WORK/kit_N/ot_s81_bftile__tN_bound.sv, WORK/proof_kit_N/ (yosys json + checker result)"""
import glob, json, os, re, shutil, subprocess, sys

W = os.path.abspath(sys.argv[1]); K = "BF"; N = sys.argv[2] if len(sys.argv) > 2 else "1"
os.chdir(W)
TOP = "ot_s81_bftcut"; KT = "ot_s81_bftile__t%s" % N
T = open("bf_rtl/%s_bound.sv" % TOP).read()
ports = json.load(open("bf_rtl/ports.json"))
region_f = glob.glob("kitrtl/*_bound.sv")[0]
R = open(region_f).read()
stem = os.path.basename(region_f)[:-3]

# --- header ports of the cut tile
hdr_end = T.index("\n);")
hdr = T[:hdr_end]
pl = re.findall(r"^\s*(input|output) wire (?:\[(\d+):0\] )?(\w+)", hdr, re.M)
wid = {n: (int(w) + 1 if w else 1) for _, w, n in pl}
ins = [n for d, _, n in pl if d == "input"]; outs = [n for d, _, n in pl if d == "output"]
role = {}
rootm = [n for n in ins if re.match(r"i_d\d+_", n) and not re.search(r"_r\d+$", n)]
assert len(rootm) == 1, ins
ROOT = rootm[0][2:]
role[rootm[0]] = "rst_i"
repl = []
IN_BY_W = {283: "xai_i", 266: "xbi_i", 15: "cc_i", 536: "pl_i", 321: "fr_i", 198: "fr_i"}
OUT_BY_W = {283: "qa_o", 266: "qb_o", 536: "qp_o", 15: "cc_o", 2: "so_o"}
for n in ins:
    if n == "i_clk": role[n] = "clk"
    elif n == rootm[0]: pass
    elif re.fullmatch(r"i_%s_r\d+" % ROOT, n): repl.append(n)
    elif wid[n] in IN_BY_W: role[n] = IN_BY_W[wid[n]]
    else: raise SystemExit("unmapped input %s" % n)
for n in outs:
    if wid[n] in OUT_BY_W: role[n] = OUT_BY_W[wid[n]]
o63 = sorted((n for n in outs if wid[n] == 63), key=lambda n: re.sub(r"\d+", "", n.split("_rt_")[-1]) if "_rt_" in n else n)
assert len(o63) == 2, o63
role[o63[0]] = "lane_w_o"; role[o63[1]] = "lane_e_o"
assert len(set(role.values())) == len(role) and len(role) == len(ins) - len(repl) + len(outs), role
assert {"clk", "rst_i", "xai_i", "xbi_i", "cc_i", "pl_i", "fr_i", "qa_o", "qb_o", "qp_o", "cc_o", "lane_w_o", "lane_e_o", "so_o"} == set(role.values()), sorted(role.values())

# --- shared reset ranks the cut takes as inputs: replicate the region's private chain inside the tile
dup, rep_txt = [], []
rtxt = {m[2]: m for m in re.finditer(r"^\s*(ot_dp_rrelay\w*)\s+(u_\w+)\s*\(\.clk\(clk\),\s*\.d\(([^)]*)\),\s*\.q\(([^)]*)\)\);.*$", R, re.M)}
byq = {m[4].strip(): m for m in rtxt.values()}
for n in repl:
    net = "%s_%s[0]" % (ROOT, n.split("_r")[-1] and "r" + n.split("_r")[-1]); chain = []
    while net != "%s[0]" % ROOT:
        m = byq[net]; chain.append(m); net = m[3].strip()
    rep_txt.append("    wire [0:0] %s;" % n)
    prev_d = "i_%s[0]" % ROOT
    names = []
    for m in reversed(chain):
        q = m[4].strip(); nm = m[2]
        qn = "%s[0]" % n if q.endswith("[0]") and q.startswith("%s_r" % ROOT) and q == "%s_r%s[0]" % (ROOT, n.split("_r")[-1]) else "rep_" + q
        if not qn.startswith(n):
            rep_txt.append("    wire %s;" % qn)
        rep_txt.append("    %s %s (.clk(i_clk[0]), .d(%s), .q(%s));" % (m[1], nm, prev_d, qn)); prev_d = qn; dup.append(nm)
ins_main = [n for n in ins if n not in repl]

# --- body: drop the header, rename cores, rewrite port wires
ecut = json.load(open(glob.glob("ecut_bf*.json")[0]))
cores = ecut["cores"]
assert len(cores) == 13, cores
plan = ["u_u_e13", "u_u_e13w", "u_u_e13e", "u_u_s13"] + ["u_u_c13_%d" % i for i in range(7)] + ["u_u_t8", "u_u_t8_payload"]
ren = dict(zip(ecut["cores"], plan))
body = T[hdr_end + 3:]
body = body[:body.rindex("endmodule")]
for a, b in sorted(ren.items(), key=lambda x: -len(x[0])):
    body = re.sub(r"\b%s\b" % re.escape(a), b, body)
kit_ports = ["clk", "xai_i", "xbi_i", "cc_i", "pl_i", "fr_i", "rst_i", "qa_o", "qb_o", "qp_o", "cc_o", "lane_w_o", "lane_e_o", "so_o"]
kw = {"clk": 1, "xai_i": 283, "xbi_i": 266, "cc_i": 15, "pl_i": 536, "rst_i": 1, "qa_o": 283, "qb_o": 266, "qp_o": 536, "cc_o": 15, "lane_w_o": 63, "lane_e_o": 63, "so_o": 2}
kw["fr_i"] = [wid[n] for n in ins if role.get(n) == "fr_i"][0]
head = ["`timescale 1ns/1ps", "`default_nettype none",
        "// GENERATED by tools/s81_col/bftile_wrap.py from the proven cut %s of %s; kit form of %s (cores renamed to the h9_r2 BFTILE plan names; ranks replicated: %s)" % (TOP, stem, KT, ",".join(repl) or "none"),
        "module %s_bound (" % KT]
for p in kit_ports:
    d = "output" if p.endswith("_o") else "input"
    head.append("    %s  wire%s %s%s" % (d, " [%d:0]" % (kw[p] - 1) if kw[p] > 1 else "", p, "," if p != kit_ports[-1] else ""))
head.append(");")
adapt = []
for n in ins_main:
    adapt.append("    wire [%d:0] %s;" % (wid[n] - 1, n)); adapt.append("    assign %s = %s;" % (n, {"clk": "clk", "rst_i": "rst_i"}.get(role[n], role[n])) if wid[n] > 1 else "    assign %s = %s;" % (n, role[n]))
for n in outs:
    adapt.append("    wire [%d:0] %s;" % (wid[n] - 1, n)); adapt.append("    assign %s = %s;" % (role[n], n))
out = "\n".join(head) + "\n" + "\n".join(adapt) + "\n" + "\n".join(rep_txt) + "\n" + body + "endmodule\n`default_nettype wire\n"
os.makedirs("kit_%s" % N, exist_ok=True)
open("kit_%s/%s_bound.sv" % (N, KT), "w").write(out)

# --- proof: recomposed region = region minus tile + adapter (gs-port names -> kit ports) + the emitted tile
rec = open("bf_rtl/%s_recomposed.sv" % stem).read()
conn = {}
for m in re.finditer(r"\.(\w+)\(([^\n]*?)\),?\n", rec[rec.index("%s u_spine (" % TOP):]): conn[m[1]] = m[2]
PW = "%s_proofadapt" % KT
ad = ["module %s (" % PW] + [",\n".join(("    %s wire%s %s" % ("input" if n.startswith("i_") else "output", " [%d:0]" % (wid[n] - 1) if wid.get(n, 1) > 1 else "", n)) for n in pl_names) for pl_names in [[n for _, _, n in pl if n not in repl]]] + [");"]
ad = "\n".join(ad) + "\n"
ad += "    %s_bound u_bound (\n" % KT + ",\n".join(["        .%s(%s)" % (role[n], n) for n in ins_main if True] + ["        .%s(%s)" % (role[n], n) for n in outs]) + "\n    );\nendmodule\n"
open("kit_%s/%s.sv" % (N, PW), "w").write("`timescale 1ns/1ps\n`default_nettype none\n" + ad + "`default_nettype wire\n")
rec2 = rec.replace("%s u_spine (" % TOP, "%s u_spine (" % PW)
for n in repl:                      # the cut's replicated-rank inputs no longer exist as ports
    rec2 = re.sub(r"\n\s*\.%s\([^\n]*\),?" % re.escape(n), "", rec2)
rec2 = re.sub(r",(\s*\n\s*\)?;?\s*\nendmodule)", r"\1", rec2) if False else rec2
open("kit_%s/%s_recomposed.sv" % (N, stem), "w").write(rec2)
PR = "proof_kit_%s" % N
shutil.rmtree(PR, ignore_errors=True); os.makedirs(PR)
for f in glob.glob("kit_%s/*.sv" % N): shutil.copy(f, PR)
shutil.copy("proof/check_cut_equivalence.py", PR)
c = open(PR + "/check_cut_equivalence.py").read()
c = c.replace("def cell_name(name, cell):", "RENAME = json.loads(Path('rename.json').read_text()) if Path('rename.json').exists() else {}\n\n\ndef cell_name(name, cell):", 1)
c = c.replace("    if name.startswith(TILE_PREFIX):\n        return name.removeprefix(TILE_PREFIX)", "    if name.startswith(TILE_PREFIX):\n        return RENAME.get(name.removeprefix(TILE_PREFIX), name.removeprefix(TILE_PREFIX))", 1)
open(PR + "/check_cut_equivalence.py", "w").write(c)
json.dump({b: a for a, b in ren.items()}, open(PR + "/rename.json", "w"))
json.dump({"duplicated": dup}, open(PR + "/dup.json", "w"))
extra = " ".join(os.path.abspath(e) for e in glob.glob("kitrtl/ot_h9r0_aff.sv"))
open(PR + "/original.ys", "w").write("read_verilog -sv %s %s\nhierarchy -top %s\nproc\nflatten\nwrite_json original.json\n" % (os.path.abspath("kitrtl/%s.sv" % stem), extra, stem))
open(PR + "/recomposed.ys", "w").write("read_verilog -sv %s_bound.sv %s.sv %s_recomposed.sv %s\nhierarchy -top %s_recomposed\nproc\nflatten\nwrite_json recomposed.json\n" % (KT, PW, stem, extra, stem))
Y = os.environ.get("OT_YOSYS") or os.path.expanduser("~/.local/opentallas-tools/yosys-0.68/bin/yosys")
for ys in ("original", "recomposed"):
    r = subprocess.run([Y, "-q", "-s", ys + ".ys"], cwd=PR, capture_output=True, text=True, timeout=1500)
    if r.returncode: print("YOSYS FAIL", ys, r.stderr[-700:]); sys.exit(1)
r = subprocess.run([sys.executable, "-I", "check_cut_equivalence.py"], cwd=PR, capture_output=True, text=True)
print("KIT", KT, "replicated", dup, "FRAME", kw["fr_i"])
print("PROOF rc", r.returncode, (r.stdout + r.stderr)[-600:].replace("\n", " "))
sys.exit(r.returncode)
