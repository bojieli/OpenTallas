# CLOSURE-DRC 12-19 (COORD): read-only replay of route_bind.exempt() on the check-only report of one database: per marker Y/N + failing condition.
# Uses route_bind own code: the special-net list as ITER0_TCL builds it (sigType CLOCK or an NDR), the measured gaps from Session.digest(markers=...).
import sys, json, re, subprocess, os
from pathlib import Path
dp, odb, rpt, work, image = sys.argv[1:6]
sys.path.insert(0, dp)
import route_bind as RB
G, PED = RB.G, RB.PED
work = Path(work); work.mkdir(parents=True, exist_ok=True)
tcl = work / "ndr.tcl"
tcl.write_text("read_db /in/final.odb\nset f [open /w/ndr.txt w]\nset g [open /w/sig.txt w]\nforeach n [[ord::get_db_block] getNets] {\n  set r [$n getNonDefaultRule]\n  puts $g \"[$n getName]\\t[$n getSigType]\\t[expr {($r ne {NULL} && $r ne {}) ? [$r getName] : {-}}]\"\n  if {[$n getSigType] eq \"CLOCK\" || ($r ne \"NULL\" && $r ne \"\")} { puts $f [$n getName] }\n}\nclose $f\nclose $g\nputs OT_NDR_DONE\n")
subprocess.check_call(["sudo", "docker", "run", "--rm", "--network", "none", "--memory", "16g", "-v", "%s:/in/final.odb:ro" % odb, "-v", "%s:/w" % work, image,
                       "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", "-no_init", "-exit", "/w/ndr.tcl"], stdout=subprocess.DEVNULL)
special = {G.plain(x) for x in (work / "ndr.txt").read_text().split()}
sig = {}
for ln in (work / "sig.txt").read_text().split("\n"):
    f = ln.split("\t")
    if len(f) == 3: sig[G.plain(f[0])] = (f[1], f[2])
found = list(PED.drc_markers(Path(rpt).read_text(errors="replace")).elements())
ask = sorted({m for m in found if RB.exempt(m, dict(inst_on_net=True, notch_clear=True, gap=10 ** 9, spacing=0), special)})
s = RB.Session(work, image, "sudo docker", RB.run_logged, 32)
gaps = s.digest(Path(odb), Path(odb), RB.sha256(Path(odb)), tag="k3_digest", metal=True, markers=ask).get("gaps") or {}
rows = []
for m in sorted(found):
    p = G.parse_marker(m); info = gaps.get(m); ok = RB.exempt(m, info, special)
    nets = [n for k, n in p["srcs"] if k == "net"]
    why = ""
    if not ok:
        if p["type"] != "Metal Spacing" or p["layer"] not in ("M1", "M2"): why = "not M1/M2 Metal Spacing"
        elif not any(n in special for n in nets): why = "no source net is CLOCK sigType or NDR"
        elif info is None: why = "no measured geometry for this marker"
        elif any(k == "inst" for k, _ in p["srcs"]) and not info.get("inst_on_net"): why = "instance source not on the clock net"
        elif len(p["srcs"]) == 1: why = "single source: notch_clear=%s" % info.get("notch_clear")
        else: why = "gap %s < spacing %s" % (info.get("gap"), info.get("spacing"))
    rows.append(dict(exempt="Y" if ok else "N", why=why, layer=p["layer"], srcs=" ".join("%s:%s" % (k, n) for k, n in p["srcs"]),
                     sig=";".join("%s=%s/%s" % ((n,) + sig.get(n, ("?", "?"))) for n in nets), measured=info, box=p.get("box")))
json.dump(dict(odb_sha256=RB.sha256(Path(odb)), image=image, total=len(found), exempt=sum(r["exempt"] == "Y" for r in rows), rows=rows), open(work / "k3_exempt.json", "w"), indent=1)
print("K3 total %d exempt %d left %d" % (len(found), sum(r["exempt"] == "Y" for r in rows), sum(r["exempt"] == "N" for r in rows)))
for r in rows: print(r["exempt"], r["layer"], r["srcs"][:70], "|", r["sig"][:90], "|", r["why"], "|", {k: v for k, v in (r["measured"] or {}).items() if k != "shapes"})
