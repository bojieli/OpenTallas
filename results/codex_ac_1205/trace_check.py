import json
from pathlib import Path
def inputs(name):
    raw=Path('trace-'+name+'.tsv').read_text().splitlines()
    rows=dict(s.split('\t',1) for s in raw)
    assert len(raw)==len(rows)
    return rows
old,new=inputs('base'),inputs('bay')
assert old.keys()==new.keys()
diff={pin:[old[pin],new[pin]] for pin in old if old[pin]!=new[pin]}
assert len(diff)==1, list(diff.items())[:12]
pin,(src,dst)=next(iter(diff.items()))
assert 'lkf_nk_head3_e0_u_kt_gf_in' in pin and pin.endswith('/CLK')
assert src=='clknet_leaf_47_clk_t2' and dst=='clknet_5_24__leaf_clk_t2'
result={'original_signal_and_port_terminals':len(old),'different_normalized_data_nets':0,
'changed_clock_attachment_after_folding_new_cells':diff,'check':'OpenDB connectivity with declared noninverting buffer/latch/falling-edge capture data arcs folded. Temporal equivalence remains pending.'}
Path('trace-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
