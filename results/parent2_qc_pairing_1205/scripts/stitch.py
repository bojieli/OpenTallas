# PARENT2: stitched flat parent + 11-04 routed lane cores (die_sta.write_stitch, after CODEX-AO replay/stitch.py), FF
import sys, json
from pathlib import Path
sys.path.insert(0, "/srv/opentallas-scratch2/claude/rt/193e964c8e2d/tools/die_plan")
import die_sta as d
F = Path("/srv/opentallas-scratch2/claude/PARENT2/flat2")
el, rec = sys.argv[1], sys.argv[2]
parent = Path("/srv/opentallas-scratch2/claude/QC-PARENT-ECO/sweep/rec/%s__%s" % (el, rec))
out = Path("/srv/opentallas-scratch2/claude/PARENT2/stitch/" + rec); out.mkdir(exist_ok=True)
ch = {"u_bound.u_lane0": F/"children/l0o", "u_bound.u_lane1": F/"children/l1o", "u_bound.u_lane2": F/"children/l2", "u_bound.u_lane3": F/"children/l3"}
top = d.read_verilog(parent/"6_final.v")[el]
kids = {m: ch[i] for m, i, _ in top.insts if i in ch}
assert len(kids) == 4, kids
seams, inner, outer, stats = d.write_stitch(top, {m: d.port_dirs(p/"6_final.v") for m, p in kids.items()}, {i: str(p/"6_final.spef") for i, p in ch.items()}, str(out/"s"), die_spef=parent/"6_final.spef")
(out/"stitch.json").write_text(json.dumps(stats, indent=2))
assert not stats["skipped_multi_top"] and stats["merged_die_nets"] >= 4 * 760, stats
def c(p): return "/h" + str(p).replace("/srv/opentallas-scratch2/claude", "") if str(p).startswith("/srv") else "/h/PARENT2/stitch/" + rec + "/" + str(p)
L = ["set pdk /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM",
     "foreach vt {RVT LVT SLVT} { foreach kind {AO OA SIMPLE} { read_liberty $pdk/asap7sc7p5t_${kind}_${vt}_FF_nldm_211120.lib.gz }\n foreach f [glob -nocomplain /nomcap/*_${vt}_FF*] { read_liberty $f } }",
     "read_liberty /h/PARENT2/flat2/libs/ot_sram_1r1w2c_128x64_m1_ff.lib"]
L += ["read_verilog {%s}" % c((p/"6_final.v").resolve()) for p in list(ch.values()) + [parent]]
L.append("link_design " + el)
L += ["read_spef -path {%s} {%s}" % (i, c(Path(s).resolve())) for i, s in inner.items()]
L += ["read_spef {%s}" % c(Path(outer).resolve()), "read_spef {%s}" % c(Path(seams).resolve()), "read_sdc {%s}" % c(parent/"6_final.sdc"),
      "read_sdc /h/PARENT2/flat2/ov/%s.sdc" % rec, "set_propagated_clock [all_clocks]", Path("/srv/opentallas-scratch2/claude/PARENT2/stitch/measure.tcl").read_text()]
(out/"flat_FF.tcl").write_text("\n".join(L) + "\n")
print("STITCH_OK", rec, json.dumps(stats)[:300])
