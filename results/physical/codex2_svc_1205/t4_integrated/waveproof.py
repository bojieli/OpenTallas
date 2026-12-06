"""Compose the physical primitive paths symbolically on arbitrary reset waveforms.

Inputs are independent symbols at each half cycle. Once both paths have flushed
unknown power-up state, equal expressions at both edge polarities prove equality
for every choice of input samples, including reset assertion and release.
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

def run(trace, initial):
    stages = {i: (f'{initial}.{i}', 0) for i, step in enumerate(trace) if step != 'I'}
    values = []
    for half in range(80):
        edge = 'P' if half % 2 == 0 else 'N'
        v = (half, 0)
        for i, op in enumerate(trace):
            if op == 'I':
                v = (v[0], 1 ^ v[1])
                continue
            if op not in 'PN':
                raise ValueError(op)
            prev = stages[i]
            if edge == op:
                stages[i] = (v[0], 1 ^ v[1])
            v = prev
        # New state is visible just after this edge through final combinational logic.
        out = (half, 0)
        for i, step in enumerate(trace):
            out = (out[0], 1 ^ out[1]) if step == 'I' else stages[i]
        values.append(out)
    return values

def gate(a,b):
    lhs=run(a,'orig');rhs=run(b,'eco')
    flush=next((h for h in range(80) if isinstance(lhs[h][0],int) and isinstance(rhs[h][0],int)),None)
    if flush is None or flush>=64 or any(lhs[k]!=rhs[k] for k in range(flush,80)):
        return None
    return flush

rows=list(csv.reader(Path(sys.argv[1]).open(),delimiter='\t'))
assert rows
sigs=Counter()
for name,pin,root,old,new,a,b in rows:
    assert root=='arst_n'
    flush=gate(a,b); assert flush is not None,(name,pin,a,b)
    assert gate(a,b+'I') is None and gate(a,b+'P') is None
    sigs[flush]+=1
print(json.dumps(dict(checked_pairs=len(rows), posedge_negedge_equivalent=True, max_flush_half_edges=max(sigs)+1, moved_polarity_mutants_caught=len(rows), extra_stage_mutants_caught=len(rows), flush_histogram=sigs),indent=2))
