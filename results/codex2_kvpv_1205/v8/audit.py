"""Check emitted geometry, forwarded RTL/SDC/Tcl source identity and fixed 833-ps period."""
import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def audit(kit, original):
    sys.path.insert(0, str(kit.resolve()))
    import kit_contract

    before, _ = kit_contract.clock_pin_geometry(original)
    errors, info = kit_contract.clock_pin_geometry(kit)
    budget=json.loads((kit/"budget.json").read_bytes())
    assert budget["period_ps"] == 833
    taps={t["name"]:t["xy"] for t in budget["clock"]["taps"]}
    edges={t["name"]:t["xy"] for t in budget["clock"]["edge_clocks"]}
    pins=json.loads((kit/"landing_contract.json").read_bytes())["pins"]
    exports=(kit/"landing_exports.tcl").read_text()
    rtl=(kit/"rtl/kv3_pv_v8e_part_bound.sv").read_text()
    sdc=(kit/"constraint.sdc").read_text()
    result={}
    for p in pins:
        if p.get("kind")!="clock":
            continue
        name=p["name"]
        if p["dir"]=="in":
            assert math.dist(edges[name],p["xy_um"])<0.001,(name,edges[name],p)
            continue
        src=p["source_clock_port"]
        assert p["source_clock_tap"]==src
        assert re.search(r"assign\s+"+name+r"\s*=\s*"+src+r"\s*;",rtl), (name,src,"RTL")
        match=re.search(r"findBTerm \{"+name+r"(?:\[0\])?\}\]\s*\nset cland_src \[\$cland_block findBTerm \{([^}]*)\}",exports)
        assert match and match[1]==src,(name,src,"export Tcl")
        for line in sdc.splitlines():
            if "create_generated_clock" in line and name in line:
                assert re.search(r"-source\s+\[get_ports\s+\{?"+src+r"\}?[\s\]]",line), (src,line)
                break
        else:
            raise ValueError(f"SDC generated clock absent for {name}")
        result[name]={"source":src,"pin_um":p["xy_um"],"source_um":taps[src],
                      "manhattan_um":round(sum(abs(a-b) for a,b in zip(p["xy_um"],taps[src])),4)}
    oldrtl=(original/"rtl/kv3_pv_v8e_part_bound.sv").read_text()
    moved_taps={}
    for name,rec in result.items():
        pattern=rf"(assign\s+{name}\s*=\s*)clk(?:_t[0-9]+)?(\s*;)"
        previous=re.search(rf"assign\s+{name}\s*=\s*(clk(?:_t[0-9]+)?)\s*;",oldrtl).group(1)
        if previous!=rec["source"]:
            assert moved_taps.setdefault(previous,rec["source"])==rec["source"]
        oldrtl,n=re.subn(pattern,lambda m:m[1]+rec["source"]+m[2],oldrtl)
        assert n==1,(name,n)
    for previous,new in moved_taps.items():
        old=f"input wire {previous}  /* planned physical tap: forwarded-clock export only */"
        assert oldrtl.count(old)==1,previous
        oldrtl=oldrtl.replace(old,old.replace(previous,new,1))
    assert oldrtl==rtl,"emitted bound RTL differs beyond the declared forwarded clock assignments and their two export-only tap declarations"
    assert not errors,errors
    return {"period_ps":833,"type":"kv3_pv_v8e","original_geometry_errors":before,
            "geometry_errors":errors,"ft0_clock_input_um":edges["fclk_in_ft0_i"],"outputs":result,
            "scope":"Generated kit geometry and declared RTL, SDC and placement Tcl; physical timing and DRC unmeasured.",
            "sha256":{f:digest(kit/f) for f in ("budget.json","landing_contract.json","io.tcl","constraint.sdc","landing_exports.tcl","rtl/kv3_pv_v8e_part_bound.sv")}}
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for field in ("kit","original","out"):
        ap.add_argument(field,type=Path)
    a=ap.parse_args()
    a.out.write_text(json.dumps(audit(a.kit,a.original),indent=2)+"\n")
