"""Reuse transform receipts only for the identical post-transform v7 RTL, with the one measured child substitution."""
import json
from pathlib import Path
def install(seed,early=False):
    import kit_dly_ap,kit_dly_ram,kit_dly_lockup,kit_zl_lockup
    name='kv3_pv_v7_part_bound.sv'
    old=(seed/'rtl'/name).read_bytes()
    declaration=next(line for line in old.splitlines(keepends=True) if b' u_cland_i_pvw__u_ctl_req_t (' in line)
    assert declaration.count(b'ot_dp_clk_landing_cas #')==1 and old.count(declaration)==1
    wanted=old.replace(declaration,b'    kv_cland_w113_ns_541f9_f17280 u_cland_i_pvw__u_ctl_req_t (\n')
    if early:
        import early_binding
        wanted=early_binding.bind(wanted.decode()).encode()
    def reader(record):
        data=json.loads((seed/record).read_bytes())
        def replay(directory,*args,**kwargs):
            assert (Path(directory)/name).read_bytes()==wanted, 'post-transform RTL differs beyond the W113 substitution'
            if record=='dly_ap.json':assert args[0]==data['cfg']
            print('CODEX_Y_BOUND preserved native physical transform '+record,flush=True)
            return data['files']
        return replay
    for mod,n in [(kit_dly_ap,'dly_ap'),(kit_dly_ram,'dly_ram'),(kit_dly_lockup,'dly_lockup'),(kit_zl_lockup,'zl_lockup')]:
        mod.apply_kit=reader(n+'.json')
    import re
    receipt=json.loads((seed/'dly_ram.json').read_bytes())
    rows=receipt['files'][name]
    places=(seed/'macro_place.tcl').read_text()
    def captured_rams(files,t,pins=(),*,clock_sites=()):
        assert json.loads(json.dumps(kit_dly_ram.cfg_of(t)))==receipt['cfg']
        inp,=[Path(f) for f in files if Path(f).name==name]
        assert inp.read_bytes()==wanted
        chunks=[]
        for r in rows['rams']:
            inst=r['physical_inst'].replace('[',r'\[').replace(']',r'\]')
            line,=[l for l in places.splitlines() if '{'+inst+'}' in l]
            xy=re.search(r'-location \{([\d.]+) ([\d.]+)\} -orientation R0 -exact',line)
            assert xy
            exact=list(map(float,xy.groups()))
            assert all(abs(a-b)<0.006 for a,b in zip(exact,r['origin_um']))
            chunks.append(dict(r,origin_um=exact))
        assert len(chunks)==rows['chunks']==6
        print('CODEX_Y_BOUND restored six native SRAM sites from captured placement',flush=True)
        return {name:(wanted.decode(),chunks,rows,{})}
    kit_dly_ram.plan_kit=captured_rams
