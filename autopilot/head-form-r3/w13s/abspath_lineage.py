"""HEAD-FORM-R3 11-28: P-ABSPATH-WAVEPREP-LINEAGE evidence for W13s. argv: RT W13Q_PREP W13S_PREP OUT"""
import json, sys, hashlib
from pathlib import Path
rt, qp, sp, out = sys.argv[1:5]
sys.path.insert(0, str(Path(rt) / "tools/die_plan"))
import plan_gate_pre as G
qp, sp = Path(qp), Path(sp)
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
L = []
L.append("# P-ABSPATH-WAVEPREP-LINEAGE evidence, HEAD W13s (HEAD-FORM-R3, 11-28)")
L.append("# Method: mv_lineage.py (e448741df80b, HEAD-INT-R3 ruling (a)) ran as WAVEPREP_FIX in form_gate.v8 before wave_prepare_refresh;")
L.append("#  it moved exactly the 11 past-event l48* lineage records of wave_prepare.json under history.lineage_moved_1128.records (key 'history'")
L.append("#  is in plan_gate_pre ABS_SKIP). Kit gen does not read these records (kit_wave pre_gen_inputs). Plan and sidecar untouched.")
L.append(f"# before: {qp}/wave_prepare.json sha {sha(qp/'wave_prepare.json')[:12]}")
L.append(f"# after:  {sp}/wave_prepare.json sha {sha(sp/'wave_prepare.json')[:12]}")
L.append(f"# plan {sha(sp/'source_plan.json')[:12]} (W13q {sha(qp/'source_plan.json')[:12]}), sidecar {sha(sp/'source_sidecar.json')[:12]} (W13q {sha(qp/'source_sidecar.json')[:12]})")
lf = Path("/srv/opentallas-scratch2/claude/HEAD-INT-R3/form_i1/w13s_leafdiff.txt")
L.append(f"# leaf diff: intel1:{lf} (168 leaves removed = the 11 l48* keys, all verbatim under history.lineage_moved_1128.records, 0 other changes)")
wq = json.loads((qp / "wave_prepare.json").read_text())
ws = json.loads((sp / "wave_prepare.json").read_text())
moved = ws["history"]["lineage_moved_1128"]["records"]
L.append("# columns: n  wave_prepare.json key path (before)  missing absolute target  l48 record  now at")
n = 0
for jp, v in G.abs_refs(wq):
    if Path(v).exists():
        continue
    rec = jp.split("/")[1]
    assert rec in moved, (jp, "not moved")
    n += 1
    L.append(f"{n}\twave_prepare.json:{jp}\t{v}\t{rec}\thistory/lineage_moved_1128/records{jp}")
L.append(f"# total missing absolute paths in W13q wave_prepare.json: {n}")
for tag, p in (("W13s", sp), ("W13q", qp)):
    f = G.abspath_findings(str(p / "source_plan.json"), sidecar=str(p / "source_sidecar.json"), today="2026-11-29")
    L.append(f"# PRE abspath_findings (rt {Path(rt).name}, today=2026-11-29 strict, no OT_PLAN_ABSPATH) {tag}: {len(f)} finding(s)")
    for x in f: L.append("#   " + x[:400])
Path(out).write_text("\n".join(L) + "\n")
print("\n".join(L[-6:]))
