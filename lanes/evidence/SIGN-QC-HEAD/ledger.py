#!/usr/bin/env python3
"""HEAD+QC sign-off ledger (SIGN-QC-HEAD, COORD R26): one row per unit not signed or signed with an open mark.
Reads lanes/STAGE1-TALLY.tsv + mark lists; unsigned-unit notes come from headqc_notes.tsv beside this file (die, unit, check, owner, eta)."""
import os, collections, time
L = os.path.expanduser("~/coord/lanes"); H = os.path.join(L, "evidence/SIGN-QC-HEAD")
def tsv(p):
    try: return [l.rstrip("\n").split("\t") for l in open(os.path.join(L, p)) if l.strip() and not l.startswith("#")]
    except OSError: return []
t = tsv("STAGE1-TALLY.tsv"); head = t[0]
R = [dict(zip(head, r + [""] * (len(head) - len(r)))) for r in t[1:]]
notes = {(r[0], r[1]): r[2:] for r in tsv("evidence/SIGN-QC-HEAD/headqc_notes.tsv")}
keep = {r[1]: r[7] for r in tsv("evidence/LAYERS2/DIE-KEEPOUT-VIOLATED.tsv") if len(r) > 7}
repin = {f for row in tsv("evidence/DIE-QC/qc_repin11.tsv") for f in row[:2]}
out = []
for r in R:
    if r["die"] not in ("HEAD", "QC"): continue
    k = (r["die"], r["unit"]); marks, checks, owners, etas = [], [], [], []
    if r["signed"] != "yes":
        n = notes.get(k, ["no note yet: " + (r["blocker"] or "see TYPE-STATUS"), r["owner"] or "SIGN-QC-HEAD", "none"])
        marks.append("UNSIGNED"); checks.append(n[0]); owners.append(n[1]); etas.append(n[2])
    if r["slot_fit"]:
        marks.append("SLOT-FIT"); a = r["slot_fit"]
        if r["die"] == "QC" and r["unit"] in repin:
            checks.append("pins at pre-SUC-N position: rebuild (evidence/DIE-QC/qc_repin11.tsv)"); owners.append("QC-PLACE"); etas.append("none")
        elif r["die"] == "QC":
            checks.append("die-view proof from the counted database, then RECORDS-HYGIENE clears (" + a[:50] + ")"); owners.append("DIE-QC"); etas.append("12-08 15:00-16:00 (its estimate)")
        else:
            checks.append("slot fit: " + a[:70]); owners.append("DIE-ASSEMBLY"); etas.append("none")
    if r["die_keepout"]:
        c = keep.get(r["unit"], "not classified"); marks.append("KEEPOUT")
        checks.append("die keepout: " + c); owners.append({"die-can-move": ("DIE-QC" if r["die"] == "QC" else "DIE-ASSEMBLY") + " records moved landing", "needs-reroute": "build lane re-route"}.get(c, "STACK-TOOLS classifies")); etas.append("none")
    if r["mdrc_recheck"]:
        marks.append("MDRC-RECHECK"); checks.append("merged DRC re-check on current deck"); owners.append("MDRC-CORES"); etas.append("12-08 16:00-21:00 (its estimate)")
    if r["layout_replace"]:
        marks.append("REPLACE-LAYOUT"); checks.append("rebuild: " + r["layout_replace"][:70]); owners.append(("QC-PLACE" if r["die"] == "QC" else "HEAD-FIX") + " (counted with mark; unsigned units first)"); etas.append("none")
    if r["old_stack"] == "yes":
        marks.append("OLD-STACK"); checks.append("re-route below M10"); owners.append("HEAD-BLOCK"); etas.append("with its rebuild")
    if r["die_obligation"]:
        marks.append("DIE-OBLIGATION"); checks.append("die check must close: " + r["die_obligation"][:60]); owners.append("DIE-QC/DIE-ASSEMBLY"); etas.append("at die cut")
    if marks and r["equivalence"] == "PENDING":
        marks.append("EQUIV-PENDING"); checks.append("equivalence (pending does not remove sign-off; NOT-EQUIVALENT does)"); owners.append("EQUIV-HEADQC"); etas.append("none")
    elif not marks and r["equivalence"] == "PENDING":
        marks.append("EQUIV-PENDING-ONLY"); checks.append("equivalence (pending does not remove sign-off; NOT-EQUIVALENT does)"); owners.append("EQUIV-HEADQC"); etas.append("none")
    if marks: out.append((r["die"], r["unit"], r["signed"], ",".join(marks), " | ".join(checks), " | ".join(owners), " | ".join(etas)))
out.sort(key=lambda x: (x[2] == "yes", x[3] == "EQUIV-PENDING-ONLY", x[0], x[1]))
stamp = time.strftime("%Y-%m-%d %H:%M")
with open(os.path.join(H, "HEADQC-LEDGER.tsv"), "w") as f:
    f.write("# HEAD+QC sign-off ledger, %s (ledger.py; rerun to refresh)\ndie\tunit\tsigned\tmarks\tchecks_needed\towners\tetas\n" % stamp)
    for x in out: f.write("\t".join(x) + "\n")
un = [x for x in out if x[2] != "yes"]; ph = [x for x in out if x[2] == "yes" and x[3] != "EQUIV-PENDING-ONLY"]; eq = [x for x in out if x[3] == "EQUIV-PENDING-ONLY"]
print("unsigned", len(un), "signed-with-physical/DRC-mark", len(ph), "signed-equivalence-pending-only", len(eq))
c = collections.Counter(m for x in out if x[2] == "yes" for m in x[3].split(",")); print("marks on signed", dict(c))
