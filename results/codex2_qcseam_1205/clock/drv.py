"""Compare propagated electrical checks on identical representative clock cones under both library profiles."""
from pathlib import Path
import argparse
import subprocess
import json
import hashlib
import re
D=Path(__file__).resolve().parent
P=Path("/srv/opentallas-scratch2/claude/PARENT-HOLD/qc")
sta=Path.home()/".local/opentallas-tools/bin/sta"
args=argparse.ArgumentParser(description=__doc__)
args.add_argument("--out", default="electrical")
args.add_argument("trees", nargs="*")
a=args.parse_args()
out=D/a.out
out.mkdir()
tables={}
for tree in ([D/t for t in a.trees] if a.trees else [D.parent/"cones/hc4", D/"invcone2", D/"leafcone"]):
    for profile, libdir in (("pp",P/"tools/die_plan/nomcap_libs"),("standalone",Path.home()/".cache/opentallas/asap7_nldm")):
        for corner in ("FF","TT"):
            key=f"{tree.name}-{profile}-{corner}"
            lib=next(libdir.glob(f"asap7sc7p5t_INVBUF_RVT_{corner}_nldm*.lib.gz"))
            tcl=out/f"{key}.tcl"
            tcl.write_text(f"""read_liberty {lib}
read_verilog {tree}/ctree.v
link_design die_ctree
read_spef {tree}/ctree.spef
create_clock -name ref -period 833
set_input_delay 0 -clock ref [get_ports root]
set_input_transition 20 [get_ports root]
set_load 3 [all_outputs]
set_output_delay 0 -clock ref [all_outputs]
report_check_types -max_slew -max_capacitance -violators
set peak [sta::worst_slack_cmd max]
set peak [sta::worst_slack_cmd min]
set lo 99999
set hi 99999
foreach p [all_outputs] {{
  foreach diff [list [expr {{[get_property $p slack_max_rise]-[get_property $p slack_max_fall]}}] [expr {{[get_property $p slack_min_fall]-[get_property $p slack_min_rise]}}]] {{
    set lo [expr {{min($lo,416.5-$diff)}}]
    set hi [expr {{min($hi,416.5+$diff)}}]
  }}
}}
puts "PULSE $hi $lo"
puts DRV_DONE
""")
            log=out/f"{key}.log"
            with log.open("w") as f: subprocess.run([sta,"-threads","4","-no_splash","-exit",tcl],check=True,stdout=f,stderr=subprocess.STDOUT)
            by_kind={k:[] for k in ("max slew","max capacitance")}
            kind=None
            for line in log.read_text().splitlines():
                if line.strip() in by_kind: kind=line.strip()
                if "(VIOLATED)" in line:
                    name,lim,actual,slack,_=line.split()
                    by_kind[kind].append((name,float(lim),float(actual),float(slack)))
            pulse=re.search(r"^PULSE (.+) (.+)$", log.read_text(), flags=re.M)
            row={"high_min_ps":float(pulse[1]),"low_min_ps":float(pulse[2]),"lib":str(lib),"sha256":hashlib.sha256(lib.read_bytes()).hexdigest()}
            for k,items in by_kind.items():
                leaf=[v for v in items if re.match(r"(td|n10_|lf_)",v[0])]
                row[k]=dict(count=len(items), worst=min(items,key=lambda x:x[-1]) if items else None,leaf_count=len(leaf),leaf_worst=min(leaf,key=lambda x:x[-1]) if leaf else None)
            tables[key]=row
            print(key, row, flush=True)
            (out/"drv.json").write_text(json.dumps(tables,indent=2)+"\n")
