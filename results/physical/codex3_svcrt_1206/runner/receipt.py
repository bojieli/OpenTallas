"""Record the measured gates and export only the files actually produced."""
from pathlib import Path
import hashlib
import json
import os
import re
import socket
import sys

out=Path(sys.argv[1]); kit=out/"kit"; audit=out/"audit"; dest=out/"export"
base=kit/"run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
router=kit/"run/logs/asap7/dp_svc_hi_dsdv_svc_rs__t4/base/5_2_route.json"
def read(p):
    return json.loads(p.read_text()) if p.is_file() else {}
def text(p):
    return p.read_text(errors="replace") if p.is_file() else ""
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for buf in iter(lambda:f.read(2**20),b""):h.update(buf)
    return h.hexdigest()

diagnostic = read(kit/"resume.json").get("diagnostic_only") is True
so = kit/("diagnostic_timing/signoff.json" if diagnostic else "signoff/signoff.json")
rec = read(so)
sys.path.insert(0,str(kit))
from signoff_profile import internal_hold_measurement, metrics
_,tt,ff,ff_source=metrics(rec)
hold=internal_hold_measurement(rec)
raw=read(router)
count=raw.get("detailedroute__route__drc_errors")
fresh=audit/"fresh.rpt"
dr_complete=(text(audit/"fresh.rc").strip()=="0" and "SVC_FRESH_DRC_COMPLETE" in text(audit/"fresh.log") and fresh.is_file())
fresh_count=None
if dr_complete:
    with fresh.open() as f: fresh_count=sum(line.startswith("violation type: ") for line in f)
ss=read(audit/"short_scan.json")
ss_complete=(text(audit/"short_scan.rc").strip()=="0" and ss.get("shapes",0)>0 and isinstance(ss.get("net_pairs"),int))
cov=read(audit/"coverage.json"); merged=read(kit/"merged_gds_drc/verdict.json")
native_cells=read(kit/"merged_gds_drc/parent_cells.json")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from clock_period import core_clock_period
from tap_sink_receipt import record as record_tap_sinks
final_sdc = base/"6_final.sdc"
final_clock = core_clock_period(final_sdc) if final_sdc.is_file() else None
expected = set()
for lef in (kit/"macros").glob("*.lef"):
    with lef.open() as f:
        expected.update(match.group(1) for line in f if (match:=re.match(r"^MACRO\s+(\S+)",line)))
used = set()
final_def = base/"6_final.def"
if final_def.is_file():
    with final_def.open() as f:
        inside = False
        for line in f:
            if line.startswith("COMPONENTS "):
                inside = True
            elif line.startswith("END COMPONENTS"):
                break
            elif inside:
                m = re.match(r"^\s*-\s+\S+\s+(\S+)",line)
                if m and m.group(1) in expected:
                    used.add(m.group(1))
missing_logic = []
missing_mem_phy = []
rom = []
for name in sorted(used - set(native_cells.get("filled", {}))):
    if name.lower().startswith("ot_rom_"):
        rom.append(name)
    elif name.lower().startswith("ot_sram_") or re.search(r"(^|_)(phy|pma)(_|$)", name.lower()):
        missing_mem_phy.append(name)
    else:
        missing_logic.append(name)
files={}
def save(p,label):
    if not p.is_file() or (not p.stat().st_size and label.parts[0] != "audit"): return
    target=dest/label; target.parent.mkdir(parents=True,exist_ok=True)
    os.link(p.resolve(),target)
    files[str(label)]={"size":p.stat().st_size,"sha256":sha(p)}

for p in sorted(base.glob("*")):
    if p.name.startswith("6_final.") or p.name.endswith((".lef",".lib",".lib.gz")):
        save(p,Path("routed")/p.name)
if so.exists():
    for p in so.parent.rglob("*"):
        if p.is_file() and (p.suffix in {".json",".lib",".tsv"} or p.name in {"sta.log","session.tcl"} or p.name.endswith(".lib.gz")):
            save(p,Path("signoff")/p.relative_to(so.parent))
for p in (router,out/"provenance/clock-window.json",out/"provenance/signoff-active-sha256.txt",kit/"merged_gds_drc/verdict.json",kit/"merged_gds_drc/parent_cells.json",kit/"merged_gds_drc/merged.gds",
          kit/"merged_gds_drc/kit_plan.json",kit/"config.mk",kit/"constraint.sdc",kit/"abstract_exact_receipt.json",
          kit/"land_slots.json",kit/"face_guard.json",kit/"row_readiness.json",kit/"ROW-READY.json",kit/"resume.json",out/"input.json"):
    save(p,Path("evidence")/p.name)
for p in audit.iterdir():
    if p.is_file():save(p,Path("audit")/p.name)
layout=("routed/6_final.gds" in files or "evidence/merged.gds" in files)
routed=all("routed/6_final."+ext in files for ext in ("odb","v","sdc","spef","def")) and layout
# The receipt requires a fresh STA row witness from each final-route corner.
# Both logs must come from this attempt and the session must load its own final
# ODB and SPEF before propagating the physical clock trees.
corner_witness = {}
tap_scope = {}
for name in ("tt", "ff"):
    c = (rec.get("corners") or {}).get(name, {})
    session = so.parent/name/"session.tcl"
    log = so.parent/name/"sta.log"
    program = text(session)
    corner_log = text(log)
    measured = re.findall(r" (clk(?:_t[0-9]+|_c[0-9]+)?)=-?[0-9.]+\(", next(
        (line for line in corner_log.splitlines() if line.startswith("OT_TAP_RC mean(min-max,sinks):")), ""))
    sites = dict((row[0], row[1:]) for row in re.findall(
        r"^SVCRT_TAP_SITE (\S+) (-?\d+) (-?\d+) (-?\d+) (-?\d+)$", corner_log,re.M))
    site_units = re.search(r"^SVCRT_TAP_DONE (\d+)$", corner_log,re.M)
    if site_units:
        tap_scope[name] = record_tap_sinks(out, so.parent/name, measured, sites)
    required = (base/"6_final.odb",base/"6_final.spef",base/"6_final.sdc")
    if (c.get("done") is True and c.get("rc") == 0 and not c.get("errors")
            and c.get("parasitics") == "spef" and measured and site_units
            and tap_scope[name]["valid"]
            and len(set(measured)) == len(measured) and set(measured) <= set(sites)
            and "read_db /base/6_final.odb" in program
            and "read_spef /base/6_final.spef" in program
            and "set_propagated_clock [all_clocks]" in program
            and all(f.is_file() and log.stat().st_mtime_ns >= f.stat().st_mtime_ns for f in required)):
        corner_witness[name] = {"basis":"EXTRACTED", "tap_rows":len(measured),
                                "tap_sites_dbu":{p:sites[p] for p in sorted(measured)},
                                "dbu_per_um":int(site_units[1]), "log_sha256":sha(log),
                                "session_sha256":sha(session)}
extracted = set(corner_witness) == {"tt", "ff"}
# This tile signs against a type-wide interface budget. Qualification of
# site-specific parent timing remains separate from measured tile insertion.
external_tap_rows_verified = False
ttff=extracted and final_clock==833.0 and tt is not None and tt>=-42 and ff is not None and ff>=0 and hold["complete"]
native=rec.get("verdict")
signals={"host":socket.gethostname(),"timing_basis":"EXTRACTED" if extracted else None,
         "corner_tap_witness":corner_witness,"corner_tap_sink_records":tap_scope,
         "external_tap_rows_verified":external_tap_rows_verified,"profile":"S81 academic closure, 833 ps",
         "input":read(out/"input.json"),"routed_database_used_for_diagnostics":text(audit/"database").strip(),
         "router_record":str(router),"router_drc_count":count,
         "fresh_drt_marker_count":fresh_count,"fresh_drt_complete":dr_complete,
         "all_layer_short_scan_complete":ss_complete,"shorts":ss.get("shorts"),"net_pairs":ss.get("net_pairs"),
         "shapes":ss.get("shapes"),"short_scan_scope":"net-to-net routing and supply wire/via shapes; excludes pin and obstruction checks",
         "final_core_clock_ps":final_clock,"used_lef_masters":sorted(used),
         "unfilled_logic_masters":missing_logic,"unfilled_sram_phy_masters":missing_mem_phy,
         "unfilled_rom_masters":rom,"tt_setup_ps":tt,"ff_internal_hold_ps":ff,"ff_source":ff_source,"internal_hold":hold,
         "native_signoff_verdict":native,"native_reasons":rec.get("reasons"),
         "merged_drc_native_verdict":merged.get("verdict"),"merged_child_inventory":cov or None,
         "merged_source_records":{"missing":native_cells.get("missing"),"filled":native_cells.get("filled"),
                                  "empty_allowed_by_native_deck":native_cells.get("empty_allowed")},
         "routed_export_present":routed,"export_files":files}
# A native merged result alone cannot decide the owner's SRAM/PHY ruling.
coverage_complete=(text(audit/"coverage.rc").strip()=="0" and cov.get("reachable_cells",0)>0 and
                   not cov["other_empty_cells_requiring_fill_or_identification"] and
                   bool(used) and not missing_logic)
signals["physical_gates_met"]=bool(ttff and count==0 and routed and ss_complete and ss.get("net_pairs")==0 and ss.get("shorts")==0)
signals["merged_coverage_clear"]=coverage_complete
signals["routed_physical_signoff"] = bool(
    signals["physical_gates_met"] and merged.get("verdict") == "PASS"
    and coverage_complete and not diagnostic
)
signals["credit"] = {
    "routed": routed,
    "routed_plus_drc": bool(routed and count == 0 and ss_complete
                            and ss.get("net_pairs") == 0 and ss.get("shorts") == 0),
    "routed_plus_timing": bool(routed and ttff),
    "signed_off": signals["routed_physical_signoff"],
}
row = read(kit/"row_readiness.json")
signals["row_readiness"] = row or None
signals["modified_netlist_equivalence"] = "PENDING"
signals["equivalence_evidence_scope"] = "Requires an independent proof on the final modified netlist or ODB; reused synthesis or pre-place LEC cannot establish it."
signals["root_go_proven"] = row.get("root_go_proven") is True
signals["arrival_adoption_admissible"] = row.get("adoption_ok") is True
signals["row_adoptable"] = signals["routed_physical_signoff"]
signals["qualified"] = signals["routed_physical_signoff"]
dest.mkdir(exist_ok=True)
(dest/"manifest.json").write_text(json.dumps(signals,indent=2)+"\n")
print(json.dumps({k:v for k,v in signals.items() if k not in {"export_files","merged_source_records","native_reasons","input"}},indent=1))
sys.exit(0 if signals["qualified"] else 1)
