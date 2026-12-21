import sys, json
sys.path.insert(0, "/srv/opentallas-scratch2/claude/rt/54470e3aba98/tools/die_plan")
import drc_truth as T
odb, out, work = sys.argv[1:4]
orig = T.classify
def spy(marks, need=T.MIN_GAP_NM):
    json.dump(marks, open(out, "w"))
    return orig(marks, need)
T.classify = spy
r = T.run(odb, threads=8, mem=48, work=work)
print("DRC_TRUTH", r["report_markers"], r["class_a"], r["real_candidates"], r["odb_sha256"][:12])
