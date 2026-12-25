import sys
p=sys.argv[1]; s=open(p).read()
old="""            ident = (s << 3) | g
            group[f'{stn}_{g}'] = dict("""
new="""            ld_g = pr['ld']
            if os.environ.get('OT_KV_LD_PER_GROUP') == '1':
                d_g = (pr.get('cal_pin_edges', CAL_PIN_EDGES) - CAL_PIN_EDGES) - (pr.get('pc_group_pads') or {}).get(f'{stn}_{g}', 0)
                ld_g = LD_RETURN_BASE + d_g
            ident = (s << 3) | g
            group[f'{stn}_{g}'] = dict("""
assert old in s; s=s.replace(old,new,1)
old2="landing_words=[ident, xu, h0_l, (pr['ld'] << 4) | pr['rc'],"; assert old2 in s
s=s.replace(old2,"landing_words=[ident, xu, h0_l, (ld_g << 4) | pr['rc'],",1)
s=s.replace("K_CMDS = [(-110,","LD_RETURN_BASE = 2\nK_CMDS = [(-110,",1)
open(p,'w').write(s)
