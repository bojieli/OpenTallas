"""Build a compact source-pinned readout for the actual four-instance data and clock proofs."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
def load(n): return json.loads((D/n).read_text())
def sha(n):
    h=hashlib.sha256()
    with (D/n).open("rb") as f:
        while b:=f.read(1<<20): h.update(b)
    return h.hexdigest()
def corners(run):
    r=load(run+"/die_sta.json")
    out={}
    for c,t in (("FF","min"),("TT","max")):
        q=r["corners"][c]
        data={k:x[t] for k,x in q["seams"].items() if x[t]}
        group, worst=min(data.items(),key=lambda x:x[1]["worst"])
        out[c]={"groups":len(data),"bits":sum(x["bits"] for x in data.values()),"worst_ps":worst["worst"],"worst_group":group,
                "failing_groups":sum(x["worst"]<(0 if c=="FF" else -42) for x in data.values()),
                "data_pair_skew_diagnostic_ps":q["pair_skew"]["seam_worst_abs"], "opensta_exit":q["exit"]}
    return {"native_aggregate":r["verdict"]["status"],"native_reason":r["verdict"].get("fail_reason"),"corners":out,
            "period_ps":r["period_ps"],"setup_uncertainty_ps":r["unc_setup_ps"],"hold_uncertainty_ps":r["unc_hold_ps"],"sha256":sha(run+"/die_sta.json")}
q=load("refined_electrical/drv.json")
result={"host":"epyc8","root":str(D),"scope":"QC r002p static hierarchical parent; four included instances; extracted routed child ILMs; modeled die tree and zero-length parent data abutments",
        "route_signoff":"not measured","instances":load("pair/clean.coverage.json"),"full_tree_taps":57162,
        "data_and_clock_receipts":{"prior_parent":corners("reference"),"original_electrically_repaired":corners("shortsta"),"five_edit_parent":corners("fix5")},
        "conventional_tree_repair":{"replaced_buffers":782865,"positive_terminal_buffers":4898,"added_fanout_inverters":30030,"added_wire_repeaters":56542+66,
                        "cell_area_original_um2":787763*.4374,"cell_area_repaired_um2":4898*.4374+(782865+30030+56542+66)*.55404},
        "full_tree_electrical":{"load_ff":3,"input_slew_ps":20,"corners":q},
        "parent_data_eco":{"HB4xp67_ASAP7_75t_R":11037,"destinations":load("fix5.json")},
        "linked_forward_clock_witnesses":{},"input_sha256":{n:sha(n) for n in ("fullrefine/ctree.v","fullrefine/ctree.spef","pair/clean.v","fix5/seam_cells.v","clock_witnesses.json","braced-sdc.patch","confirm_full/ctree.v","confirm_full/ctree.spef","confirm_refine/ctree.v","confirm_refine/ctree.spef")}}
for c in ("FF","TT"):
    proof=D/f"proof_{c}/witnesses.txt"
    text=proof.read_text()
    result["linked_forward_clock_witnesses"][c]={"linked_pass":sum(l.startswith("CLOCK_TRANSFER") and " PASS " in l for l in text.splitlines()),"min_period_min_pulse_violations":(D/f"proof_{c}/pulse.log").read_text().count("(VIOLATED)"),"receipt_sha256":sha(f"proof_{c}/witnesses.txt")}
if (D/"nativefix/die_sta.json").exists(): result["data_and_clock_receipts"]["native_clock_classification_fixed"]=corners("nativefix")
(D/"clock_result.json").write_text(json.dumps(result,indent=2)+"\n")
