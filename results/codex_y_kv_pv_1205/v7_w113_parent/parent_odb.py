import json,sys
from pathlib import Path
import openroad as ora
from openroad import Design,Tech
tech=Tech();d=Design(tech)
p=Path('/work/run/results/asap7/dp_kv3_pv_v7/base/2_floorplan.odb');d.readDb(str(p))
b=d.getBlock();u=b.findInst('u_bound.u_cland_i_pvw__u_ctl_req_t')
assert u and u.getMaster().getName()=='kv_cland_w113_ns_541f9_f17280'
box=u.getBBox()
pins={t.getMTerm().getName():t.getNet().getName() if t.getNet() else None for t in u.getITerms()}
def loc(rect):return [rect.xMin(),rect.yMin(),rect.xMax(),rect.yMax()]
r=dict(master=u.getMaster().getName(),instance=u.getName(),orientation=str(u.getOrient()),status=str(u.getPlacementStatus()),bbox_dbu=loc(box),dbu_per_um=b.getDbUnitsPerMicron(),iterms=len(pins),unconnected=[p for p,n in pins.items() if n is None],clock=pins.get('clk'),fclk=pins.get('fclk'),power={p:n for p,n in pins.items() if p in ('VDD','VSS')},num_io=len(b.getBTerms()),plan_pins=15806)
print(json.dumps(r),flush=True)
Path('/work/physical_floorplan.json').write_text(json.dumps(r,indent=2)+'\n')
assert b.findBTerm('clk_c14') and pins['clk']=='clk_c14' and pins['fclk']=='fclk_in_i_pvw__u_ctl_req_t[0]'
assert not r['unconnected'] and r['orientation']=='MX'
assert r['bbox_dbu']==[371532,1477452,430284,1494732]

for pin in ('clk','fclk'):
    top=b.findBTerm(pins[pin])
    assert top and top.getNet()==u.findITerm(pin).getNet()
for i in range(113):
    it=u.findITerm('d['+str(i)+']')
    top=b.findBTerm('i_pvw__u_ctl_req_t['+str(i)+']')
    assert top and it and top.getNet()==it.getNet(),i
assert len({pins['q['+str(i)+']'] for i in range(113)})==113
r.update(checked_input_bits=113,distinct_output_nets=113,forwarded_clock_top_bit=0)
Path('/work/physical_floorplan.json').write_text(json.dumps(r,indent=2)+'\n')
