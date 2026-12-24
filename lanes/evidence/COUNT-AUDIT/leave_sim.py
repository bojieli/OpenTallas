#!/usr/bin/env python3 -I
"""DRY ONLY. usage: leave_sim.py unit [unit...]  -> headline if these proven units leave (column: proven; signed stays unless COORD uses SIGNED-EXCLUDE).
Base = PROVEN-LIST-0640-1224.tsv (178: HEAD 29, QC 149), minus units already out of the live tally. Writes nothing."""
import sys,collections
P={}
for l in open("PROVEN-LIST-0640-1224.tsv"):
    if l.startswith(("#","die")): continue
    r=l.rstrip("\n").split("\t")
    if r[0] in ("HEAD","QC"): P[r[1]]=r[0]
gone=[u for u in sys.argv[1:] if u not in P]
left=[u for u in sys.argv[1:] if u in P]
c=collections.Counter(P[u] for u in P if u not in left)
tot=sum(c.values())
print("leaving:",left,"| not in proven list:",gone)
print("HEAD %d of 32, QC %d of 195 -> %d of 227 (base 178)"%(c["HEAD"],c["QC"],tot))
